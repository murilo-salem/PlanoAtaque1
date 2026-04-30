from __future__ import annotations

import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from time import perf_counter
from typing import Any

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.decomposition import PCA

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from classical.models import (  # noqa: E402
    ClassicalModelConfig,
    predict_with_classical_model,
    train_classical_model,
)
from experiments.metrics import evaluate_binary_classifier  # noqa: E402
from experiments.path_test_utils import fit_qpca_reducer, fit_swap_selector, threshold_sweep  # noqa: E402
from preprocessing.preprocess import (  # noqa: E402
    DatasetConfig,
    PreparedDataset,
    prepare_dataset,
)
from quantum.vqc import VQCConfig, predict_with_vqc, train_vqc_classifier  # noqa: E402


FINAL_RESULTS_ROOT = ROOT / "results" / "final_submission_runs"
FINAL_CACHE_DIR = FINAL_RESULTS_ROOT / "_cache"
WRITING_DIR = ROOT / "writing"
SEEDS: tuple[int, ...] = (7, 21, 42, 84, 168)
THRESHOLD_GRID = np.round(np.arange(0.05, 0.951, 0.01), 2)


@dataclass(slots=True)
class SubmissionRegime:
    name: str
    max_train_samples: int
    max_test_samples: int
    quantum_features: int = 8
    initial_feature_cap: int = 16
    qpca_fit_samples: int = 256
    calibration_fraction: float = 0.2
    cicids_rows_per_file: int | None = 25_000
    description: str = ""


FINAL_REGIMES: dict[str, SubmissionRegime] = {
    "nisq_preset": SubmissionRegime(
        name="nisq_preset",
        max_train_samples=512,
        max_test_samples=512,
        quantum_features=8,
        initial_feature_cap=16,
        qpca_fit_samples=256,
        calibration_fraction=0.2,
        cicids_rows_per_file=25_000,
        description=(
            "Preset NISQ reproduzivel com 512 amostras de treino, 512 de teste "
            "e 8 features quanticas."
        ),
    ),
    "scaled_preset": SubmissionRegime(
        name="scaled_preset",
        max_train_samples=1024,
        max_test_samples=1024,
        quantum_features=8,
        initial_feature_cap=16,
        qpca_fit_samples=384,
        calibration_fraction=0.2,
        cicids_rows_per_file=25_000,
        description=(
            "Preset ampliado com 1024 amostras de treino, 1024 de teste "
            "e 8 features quanticas."
        ),
    ),
}


PIPELINE_ORDER: tuple[str, ...] = (
    "pca_svm",
    "pca_logistic_regression",
    "pca_random_forest",
    "qpca_svm",
    "qpca_logistic_regression",
    "qpca_random_forest",
    "qpca_vqc",
    "swap_selection_logistic_regression",
    "swap_selection_svm",
)


@dataclass(slots=True)
class FinalDatasetSplit:
    dataset_name: str
    regime_name: str
    seed: int
    X_fit: np.ndarray
    y_fit: np.ndarray
    X_val: np.ndarray
    y_val: np.ndarray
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
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    return value


