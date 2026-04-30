from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.final_submission_v2_utils import V2_RESULTS_ROOT, bootstrap_mean_ci  # noqa: E402


REPRESENTATION_CASES: tuple[dict[str, str], ...] = (
    {
        "dataset": "cicids2017",
        "regime": "scaled_preset",
        "pca_pipeline": "pca_logistic_regression",
        "qpca_pipeline": "qpca_logistic_regression",
        "title": "CICIDS2017 / scaled_preset / LR",
    },
    {
        "dataset": "nsl_kdd",
        "regime": "scaled_preset",
        "pca_pipeline": "pca_svm",
        "qpca_pipeline": "qpca_svm",
        "title": "NSL-KDD / scaled_preset / SVM",
    },
)

PCA_COLOR = "#4C78A8"
QPCA_COLOR = "#E45756"
PAIR_LINE_COLOR = "#B5B5B5"
GROUP_PALETTE = {
    "classical_baseline": "#4C78A8",
    "hybrid_quantum_classical": "#E45756",
    "quantum_comparative_arm": "#2F2F2F",
}
GROUP_LABELS = {
    "classical_baseline": "Classical baseline",
    "hybrid_quantum_classical": "Hybrid quantum-classical",
    "quantum_comparative_arm": "QPCA -> VQC",
}
DATASET_MARKERS = {
    "cicids2017": "o",
    "nsl_kdd": "s",
}
DATASET_LABELS = {
    "cicids2017": "CICIDS2017",
    "nsl_kdd": "NSL-KDD",
}
TRADEOFF_ANNOTATION_KEYS: tuple[tuple[str, str, str], ...] = (
    ("cicids2017", "scaled_preset", "pca_random_forest"),
    ("cicids2017", "scaled_preset", "qpca_random_forest"),
    ("nsl_kdd", "nisq_preset", "qpca_svm"),
    ("nsl_kdd", "nisq_preset", "qpca_vqc"),
    ("nsl_kdd", "scaled_preset", "pca_svm"),
    ("nsl_kdd", "scaled_preset", "qpca_svm"),
    ("nsl_kdd", "scaled_preset", "qpca_vqc"),
)
TRADEOFF_LABEL_OFFSETS = {
    ("cicids2017", "scaled_preset", "pca_random_forest"): (8, -14),
    ("cicids2017", "scaled_preset", "qpca_random_forest"): (8, 8),
    ("nsl_kdd", "nisq_preset", "qpca_svm"): (8, -14),
    ("nsl_kdd", "nisq_preset", "qpca_vqc"): (8, 8),
    ("nsl_kdd", "scaled_preset", "pca_svm"): (8, -14),
    ("nsl_kdd", "scaled_preset", "qpca_svm"): (8, 8),
    ("nsl_kdd", "scaled_preset", "qpca_vqc"): (-96, 8),
}


def load_detail_payload(regime: str, dataset: str, seed: int) -> dict[str, object]:
    path = V2_RESULTS_ROOT / regime / "per_seed" / "details" / f"{dataset}_seed{seed}.json"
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


def pick_main_body_points(aggregated: pd.DataFrame) -> pd.DataFrame:
    frames: list[pd.DataFrame] = []
    for (dataset, regime), group in aggregated.groupby(["dataset", "regime"], dropna=False):
        baseline = group[group["group"] == "classical_baseline"].sort_values(
            by=["f1_mean", "roc_auc_mean"],
            ascending=[False, False],
        ).head(1)
        hybrid = group[group["group"] == "hybrid_quantum_classical"].sort_values(
            by=["f1_mean", "roc_auc_mean"],
            ascending=[False, False],
        ).head(1)
        vqc = group[group["pipeline"] == "qpca_vqc"].head(1)
        frames.extend([baseline, hybrid, vqc])
    main_body = pd.concat(frames, ignore_index=True).drop_duplicates(["dataset", "regime", "pipeline"])
    main_body["annotation"] = (
        main_body["dataset"].str.replace("cicids2017", "CIC", regex=False).str.replace("nsl_kdd", "NSL", regex=False)
        + " / "
        + main_body["regime"].str.replace("_preset", "", regex=False)
        + " / "
        + main_body["display_name"].str.replace("Logistic Regression", "LR", regex=False)
        .str.replace("Random Forest", "RF", regex=False)
    )
    return main_body


