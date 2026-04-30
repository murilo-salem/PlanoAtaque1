from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.metrics import evaluate_binary_classifier  # noqa: E402
from experiments.path_test_utils import (  # noqa: E402
    DATASET_PRESETS,
    PATH_TEST_ROOT,
    load_or_prepare_dataset,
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
    depths = [2, 4, 6]

    for dataset_name, preset in DATASET_PRESETS.items():
        dataset = load_or_prepare_dataset(dataset_name)
        transformed_train, transformed_targets, reducer_metadata = transform_for_quantum_pipeline(
            pipeline_name="qpca_vqc",
            X_train=dataset.X_train,
            y_train=dataset.y_train,
            X_targets={"test": dataset.X_test},
            feature_names=dataset.feature_names,
            preset=preset,
        )
        payload["datasets"][dataset_name] = {
            "pipeline": "qpca_vqc",
            "reducer_metadata": reducer_metadata,
            "runs": {},
        }
        histories: dict[str, list[float]] = {}

        for depth in depths:
            label = f"qpca_vqc_depth_{depth}"
            artifact = train_vqc_classifier(
                transformed_train,
                dataset.y_train,
                VQCConfig(
                    num_qubits=transformed_train.shape[1],
                    reps=depth,
                    optimizer_name="cobyla",
                    maxiter=120,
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
                    "pipeline": "qpca_vqc",
                    "depth": depth,
                    "train_time_seconds": artifact.train_time_seconds,
                    "num_parameters": artifact.num_parameters,
                    **evaluation.metrics,
                }
            )

        plot_loss_histories(
            histories,
            output_dir / "plots" / f"{dataset_name}_depth_loss.png",
            title=f"{dataset_name} depth comparison",
        )

    frame = pd.DataFrame(rows).sort_values(
        by=["dataset", "depth"],
        ascending=[True, True],
    )
    frame.to_csv(output_dir / "depth_comparison.csv", index=False)
    save_json(payload, output_dir / "depth_results.json")

    plt.figure(figsize=(10, 5))
    sns.lineplot(data=frame, x="depth", y="f1", hue="dataset", marker="o")
    plt.title("VQC depth vs F1")
    plt.tight_layout()
    plt.savefig(output_dir / "plots" / "depth_vs_f1.png", dpi=200)
    plt.close()

    plt.figure(figsize=(10, 5))
    sns.lineplot(data=frame, x="depth", y="roc_auc", hue="dataset", marker="o")
    plt.title("VQC depth vs ROC-AUC")
    plt.tight_layout()
    plt.savefig(output_dir / "plots" / "depth_vs_roc_auc.png", dpi=200)
    plt.close()

    plt.figure(figsize=(10, 5))
    sns.lineplot(data=frame, x="depth", y="train_time_seconds", hue="dataset", marker="o")
    plt.title("VQC depth vs train time")
    plt.tight_layout()
    plt.savefig(output_dir / "plots" / "depth_vs_train_time.png", dpi=200)
    plt.close()

    print(frame.to_string(index=False))


if __name__ == "__main__":
    main()
