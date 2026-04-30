from __future__ import annotations

import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from time import perf_counter
from typing import Any

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.calibration import calibration_curve
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.isotonic import IsotonicRegression
from sklearn.metrics import (
    balanced_accuracy_score,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_curve,
)
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from classical.models import (  # noqa: E402
    ClassicalModelArtifact,
    ClassicalModelConfig,
    predict_with_classical_model,
    train_classical_model,
)
from experiments.metrics import evaluate_binary_classifier  # noqa: E402
from preprocessing.preprocess import (  # noqa: E402
    DatasetConfig,
    PreparedDataset,
    prepare_dataset,
)
from quantum.qpca import QPCAConfig, QPCAFeatureExtractor  # noqa: E402
from quantum.swap_test import SwapTestConfig, SwapTestFeatureSelector  # noqa: E402


PATH_TEST_ROOT = ROOT / "results" / "path_tests"
CACHE_DIR = PATH_TEST_ROOT / "_cache"


@dataclass(slots=True)
class DatasetPreset:
    dataset_name: str
    initial_feature_cap: int = 16
    quantum_features: int = 8
    max_train_samples: int = 512
    max_test_samples: int = 512
    qpca_fit_samples: int = 256
    seed: int = 42
    use_local_only: bool = True
    cicids_rows_per_file: int | None = 0
    max_preprocess_train_rows: int | None = None
    max_preprocess_test_rows: int | None = None


DATASET_PRESETS = {
    "nsl_kdd": DatasetPreset(dataset_name="nsl_kdd"),
    "cicids2017": DatasetPreset(dataset_name="cicids2017"),
}


@dataclass(slots=True)
class DatasetSplit:
    dataset_name: str
    X_train: np.ndarray
    y_train: np.ndarray
    X_calib: np.ndarray
    y_calib: np.ndarray
    X_test: np.ndarray
    y_test: np.ndarray
    feature_names: list[str]
    metadata: dict[str, Any]


