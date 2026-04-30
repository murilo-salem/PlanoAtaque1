from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_step(script_name: str) -> None:
    script_path = ROOT / "experiments" / script_name
    print(f"[final-benchmark] running {script_name}")
    subprocess.run([sys.executable, str(script_path)], check=True, cwd=ROOT)


def main() -> None:
    for script_name in [
        "run_multi_seed_experiments.py",
        "aggregate_mean_std.py",
        "run_statistical_tests.py",
        "generate_final_tables.py",
        "generate_final_plots.py",
        "build_submission_memo.py",
    ]:
        run_step(script_name)


if __name__ == "__main__":
    main()
