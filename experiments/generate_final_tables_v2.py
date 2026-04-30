from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.final_submission_v2_utils import V2_RESULTS_ROOT  # noqa: E402


def main() -> None:
    aggregated = pd.read_csv(V2_RESULTS_ROOT / "aggregated_results.csv")
    stats = pd.read_csv(V2_RESULTS_ROOT / "statistics" / "statistical_tests.csv")
    effects = pd.read_csv(V2_RESULTS_ROOT / "statistics" / "effect_sizes.csv")
    comparison_summary = pd.read_csv(V2_RESULTS_ROOT / "statistics" / "central_comparison_summary.csv")

    output_dir = V2_RESULTS_ROOT / "final_tables"
    output_dir.mkdir(parents=True, exist_ok=True)

    performance = aggregated.sort_values(
        by=["dataset", "regime", "f1_mean", "roc_auc_mean"],
        ascending=[True, True, False, False],
    )
    performance.to_csv(output_dir / "main_performance_table.csv", index=False)

    core_body = performance[
        performance["pipeline"].isin(
            [
                "pca_svm",
                "pca_logistic_regression",
                "pca_random_forest",
                "qpca_svm",
                "qpca_logistic_regression",
                "qpca_random_forest",
                "qpca_vqc",
            ]
        )
    ].copy()
    core_body.to_csv(output_dir / "core_body_table.csv", index=False)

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
    ).sort_values(by=["dataset", "regime", "metric", "p_value_holm"])
    merged_stats.to_csv(output_dir / "statistics_table.csv", index=False)
    comparison_summary.to_csv(output_dir / "central_comparison_table.csv", index=False)

    lines = ["# Core Body Table V2", ""]
    for (dataset, regime), group in core_body.groupby(["dataset", "regime"], dropna=False):
        lines.append(f"## {dataset} / {regime}")
        lines.append("")
        lines.append("| Pipeline | F1 mean ± std [CI95] | ROC-AUC mean ± std [CI95] | Train Time Mean (s) |")
        lines.append("|---|---:|---:|---:|")
        for _, row in group.iterrows():
            lines.append(
                f"| {row['display_name']} | {row['f1_mean_ci95']} | {row['roc_auc_mean_ci95']} | "
                f"{row['train_time_seconds_mean']:.4f} |"
            )
        lines.append("")
    (output_dir / "paper_core_table.md").write_text("\n".join(lines), encoding="utf-8")

    print(core_body.to_string(index=False))


if __name__ == "__main__":
    main()