def annotate_points(frame: pd.DataFrame, x_col: str, y_col: str) -> None:
    for _, row in frame.iterrows():
        plt.annotate(
            row["annotation"],
            (row[x_col], row[y_col]),
            textcoords="offset points",
            xytext=(5, 5),
            fontsize=8,
        )


def plot_representative_curves(
    aggregated: pd.DataFrame,
    per_seed: pd.DataFrame,
    output_dir: Path,
) -> None:
    main_points = pick_main_body_points(aggregated)
    for (dataset, regime), group in main_points.groupby(["dataset", "regime"], dropna=False):
        plt.figure(figsize=(8, 6))
        for _, row in group.iterrows():
            pipeline = str(row["pipeline"])
            seed = representative_seed(per_seed, dataset, regime, pipeline)
            payload = load_detail_payload(regime, dataset, seed)["pipelines"][pipeline]
            roc = payload["roc_curve"]
            plt.plot(roc["fpr"], roc["tpr"], label=f"{row['display_name']} (seed={seed})")
        plt.plot([0, 1], [0, 1], linestyle="--", color="grey", linewidth=1)
        plt.xlabel("False Positive Rate")
        plt.ylabel("True Positive Rate")
        plt.title(f"{dataset} / {regime} ROC")
        plt.legend(fontsize=8)
        plt.tight_layout()
        plt.savefig(output_dir / f"{dataset}_{regime}_roc.png", dpi=200)
        plt.close()

        plt.figure(figsize=(8, 6))
        for _, row in group.iterrows():
            pipeline = str(row["pipeline"])
            seed = representative_seed(per_seed, dataset, regime, pipeline)
            payload = load_detail_payload(regime, dataset, seed)["pipelines"][pipeline]
            pr = payload["pr_curve"]
            plt.plot(pr["recall"], pr["precision"], label=f"{row['display_name']} (seed={seed})")
        plt.xlabel("Recall")
        plt.ylabel("Precision")
        plt.title(f"{dataset} / {regime} PR")
        plt.legend(fontsize=8)
        plt.tight_layout()
        plt.savefig(output_dir / f"{dataset}_{regime}_pr.png", dpi=200)
        plt.close()


def short_tradeoff_label(row: pd.Series) -> str:
    dataset = str(row["dataset"]).replace("cicids2017", "CIC", 1).replace("nsl_kdd", "NSL", 1)
    regime = str(row["regime"]).replace("_preset", "", 1)
    display = (
        str(row["display_name"])
        .replace("Logistic Regression", "LR")
        .replace("Random Forest", "RF")
    )
    return f"{dataset}/{regime}/{display}"


