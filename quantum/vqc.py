from __future__ import annotations

from dataclasses import dataclass, field
from time import perf_counter
from typing import Any

import numpy as np
from scipy.optimize import minimize as scipy_minimize
from qiskit.primitives import StatevectorSampler
from qiskit_aer import AerSimulator
from qiskit_aer.primitives import SamplerV2 as AerSamplerV2
from qiskit_algorithms.optimizers import COBYLA, SPSA
from qiskit_machine_learning.algorithms.classifiers import VQC
from qiskit.circuit.library import real_amplitudes

from quantum.encoding import build_angle_encoding_circuit


@dataclass(slots=True)
class VQCConfig:
    num_qubits: int
    reps: int = 2
    optimizer_name: str = "cobyla"
    maxiter: int = 40
    loss: str = "cross_entropy"
    backend: str = "auto"
    shots: int = 1024
    random_state: int = 42
    entanglement: str = "linear"


@dataclass(slots=True)
class VQCTrainingArtifact:
    estimator: VQC
    train_time_seconds: float
    num_parameters: int
    loss_history: list[float]
    metadata: dict[str, Any] = field(default_factory=dict)


def available_aer_devices() -> tuple[str, ...]:
    try:
        return tuple(AerSimulator().available_devices())
    except Exception:  # noqa: BLE001
        return tuple()


def _make_optimizer(
    name: str,
    maxiter: int,
    random_state: int,
    num_parameters: int,
    loss_history: list[float],
) -> Any:
    name = name.lower()
    if name == "cobyla":
        effective_maxiter = max(maxiter, num_parameters + 2)

        def minimize_with_history(fun, x0, jac=None, bounds=None):
            del jac, bounds

            def callback(xk):
                loss_history.append(float(fun(np.asarray(xk, dtype=float))))

            return scipy_minimize(
                fun=fun,
                x0=x0,
                method="COBYLA",
                callback=callback,
                options={
                    "maxiter": effective_maxiter,
                    "disp": False,
                },
            )

        return minimize_with_history
    if name == "spsa":
        def minimize_with_history(fun, x0, jac=None, bounds=None):
            del jac, bounds

            def spsa_callback(_nfev, _params, loss, _step, _accepted):
                loss_history.append(float(loss))

            optimizer = SPSA(maxiter=maxiter, callback=spsa_callback)
            return optimizer.minimize(fun=fun, x0=x0)

        return minimize_with_history
    raise ValueError(f"Unsupported optimizer: {name}")


def _make_sampler(config: VQCConfig) -> tuple[Any, dict[str, Any]]:
    devices = available_aer_devices()
    backend = config.backend.lower()
    backend_name = "statevector"
    sampler: Any

    if backend == "statevector":
        sampler = StatevectorSampler(seed=config.random_state)
    elif backend == "aer":
        sampler = AerSamplerV2(default_shots=config.shots, seed=config.random_state)
        backend_name = "aer_cpu"
    elif backend == "aer_gpu":
        if "GPU" not in devices:
            sampler = StatevectorSampler(seed=config.random_state)
            backend_name = "statevector_fallback_no_gpu"
        else:
            sampler = AerSamplerV2(
                default_shots=config.shots,
                seed=config.random_state,
                options={"backend_options": {"method": "statevector", "device": "GPU"}},
            )
            backend_name = "aer_gpu"
    elif backend == "auto":
        if "GPU" in devices:
            sampler = AerSamplerV2(
                default_shots=config.shots,
                seed=config.random_state,
                options={"backend_options": {"method": "statevector", "device": "GPU"}},
            )
            backend_name = "aer_gpu"
        else:
            sampler = StatevectorSampler(seed=config.random_state)
    else:
        raise ValueError(f"Unsupported quantum backend: {config.backend}")

    metadata = {
        "backend": backend_name,
        "requested_backend": config.backend,
        "aer_available_devices": list(devices),
        "shots": int(config.shots),
    }
    return sampler, metadata


def _cross_entropy_loss(
    probabilities: np.ndarray,
    labels: np.ndarray,
) -> float:
    probabilities = np.clip(np.asarray(probabilities, dtype=float), 1e-9, 1.0)
    labels = np.asarray(labels, dtype=int)
    one_hot = np.eye(probabilities.shape[1], dtype=float)[labels]
    return float(-np.mean(np.sum(one_hot * np.log(probabilities), axis=1)))


def train_vqc_classifier(
    X_train: np.ndarray,
    y_train: np.ndarray,
    config: VQCConfig,
) -> VQCTrainingArtifact:
    loss_history: list[float] = []
    X_train_array = np.asarray(X_train, dtype=float)
    y_train_array = np.asarray(y_train, dtype=int)
    feature_map = build_angle_encoding_circuit(config.num_qubits)
    ansatz = real_amplitudes(
        num_qubits=config.num_qubits,
        reps=config.reps,
        entanglement=config.entanglement,
    )
    optimizer = _make_optimizer(
        config.optimizer_name,
        config.maxiter,
        config.random_state,
        ansatz.num_parameters,
        loss_history,
    )
    sampler, backend_metadata = _make_sampler(config)
    rng = np.random.default_rng(config.random_state)
    initial_point = rng.uniform(-0.1, 0.1, size=ansatz.num_parameters)

    estimator = VQC(
        num_qubits=config.num_qubits,
        feature_map=feature_map,
        ansatz=ansatz,
        loss=config.loss,
        optimizer=optimizer,
        initial_point=initial_point,
        sampler=sampler,
        interpret=lambda bitstring: bitstring % 2,
        output_shape=2,
        callback=None,
    )
    initial_probabilities = estimator.neural_network.forward(X_train_array, initial_point)
    initial_loss = _cross_entropy_loss(initial_probabilities, y_train_array)

    start_time = perf_counter()
    estimator.fit(X_train_array, y_train_array)
    train_time_seconds = perf_counter() - start_time
    final_probabilities = estimator.neural_network.forward(X_train_array, estimator.weights)
    final_loss = _cross_entropy_loss(final_probabilities, y_train_array)
    if not loss_history:
        loss_history = [initial_loss, final_loss]
    else:
        if not np.isclose(loss_history[0], initial_loss):
            loss_history.insert(0, initial_loss)
        if not np.isclose(loss_history[-1], final_loss):
            loss_history.append(final_loss)

    metadata = {
        "optimizer": config.optimizer_name,
        "loss": config.loss,
        "reps": int(config.reps),
        "entanglement": config.entanglement,
        "initial_train_loss": initial_loss,
        "final_train_loss": final_loss,
        "history_points": int(len(loss_history)),
        **backend_metadata,
    }
    return VQCTrainingArtifact(
        estimator=estimator,
        train_time_seconds=train_time_seconds,
        num_parameters=int(ansatz.num_parameters),
        loss_history=loss_history,
        metadata=metadata,
    )


def predict_with_vqc(
    artifact: VQCTrainingArtifact,
    X: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    probabilities = artifact.estimator.predict_proba(np.asarray(X, dtype=float))
    predictions = probabilities.argmax(axis=1)
    return predictions.astype(int), probabilities.astype(float)
