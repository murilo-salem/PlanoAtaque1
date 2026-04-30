from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.final_submission_utils import FINAL_REGIMES, build_seed_split, run_pipeline_for_seed  # noqa: E402
from experiments.final_submission_v2_utils import (  # noqa: E402
    ADDITIONAL_SEEDS,
    CENTRAL_PIPELINE_SELECTIONS,
    V2_RESULTS_ROOT,
    save_json,
    stage_v2_workspace,
)


def main() -> None:
    stage_v2_workspace()

    top_level_path = V2_RESULTS_ROOT / "per_seed_results.csv"
    top_level_frame = pd.read_csv(top_level_path)

    manifest: dict[str, object] = {
        "additional_seeds": list(ADDITIONAL_SEEDS),
        "central_pipeline_selections": {
            f"{dataset}:{regime}": list(pipelines)
            for (dataset, regime), pipelines in CENTRAL_PIPELINE_SELECTIONS.items()
        },
        "new_runs": [],
    }
    new_rows: list[dict[str, object]] = []

    for (dataset_name, regime_name), pipelines in CENTRAL_PIPELINE_SELECTIONS.items():
        regime = FINAL_REGIMES[regime_name]
        regime_root = V2_RESULTS_ROOT / regime_name
        per_seed_dir = regime_root / "per_seed"
        details_dir = per_seed_dir / "details"
        existing_regime_frame = pd.read_csv(per_seed_dir / "per_seed_results.csv")

        for seed in ADDITIONAL_SEEDS:
            print(
                f"[v2-extension] regime={regime_name} dataset={dataset_name} "
                f"seed={seed} loading split..."
            )
            split = build_seed_split(dataset_name, regime, seed)
            detail_payload: dict[str, object] = {
                "dataset": dataset_name,
                "regime": regime_name,
                "seed": seed,
                "split_metadata": split.metadata,
                "pipelines": {},
            }
            for pipeline_id in pipelines:
                print(
                    f"[v2-extension] regime={regime_name} dataset={dataset_name} "
                    f"seed={seed} pipeline={pipeline_id}"
                )
                row, detail = run_pipeline_for_seed(pipeline_id, split, regime)
                new_rows.append(row)
                detail_payload["pipelines"][pipeline_id] = detail
                manifest["new_runs"].append(
                    {
                        "dataset": dataset_name,
                        "regime": regime_name,
                        "seed": seed,
                        "pipeline": pipeline_id,
                    }
                )

            save_json(detail_payload, details_dir / f"{dataset_name}_seed{seed}.json")

        regime_new_frame = pd.DataFrame(
            [row for row in new_rows if row["dataset"] == dataset_name and row["regime"] == regime_name]
        )
        combined_regime = pd.concat([existing_regime_frame, regime_new_frame], ignore_index=True).sort_values(
            by=["dataset", "regime", "seed", "pipeline"],
            ascending=[True, True, True, True],
        )
        combined_regime.to_csv(per_seed_dir / "per_seed_results.csv", index=False)

    combined_top_level = pd.concat([top_level_frame, pd.DataFrame(new_rows)], ignore_index=True).sort_values(
        by=["dataset", "regime", "seed", "pipeline"],
        ascending=[True, True, True, True],
    )
    combined_top_level.to_csv(top_level_path, index=False)
    save_json(manifest, V2_RESULTS_ROOT / "v2_extension_manifest.json")
    print(combined_top_level.to_string(index=False))


if __name__ == "__main__":
    main()
