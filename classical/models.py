from __future__ import annotations

from dataclasses import dataclass, field
from time import perf_counter
from typing import Any

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC


@dataclass(slots=True)
class ClassicalModelConfig:
    model_name: str
    random_state: int = 42
    C: float = 1.0
    gamma: str | float = "scale"
    max_iter: int = 2_000
    n_estimators: int = 300


@dataclass(slots=True)
class ClassicalModelArtifact:
    estimator: Any
    train_time_seconds: float
    num_parameters: int
    metadata: dict[str, Any] = field(default_factory=dict)


def build_classical_estimator(config: ClassicalModelConfig) -> Any:
    model_name = config.model_name.lower()
    if model_name == "svm":
        return SVC(
            kernel="rbf",
            C=config.C,
            gamma=config.gamma,
            probability=True,
            random_state=config.random_state,
        )
    if model_name == "logistic_regression":
        return LogisticRegression(
            max_iter=config.max_iter,
            random_state=config.random_state,
        )
    if model_name == "random_forest":
        return RandomForestClassifier(
            n_estimators=config.n_estimators,
            random_state=config.random_state,
            n_jobs=-1,
        )
    raise ValueError(f"Unsupported classical model: {config.model_name}")


def estimate_model_complexity(estimator: Any) -> int:
    if isinstance(estimator, SVC):
        return int(
            estimator.support_vectors_.size
            + estimator.dual_coef_.size
            + estimator.intercept_.size
        )
    if isinstance(estimator, LogisticRegression):
        return int(estimator.coef_.size + estimator.intercept_.size)
    if isinstance(estimator, RandomForestClassifier):
        return int(sum(tree.tree_.node_count for tree in estimator.estimators_))
    return 0


def train_classical_model(
    X_train: np.ndarray,
    y_train: np.ndarray,
    config: ClassicalModelConfig,
) -> ClassicalModelArtifact:
    estimator = build_classical_estimator(config)
    start_time = perf_counter()
    estimator.fit(np.asarray(X_train, dtype=float), np.asarray(y_train, dtype=int))
    train_time_seconds = perf_counter() - start_time

    metadata = {
        "model_name": config.model_name,
    }
    if isinstance(estimator, SVC):
        metadata["support_vector_count"] = int(estimator.support_vectors_.shape[0])
    if isinstance(estimator, LogisticRegression):
        metadata["solver"] = str(estimator.solver)
    if isinstance(estimator, RandomForestClassifier):
        metadata["n_estimators"] = int(len(estimator.estimators_))

    return ClassicalModelArtifact(
        estimator=estimator,
        train_time_seconds=train_time_seconds,
        num_parameters=estimate_model_complexity(estimator),
        metadata=metadata,
    )


def predict_with_classical_model(
    artifact: ClassicalModelArtifact,
    X: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    probabilities = artifact.estimator.predict_proba(np.asarray(X, dtype=float))
    predictions = probabilities.argmax(axis=1)
    return predictions.astype(int), probabilities.astype(float)
