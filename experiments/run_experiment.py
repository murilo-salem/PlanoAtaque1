from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from classical.baseline import (  # noqa: E402
    BaselineConfig,
    predict_with_baseline,
    train_pca_svm_baseline,
)
from experiments.metrics import evaluate_binary_classifier  # noqa: E402
from preprocessing.preprocess import (  # noqa: E402
    DatasetConfig,
    PreparedDataset,
    prepare_dataset,
    save_metadata,
)
from quantum.qpca import QPCAConfig, QPCAFeatureExtractor  # noqa: E402
from quantum.swap_test import SwapTestConfig, SwapTestFeatureSelector  # noqa: E402
from quantum.vqc import (  # noqa: E402
    VQCConfig,
    predict_with_vqc,
    train_vqc_classifier,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run hybrid quantum-classical IDS experiments."
    )
    parser.add_argument(
        "--dataset",
        choices=["nsl_kdd", "cicids2017"],
        default="nsl_kdd",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=ROOT / "data",
    )
    parser.add_argument(
        "--results-dir",
        type=Path,
        default=ROOT / "results",
    )
    parser.add_argument(
        "--pipelines",
        type=str,
        default="qpca_vqc,swap_vqc,pca_svm",
        help="Comma-separated subset of: qpca_vqc, swap_vqc, pca_svm",
    )
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--initial-feature-cap", type=int, default=8)
    parser.add_argument("--quantum-features", type=int, default=4)
    parser.add_argument("--max-preprocess-train-rows", type=int, default=0)
    parser.add_argument("--max-preprocess-test-rows", type=int, default=0)
    parser.add_argument("--max-train-samples", type=int, default=256)
    parser.add_argument("--max-test-samples", type=int, default=256)
    parser.add_argument("--test-size", type=float, default=0.2)
    parser.add_argument("--qpca-fit-samples", type=int, default=256)
    parser.add_argument("--vqc-reps", type=int, default=2)
    parser.add_argument("--vqc-maxiter", type=int, default=40)
    parser.add_argument(
        "--vqc-optimizer",
        choices=["cobyla", "spsa"],
        default="cobyla",
    )
    parser.add_argument(
        "--quantum-backend",
        choices=["auto", "statevector", "aer", "aer_gpu"],
        default="auto",
    )
    parser.add_argument("--quantum-shots", type=int, default=1024)
    parser.add_argument("--swap-redundancy-weight", type=float, default=0.5)
    parser.add_argument("--svm-c", type=float, default=1.0)
    parser.add_argument("--svm-gamma", type=str, default="scale")
    parser.add_argument(
        "--cicids-files",
        type=str,
        default="",
        help="Optional comma-separated list of CICIDS2017 CSV files to load.",
    )
    parser.add_argument(
        "--cicids-rows-per-file",
        type=int,
        default=25000,
        help="Use 0 to load each selected CICIDS file completely.",
    )
    parser.add_argument(
        "--use-local-only",
        action="store_true",
        help="Do not download datasets. Fail if files are missing locally.",
    )
    return parser.parse_args()


def parse_pipeline_names(raw: str) -> list[str]:
    names = [item.strip() for item in raw.split(",") if item.strip()]
    supported = {"qpca_vqc", "swap_vqc", "pca_svm"}
    invalid = sorted(set(names) - supported)
    if invalid:
        raise ValueError(f"Unsupported pipelines: {', '.join(invalid)}")
    return names


def make_run_directory(results_dir: Path, dataset_name: str) -> Path:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = results_dir / f"{dataset_name}_{timestamp}"
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir


def save_json(payload: dict[str, Any], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8") as handle:
        json.dump(make_serializable(payload), handle, indent=2, sort_keys=True)


def save_yaml(payload: dict[str, Any], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8") as handle:
        yaml.safe_dump(make_serializable(payload), handle, sort_keys=True)


def make_serializable(value: Any) -> Any:
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, dict):
        return {str(key): make_serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [make_serializable(item) for item in value]
    return value


def plot_metric_summary(results_frame: pd.DataFrame, destination: Path) -> None:
    metrics = ["accuracy", "precision", "recall", "f1", "roc_auc"]
    melted = results_frame.melt(
        id_vars=["pipeline"],
        value_vars=metrics,
        var_name="metric",
        value_name="value",
    )

    plt.figure(figsize=(12, 6))
    sns.barplot(data=melted, x="metric", y="value", hue="pipeline")
    plt.ylim(0.0, 1.05)
    plt.title("IDS Pipeline Metrics Comparison")
    plt.tight_layout()
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=200)
    plt.close()


def plot_training_time(results_frame: pd.DataFrame, destination: Path) -> None:
    plt.figure(figsize=(10, 5))
    sns.barplot(data=results_frame, x="pipeline", y="train_time_seconds", hue="pipeline", legend=False)
    plt.title("Training Time Comparison")
    plt.ylabel("Seconds")
    plt.tight_layout()
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=200)
    plt.close()