def save_json(payload: dict[str, Any], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8") as handle:
        json.dump(make_serializable(payload), handle, indent=2, sort_keys=True)


def pipeline_display_name(pipeline_id: str) -> str:
    mapping = {
        "pca_svm": "PCA -> SVM",
        "pca_logistic_regression": "PCA -> Logistic Regression",
        "pca_random_forest": "PCA -> Random Forest",
        "qpca_svm": "QPCA -> SVM",
        "qpca_logistic_regression": "QPCA -> Logistic Regression",
        "qpca_random_forest": "QPCA -> Random Forest",
        "qpca_vqc": "QPCA -> VQC",
        "swap_selection_logistic_regression": "Swap Selection -> Logistic Regression",
        "swap_selection_svm": "Swap Selection -> SVM",
    }
    return mapping[pipeline_id]


def pipeline_group(pipeline_id: str) -> str:
    if pipeline_id.startswith("pca_"):
        return "classical_baseline"
    if pipeline_id.startswith("qpca_") and pipeline_id != "qpca_vqc":
        return "hybrid_quantum_classical"
    if pipeline_id == "qpca_vqc":
        return "quantum_comparative_arm"
    return "auxiliary_ablation"


def vqc_config_for_dataset(dataset_name: str, seed: int, num_qubits: int) -> VQCConfig:
    dataset_name = dataset_name.lower()
    reps = 3 if dataset_name == "nsl_kdd" else 2
    return VQCConfig(
        num_qubits=num_qubits,
        reps=reps,
        optimizer_name="cobyla",
        maxiter=120,
        backend="auto",
        random_state=seed,
    )


def _select_stratified_indices(
    y: np.ndarray,
    max_samples: int | None,
    random_state: int,
) -> np.ndarray:
    if max_samples is None or y.shape[0] <= max_samples:
        return np.arange(y.shape[0])

    classes, counts = np.unique(y, return_counts=True)
    if max_samples < classes.size:
        raise ValueError(
            f"max_samples={max_samples} is too small for {classes.size} classes."
        )

    proportions = counts / counts.sum()
    desired = proportions * max_samples
    allocations = np.floor(desired).astype(int)
    allocations = np.maximum(allocations, 1)
    allocations = np.minimum(allocations, counts)

    while allocations.sum() > max_samples:
        reducible = np.where(allocations > 1)[0]
        if reducible.size == 0:
            break
        idx = reducible[np.argmax(allocations[reducible] - desired[reducible])]
        allocations[idx] -= 1

    while allocations.sum() < max_samples:
        expandable = np.where(allocations < counts)[0]
        if expandable.size == 0:
            break
        idx = expandable[np.argmax(desired[expandable] - allocations[expandable])]
        allocations[idx] += 1

    rng = np.random.default_rng(random_state)
    sampled_parts: list[np.ndarray] = []
    for class_value, allocation in zip(classes, allocations, strict=True):
        class_indices = np.where(y == class_value)[0]
        sampled = rng.choice(class_indices, size=allocation, replace=False)
        sampled_parts.append(np.sort(sampled))
    return np.sort(np.concatenate(sampled_parts))


def stratified_subsample(
    X: np.ndarray,
    y: np.ndarray,
    max_samples: int | None,
    random_state: int,
) -> tuple[np.ndarray, np.ndarray]:
    sampled_indices = _select_stratified_indices(np.asarray(y, dtype=int), max_samples, random_state)
    return (
        np.asarray(X, dtype=float)[sampled_indices],
        np.asarray(y, dtype=int)[sampled_indices],
    )


def _base_cache_key(
    dataset_name: str,
    seed: int,
    initial_feature_cap: int,
    cicids_rows_per_file: int | None,
) -> str:
    cicids_token = "full" if cicids_rows_per_file is None else str(cicids_rows_per_file)
    return f"{dataset_name}_seed{seed}_f{initial_feature_cap}_cic{cicids_token}"


def load_or_prepare_base_dataset(
    dataset_name: str,
    seed: int,
    initial_feature_cap: int,
    cicids_rows_per_file: int | None,
    use_local_only: bool = True,
) -> PreparedDataset:
    FINAL_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_key = _base_cache_key(dataset_name, seed, initial_feature_cap, cicids_rows_per_file)
    cache_path = FINAL_CACHE_DIR / f"{cache_key}.npz"
    metadata_path = FINAL_CACHE_DIR / f"{cache_key}_metadata.json"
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

    dataset = prepare_dataset(
        DatasetConfig(
            dataset_name=dataset_name,
            data_dir=ROOT / "data",
            initial_feature_cap=initial_feature_cap,
            random_state=seed,
            max_train_samples=None,
            max_test_samples=None,
            cicids_rows_per_file=cicids_rows_per_file,
            use_local_only=use_local_only,
        )
    )
    np.savez_compressed(
        cache_path,
        X_train=np.asarray(dataset.X_train, dtype=np.float32),
        X_test=np.asarray(dataset.X_test, dtype=np.float32),
        y_train=np.asarray(dataset.y_train, dtype=np.int8),
        y_test=np.asarray(dataset.y_test, dtype=np.int8),
        feature_names=np.asarray(dataset.feature_names, dtype=object),
    )
    save_json(dataset.metadata, metadata_path)
    return dataset


def build_seed_split(
    dataset_name: str,
    regime: SubmissionRegime,
    seed: int,
) -> FinalDatasetSplit:
    base_dataset = load_or_prepare_base_dataset(
        dataset_name=dataset_name,
        seed=seed,
        initial_feature_cap=regime.initial_feature_cap,
        cicids_rows_per_file=regime.cicids_rows_per_file,
        use_local_only=True,
    )
    X_train_sampled, y_train_sampled = stratified_subsample(
        base_dataset.X_train,
        base_dataset.y_train,
        regime.max_train_samples,
        random_state=seed,
    )
    X_test_sampled, y_test_sampled = stratified_subsample(
        base_dataset.X_test,
        base_dataset.y_test,
        regime.max_test_samples,
        random_state=seed,
    )
    X_fit, X_val, y_fit, y_val = train_test_split(
        X_train_sampled,
        y_train_sampled,
        test_size=regime.calibration_fraction,
        random_state=seed,
        stratify=y_train_sampled,
    )
    metadata = {
        "dataset_name": dataset_name,
        "seed": int(seed),
        "regime": regime.name,
        "regime_description": regime.description,
        "initial_feature_cap": int(regime.initial_feature_cap),
        "quantum_features": int(regime.quantum_features),
        "sampled_train_size": int(X_train_sampled.shape[0]),
        "fit_train_size": int(X_fit.shape[0]),
        "validation_size": int(X_val.shape[0]),
        "test_size": int(X_test_sampled.shape[0]),
        "base_dataset_metadata": base_dataset.metadata,
    }
    return FinalDatasetSplit(
        dataset_name=dataset_name,
        regime_name=regime.name,
        seed=seed,
        X_fit=np.asarray(X_fit, dtype=float),
        y_fit=np.asarray(y_fit, dtype=int),
        X_val=np.asarray(X_val, dtype=float),
        y_val=np.asarray(y_val, dtype=int),
        X_test=np.asarray(X_test_sampled, dtype=float),
        y_test=np.asarray(y_test_sampled, dtype=int),
        feature_names=list(base_dataset.feature_names),
        metadata=metadata,
    )


def _best_threshold_row(frame: pd.DataFrame) -> pd.Series:
    ordered = frame.sort_values(
        by=["f1", "balanced_accuracy", "recall", "precision"],
        ascending=False,
    )
    return ordered.iloc[0]


def _evaluate_classical_pipeline(
    X_fit: np.ndarray,
    y_fit: np.ndarray,
    X_test: np.ndarray,
    y_test: np.ndarray,
    model_name: str,
    seed: int,
) -> tuple[dict[str, Any], dict[str, Any]]:
    artifact = train_classical_model(
        X_fit,
        y_fit,
        ClassicalModelConfig(model_name=model_name, random_state=seed),
    )
    inference_start = perf_counter()
    predictions, probabilities = predict_with_classical_model(artifact, X_test)
    inference_time_seconds = perf_counter() - inference_start
    evaluation = evaluate_binary_classifier(y_test, predictions, probabilities[:, 1])
    detail = {
        "metrics": evaluation.metrics,
        "roc_curve": evaluation.roc_curve,
        "pr_curve": evaluation.pr_curve,
        "confusion_matrix": evaluation.confusion_matrix,
        "train_time_seconds": artifact.train_time_seconds,
        "inference_time_seconds": inference_time_seconds,
        "num_parameters": artifact.num_parameters,
        "model_metadata": artifact.metadata,
    }
    row = {
        **evaluation.metrics,
        "train_time_seconds": artifact.train_time_seconds,
        "inference_time_seconds": inference_time_seconds,
        "num_parameters": artifact.num_parameters,
    }
    return row, detail


def _apply_reduction(
    reducer_name: str,
    split: FinalDatasetSplit,
    regime: SubmissionRegime,
    seed: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, dict[str, Any]]:
    if reducer_name == "pca":
        n_components = min(regime.quantum_features, split.X_fit.shape[1], split.X_fit.shape[0])
        reducer = PCA(n_components=n_components, random_state=seed)
        start_time = perf_counter()
        X_fit_reduced = reducer.fit_transform(split.X_fit)
        fit_time = perf_counter() - start_time
        return (
            X_fit_reduced,
            reducer.transform(split.X_val),
            reducer.transform(split.X_test),
            {
                "reducer": "pca",
                "fit_time_seconds": fit_time,
                "explained_variance_ratio": reducer.explained_variance_ratio_.astype(float).tolist(),
                "n_components": int(n_components),
            },
        )

    if reducer_name == "qpca":
        qpca = fit_qpca_reducer(
            X_train=split.X_fit,
            n_components=regime.quantum_features,
            fit_sample_size=regime.qpca_fit_samples,
            random_state=seed,
        )
        return (
            qpca.transform(split.X_fit),
            qpca.transform(split.X_val),
            qpca.transform(split.X_test),
            {"reducer": "qpca", **make_serializable(asdict(qpca.report_))},
        )

    if reducer_name == "swap_selection":
        selector = fit_swap_selector(
            X_train=split.X_fit,
            y_train=split.y_fit,
            feature_names=split.feature_names,
            n_features=regime.quantum_features,
            redundancy_weight=0.5,
        )
        return (
            selector.transform(split.X_fit),
            selector.transform(split.X_val),
            selector.transform(split.X_test),
            {"reducer": "swap_selection", **make_serializable(asdict(selector.report_))},
        )

    raise ValueError(f"Unsupported reducer: {reducer_name}")


def run_pipeline_for_seed(
    pipeline_id: str,
    split: FinalDatasetSplit,
    regime: SubmissionRegime,
) -> tuple[dict[str, Any], dict[str, Any]]:
    dataset_name = split.dataset_name
    seed = split.seed
    threshold = None
    threshold_source = "default_0.5"

    if pipeline_id.startswith("pca_"):
        X_fit, X_val, X_test, reducer_metadata = _apply_reduction("pca", split, regime, seed)
        del X_val
        model_name = pipeline_id.removeprefix("pca_")
        row_metrics, detail = _evaluate_classical_pipeline(
            X_fit,
            split.y_fit,
            X_test,
            split.y_test,
            model_name=model_name,
            seed=seed,
        )
        detail["reducer_metadata"] = reducer_metadata
    elif pipeline_id.startswith("qpca_") and pipeline_id != "qpca_vqc":
        X_fit, X_val, X_test, reducer_metadata = _apply_reduction("qpca", split, regime, seed)
        del X_val
        model_name = pipeline_id.removeprefix("qpca_")
        row_metrics, detail = _evaluate_classical_pipeline(
            X_fit,
            split.y_fit,
            X_test,
            split.y_test,
            model_name=model_name,
            seed=seed,
        )
        detail["reducer_metadata"] = reducer_metadata
    elif pipeline_id.startswith("swap_selection_"):
        X_fit, X_val, X_test, reducer_metadata = _apply_reduction(
            "swap_selection",
            split,
            regime,
            seed,
        )
        del X_val
        model_name = pipeline_id.removeprefix("swap_selection_")
        row_metrics, detail = _evaluate_classical_pipeline(
            X_fit,
            split.y_fit,
            X_test,
            split.y_test,
            model_name=model_name,
            seed=seed,
        )
        detail["reducer_metadata"] = reducer_metadata
    elif pipeline_id == "qpca_vqc":
        X_fit, X_val, X_test, reducer_metadata = _apply_reduction("qpca", split, regime, seed)
        artifact = train_vqc_classifier(
            X_fit,
            split.y_fit,
            vqc_config_for_dataset(dataset_name, seed, num_qubits=X_fit.shape[1]),
        )
        _val_predictions, val_probabilities = predict_with_vqc(artifact, X_val)
        val_scores = val_probabilities[:, 1]
        sweep_frame = threshold_sweep(
            split.y_val,
            val_scores,
            thresholds=THRESHOLD_GRID,
            dataset_name=dataset_name,
            pipeline_name=pipeline_id,
            split_name="validation",
        )
        best_threshold = _best_threshold_row(sweep_frame)
        threshold = float(best_threshold["threshold"])
        threshold_source = "validation_f1_max"

        inference_start = perf_counter()
        _test_predictions_default, test_probabilities = predict_with_vqc(artifact, X_test)
        inference_time_seconds = perf_counter() - inference_start
        test_scores = test_probabilities[:, 1]
        tuned_predictions = (test_scores >= threshold).astype(int)
        tuned_evaluation = evaluate_binary_classifier(split.y_test, tuned_predictions, test_scores)
        default_predictions = (test_scores >= 0.5).astype(int)
        default_evaluation = evaluate_binary_classifier(split.y_test, default_predictions, test_scores)
        row_metrics = {
            **tuned_evaluation.metrics,
            "train_time_seconds": artifact.train_time_seconds,
            "inference_time_seconds": inference_time_seconds,
            "num_parameters": artifact.num_parameters,
        }
        detail = {
            "metrics": tuned_evaluation.metrics,
            "default_threshold_metrics": default_evaluation.metrics,
            "roc_curve": tuned_evaluation.roc_curve,
            "pr_curve": tuned_evaluation.pr_curve,
            "confusion_matrix": tuned_evaluation.confusion_matrix,
            "train_time_seconds": artifact.train_time_seconds,
            "inference_time_seconds": inference_time_seconds,
            "num_parameters": artifact.num_parameters,
            "chosen_threshold": threshold,
            "threshold_source": threshold_source,
            "threshold_validation_sweep": sweep_frame.to_dict(orient="records"),
            "loss_history": artifact.loss_history,
            "model_metadata": artifact.metadata,
            "reducer_metadata": reducer_metadata,
        }
    else:
        raise ValueError(f"Unsupported pipeline: {pipeline_id}")

    row = {
        "dataset": dataset_name,
        "regime": regime.name,
        "seed": int(seed),
        "pipeline": pipeline_id,
        "display_name": pipeline_display_name(pipeline_id),
        "group": pipeline_group(pipeline_id),
        "train_samples": int(split.X_fit.shape[0]),
        "validation_samples": int(split.X_val.shape[0]),
        "test_samples": int(split.X_test.shape[0]),
        "quantum_features": int(regime.quantum_features),
        "threshold": threshold,
        "threshold_source": threshold_source,
        **row_metrics,
    }
    detail["split_metadata"] = split.metadata
    detail["pipeline"] = pipeline_id
    detail["display_name"] = pipeline_display_name(pipeline_id)
    detail["group"] = pipeline_group(pipeline_id)
    return row, detail