def plot_cost_performance_tradeoff(
    aggregated: pd.DataFrame,
    output_dir: Path,
) -> None:
    plot_df = aggregated[aggregated["group"] != "auxiliary_ablation"].copy()
    plot_df["tradeoff_label"] = plot_df.apply(short_tradeoff_label, axis=1)
    annotation_df = plot_df[
        plot_df.apply(
            lambda row: (str(row["dataset"]), str(row["regime"]), str(row["pipeline"])) in TRADEOFF_ANNOTATION_KEYS,
            axis=1,
        )
    ].copy()

    fig, ax = plt.subplots(figsize=(12.5, 7.2))

    for _, row in plot_df.iterrows():
        color = GROUP_PALETTE[str(row["group"])]
        marker = DATASET_MARKERS[str(row["dataset"])]
        alpha = 0.95 if str(row["regime"]) == "scaled_preset" else 0.75
        size = 140 if str(row["pipeline"]) == "qpca_vqc" else 100
        edge_width = 1.6 if str(row["pipeline"]) == "qpca_vqc" else 0.9

        ax.errorbar(
            row["train_time_seconds_mean"],
            row["f1_mean"],
            yerr=row["f1_std"],
            fmt="none",
            ecolor=color,
            elinewidth=1.4,
            capsize=3,
            alpha=0.30,
            zorder=1,
        )
        ax.scatter(
            row["train_time_seconds_mean"],
            row["f1_mean"],
            s=size,
            marker=marker,
            color=color,
            edgecolor="black",
            linewidth=edge_width,
            alpha=alpha,
            zorder=3,
        )

    for _, row in annotation_df.iterrows():
        key = (str(row["dataset"]), str(row["regime"]), str(row["pipeline"]))
        xytext = TRADEOFF_LABEL_OFFSETS.get(key, (8, 8))
        ax.annotate(
            row["tradeoff_label"],
            (row["train_time_seconds_mean"], row["f1_mean"]),
            textcoords="offset points",
            xytext=xytext,
            fontsize=8.5,
            bbox={"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": "#D9D9D9", "alpha": 0.9},
            zorder=4,
        )

    ax.set_xscale("log")
    ax.set_xlabel("Mean Train Time (s, log scale)")
    ax.set_ylabel("Mean F1")
    ax.set_title("Cost-Performance Trade-off Across Core Pipelines", fontsize=14, fontweight="bold")
    ax.grid(True, which="major", linestyle="--", linewidth=0.6, alpha=0.4)
    ax.set_axisbelow(True)

    group_handles = [
        Line2D(
            [0],
            [0],
            marker="o",
            linestyle="",
            markersize=8,
            markerfacecolor=color,
            markeredgecolor="black",
            label=GROUP_LABELS[group],
        )
        for group, color in GROUP_PALETTE.items()
    ]
    dataset_handles = [
        Line2D(
            [0],
            [0],
            marker=marker,
            linestyle="",
            markersize=8,
            markerfacecolor="white",
            markeredgecolor="black",
            color="black",
            label=DATASET_LABELS[dataset],
        )
        for dataset, marker in DATASET_MARKERS.items()
    ]
    regime_handles = [
        Line2D(
            [0],
            [0],
            marker="o",
            linestyle="",
            markersize=8,
            markerfacecolor="#777777",
            markeredgecolor="black",
            alpha=alpha,
            label=label,
        )
        for label, alpha in [("scaled_preset", 0.95), ("nisq_preset", 0.75)]
    ]
    legend_groups = ax.legend(handles=group_handles, title="Pipeline family", loc="lower right")
    ax.add_artist(legend_groups)
    legend_datasets = ax.legend(handles=dataset_handles + regime_handles, title="Dataset / Regime", loc="upper left")
    ax.add_artist(legend_datasets)

    fig.text(
        0.5,
        0.02,
        "Vertical bars show +/- 1 standard deviation across seeds; labels mark the main practical reference points.",
        ha="center",
        fontsize=10,
    )
    fig.tight_layout(rect=[0, 0.05, 1, 1])
    fig.savefig(output_dir / "cost_performance_tradeoff.png", dpi=220)
    plt.close(fig)


