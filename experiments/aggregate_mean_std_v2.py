from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.aggregate_mean_std import AGG_METRICS, flatten_columns, format_mean_std  # noqa: E402
from experiments.final_submission_utils import FINAL_REGIMES  # noqa: E402
from experiments.final_submission_v2_utils import V2_RESULTS_ROOT, bootstrap_mean_ci  # noqa: E402


def aggregate_regime(regime_name: str) -> pd.DataFrame:
    regime_root = V2_RESULTS_ROOT / regime_name
    per_seed_path = regime_root / "per_seed" / "per_seed_results.csv"
    frame = pd.read_csv(per_seed_path)

    aggregated = (
        frame.groupby(["dataset", "regime", "pipeline", "display_name", "group"], dropna=False)[AGG_METRICS]
        .agg(["mean", "std", "count"])
        .reset_index()
    )
    aggregated = flatten_columns(aggregated)
    aggregated = aggregated.rename(columns={"accuracy_count": "n_runs"})

    ci_rows: list[dict[str, object]] = []
    for (dataset, regime, pipeline), group in frame.groupby(["dataset", "regime", "pipeline"], dropna=False):
        f1_low, f1_high = bootstrap_mean_ci(group["f1"].to_numpy(dtype=float))
        roc_low, roc_high = bootstrap_mean_ci(group["roc_auc"].to_numpy(dtype=float))
        ci_rows.append(
            {
                "dataset": dataset,
                "regime": regime,
                "pipeline": pipeline,
                "f1_ci95_low": f1_low,
                "f1_ci95_high": f1_high,
                "roc_auc_ci95_low": roc_low,
                "roc_auc_ci95_high": roc_high,
            }
        )
    ci_frame = pd.DataFrame(ci_rows)
    aggregated = aggregated.merge(ci_frame, on=["dataset", "regime", "pipeline"], how="left")
    aggregated["f1_mean_ci95"] = aggregated.apply(
        lambda row: f"{row['f1_mean']:.4f} ± {row['f1_std']:.4f} [{row['f1_ci95_low']:.4f}, {row['f1_ci95_high']:.4f}]",
        axis=1,
    )
    aggregated["roc_auc_mean_ci95"] = aggregated.apply(
        lambda row: f"{row['roc_auc_mean']:.4f} ± {row['roc_auc_std']:.4f} [{row['roc_auc_ci95_low']:.4f}, {row['roc_auc_ci95_high']:.4f}]",
        axis=1,
    )
    aggregated.to_csv(regime_root / "aggregated" / "aggregated_results.csv", index=False)

    summary = aggregated.copy()
    for metric in AGG_METRICS[:7]:
        summary[f"{metric}_mean_std"] = summary.apply(
            lambda row: format_mean_std(row[f"{metric}_mean"], row[f"{metric}_std"]),
            axis=1,
        )
    summary.to_csv(regime_root / "aggregated" / "summary_mean_std.csv", index=False)
    return summary


def main() -> None:
    combined_frames: list[pd.DataFrame] = []
    for regime_name in FINAL_REGIMES:
        regime_root = V2_RESULTS_ROOT / regime_name / "aggregated"
        regime_root.mkdir(parents=True, exist_ok=True)
        combined_frames.append(aggregate_regime(regime_name))

    combined = pd.concat(combined_frames, ignore_index=True).sort_values(
        by=["dataset", "regime", "f1_mean", "roc_auc_mean"],
        ascending=[True, True, False, False],
    )
    combined.to_csv(V2_RESULTS_ROOT / "aggregated_results.csv", index=False)
    combined.to_csv(V2_RESULTS_ROOT / "summary_mean_std.csv", index=False)
    print(combined.to_string(index=False))


if __name__ == "__main__":
    main()
