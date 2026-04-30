from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.final_submission_utils import FINAL_RESULTS_ROOT, pipeline_display_name  # noqa: E402


METRICS = [
    "accuracy",
    "precision",
    "recall",
    "f1",
    "roc_auc",
    "pr_auc",
    "balanced_accuracy",
]


def mean_std_string(row: pd.Series, metric: str) -> str:
    return f"{row[f'{metric}_mean']:.4f} ± {row[f'{metric}_std']:.4f}"


def main() -> None:
    aggregated = pd.read_csv(FINAL_RESULTS_ROOT / "aggregated_results.csv")
    stats = pd.read_csv(FINAL_RESULTS_ROOT / "statistics" / "statistical_tests.csv")
    effects = pd.read_csv(FINAL_RESULTS_ROOT / "statistics" / "effect_sizes.csv")

    output_dir = FINAL_RESULTS_ROOT / "final_tables"
    output_dir.mkdir(parents=True, exist_ok=True)

    performance = aggregated.copy()
    for metric in METRICS:
        performance[f"{metric}_mean_std"] = performance.apply(mean_std_string, axis=1, metric=metric)
    performance = performance.sort_values(
        by=["dataset", "regime", "f1_mean", "roc_auc_mean"],
        ascending=[True, True, False, False],
    )
    performance.to_csv(output_dir / "main_performance_table.csv", index=False)

    cost_table = performance[
        [
            "dataset",
            "regime",
            "pipeline",
            "display_name",
            "group",
            "n_runs",
            "train_time_seconds_mean",
            "train_time_seconds_std",
            "inference_time_seconds_mean",
            "inference_time_seconds_std",
            "num_parameters_mean",
            "num_parameters_std",
        ]
    ].copy()
    cost_table.to_csv(output_dir / "cost_table.csv", index=False)

    merged_stats = stats.merge(
        effects,
        on=["dataset", "regime", "metric", "left_pipeline", "right_pipeline"],
        how="left",
    )
    merged_stats["left_display_name"] = merged_stats["left_pipeline"].map(pipeline_display_name)
    merged_stats["right_display_name"] = merged_stats["right_pipeline"].map(pipeline_display_name)
    merged_stats = merged_stats.sort_values(by=["dataset", "regime", "metric", "p_value_holm"])
    merged_stats.to_csv(output_dir / "statistics_table.csv", index=False)

    lines = ["# Main Performance Table", ""]
    for (dataset, regime), group in performance.groupby(["dataset", "regime"], dropna=False):
        lines.append(f"## {dataset} / {regime}")
        lines.append("")
        header = "| Pipeline | F1 | ROC-AUC | PR-AUC | Balanced Acc. |"
        divider = "|---|---:|---:|---:|---:|"
        lines.extend([header, divider])
        for _, row in group.iterrows():
            lines.append(
                f"| {row['display_name']} | {row['f1_mean_std']} | {row['roc_auc_mean_std']} | "
                f"{row['pr_auc_mean_std']} | {row['balanced_accuracy_mean_std']} |"
            )
        lines.append("")
    (output_dir / "paper_main_table.md").write_text("\n".join(lines), encoding="utf-8")

    print(performance.to_string(index=False))


if __name__ == "__main__":
    main()