def plot_representation_roc_auc_grid(
    per_seed: pd.DataFrame,
    stats: pd.DataFrame,
    output_dir: Path,
) -> None:
    rng = np.random.default_rng(42)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5), sharey=True)
    all_values: list[float] = []

    for case in REPRESENTATION_CASES:
        subset = per_seed[
            (per_seed["dataset"] == case["dataset"])
            & (per_seed["regime"] == case["regime"])
            & (per_seed["pipeline"].isin([case["pca_pipeline"], case["qpca_pipeline"]]))
        ].copy()
        all_values.extend(subset["roc_auc"].tolist())
        for pipeline in [case["pca_pipeline"], case["qpca_pipeline"]]:
            values = subset.loc[subset["pipeline"] == pipeline, "roc_auc"].to_numpy(dtype=float)
            ci_low, ci_high = bootstrap_mean_ci(values)
            all_values.extend([ci_low, ci_high])

    y_min = max(0.0, min(all_values) - 0.04)
    y_max = min(1.0, max(all_values) + 0.04)

    for ax, case in zip(axes, REPRESENTATION_CASES):
        subset = per_seed[
            (per_seed["dataset"] == case["dataset"])
            & (per_seed["regime"] == case["regime"])
            & (per_seed["pipeline"].isin([case["pca_pipeline"], case["qpca_pipeline"]]))
        ].copy()
        subset = subset.sort_values(["seed", "pipeline"])

        paired = (
            subset.pivot(index="seed", columns="pipeline", values="roc_auc")
            .dropna()
            .sort_index()
        )
        for _, row in paired.iterrows():
            ax.plot(
                [0, 1],
                [row[case["pca_pipeline"]], row[case["qpca_pipeline"]]],
                color=PAIR_LINE_COLOR,
                linewidth=1.0,
                alpha=0.7,
                zorder=1,
            )

        for x_pos, pipeline, label, color in [
            (0, case["pca_pipeline"], "PCA", PCA_COLOR),
            (1, case["qpca_pipeline"], "QPCA", QPCA_COLOR),
        ]:
            values = (
                subset.loc[subset["pipeline"] == pipeline]
                .sort_values("seed")["roc_auc"]
                .to_numpy(dtype=float)
            )
            jitter = rng.uniform(-0.045, 0.045, size=values.size)
            ax.scatter(
                np.full(values.shape, x_pos, dtype=float) + jitter,
                values,
                s=42,
                color=color,
                edgecolor="white",
                linewidth=0.6,
                alpha=0.92,
                zorder=3,
            )
            mean_value = float(values.mean())
            ci_low, ci_high = bootstrap_mean_ci(values)
            ax.errorbar(
                [x_pos],
                [mean_value],
                yerr=[[mean_value - ci_low], [ci_high - mean_value]],
                fmt="o",
                color=color,
                markeredgecolor="black",
                markeredgewidth=1.1,
                markersize=11,
                capsize=6,
                elinewidth=2.2,
                zorder=4,
            )
            ax.text(
                x_pos,
                mean_value + 0.015,
                f"{label}: {mean_value:.4f}",
                ha="center",
                va="bottom",
                fontsize=9,
                color=color,
                fontweight="bold",
            )

        stat_row = stats[
            (stats["dataset"] == case["dataset"])
            & (stats["regime"] == case["regime"])
            & (stats["metric"] == "roc_auc")
            & (stats["left_pipeline"] == case["qpca_pipeline"])
            & (stats["right_pipeline"] == case["pca_pipeline"])
        ].iloc[0]
        pca_mean = float(
            subset.loc[subset["pipeline"] == case["pca_pipeline"], "roc_auc"].mean()
        )
        qpca_mean = float(
            subset.loc[subset["pipeline"] == case["qpca_pipeline"], "roc_auc"].mean()
        )
        ax.text(
            0.03,
            0.97,
            (
                f"Delta = {qpca_mean - pca_mean:+.4f}\n"
                f"Holm-adjusted p = {float(stat_row['p_value_holm']):.4f}"
            ),
            transform=ax.transAxes,
            ha="left",
            va="top",
            fontsize=9,
            bbox={"boxstyle": "round,pad=0.35", "facecolor": "white", "edgecolor": "#D9D9D9"},
        )

        ax.set_title(case["title"], fontsize=12, fontweight="bold")
        ax.set_xticks([0, 1], labels=["PCA", "QPCA"])
        ax.set_xlabel("")
        ax.set_ylim(y_min, y_max)
        ax.grid(axis="y", linestyle="--", linewidth=0.6, alpha=0.45)

    axes[0].set_ylabel("ROC-AUC")
    axes[1].set_ylabel("")
    fig.suptitle(
        "Does QPCA Improve Representation? Two strongest ROC-AUC comparisons",
        fontsize=14,
        fontweight="bold",
    )
    fig.text(
        0.5,
        0.02,
        "Points are per-seed scores; large markers and bars show mean with bootstrap 95% CI.",
        ha="center",
        fontsize=10,
    )
    fig.tight_layout(rect=[0, 0.06, 1, 0.95])
    fig.savefig(output_dir / "qpca_representation_roc_auc_grid.png", dpi=220)
    plt.close(fig)


