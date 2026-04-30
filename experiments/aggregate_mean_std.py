from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.final_submission_utils import FINAL_REGIMES, FINAL_RESULTS_ROOT  # noqa: E402


AGG_METRICS = [
    "accuracy",
    "precision",
    "recall",
    "f1",
    "roc_auc",
    "pr_auc",
    "balanced_accuracy",
    "train_time_seconds",
    "inference_time_seconds",
    "num_parameters",
]


def flatten_columns(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.columns = [
        "_".join(str(part) for part in column if str(part))
        if isinstance(column, tuple)
        else str(column)
        for column in frame.columns
    ]
    return frame


def format_mean_std(mean_value: float, std_value: float) -> str:
    return f"{mean_value:.4f} ± {std_value:.4f}"


def aggregate_regime(regime_name: str) -> pd.DataFrame:
    regime_root = FINAL_RESULTS_ROOT / regime_name
    per_seed_path = regime_root / "per_seed" / "per_seed_results.csv"
    frame = pd.read_csv(per_seed_path)

    aggregated = (
        frame.groupby(["dataset", "regime", "pipeline", "display_name", "group"], dropna=False)[AGG_METRICS]
        .agg(["mean", "std", "count"])
        .reset_index()
    )
    aggregated = flatten_columns(aggregated)
    aggregated = aggregated.rename(columns={"accuracy_count": "n_runs"})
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
        regime_root = FINAL_RESULTS_ROOT / regime_name / "aggregated"
        regime_root.mkdir(parents=True, exist_ok=True)
        combined_frames.append(aggregate_regime(regime_name))

    combined = pd.concat(combined_frames, ignore_index=True).sort_values(
        by=["dataset", "regime", "f1_mean", "roc_auc_mean"],
        ascending=[True, True, False, False],
    )
    combined.to_csv(FINAL_RESULTS_ROOT / "aggregated_results.csv", index=False)
    combined.to_csv(FINAL_RESULTS_ROOT / "summary_mean_std.csv", index=False)
    print(combined.to_string(index=False))


if __name__ == "__main__":
    main()
