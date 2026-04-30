from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.path_test_utils import (  # noqa: E402
    DATASET_PRESETS,
    PATH_TEST_ROOT,
    apply_pca_reduction,
    apply_qpca_reduction,
    load_or_prepare_dataset,
    plot_grouped_metric_bars,
    ranking_frame_from_payload,
    reducer_and_model_label,
    run_classical_model_evaluation,
    save_json,
)


def main() -> None:
    output_dir = PATH_TEST_ROOT / "qpca_classical_models"
    output_dir.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, Any]] = []
    payload: dict[str, Any] = {"datasets": {}}
    model_names = ["svm", "logistic_regression", "random_forest"]

    for dataset_name, preset in DATASET_PRESETS.items():
        dataset = load_or_prepare_dataset(dataset_name)
        payload["datasets"][dataset_name] = {}

        pca_train, pca_test, pca_metadata = apply_pca_reduction(
            dataset.X_train,
            dataset.X_test,
            n_components=preset.quantum_features,
            random_state=preset.seed,
        )
        qpca_train, qpca_test, qpca_metadata, _qpca = apply_qpca_reduction(
            dataset.X_train,
            dataset.X_test,
            n_components=preset.quantum_features,
            fit_sample_size=preset.qpca_fit_samples,
            random_state=preset.seed,
        )

        reducer_payloads = {
            "pca": (pca_train, pca_test, pca_metadata),
            "qpca": (qpca_train, qpca_test, qpca_metadata),
        }

        for reducer_name, (X_train_reduced, X_test_reduced, reducer_metadata) in reducer_payloads.items():
            payload["datasets"][dataset_name][reducer_name] = {}
            for model_name in model_names:
                result = run_classical_model_evaluation(
                    X_train=X_train_reduced,
                    y_train=dataset.y_train,
                    X_test=X_test_reduced,
                    y_test=dataset.y_test,
                    model_name=model_name,
                    random_state=preset.seed,
                )
                pipeline_name = reducer_and_model_label(reducer_name, model_name)
                payload["datasets"][dataset_name][reducer_name][model_name] = {
                    **result,
                    "reducer_metadata": reducer_metadata,
                }
                rows.append(
                    {
                        "dataset": dataset_name,
                        "reducer": reducer_name,
                        "model": model_name,
                        "pipeline": pipeline_name,
                        "train_time_seconds": result["train_time_seconds"],
                        "inference_time_seconds": result["inference_time_seconds"],
                        "num_parameters": result["num_parameters"],
                        **result["metrics"],
                    }
                )

    summary = ranking_frame_from_payload(rows)
    summary.to_csv(output_dir / "summary.csv", index=False)
    save_json(payload, output_dir / "results.json")

    plot_grouped_metric_bars(
        summary,
        output_dir / "plots" / "f1_by_dataset_model.png",
        metric="f1",
        title="F1 Comparison: QPCA vs PCA with Classical Models",
    )
    plot_grouped_metric_bars(
        summary,
        output_dir / "plots" / "roc_auc_by_dataset_model.png",
        metric="roc_auc",
        title="ROC-AUC Comparison: QPCA vs PCA with Classical Models",
    )
    plot_grouped_metric_bars(
        summary,
        output_dir / "plots" / "pr_auc_by_dataset_model.png",
        metric="pr_auc",
        title="PR-AUC Comparison: QPCA vs PCA with Classical Models",
    )

    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