def main() -> None:
    aggregated = pd.read_csv(V2_RESULTS_ROOT / "aggregated_results.csv")
    per_seed = pd.read_csv(V2_RESULTS_ROOT / "per_seed_results.csv")
    stats = pd.read_csv(V2_RESULTS_ROOT / "statistics" / "statistical_tests.csv")
    output_dir = V2_RESULTS_ROOT / "final_plots"
    output_dir.mkdir(parents=True, exist_ok=True)

    aggregated["dataset_regime"] = aggregated["dataset"] + " / " + aggregated["regime"]

    plt.figure(figsize=(16, 7))
    sns.barplot(data=aggregated, x="dataset_regime", y="f1_mean", hue="display_name")
    plt.title("Mean F1 by Pipeline, Dataset, and Regime")
    plt.ylabel("Mean F1")
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(output_dir / "f1_by_pipeline.png", dpi=200)
    plt.close()

    plt.figure(figsize=(16, 7))
    sns.barplot(data=aggregated, x="dataset_regime", y="roc_auc_mean", hue="display_name")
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

    main_body = pick_main_body_points(aggregated)

    plt.figure(figsize=(14, 8))
    sns.scatterplot(
        data=main_body,
        x="train_time_seconds_mean",
        y="f1_mean",
        hue="group",
        style="group",
        s=180,
    )
    plt.xscale("log")
    plt.title("Main Body Cost vs F1")
    plt.xlabel("Mean Train Time (s, log scale)")
    plt.ylabel("Mean F1")
    annotate_points(main_body, "train_time_seconds_mean", "f1_mean")
    plt.tight_layout()
    plt.savefig(output_dir / "cost_vs_f1_main.png", dpi=200)
    plt.close()

    plt.figure(figsize=(14, 8))
    sns.scatterplot(
        data=main_body,
        x="train_time_seconds_mean",
        y="roc_auc_mean",
        hue="group",
        style="group",
        s=180,
    )
    plt.xscale("log")
    plt.title("Main Body Cost vs ROC-AUC")
    plt.xlabel("Mean Train Time (s, log scale)")
    plt.ylabel("Mean ROC-AUC")
    annotate_points(main_body, "train_time_seconds_mean", "roc_auc_mean")
    plt.tight_layout()
    plt.savefig(output_dir / "cost_vs_roc_auc_main.png", dpi=200)
    plt.close()

    plt.figure(figsize=(14, 8))
    sns.scatterplot(
        data=aggregated,
        x="train_time_seconds_mean",
        y="f1_mean",
        hue="group",
        style="group",
        s=120,
        alpha=0.9,
    )
    plt.xscale("log")
    plt.title("All Pipelines Cost vs F1")
    plt.xlabel("Mean Train Time (s, log scale)")
    plt.ylabel("Mean F1")
    plt.tight_layout()
    plt.savefig(output_dir / "cost_vs_f1_all.png", dpi=200)
    plt.close()

    plt.figure(figsize=(14, 8))
    sns.scatterplot(
        data=aggregated,
        x="train_time_seconds_mean",
        y="roc_auc_mean",
        hue="group",
        style="group",
        s=120,
        alpha=0.9,
    )
    plt.xscale("log")
    plt.title("All Pipelines Cost vs ROC-AUC")
    plt.xlabel("Mean Train Time (s, log scale)")
    plt.ylabel("Mean ROC-AUC")
    plt.tight_layout()
    plt.savefig(output_dir / "cost_vs_roc_auc_all.png", dpi=200)
    plt.close()

    plot_representative_curves(aggregated, per_seed, output_dir)
    plot_cost_performance_tradeoff(aggregated, output_dir)
    plot_representation_roc_auc_grid(per_seed, stats, output_dir)

    print(aggregated.to_string(index=False))


if __name__ == "__main__":
    main()
