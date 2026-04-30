from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_step(script_name: str) -> None:
    script_path = ROOT / "experiments" / script_name
    print(f"[final-benchmark-v2] running {script_name}")
    subprocess.run([sys.executable, str(script_path)], check=True, cwd=ROOT)


def main() -> None:
    for script_name in [
        "run_central_pair_extension_v2.py",
        "aggregate_mean_std_v2.py",
        "run_statistical_tests_v2.py",
        "generate_final_tables_v2.py",
        "generate_final_plots_v2.py",
        "build_submission_memo_v2.py",
    ]:
        run_step(script_name)


if __name__ == "__main__":
    main()
