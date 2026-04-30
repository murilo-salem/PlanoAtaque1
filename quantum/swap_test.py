from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import numpy as np
from qiskit import QuantumCircuit

from quantum.encoding import single_qubit_fidelity


@dataclass(slots=True)
class SwapTestConfig:
    n_features: int
    angle_scale: float = float(np.pi)
    redundancy_weight: float = 0.5


@dataclass(slots=True)
class SwapTestReport:
    selected_indices: list[int]
    selected_feature_names: list[str]
    relevance_scores: list[float]
    average_redundancy_scores: list[float]
    metadata: dict[str, Any] = field(default_factory=dict)


def build_swap_test_circuit(theta_a: float, theta_b: float) -> QuantumCircuit:
    circuit = QuantumCircuit(3, 1, name="swap_test")
    circuit.h(0)
    circuit.ry(theta_a, 1)
    circuit.ry(theta_b, 2)
    circuit.cswap(0, 1, 2)
    circuit.h(0)
    circuit.measure(0, 0)
    return circuit


def average_swap_similarity(
    feature_a: np.ndarray,
    feature_b: np.ndarray,
    angle_scale: float = float(np.pi),
) -> float:
    fidelities = single_qubit_fidelity(
        feature_a,
        feature_b,
        angle_scale=angle_scale,
    )
    return float(np.mean(fidelities))


class SwapTestFeatureSelector:
    def __init__(self, config: SwapTestConfig) -> None:
        self.config = config
        self.selected_indices_: np.ndarray | None = None
        self.selected_feature_names_: list[str] | None = None
        self.relevance_scores_: np.ndarray | None = None
        self.redundancy_matrix_: np.ndarray | None = None
        self.report_: SwapTestReport | None = None

    def fit(
        self,
        X: np.ndarray,
        y: np.ndarray,
        feature_names: list[str] | None = None,
    ) -> "SwapTestFeatureSelector":
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=int)
        n_total_features = X.shape[1]
        n_features = min(self.config.n_features, n_total_features)

        benign_mean = X[y == 0].mean(axis=0)
        attack_mean = X[y == 1].mean(axis=0)
        relevance = 1.0 - single_qubit_fidelity(
            benign_mean,
            attack_mean,
            angle_scale=self.config.angle_scale,
        )

        redundancy = np.eye(n_total_features, dtype=float)
        for i in range(n_total_features):
            for j in range(i + 1, n_total_features):
                score = average_swap_similarity(
                    X[:, i],
                    X[:, j],
                    angle_scale=self.config.angle_scale,
                )
                redundancy[i, j] = score
                redundancy[j, i] = score

        selected: list[int] = []
        remaining = set(range(n_total_features))

        while len(selected) < n_features and remaining:
            scores: list[tuple[float, int]] = []
            for idx in remaining:
                if selected:
                    redundancy_penalty = float(np.mean(redundancy[idx, selected]))
                else:
                    redundancy_penalty = 0.0
                score = float(relevance[idx] - self.config.redundancy_weight * redundancy_penalty)
                scores.append((score, idx))
            scores.sort(reverse=True)
            best_idx = scores[0][1]
            selected.append(best_idx)
            remaining.remove(best_idx)

        selected_array = np.array(selected, dtype=int)
        feature_names = feature_names or [f"feature_{idx}" for idx in range(n_total_features)]
        selected_feature_names = [feature_names[idx] for idx in selected]

        self.selected_indices_ = selected_array
        self.selected_feature_names_ = selected_feature_names
        self.relevance_scores_ = relevance
        self.redundancy_matrix_ = redundancy

        selected_redundancy = []
        for idx in selected_array:
            peers = [peer for peer in selected_array if peer != idx]
            if peers:
                selected_redundancy.append(float(np.mean(redundancy[idx, peers])))
            else:
                selected_redundancy.append(0.0)
        self.report_ = SwapTestReport(
            selected_indices=selected_array.tolist(),
            selected_feature_names=selected_feature_names,
            relevance_scores=[float(relevance[idx]) for idx in selected_array],
            average_redundancy_scores=selected_redundancy,
            metadata={
                "redundancy_weight": float(self.config.redundancy_weight),
                "n_input_features": int(n_total_features),
                "n_selected_features": int(selected_array.size),
            },
        )
        return self

    def transform(self, X: np.ndarray) -> np.ndarray:
        if self.selected_indices_ is None:
            raise RuntimeError("SwapTestFeatureSelector must be fitted before transform.")
        return np.asarray(X, dtype=float)[:, self.selected_indices_]

    def fit_transform(
        self,
        X: np.ndarray,
        y: np.ndarray,
        feature_names: list[str] | None = None,
    ) -> np.ndarray:
        self.fit(X, y, feature_names=feature_names)
        return self.transform(X)