def make_serializable(value: Any) -> Any:
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, dict):
        return {str(key): make_serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [make_serializable(item) for item in value]
    if isinstance(value, np.generic):
        return value.item()
    return value


def save_json(payload: dict[str, Any], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8") as handle:
        json.dump(make_serializable(payload), handle, indent=2, sort_keys=True)


def load_or_prepare_dataset(dataset_name: str) -> PreparedDataset:
    preset = DATASET_PRESETS[dataset_name]
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = CACHE_DIR / f"{dataset_name}.npz"
    metadata_path = CACHE_DIR / f"{dataset_name}_metadata.json"
    if cache_path.exists() and metadata_path.exists():
        cached = np.load(cache_path, allow_pickle=True)
        with metadata_path.open("r", encoding="utf-8") as handle:
            metadata = json.load(handle)
        return PreparedDataset(
            dataset_name=dataset_name,
            X_train=cached["X_train"].astype(float),
            X_test=cached["X_test"].astype(float),
            y_train=cached["y_train"].astype(int),
            y_test=cached["y_test"].astype(int),
            feature_names=cached["feature_names"].astype(object).tolist(),
            metadata=metadata,
        )

    cicids_rows_per_file = None if preset.cicids_rows_per_file == 0 else preset.cicids_rows_per_file
    dataset = prepare_dataset(
        DatasetConfig(
            dataset_name=dataset_name,
            data_dir=ROOT / "data",
            initial_feature_cap=preset.initial_feature_cap,
            random_state=preset.seed,
            max_preprocess_train_rows=preset.max_preprocess_train_rows,
            max_preprocess_test_rows=preset.max_preprocess_test_rows,
            max_train_samples=preset.max_train_samples,
            max_test_samples=preset.max_test_samples,
            cicids_rows_per_file=cicids_rows_per_file,
            use_local_only=preset.use_local_only,
        )
    )
    np.savez_compressed(
        cache_path,
        X_train=dataset.X_train,
        X_test=dataset.X_test,
        y_train=dataset.y_train,
        y_test=dataset.y_test,
        feature_names=np.asarray(dataset.feature_names, dtype=object),
    )
    save_json(dataset.metadata, metadata_path)
    return dataset


def make_calibration_split(
    dataset: PreparedDataset,
    calibration_fraction: float = 0.25,
    random_state: int = 42,
) -> DatasetSplit:
    X_train, X_calib, y_train, y_calib = train_test_split(
        dataset.X_train,
        dataset.y_train,
        test_size=calibration_fraction,
        random_state=random_state,
        stratify=dataset.y_train,
    )
    metadata = dict(dataset.metadata)
    metadata["calibration_fraction"] = calibration_fraction
    metadata["core_train_samples"] = int(X_train.shape[0])
    metadata["calibration_samples"] = int(X_calib.shape[0])
    return DatasetSplit(
        dataset_name=dataset.dataset_name,
        X_train=X_train.astype(float),
        y_train=y_train.astype(int),
        X_calib=X_calib.astype(float),
        y_calib=y_calib.astype(int),
        X_test=dataset.X_test.astype(float),
        y_test=dataset.y_test.astype(int),
        feature_names=list(dataset.feature_names),
        metadata=metadata,
    )


def apply_pca_reduction(
    X_train: np.ndarray,
    X_other: np.ndarray,
    n_components: int,
    random_state: int,
) -> tuple[np.ndarray, np.ndarray, dict[str, Any]]:
    n_components = min(n_components, X_train.shape[1], X_train.shape[0])
    reducer = PCA(n_components=n_components, random_state=random_state)
    start_time = perf_counter()
    X_train_reduced = reducer.fit_transform(X_train)
    fit_time = perf_counter() - start_time
    X_other_reduced = reducer.transform(X_other)
    metadata = {
        "reducer": "pca",
        "fit_time_seconds": fit_time,
        "explained_variance_ratio": reducer.explained_variance_ratio_.astype(float).tolist(),
        "n_components": int(n_components),
    }
    return X_train_reduced, X_other_reduced, metadata


def fit_qpca_reducer(
    X_train: np.ndarray,
    n_components: int,
    fit_sample_size: int,
    random_state: int,
) -> QPCAFeatureExtractor:
    qpca = QPCAFeatureExtractor(
        QPCAConfig(
            n_components=n_components,
            fit_sample_size=fit_sample_size,
            random_state=random_state,
        )
    )
    qpca.fit(X_train)
    return qpca


def apply_qpca_reduction(
    X_train: np.ndarray,
    X_other: np.ndarray,
    n_components: int,
    fit_sample_size: int,
    random_state: int,
) -> tuple[np.ndarray, np.ndarray, dict[str, Any], QPCAFeatureExtractor]:
    qpca = fit_qpca_reducer(
        X_train=X_train,
        n_components=n_components,
        fit_sample_size=fit_sample_size,
        random_state=random_state,
    )
    X_train_reduced = qpca.transform(X_train)
    X_other_reduced = qpca.transform(X_other)
    metadata = make_serializable(asdict(qpca.report_))
    metadata["reducer"] = "qpca"
    return X_train_reduced, X_other_reduced, metadata, qpca


def fit_swap_selector(
    X_train: np.ndarray,
    y_train: np.ndarray,
    feature_names: list[str],
    n_features: int,
    redundancy_weight: float,
) -> SwapTestFeatureSelector:
    selector = SwapTestFeatureSelector(
        SwapTestConfig(
            n_features=n_features,
            redundancy_weight=redundancy_weight,
        )
    )
    selector.fit(X_train, y_train, feature_names=feature_names)
    return selector


def apply_swap_selection(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_other: np.ndarray,
    feature_names: list[str],
    n_features: int,
    redundancy_weight: float,
) -> tuple[np.ndarray, np.ndarray, dict[str, Any], SwapTestFeatureSelector]:
    selector = fit_swap_selector(
        X_train=X_train,
        y_train=y_train,
        feature_names=feature_names,
        n_features=n_features,
        redundancy_weight=redundancy_weight,
    )
    X_train_reduced = selector.transform(X_train)
    X_other_reduced = selector.transform(X_other)
    metadata = make_serializable(asdict(selector.report_))
    metadata["reducer"] = "swap_selection"
    return X_train_reduced, X_other_reduced, metadata, selector


def transform_for_quantum_pipeline(
    pipeline_name: str,
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_targets: dict[str, np.ndarray],
    feature_names: list[str],
    preset: DatasetPreset,
    redundancy_weight: float = 0.5,
) -> tuple[np.ndarray, dict[str, np.ndarray], dict[str, Any]]:
    transformed_targets: dict[str, np.ndarray] = {}
    if pipeline_name == "qpca_vqc":
        qpca = fit_qpca_reducer(
            X_train=X_train,
            n_components=preset.quantum_features,
            fit_sample_size=preset.qpca_fit_samples,
            random_state=preset.seed,
        )
        transformed_train = qpca.transform(X_train)
        for target_name, target_array in X_targets.items():
            transformed_targets[target_name] = qpca.transform(target_array)
        metadata = make_serializable(asdict(qpca.report_))
        metadata["pipeline"] = pipeline_name
        return transformed_train, transformed_targets, metadata

    if pipeline_name == "swap_vqc":
        selector = fit_swap_selector(
            X_train=X_train,
            y_train=y_train,
            feature_names=feature_names,
            n_features=preset.quantum_features,
            redundancy_weight=redundancy_weight,
        )
        transformed_train = selector.transform(X_train)
        for target_name, target_array in X_targets.items():
            transformed_targets[target_name] = selector.transform(target_array)
        metadata = make_serializable(asdict(selector.report_))
        metadata["pipeline"] = pipeline_name
        return transformed_train, transformed_targets, metadata

    raise ValueError(f"Unsupported quantum pipeline: {pipeline_name}")


def evaluate_scores(
    y_true: np.ndarray,
    y_score: np.ndarray,
    threshold: float = 0.5,
) -> dict[str, Any]:
    y_score = np.asarray(y_score, dtype=float)
    y_pred = (y_score >= threshold).astype(int)
    evaluation = evaluate_binary_classifier(y_true, y_pred, y_score)
    payload = {
        "metrics": evaluation.metrics,
        "roc_curve": evaluation.roc_curve,
        "pr_curve": evaluation.pr_curve,
        "confusion_matrix": evaluation.confusion_matrix,
        "threshold": float(threshold),
    }
    return payload


def run_classical_model_evaluation(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_test: np.ndarray,
    y_test: np.ndarray,
    model_name: str,
    random_state: int = 42,
) -> dict[str, Any]:
    artifact = train_classical_model(
        X_train,
        y_train,
        ClassicalModelConfig(model_name=model_name, random_state=random_state),
    )
    inference_start = perf_counter()
    predictions, probabilities = predict_with_classical_model(artifact, X_test)
    inference_time_seconds = perf_counter() - inference_start
    evaluation = evaluate_binary_classifier(y_test, predictions, probabilities[:, 1])
    return {
        "metrics": evaluation.metrics,
        "roc_curve": evaluation.roc_curve,
        "pr_curve": evaluation.pr_curve,
        "confusion_matrix": evaluation.confusion_matrix,
        "train_time_seconds": artifact.train_time_seconds,
        "inference_time_seconds": inference_time_seconds,
        "num_parameters": artifact.num_parameters,
        "model_metadata": artifact.metadata,
    }


def threshold_sweep(
    y_true: np.ndarray,
    y_score: np.ndarray,
    thresholds: np.ndarray,
    dataset_name: str,
    pipeline_name: str,
    split_name: str,
) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    y_true = np.asarray(y_true, dtype=int)
    y_score = np.asarray(y_score, dtype=float)
    for threshold in thresholds:
        y_pred = (y_score >= threshold).astype(int)
        rows.append(
            {
                "dataset": dataset_name,
                "pipeline": pipeline_name,
                "split": split_name,
                "threshold": float(threshold),
                "f1": float(f1_score(y_true, y_pred, zero_division=0)),
                "precision": float(precision_score(y_true, y_pred, zero_division=0)),
                "recall": float(recall_score(y_true, y_pred, zero_division=0)),
                "balanced_accuracy": float(
                    balanced_accuracy_score(y_true, y_pred)
                ),
            }
        )
    return pd.DataFrame(rows)


def fit_platt_scaler(scores: np.ndarray, labels: np.ndarray) -> LogisticRegression:
    model = LogisticRegression(max_iter=1000, random_state=42)
    model.fit(np.asarray(scores, dtype=float).reshape(-1, 1), np.asarray(labels, dtype=int))
    return model


def apply_platt_scaler(model: LogisticRegression, scores: np.ndarray) -> np.ndarray:
    return model.predict_proba(np.asarray(scores, dtype=float).reshape(-1, 1))[:, 1]


def fit_isotonic_scaler(scores: np.ndarray, labels: np.ndarray) -> IsotonicRegression:
    model = IsotonicRegression(out_of_bounds="clip")
    model.fit(np.asarray(scores, dtype=float), np.asarray(labels, dtype=int))
    return model


def apply_isotonic_scaler(model: IsotonicRegression, scores: np.ndarray) -> np.ndarray:
    return np.asarray(model.predict(np.asarray(scores, dtype=float)), dtype=float)


def build_calibration_curve_payload(
    labels: np.ndarray,
    scores: np.ndarray,
    n_bins: int = 10,
) -> dict[str, list[float]]:
    prob_true, prob_pred = calibration_curve(
        np.asarray(labels, dtype=int),
        np.asarray(scores, dtype=float),
        n_bins=n_bins,
        strategy="quantile",
    )
    return {
        "prob_true": prob_true.astype(float).tolist(),
        "prob_pred": prob_pred.astype(float).tolist(),
    }


def latest_full_run_quantum_pipeline(dataset_name: str) -> str:
    summaries = sorted((ROOT / "results" / "full_runs").glob(f"{dataset_name}_*/summary.csv"))
    if not summaries:
        return "qpca_vqc"
    summary = pd.read_csv(summaries[-1])
    quantum_only = summary[summary["pipeline"].isin(["qpca_vqc", "swap_vqc"])]
    if quantum_only.empty:
        return "qpca_vqc"
    best_row = quantum_only.sort_values("f1", ascending=False).iloc[0]
    return str(best_row["pipeline"])


def plot_grouped_metric_bars(
    frame: pd.DataFrame,
    destination: Path,
    metric: str,
    title: str,
) -> None:
    plt.figure(figsize=(12, 6))
    sns.barplot(data=frame, x="dataset", y=metric, hue="pipeline")
    plt.title(title)
    plt.tight_layout()
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=200)
    plt.close()


def plot_threshold_curve(
    sweep_frame: pd.DataFrame,
    destination: Path,
    metric: str = "f1",
) -> None:
    plt.figure(figsize=(12, 6))
    sns.lineplot(
        data=sweep_frame,
        x="threshold",
        y=metric,
        hue="pipeline",
        style="split",
    )
    plt.title(f"{metric.upper()} vs Threshold")
    plt.tight_layout()
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=200)
    plt.close()


