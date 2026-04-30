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
    apply_swap_selection,
    load_or_prepare_dataset,
    plot_roc_pr_curves,
    plot_score_histograms,
    run_classical_model_evaluation,
    save_json,
)
from quantum.vqc import VQCConfig, predict_with_vqc, train_vqc_classifier  # noqa: E402


def dataset_swap_recommendation(rows: pd.DataFrame) -> str:
    vqc_row = rows[rows["pipeline"] == "swap_vqc"].iloc[0]
    classical_best = rows[rows["pipeline"] != "swap_vqc"].sort_values("f1", ascending=False).iloc[0]
    if classical_best["f1"] >= vqc_row["f1"] + 0.05:
        return "manter como secundario"
    if vqc_row["f1"] < 0.4 and classical_best["f1"] < 0.4:
        return "reduzir para ablacao"
    return "manter como braço principal"


def main() -> None:
    output_dir = PATH_TEST_ROOT / "swap_diagnostics"
    output_dir.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, Any]] = []
    payload: dict[str, Any] = {"datasets": {}}

    for dataset_name, preset in DATASET_PRESETS.items():
        dataset = load_or_prepare_dataset(dataset_name)
        swap_train, swap_test, swap_metadata, _selector = apply_swap_selection(
            X_train=dataset.X_train,
            y_train=dataset.y_train,
            X_other=dataset.X_test,
            feature_names=dataset.feature_names,
            n_features=preset.quantum_features,
            redundancy_weight=0.5,
        )

        vqc_artifact = train_vqc_classifier(
            swap_train,
            dataset.y_train,
            VQCConfig(
                num_qubits=swap_train.shape[1],
                reps=3,
                optimizer_name="cobyla",
                maxiter=60,
                backend="auto",
                random_state=preset.seed,
            ),
        )
        vqc_predictions, vqc_probabilities = predict_with_vqc(vqc_artifact, swap_test)
        vqc_eval = evaluate_binary_classifier(dataset.y_test, vqc_predictions, vqc_probabilities[:, 1])
        plot_score_histograms(
            dataset.y_test,
            vqc_probabilities[:, 1],
            output_dir / "plots" / f"{dataset_name}_swap_vqc_score_hist.png",
            title=f"{dataset_name} swap_vqc score distribution",
        )
        plot_roc_pr_curves(
            {
                "metrics": vqc_eval.metrics,
                "roc_curve": vqc_eval.roc_curve,
                "pr_curve": vqc_eval.pr_curve,
            },
            output_dir / "plots" / f"{dataset_name}_swap_vqc",
            title_prefix=f"{dataset_name} swap_vqc",
        )

        payload["datasets"][dataset_name] = {
            "swap_reducer_metadata": swap_metadata,
            "pipelines": {
                "swap_vqc": {
                    "metrics": vqc_eval.metrics,
                    "roc_curve": vqc_eval.roc_curve,
                    "pr_curve": vqc_eval.pr_curve,
                    "confusion_matrix": vqc_eval.confusion_matrix,
                    "train_time_seconds": vqc_artifact.train_time_seconds,
                    "num_parameters": vqc_artifact.num_parameters,
                    "loss_history": vqc_artifact.loss_history,
                    "model_metadata": vqc_artifact.metadata,
                }
            },
        }
        rows.append(
            {
                "dataset": dataset_name,
                "pipeline": "swap_vqc",
                "train_time_seconds": vqc_artifact.train_time_seconds,
                "num_parameters": vqc_artifact.num_parameters,
                **vqc_eval.metrics,
            }
        )

        for model_name in ["svm", "logistic_regression"]:
            result = run_classical_model_evaluation(
                X_train=swap_train,
                y_train=dataset.y_train,
                X_test=swap_test,
                y_test=dataset.y_test,
                model_name=model_name,
                random_state=preset.seed,
            )
            pipeline_name = f"swap_selection->{model_name}"
            payload["datasets"][dataset_name]["pipelines"][pipeline_name] = {
                **result,
                "reducer_metadata": swap_metadata,
            }
            rows.append(
                {
                    "dataset": dataset_name,
                    "pipeline": pipeline_name,
                    "train_time_seconds": result["train_time_seconds"],
                    "num_parameters": result["num_parameters"],
                    **result["metrics"],
                }
            )

    summary = pd.DataFrame(rows).sort_values(
        by=["dataset", "f1", "roc_auc", "pr_auc"],
        ascending=[True, False, False, False],
    )
    summary.to_csv(output_dir / "summary.csv", index=False)
    save_json(payload, output_dir / "results.json")

    recommendations: list[str] = ["# Swap Diagnostics Recommendation", ""]
    for dataset_name in summary["dataset"].unique():
        dataset_rows = summary[summary["dataset"] == dataset_name]
        recommendation = dataset_swap_recommendation(dataset_rows)
        recommendations.append(f"- `{dataset_name}`: {recommendation}")
    (output_dir / "swap_recommendation.md").write_text(
        "\n".join(recommendations),
        encoding="utf-8",
    )

    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
