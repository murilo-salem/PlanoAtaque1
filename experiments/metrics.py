from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter
from typing import Any

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    balanced_accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    precision_recall_curve,
    recall_score,
    roc_auc_score,
    roc_curve,
)


@dataclass(slots=True)
class EvaluationArtifacts:
    metrics: dict[str, Any]
    roc_curve: dict[str, list[float]]
    pr_curve: dict[str, list[float]]
    confusion_matrix: list[list[int]]


def evaluate_binary_classifier(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    y_score: np.ndarray,
) -> EvaluationArtifacts:
    y_true = np.asarray(y_true, dtype=int)
    y_pred = np.asarray(y_pred, dtype=int)
    y_score = np.asarray(y_score, dtype=float)

    fpr, tpr, thresholds = roc_curve(y_true, y_score)
    precision_curve, recall_curve, pr_thresholds = precision_recall_curve(y_true, y_score)
    metrics = {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision": float(precision_score(y_true, y_pred, zero_division=0)),
        "recall": float(recall_score(y_true, y_pred, zero_division=0)),
        "f1": float(f1_score(y_true, y_pred, zero_division=0)),
        "roc_auc": float(roc_auc_score(y_true, y_score)),
        "pr_auc": float(average_precision_score(y_true, y_score)),
        "balanced_accuracy": float(balanced_accuracy_score(y_true, y_pred)),
    }
    matrix = confusion_matrix(y_true, y_pred).astype(int).tolist()

    return EvaluationArtifacts(
        metrics=metrics,
        roc_curve={
            "fpr": fpr.astype(float).tolist(),
            "tpr": tpr.astype(float).tolist(),
            "thresholds": thresholds.astype(float).tolist(),
        },
        pr_curve={
            "precision": precision_curve.astype(float).tolist(),
            "recall": recall_curve.astype(float).tolist(),
            "thresholds": pr_thresholds.astype(float).tolist(),
        },
        confusion_matrix=matrix,
    )


def timed_predict_proba(
    estimator: Any,
    X: np.ndarray,
) -> tuple[np.ndarray, float]:
    start_time = perf_counter()
    probabilities = estimator.predict_proba(X)
    inference_time = perf_counter() - start_time
    return np.asarray(probabilities, dtype=float), inference_time
