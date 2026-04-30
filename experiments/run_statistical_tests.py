from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.final_submission_utils import FINAL_RESULTS_ROOT  # noqa: E402


PRIMARY_COMPARISONS = [
    ("qpca_svm", "pca_svm"),
    ("qpca_logistic_regression", "pca_logistic_regression"),
    ("qpca_random_forest", "pca_random_forest"),
]
TEST_METRICS = ["f1", "roc_auc"]


def holm_adjust(p_values: list[float]) -> list[float]:
    if not p_values:
        return []
    values = np.asarray(p_values, dtype=float)
    order = np.argsort(values)
    adjusted = np.empty_like(values)
    running_max = 0.0
    total = values.size
    for rank, idx in enumerate(order):
        candidate = (total - rank) * values[idx]
        running_max = max(running_max, candidate)
        adjusted[idx] = min(running_max, 1.0)
    return adjusted.astype(float).tolist()


def cohens_d_paired(differences: np.ndarray) -> float:
    differences = np.asarray(differences, dtype=float)
    if differences.size < 2:
        return 0.0
    std = float(np.std(differences, ddof=1))
    mean = float(np.mean(differences))
    if math.isclose(std, 0.0):
        if math.isclose(mean, 0.0):
            return 0.0
        return float(np.sign(mean) * np.inf)
    return mean / std


def paired_test(left: np.ndarray, right: np.ndarray) -> tuple[float, float]:
    left = np.asarray(left, dtype=float)
    right = np.asarray(right, dtype=float)
    differences = left - right
    if np.allclose(differences, 0.0):
        return 0.0, 1.0
    try:
        statistic, p_value = wilcoxon(left, right, zero_method="wilcox", alternative="two-sided")
        return float(statistic), float(p_value)
    except ValueError:
        return 0.0, 1.0


def main() -> None:
    per_seed = pd.read_csv(FINAL_RESULTS_ROOT / "per_seed_results.csv")
    aggregated = pd.read_csv(FINAL_RESULTS_ROOT / "aggregated_results.csv")
    output_dir = FINAL_RESULTS_ROOT / "statistics"
    output_dir.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, object]] = []
    effect_rows: list[dict[str, object]] = []

    for (dataset, regime), group in per_seed.groupby(["dataset", "regime"], dropna=False):
        baseline_candidates = aggregated[
            (aggregated["dataset"] == dataset)
            & (aggregated["regime"] == regime)
            & (aggregated["pipeline"].isin(["pca_svm", "pca_logistic_regression", "pca_random_forest"]))
        ]
        best_baseline_row = baseline_candidates.sort_values(
            by=["f1_mean", "roc_auc_mean"],
            ascending=[False, False],
        ).iloc[0]
        comparisons = list(PRIMARY_COMPARISONS)
        comparisons.append(("qpca_vqc", str(best_baseline_row["pipeline"])))

        for metric in TEST_METRICS:
            for left_pipeline, right_pipeline in comparisons:
                pair = group[group["pipeline"].isin([left_pipeline, right_pipeline])]
                pivot = pair.pivot_table(
                    index="seed",
                    columns="pipeline",
                    values=metric,
                ).dropna()
                if left_pipeline not in pivot.columns or right_pipeline not in pivot.columns:
                    continue
                left_values = pivot[left_pipeline].to_numpy(dtype=float)
                right_values = pivot[right_pipeline].to_numpy(dtype=float)
                statistic, p_value = paired_test(left_values, right_values)
                differences = left_values - right_values
                rows.append(
                    {
                        "dataset": dataset,
                        "regime": regime,
                        "metric": metric,
                        "left_pipeline": left_pipeline,
                        "right_pipeline": right_pipeline,
                        "test_name": "wilcoxon_signed_rank",
                        "n_pairs": int(pivot.shape[0]),
                        "statistic": statistic,
                        "p_value": p_value,
                    }
                )
                effect_rows.append(
                    {
                        "dataset": dataset,
                        "regime": regime,
                        "metric": metric,
                        "left_pipeline": left_pipeline,
                        "right_pipeline": right_pipeline,
                        "mean_difference": float(np.mean(differences)),
                        "median_difference": float(np.median(differences)),
                        "cohens_d_paired": float(cohens_d_paired(differences)),
                    }
                )

    tests = pd.DataFrame(rows)
    tests["p_value_holm"] = holm_adjust(tests["p_value"].tolist())
    tests["significant_0_05"] = tests["p_value_holm"] < 0.05
    effects = pd.DataFrame(effect_rows)

    tests.to_csv(output_dir / "statistical_tests.csv", index=False)
    effects.to_csv(output_dir / "effect_sizes.csv", index=False)

    merged = tests.merge(
        effects,
        on=["dataset", "regime", "metric", "left_pipeline", "right_pipeline"],
        how="left",
    ).sort_values(by=["dataset", "regime", "metric", "p_value_holm"])

    summary_lines = [
        "# Statistical Test Summary",
        "",
        "Wilcoxon signed-rank foi usado para todas as comparacoes pareadas por seed.",
        "",
    ]
    for _, row in merged.iterrows():
        summary_lines.append(
            f"- {row['dataset']} / {row['regime']} / {row['metric']}: "
            f"{row['left_pipeline']} vs {row['right_pipeline']} -> "
            f"p={row['p_value']:.4f}, p_holm={row['p_value_holm']:.4f}, "
            f"d={row['cohens_d_paired']:.4f}, mean_diff={row['mean_difference']:.4f}"
        )
    (output_dir / "summary.md").write_text("\n".join(summary_lines), encoding="utf-8")
    print(merged.to_string(index=False))


if __name__ == "__main__":
    main()
