from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


V1_RESULTS_ROOT = ROOT / "results" / "final_submission_runs"
V2_RESULTS_ROOT = ROOT / "results" / "final_submission_runs_v2"
WRITING_V2_DIR = ROOT / "writing" / "v2"
ADDITIONAL_SEEDS: tuple[int, ...] = (101, 202, 303, 404, 505)
BOOTSTRAP_SAMPLES = 10_000
BOOTSTRAP_SEED = 42

CENTRAL_PIPELINE_SELECTIONS: dict[tuple[str, str], tuple[str, ...]] = {
    ("cicids2017", "scaled_preset"): (
        "pca_random_forest",
        "qpca_random_forest",
        "pca_logistic_regression",
        "qpca_logistic_regression",
    ),
    ("nsl_kdd", "nisq_preset"): (
        "pca_svm",
        "qpca_svm",
    ),
    ("nsl_kdd", "scaled_preset"): (
        "pca_svm",
        "qpca_svm",
    ),
}

CENTRAL_COMPARISONS: tuple[tuple[str, str, str, str], ...] = (
    ("cicids2017", "scaled_preset", "qpca_random_forest", "pca_random_forest"),
    ("nsl_kdd", "nisq_preset", "qpca_svm", "pca_svm"),
    ("nsl_kdd", "scaled_preset", "qpca_svm", "pca_svm"),
    ("cicids2017", "scaled_preset", "qpca_logistic_regression", "pca_logistic_regression"),
)


def save_json(payload: dict[str, Any], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)


def stage_v2_workspace() -> None:
    if not V1_RESULTS_ROOT.exists():
        raise FileNotFoundError(f"Missing base benchmark at {V1_RESULTS_ROOT}")
    if V2_RESULTS_ROOT.exists():
        shutil.rmtree(V2_RESULTS_ROOT)
    shutil.copytree(V1_RESULTS_ROOT, V2_RESULTS_ROOT)
    WRITING_V2_DIR.mkdir(parents=True, exist_ok=True)


def percentile_interval(values: np.ndarray, alpha: float = 0.05) -> tuple[float, float]:
    lower = float(np.quantile(values, alpha / 2))
    upper = float(np.quantile(values, 1 - alpha / 2))
    return lower, upper


def bootstrap_mean_ci(
    values: np.ndarray,
    n_bootstrap: int = BOOTSTRAP_SAMPLES,
    random_state: int = BOOTSTRAP_SEED,
) -> tuple[float, float]:
    values = np.asarray(values, dtype=float)
    if values.size == 0:
        return float("nan"), float("nan")
    if values.size == 1:
        scalar = float(values[0])
        return scalar, scalar
    rng = np.random.default_rng(random_state)
    indices = rng.integers(0, values.size, size=(n_bootstrap, values.size))
    sampled_means = values[indices].mean(axis=1)
    return percentile_interval(sampled_means)


def load_v2_per_seed() -> pd.DataFrame:
    return pd.read_csv(V2_RESULTS_ROOT / "per_seed_results.csv")


def load_v2_aggregated() -> pd.DataFrame:
    return pd.read_csv(V2_RESULTS_ROOT / "aggregated_results.csv")