def plot_calibration_curves(
    curves: dict[str, dict[str, list[float]]],
    destination: Path,
    title: str,
) -> None:
    plt.figure(figsize=(8, 6))
    for label, payload in curves.items():
        plt.plot(payload["prob_pred"], payload["prob_true"], marker="o", label=label)
    plt.plot([0, 1], [0, 1], linestyle="--", color="grey", linewidth=1)
    plt.xlabel("Predicted probability")
    plt.ylabel("Observed frequency")
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=200)
    plt.close()


def plot_roc_pr_curves(
    raw_payload: dict[str, Any],
    destination_prefix: Path,
    title_prefix: str,
) -> None:
    plt.figure(figsize=(8, 6))
    roc = raw_payload["roc_curve"]
    plt.plot(roc["fpr"], roc["tpr"], label=f"ROC AUC={raw_payload['metrics']['roc_auc']:.3f}")
    plt.plot([0, 1], [0, 1], linestyle="--", color="grey", linewidth=1)
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title(f"{title_prefix} ROC")
    plt.legend()
    plt.tight_layout()
    destination_prefix.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination_prefix.with_name(destination_prefix.name + "_roc.png"), dpi=200)
    plt.close()

    plt.figure(figsize=(8, 6))
    pr = raw_payload["pr_curve"]
    plt.plot(
        pr["recall"],
        pr["precision"],
        label=f"PR AUC={raw_payload['metrics']['pr_auc']:.3f}",
    )
    plt.xlabel("Recall")
    plt.ylabel("Precision")
    plt.title(f"{title_prefix} PR")
    plt.legend()
    plt.tight_layout()
    plt.savefig(destination_prefix.with_name(destination_prefix.name + "_pr.png"), dpi=200)
    plt.close()


