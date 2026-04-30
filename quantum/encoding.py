from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from qiskit.circuit import ParameterVector, QuantumCircuit


@dataclass(slots=True)
class AngleEncodingConfig:
    num_qubits: int
    angle_scale: float = float(np.pi)


def clip_unit_interval(X: np.ndarray) -> np.ndarray:
    return np.clip(np.asarray(X, dtype=float), 0.0, 1.0)


def build_angle_encoding_circuit(
    num_qubits: int,
    angle_scale: float = float(np.pi),
) -> QuantumCircuit:
    parameters = ParameterVector("x", num_qubits)
    circuit = QuantumCircuit(num_qubits, name="angle_encoding")
    for index, parameter in enumerate(parameters):
        circuit.ry(angle_scale * parameter, index)
    return circuit


def single_qubit_state(value: float, angle_scale: float = float(np.pi)) -> np.ndarray:
    theta = float(value) * angle_scale
    return np.array(
        [
            np.cos(theta / 2.0),
            np.sin(theta / 2.0),
        ],
        dtype=float,
    )


def angle_encoded_statevector(
    sample: np.ndarray,
    angle_scale: float = float(np.pi),
) -> np.ndarray:
    state = np.array([1.0], dtype=float)
    for value in clip_unit_interval(sample):
        state = np.kron(state, single_qubit_state(value, angle_scale=angle_scale))
    norm = np.linalg.norm(state)
    if norm == 0:
        return state
    return state / norm


def angle_encoded_state_matrix(
    X: np.ndarray,
    angle_scale: float = float(np.pi),
) -> np.ndarray:
    samples = clip_unit_interval(X)
    return np.vstack(
        [angle_encoded_statevector(sample, angle_scale=angle_scale) for sample in samples]
    )


def quantum_kernel(
    X_a: np.ndarray,
    X_b: np.ndarray,
    angle_scale: float = float(np.pi),
) -> np.ndarray:
    A = clip_unit_interval(X_a) * angle_scale
    B = clip_unit_interval(X_b) * angle_scale
    deltas = A[:, None, :] - B[None, :, :]
    amplitudes = np.prod(np.cos(deltas / 2.0), axis=-1)
    return np.square(amplitudes)


def single_qubit_fidelity(
    values_a: np.ndarray,
    values_b: np.ndarray,
    angle_scale: float = float(np.pi),
) -> np.ndarray:
    diff = (np.asarray(values_a, dtype=float) - np.asarray(values_b, dtype=float)) * angle_scale
    return np.square(np.cos(diff / 2.0))
