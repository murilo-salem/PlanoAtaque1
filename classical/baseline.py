from __future__ import annotations

from dataclasses import dataclass, field
from time import perf_counter
from typing import Any

import numpy as np
from sklearn.decomposition import PCA
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC


@dataclass(slots=True)
class BaselineConfig:
    n_components: int
    kernel: str = "rbf"
    C: float = 1.0
    gamma: str | float = "scale"
    random_state: int = 42


@dataclass(slots=True)
class BaselineTrainingArtifact:
    estimator: Pipeline
    train_time_seconds: float
    num_parameters: int
    metadata: dict[str, Any] = field(default_factory=dict)


def train_pca_svm_baseline(
    X_train: np.ndarray,
    y_train: np.ndarray,
    config: BaselineConfig,
) -> BaselineTrainingArtifact:
    n_components = min(config.n_components, X_train.shape[1], X_train.shape[0])
    pipeline = Pipeline(
        steps=[
            ("pca", PCA(n_components=n_components, random_state=config.random_state)),
            (
                "svm",
                SVC(
                    kernel=config.kernel,
                    C=config.C,
                    gamma=config.gamma,
                    probability=True,
                    random_state=config.random_state,
                ),
            ),
        ]
    )

    start_time = perf_counter()
    pipeline.fit(np.asarray(X_train, dtype=float), np.asarray(y_train, dtype=int))
    train_time_seconds = perf_counter() - start_time

    pca = pipeline.named_steps["pca"]
    svm = pipeline.named_steps["svm"]
    support_vectors = int(svm.support_vectors_.shape[0])
    num_parameters = int(
        pca.components_.size
        + svm.support_vectors_.size
        + svm.dual_coef_.size
        + svm.intercept_.size
    )

    metadata = {
        "support_vector_count": support_vectors,
        "pca_explained_variance_ratio": pca.explained_variance_ratio_.astype(float).tolist(),
        "n_components": int(n_components),
    }
    return BaselineTrainingArtifact(
        estimator=pipeline,
        train_time_seconds=train_time_seconds,
        num_parameters=num_parameters,
        metadata=metadata,
    )


def predict_with_baseline(
    artifact: BaselineTrainingArtifact,
    X: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    probabilities = artifact.estimator.predict_proba(np.asarray(X, dtype=float))
    predictions = probabilities.argmax(axis=1)
    return predictions.astype(int), probabilities.astype(float)
