from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.final_submission_utils import FINAL_REGIMES, FINAL_RESULTS_ROOT  # noqa: E402


def load_detail_payload(regime: str, dataset: str, seed: int) -> dict[str, object]:
    path = FINAL_RESULTS_ROOT / regime / "per_seed" / "details" / f"{dataset}_seed{seed}.json"
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def representative_seed(per_seed: pd.DataFrame, dataset: str, regime: str, pipeline: str) -> int:
    subset = per_seed[
        (per_seed["dataset"] == dataset)
        & (per_seed["regime"] == regime)
        & (per_seed["pipeline"] == pipeline)
    ].copy()
    target = subset["f1"].mean()
    subset["distance"] = (subset["f1"] - target).abs()
    row = subset.sort_values(by=["distance", "seed"]).iloc[0]
    return int(row["seed"])


def plot_representative_curves(
    aggregated: pd.DataFrame,
    per_seed: pd.DataFrame,
    output_dir: Path,
) -> None:
    for (dataset, regime), group in aggregated.groupby(["dataset", "regime"], dropna=False):
        baseline = group[group["pipeline"].isin(["pca_svm", "pca_logistic_regression", "pca_random_forest"])]
        hybrid = group[group["pipeline"].isin(["qpca_svm", "qpca_logistic_regression", "qpca_random_forest"])]
        ablation = group[group["pipeline"].isin(["swap_selection_logistic_regression", "swap_selection_svm"])]
        selected = [
            baseline.sort_values(by=["f1_mean", "roc_auc_mean"], ascending=[False, False]).iloc[0]["pipeline"],
            hybrid.sort_values(by=["f1_mean", "roc_auc_mean"], ascending=[False, False]).iloc[0]["pipeline"],
            "qpca_vqc",
            ablation.sort_values(by=["f1_mean", "roc_auc_mean"], ascending=[False, False]).iloc[0]["pipeline"],
        ]
        selected = list(dict.fromkeys(selected))

        plt.figure(figsize=(8, 6))
        for pipeline in selected:
            seed = representative_seed(per_seed, dataset, regime, str(pipeline))
            payload = load_detail_payload(regime, dataset, seed)["pipelines"][str(pipeline)]
            roc = payload["roc_curve"]
            plt.plot(roc["fpr"], roc["tpr"], label=f"{pipeline} (seed={seed})")
        plt.plot([0, 1], [0, 1], linestyle="--", color="grey", linewidth=1)
        plt.xlabel("False Positive Rate")
        plt.ylabel("True Positive Rate")
        plt.title(f"{dataset} / {regime} Representative ROC")
        plt.legend(fontsize=8)
        plt.tight_layout()
        plt.savefig(output_dir / f"{dataset}_{regime}_roc.png", dpi=200)
        plt.close()

        plt.figure(figsize=(8, 6))
        for pipeline in selected:
            seed = representative_seed(per_seed, dataset, regime, str(pipeline))
            payload = load_detail_payload(regime, dataset, seed)["pipelines"][str(pipeline)]
            pr = payload["pr_curve"]
            plt.plot(pr["recall"], pr["precision"], label=f"{pipeline} (seed={seed})")
        plt.xlabel("Recall")
        plt.ylabel("Precision")
        plt.title(f"{dataset} / {regime} Representative PR")
        plt.legend(fontsize=8)
        plt.tight_layout()
        plt.savefig(output_dir / f"{dataset}_{regime}_pr.png", dpi=200)
        plt.close()


def main() -> None:
    aggregated = pd.read_csv(FINAL_RESULTS_ROOT / "aggregated_results.csv")
    per_seed = pd.read_csv(FINAL_RESULTS_ROOT / "per_seed_results.csv")

    output_dir = FINAL_RESULTS_ROOT / "final_plots"
    output_dir.mkdir(parents=True, exist_ok=True)

    plot_frame = aggregated.copy()
    plot_frame["dataset_regime"] = plot_frame["dataset"] + " / " + plot_frame["regime"]

    plt.figure(figsize=(16, 7))
    sns.barplot(data=plot_frame, x="dataset_regime", y="f1_mean", hue="display_name")
    plt.title("Mean F1 by Pipeline, Dataset, and Regime")
    plt.ylabel("Mean F1")
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(output_dir / "f1_by_pipeline.png", dpi=200)
    plt.close()

    plt.figure(figsize=(16, 7))
    sns.barplot(data=plot_frame, x="dataset_regime", y="roc_auc_mean", hue="display_name")
    plt.title("Mean ROC-AUC by Pipeline, Dataset, and Regime")
    plt.ylabel("Mean ROC-AUC")
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(output_dir / "roc_auc_by_pipeline.png", dpi=200)
    plt.close()

    plt.figure(figsize=(18, 8))
    sns.boxplot(data=per_seed, x="display_name", y="f1", hue="dataset")
    plt.title("F1 Stability Across Seeds")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(output_dir / "f1_boxplot_by_seed.png", dpi=200)
    plt.close()

    plt.figure(figsize=(18, 8))
    sns.boxplot(data=per_seed, x="display_name", y="roc_auc", hue="dataset")
    plt.title("ROC-AUC Stability Across Seeds")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(output_dir / "roc_auc_boxplot_by_seed.png", dpi=200)
    plt.close()

    plt.figure(figsize=(16, 7))
    sns.scatterplot(
        data=aggregated,
        x="train_time_seconds_mean",
        y="f1_mean",
        hue="group",
        style="regime",
        s=120,
    )
    plt.xscale("log")
    plt.title("Cost vs Performance")
    plt.xlabel("Mean Train Time (s, log scale)")
    plt.ylabel("Mean F1")
    plt.tight_layout()
    plt.savefig(output_dir / "cost_vs_performance.png", dpi=200)
    plt.close()

    plt.figure(figsize=(16, 7))
    sns.pointplot(
        data=aggregated,
        x="display_name",
        y="f1_mean",
        hue="dataset",
        dodge=True,
        errorbar=None,
    )
    plt.title("Pipeline Stability Summary")
    plt.ylabel("Mean F1")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(output_dir / "stability_summary.png", dpi=200)
    plt.close()

    plot_representative_curves(aggregated, per_seed, output_dir)

    for regime_name in FINAL_REGIMES:
        regime_plot_dir = FINAL_RESULTS_ROOT / regime_name / "plots"
        regime_plot_dir.mkdir(parents=True, exist_ok=True)
        regime_seed = per_seed[per_seed["regime"] == regime_name]
        plt.figure(figsize=(16, 7))
        sns.boxplot(data=regime_seed, x="display_name", y="f1", hue="dataset")
        plt.title(f"F1 by Seed - {regime_name}")
        plt.xticks(rotation=35, ha="right")
        plt.tight_layout()
        plt.savefig(regime_plot_dir / "f1_boxplot.png", dpi=200)
        plt.close()

    print(aggregated.to_string(index=False))


if __name__ == "__main__":
    main()