def plot_roc_curves(pipelines_payload: dict[str, dict[str, Any]], destination: Path) -> None:
    plt.figure(figsize=(8, 6))
    for pipeline_name, payload in pipelines_payload.items():
        roc_data = payload["roc_curve"]
        plt.plot(roc_data["fpr"], roc_data["tpr"], label=f"{pipeline_name} (AUC={payload['metrics']['roc_auc']:.3f})")
    plt.plot([0, 1], [0, 1], linestyle="--", color="grey", linewidth=1)
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("ROC Curves")
    plt.legend()
    plt.tight_layout()
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=200)
    plt.close()


def plot_confusion_matrices(
    pipelines_payload: dict[str, dict[str, Any]],
    destination: Path,
) -> None:
    columns = len(pipelines_payload)
    fig, axes = plt.subplots(1, columns, figsize=(5 * columns, 4))
    if columns == 1:
        axes = [axes]

    for axis, (pipeline_name, payload) in zip(axes, pipelines_payload.items(), strict=True):
        matrix = payload["confusion_matrix"]
        sns.heatmap(
            matrix,
            annot=True,
            fmt="d",
            cmap="Blues",
            cbar=False,
            ax=axis,
        )
        axis.set_title(pipeline_name)
        axis.set_xlabel("Predicted")
        axis.set_ylabel("Actual")

    plt.tight_layout()
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=200)
    plt.close(fig)


def plot_vqc_histories(
    pipelines_payload: dict[str, dict[str, Any]],
    destination: Path,
) -> None:
    plt.figure(figsize=(10, 5))
    plotted = False
    for pipeline_name, payload in pipelines_payload.items():
        history = payload.get("loss_history", [])
        if history:
            plotted = True
            plt.plot(history, label=pipeline_name)
    if not plotted:
        return
    plt.xlabel("Iteration")
    plt.ylabel("Objective")
    plt.title("VQC Optimization History")
    plt.legend()
    plt.tight_layout()
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=200)
    plt.close()


def run_qpca_vqc(
    dataset: PreparedDataset,
    args: argparse.Namespace,
) -> dict[str, Any]:
    qpca = QPCAFeatureExtractor(
        QPCAConfig(
            n_components=args.quantum_features,
            fit_sample_size=args.qpca_fit_samples,
            random_state=args.seed,
        )
    )
    X_train_qpca = qpca.fit_transform(dataset.X_train)
    X_test_qpca = qpca.transform(dataset.X_test)

    vqc_artifact = train_vqc_classifier(
        X_train_qpca,
        dataset.y_train,
        VQCConfig(
            num_qubits=X_train_qpca.shape[1],
            reps=args.vqc_reps,
            optimizer_name=args.vqc_optimizer,
            maxiter=args.vqc_maxiter,
            backend=args.quantum_backend,
            shots=args.quantum_shots,
            random_state=args.seed,
        ),
    )
    predictions, probabilities = predict_with_vqc(vqc_artifact, X_test_qpca)
    evaluation = evaluate_binary_classifier(
        dataset.y_test,
        predictions,
        probabilities[:, 1],
    )

    return {
        "pipeline": "qpca_vqc",
        "metrics": evaluation.metrics,
        "roc_curve": evaluation.roc_curve,
        "confusion_matrix": evaluation.confusion_matrix,
        "train_time_seconds": float(
            qpca.report_.fit_time_seconds + vqc_artifact.train_time_seconds
        ),
        "num_parameters": int(vqc_artifact.num_parameters),
        "loss_history": vqc_artifact.loss_history,
        "feature_selection": asdict(qpca.report_),
        "model_metadata": vqc_artifact.metadata,
    }


def run_swap_vqc(
    dataset: PreparedDataset,
    args: argparse.Namespace,
) -> dict[str, Any]:
    selector = SwapTestFeatureSelector(
        SwapTestConfig(
            n_features=args.quantum_features,
            redundancy_weight=args.swap_redundancy_weight,
        )
    )
    X_train_swap = selector.fit_transform(
        dataset.X_train,
        dataset.y_train,
        feature_names=dataset.feature_names,
    )
    X_test_swap = selector.transform(dataset.X_test)

    vqc_artifact = train_vqc_classifier(
        X_train_swap,
        dataset.y_train,
        VQCConfig(
            num_qubits=X_train_swap.shape[1],
            reps=args.vqc_reps,
            optimizer_name=args.vqc_optimizer,
            maxiter=args.vqc_maxiter,
            backend=args.quantum_backend,
            shots=args.quantum_shots,
            random_state=args.seed,
        ),
    )
    predictions, probabilities = predict_with_vqc(vqc_artifact, X_test_swap)
    evaluation = evaluate_binary_classifier(
        dataset.y_test,
        predictions,
        probabilities[:, 1],
    )

    return {
        "pipeline": "swap_vqc",
        "metrics": evaluation.metrics,
        "roc_curve": evaluation.roc_curve,
        "confusion_matrix": evaluation.confusion_matrix,
        "train_time_seconds": float(vqc_artifact.train_time_seconds),
        "num_parameters": int(vqc_artifact.num_parameters),
        "loss_history": vqc_artifact.loss_history,
        "feature_selection": asdict(selector.report_),
        "model_metadata": vqc_artifact.metadata,
    }


