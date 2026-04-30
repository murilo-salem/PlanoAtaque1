from __future__ import annotations

from dataclasses import dataclass, field
from time import perf_counter
from typing import Any

import numpy as np
from sklearn.preprocessing import MinMaxScaler

from quantum.encoding import quantum_kernel


@dataclass(slots=True)
class QPCAConfig:
    n_components: int
    angle_scale: float = float(np.pi)
    fit_sample_size: int | None = 256
    random_state: int = 42


@dataclass(slots=True)
class QPCAReport:
    eigenvalues: list[float]
    explained_variance_ratio: list[float]
    fit_time_seconds: float
    kernel_shape: tuple[int, int]
    metadata: dict[str, Any] = field(default_factory=dict)


class QPCAFeatureExtractor:
    def __init__(self, config: QPCAConfig) -> None:
        self.config = config
        self.fit_samples_: np.ndarray | None = None
        self.alphas_: np.ndarray | None = None
        self.lambdas_: np.ndarray | None = None
        self.train_kernel_mean_: np.ndarray | None = None
        self.train_kernel_global_mean_: float | None = None
        self.output_scaler_: MinMaxScaler | None = None
        self.report_: QPCAReport | None = None

    def _subsample(self, X: np.ndarray) -> np.ndarray:
        if self.config.fit_sample_size is None or X.shape[0] <= self.config.fit_sample_size:
            return X
        rng = np.random.default_rng(self.config.random_state)
        indices = np.sort(
            rng.choice(X.shape[0], size=self.config.fit_sample_size, replace=False)
        )
        return X[indices]

    @staticmethod
    def _center_train_kernel(K: np.ndarray) -> tuple[np.ndarray, np.ndarray, float]:
        row_mean = K.mean(axis=0)
        global_mean = float(K.mean())
        centered = K - row_mean[None, :] - row_mean[:, None] + global_mean
        return centered, row_mean, global_mean

    @staticmethod
    def _center_test_kernel(
        K: np.ndarray,
        train_row_mean: np.ndarray,
        train_global_mean: float,
    ) -> np.ndarray:
        row_mean = K.mean(axis=1, keepdims=True)
        return K - train_row_mean[None, :] - row_mean + train_global_mean

    def fit(self, X: np.ndarray) -> "QPCAFeatureExtractor":
        start_time = perf_counter()
        fit_samples = self._subsample(np.asarray(X, dtype=float))
        K = quantum_kernel(
            fit_samples,
            fit_samples,
            angle_scale=self.config.angle_scale,
        )
        K_centered, train_row_mean, train_global_mean = self._center_train_kernel(K)

        eigenvalues, eigenvectors = np.linalg.eigh(K_centered)
        order = np.argsort(eigenvalues)[::-1]
        eigenvalues = eigenvalues[order]
        eigenvectors = eigenvectors[:, order]

        positive = eigenvalues > 1e-10
        eigenvalues = eigenvalues[positive]
        eigenvectors = eigenvectors[:, positive]

        if eigenvalues.size == 0:
            raise RuntimeError("QPCA produced no positive eigenvalues. Reduce n_components or inspect data.")

        n_components = min(self.config.n_components, eigenvalues.size)
        self.lambdas_ = eigenvalues[:n_components]
        self.alphas_ = eigenvectors[:, :n_components] / np.sqrt(self.lambdas_[None, :])
        self.fit_samples_ = fit_samples
        self.train_kernel_mean_ = train_row_mean
        self.train_kernel_global_mean_ = train_global_mean

        train_projection = self._project(X)
        self.output_scaler_ = MinMaxScaler()
        self.output_scaler_.fit(train_projection)

        explained = self.lambdas_ / np.sum(eigenvalues)
        self.report_ = QPCAReport(
            eigenvalues=self.lambdas_.astype(float).tolist(),
            explained_variance_ratio=explained.astype(float).tolist(),
            fit_time_seconds=perf_counter() - start_time,
            kernel_shape=K.shape,
            metadata={
                "fit_sample_count": int(fit_samples.shape[0]),
                "n_components": int(n_components),
            },
        )
        return self

    def _project(self, X: np.ndarray) -> np.ndarray:
        if self.fit_samples_ is None or self.alphas_ is None:
            raise RuntimeError("QPCAFeatureExtractor must be fitted before transform.")
        if self.train_kernel_mean_ is None or self.train_kernel_global_mean_ is None:
            raise RuntimeError("QPCA centering statistics are missing.")

        K = quantum_kernel(
            np.asarray(X, dtype=float),
            self.fit_samples_,
            angle_scale=self.config.angle_scale,
        )
        centered = self._center_test_kernel(
            K,
            train_row_mean=self.train_kernel_mean_,
            train_global_mean=self.train_kernel_global_mean_,
        )
        return centered @ self.alphas_

    def transform(self, X: np.ndarray) -> np.ndarray:
        projection = self._project(X)
        if self.output_scaler_ is None:
            raise RuntimeError("QPCA output scaler is missing.")
        return self.output_scaler_.transform(projection)

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        self.fit(X)
        return self.transform(X)