def plot_score_histograms(
    y_true: np.ndarray,
    y_score: np.ndarray,
    destination: Path,
    title: str,
) -> None:
    frame = pd.DataFrame(
        {
            "score": np.asarray(y_score, dtype=float),
            "class": np.where(np.asarray(y_true, dtype=int) == 1, "attack", "benign"),
        }
    )
    plt.figure(figsize=(10, 5))
    sns.histplot(data=frame, x="score", hue="class", bins=30, stat="density", common_norm=False)
    plt.title(title)
    plt.tight_layout()
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=200)
    plt.close()


def plot_loss_histories(
    histories: dict[str, list[float]],
    destination: Path,
    title: str,
) -> None:
    plt.figure(figsize=(10, 5))
    for label, history in histories.items():
        if history:
            plt.plot(range(len(history)), history, label=label)
    plt.xlabel("Recorded step")
    plt.ylabel("Loss")
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=200)
    plt.close()


def ranking_frame_from_payload(rows: list[dict[str, Any]]) -> pd.DataFrame:
    frame = pd.DataFrame(rows)
    return frame.sort_values(
        by=["dataset", "f1", "roc_auc", "pr_auc"],
        ascending=[True, False, False, False],
    ).reset_index(drop=True)


def reducer_and_model_label(reducer_name: str, model_name: str) -> str:
    return f"{reducer_name}->{model_name}"