def run_pca_svm(
    dataset: PreparedDataset,
    args: argparse.Namespace,
) -> dict[str, Any]:
    artifact = train_pca_svm_baseline(
        dataset.X_train,
        dataset.y_train,
        BaselineConfig(
            n_components=args.quantum_features,
            C=args.svm_c,
            gamma=args.svm_gamma,
            random_state=args.seed,
        ),
    )
    predictions, probabilities = predict_with_baseline(artifact, dataset.X_test)
    evaluation = evaluate_binary_classifier(
        dataset.y_test,
        predictions,
        probabilities[:, 1],
    )

    return {
        "pipeline": "pca_svm",
        "metrics": evaluation.metrics,
        "roc_curve": evaluation.roc_curve,
        "confusion_matrix": evaluation.confusion_matrix,
        "train_time_seconds": float(artifact.train_time_seconds),
        "num_parameters": int(artifact.num_parameters),
        "loss_history": [],
        "feature_selection": artifact.metadata,
        "model_metadata": artifact.metadata,
    }


def flatten_results(pipelines_payload: dict[str, dict[str, Any]]) -> pd.DataFrame:
    rows = []
    for pipeline_name, payload in pipelines_payload.items():
        row = {
            "pipeline": pipeline_name,
            "train_time_seconds": payload["train_time_seconds"],
            "num_parameters": payload["num_parameters"],
        }
        row.update(payload["metrics"])
        rows.append(row)
    return pd.DataFrame(rows).sort_values("roc_auc", ascending=False).reset_index(drop=True)


def main() -> None:
    args = parse_args()
    run_dir = make_run_directory(args.results_dir, args.dataset)
    pipeline_names = parse_pipeline_names(args.pipelines)
    cicids_files = [item.strip() for item in args.cicids_files.split(",") if item.strip()]
    cicids_rows_per_file = None if args.cicids_rows_per_file == 0 else args.cicids_rows_per_file
    max_preprocess_train_rows = (
        None if args.max_preprocess_train_rows == 0 else args.max_preprocess_train_rows
    )
    max_preprocess_test_rows = (
        None if args.max_preprocess_test_rows == 0 else args.max_preprocess_test_rows
    )

    dataset = prepare_dataset(
        DatasetConfig(
            dataset_name=args.dataset,
            data_dir=args.data_dir,
            initial_feature_cap=args.initial_feature_cap,
            test_size=args.test_size,
            random_state=args.seed,
            max_preprocess_train_rows=max_preprocess_train_rows,
            max_preprocess_test_rows=max_preprocess_test_rows,
            max_train_samples=args.max_train_samples,
            max_test_samples=args.max_test_samples,
            cicids_files=cicids_files or None,
            cicids_rows_per_file=cicids_rows_per_file,
            use_local_only=args.use_local_only,
        )
    )

    pipelines_payload: dict[str, dict[str, Any]] = {}
    if "qpca_vqc" in pipeline_names:
        pipelines_payload["qpca_vqc"] = run_qpca_vqc(dataset, args)
    if "swap_vqc" in pipeline_names:
        pipelines_payload["swap_vqc"] = run_swap_vqc(dataset, args)
    if "pca_svm" in pipeline_names:
        pipelines_payload["pca_svm"] = run_pca_svm(dataset, args)

    summary_frame = flatten_results(pipelines_payload)
    summary_frame.to_csv(run_dir / "summary.csv", index=False)

    run_payload = {
        "run_directory": str(run_dir),
        "arguments": vars(args),
        "dataset_metadata": dataset.metadata,
        "pipelines": pipelines_payload,
    }
    save_json(run_payload, run_dir / "results.json")
    save_yaml(run_payload, run_dir / "results.yaml")
    save_metadata(dataset.metadata, run_dir / "dataset_metadata.json")

    plot_metric_summary(summary_frame, run_dir / "plots" / "metric_summary.png")
    plot_training_time(summary_frame, run_dir / "plots" / "training_time.png")
    plot_roc_curves(pipelines_payload, run_dir / "plots" / "roc_curves.png")
    plot_confusion_matrices(
        pipelines_payload,
        run_dir / "plots" / "confusion_matrices.png",
    )
    plot_vqc_histories(pipelines_payload, run_dir / "plots" / "vqc_loss.png")

    print(f"Run directory: {run_dir}")
    print(summary_frame.to_string(index=False))


if __name__ == "__main__":
    main()
