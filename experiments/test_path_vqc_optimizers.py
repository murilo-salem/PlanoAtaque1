from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.metrics import evaluate_binary_classifier  # noqa: E402
from experiments.path_test_utils import (  # noqa: E402
    DATASET_PRESETS,
    PATH_TEST_ROOT,
    latest_full_run_quantum_pipeline,
    load_or_prepare_dataset,
    plot_grouped_metric_bars,
    plot_loss_histories,
    save_json,
    transform_for_quantum_pipeline,
)
from quantum.vqc import VQCConfig, predict_with_vqc, train_vqc_classifier  # noqa: E402


def main() -> None:
    output_dir = PATH_TEST_ROOT / "vqc_optimizer_depth"
    output_dir.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, Any]] = []
    payload: dict[str, Any] = {"datasets": {}}
    optimizer_grid = [
        ("cobyla", 60),
        ("cobyla", 120),
        ("cobyla", 200),
        ("spsa", 120),
        ("spsa", 200),
    ]

    for dataset_name, preset in DATASET_PRESETS.items():
        dataset = load_or_prepare_dataset(dataset_name)
        chosen_pipeline = latest_full_run_quantum_pipeline(dataset_name)
        transformed_train, transformed_targets, reducer_metadata = transform_for_quantum_pipeline(
            pipeline_name=chosen_pipeline,
            X_train=dataset.X_train,
            y_train=dataset.y_train,
            X_targets={"test": dataset.X_test},
            feature_names=dataset.feature_names,
            preset=preset,
        )
        payload["datasets"][dataset_name] = {
            "chosen_pipeline": chosen_pipeline,
            "reducer_metadata": reducer_metadata,
            "runs": {},
        }
        histories: dict[str, list[float]] = {}

        for optimizer_name, maxiter in optimizer_grid:
            label = f"{chosen_pipeline}_{optimizer_name}_{maxiter}"
            artifact = train_vqc_classifier(
                transformed_train,
                dataset.y_train,
                VQCConfig(
                    num_qubits=transformed_train.shape[1],
                    reps=3,
                    optimizer_name=optimizer_name,
                    maxiter=maxiter,
                    backend="auto",
                    random_state=preset.seed,
                ),
            )
            predictions, probabilities = predict_with_vqc(artifact, transformed_targets["test"])
            evaluation = evaluate_binary_classifier(dataset.y_test, predictions, probabilities[:, 1])
            histories[label] = artifact.loss_history

            payload["datasets"][dataset_name]["runs"][label] = {
                "metrics": evaluation.metrics,
                "roc_curve": evaluation.roc_curve,
                "pr_curve": evaluation.pr_curve,
                "confusion_matrix": evaluation.confusion_matrix,
                "train_time_seconds": artifact.train_time_seconds,
                "num_parameters": artifact.num_parameters,
                "loss_history": artifact.loss_history,
                "model_metadata": artifact.metadata,
            }
            rows.append(
                {
                    "dataset": dataset_name,
                    "pipeline": chosen_pipeline,
                    "optimizer": optimizer_name,
                    "maxiter": maxiter,
                    "run_label": label,
                    "train_time_seconds": artifact.train_time_seconds,
                    "num_parameters": artifact.num_parameters,
                    **evaluation.metrics,
                }
            )

        plot_loss_histories(
            histories,
            output_dir / "plots" / f"{dataset_name}_optimizer_loss.png",
            title=f"{dataset_name} optimizer comparison",
        )

    frame = pd.DataFrame(rows).sort_values(
        by=["dataset", "f1", "roc_auc", "pr_auc"],
        ascending=[True, False, False, False],
    )
    frame.to_csv(output_dir / "optimizer_comparison.csv", index=False)
    save_json(payload, output_dir / "optimizer_results.json")

    plot_grouped_metric_bars(
        frame.assign(pipeline=lambda df: df["run_label"]),
        output_dir / "plots" / "optimizer_f1.png",
        metric="f1",
        title="VQC Optimizer Comparison by Dataset",
    )
    plot_grouped_metric_bars(
        frame.assign(pipeline=lambda df: df["run_label"]),
        output_dir / "plots" / "optimizer_roc_auc.png",
        metric="roc_auc",
        title="VQC Optimizer ROC-AUC by Dataset",
    )

    print(frame.to_string(index=False))


if __name__ == "__main__":
    main()
