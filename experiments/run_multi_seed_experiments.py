from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd
from dataclasses import asdict

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.final_submission_utils import (  # noqa: E402
    FINAL_REGIMES,
    FINAL_RESULTS_ROOT,
    PIPELINE_ORDER,
    SEEDS,
    build_seed_split,
    run_pipeline_for_seed,
    save_json,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the final multi-seed submission benchmark.")
    parser.add_argument(
        "--regime",
        choices=["all", *FINAL_REGIMES.keys()],
        default="all",
        help="Experimental regime to run.",
    )
    parser.add_argument(
        "--datasets",
        nargs="+",
        choices=["nsl_kdd", "cicids2017"],
        default=["nsl_kdd", "cicids2017"],
        help="Datasets to execute.",
    )
    return parser.parse_args()


def run_regime(regime_name: str, dataset_names: list[str]) -> pd.DataFrame:
    regime = FINAL_REGIMES[regime_name]
    regime_root = FINAL_RESULTS_ROOT / regime_name
    per_seed_dir = regime_root / "per_seed"
    details_dir = per_seed_dir / "details"
    details_dir.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, object]] = []
    manifest: dict[str, object] = {
        "regime": regime_name,
        "regime_config": asdict(regime),
        "datasets": dataset_names,
        "seeds": list(SEEDS),
        "pipelines": list(PIPELINE_ORDER),
    }

    for dataset_name in dataset_names:
        for seed in SEEDS:
            print(
                f"[multi-seed] regime={regime_name} dataset={dataset_name} seed={seed} "
                f"loading split..."
            )
            split = build_seed_split(dataset_name, regime, seed)
            seed_payload: dict[str, object] = {
                "dataset": dataset_name,
                "regime": regime_name,
                "seed": seed,
                "split_metadata": split.metadata,
                "pipelines": {},
            }
            for pipeline_id in PIPELINE_ORDER:
                print(
                    f"[multi-seed] regime={regime_name} dataset={dataset_name} seed={seed} "
                    f"pipeline={pipeline_id}"
                )
                row, detail = run_pipeline_for_seed(pipeline_id, split, regime)
                rows.append(row)
                seed_payload["pipelines"][pipeline_id] = detail
            save_json(seed_payload, details_dir / f"{dataset_name}_seed{seed}.json")

    frame = pd.DataFrame(rows).sort_values(
        by=["dataset", "regime", "seed", "pipeline"],
        ascending=[True, True, True, True],
    )
    frame.to_csv(per_seed_dir / "per_seed_results.csv", index=False)
    save_json(manifest, per_seed_dir / "run_manifest.json")
    return frame


def main() -> None:
    args = parse_args()
    regimes = list(FINAL_REGIMES) if args.regime == "all" else [args.regime]
    all_frames: list[pd.DataFrame] = []
    for regime_name in regimes:
        frame = run_regime(regime_name, args.datasets)
        all_frames.append(frame)
        print(frame.to_string(index=False))

    combined = pd.concat(all_frames, ignore_index=True)
    combined.to_csv(FINAL_RESULTS_ROOT / "per_seed_results.csv", index=False)


if __name__ == "__main__":
    main()
