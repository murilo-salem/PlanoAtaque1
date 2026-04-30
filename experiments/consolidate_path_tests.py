from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.path_test_utils import PATH_TEST_ROOT  # noqa: E402


def latest_full_run_dir(dataset_name: str) -> Path:
    matches = sorted((ROOT / "results" / "full_runs").glob(f"{dataset_name}_*"))
    if not matches:
        raise FileNotFoundError(f"No full run directory found for {dataset_name}")
    return matches[-1]


def load_optional_csv(path: Path) -> pd.DataFrame:
    if not path.exists():
        return pd.DataFrame()
    return pd.read_csv(path)


def choose_paper_frame(
    classical_frame: pd.DataFrame,
    threshold_frame: pd.DataFrame,
    optimizer_frame: pd.DataFrame,
    consolidated: pd.DataFrame,
) -> str:
    qpca_vs_pca = classical_frame[classical_frame["reducer"].isin(["qpca", "pca"])]
    pairwise = (
        qpca_vs_pca[qpca_vs_pca["model"].isin(["svm", "logistic_regression"])]
        .pivot_table(
            index=["dataset", "model"],
            columns="reducer",
            values=["f1", "roc_auc"],
        )
        .dropna()
    )
    qpca_feature_signal = False
    if not pairwise.empty:
        f1_gain = pairwise[("f1", "qpca")] - pairwise[("f1", "pca")]
        auc_gain = pairwise[("roc_auc", "qpca")] - pairwise[("roc_auc", "pca")]
        qpca_feature_signal = bool(((f1_gain > 0) | (auc_gain > 0)).any())

    threshold_gain = 0.0
    if not threshold_frame.empty:
        threshold_gain = float(threshold_frame["f1_gain_threshold"].max())

    optimizer_gain = 0.0
    if not optimizer_frame.empty:
        baseline = optimizer_frame[optimizer_frame["maxiter"] == 60][["dataset", "pipeline", "f1"]]
        best = optimizer_frame.sort_values("f1", ascending=False).drop_duplicates(["dataset", "pipeline"])
        merged = best.merge(
            baseline,
            on=["dataset", "pipeline"],
            suffixes=("_best", "_baseline"),
        )
        if not merged.empty:
            optimizer_gain = float((merged["f1_best"] - merged["f1_baseline"]).max())

    scored = consolidated.dropna(subset=["f1"]).copy()
    if scored.empty:
        return "limitations of current VQC pipelines in IDS"

    is_vqc = scored["pipeline"].str.contains("vqc", case=False, na=False)
    vqc_rows = scored[is_vqc]
    non_vqc_rows = scored[~is_vqc]
    best_vqc = vqc_rows.sort_values(
        by=["dataset", "f1", "roc_auc"],
        ascending=[True, False, False],
    ).drop_duplicates(["dataset"])
    best_non_vqc = non_vqc_rows.sort_values(
        by=["dataset", "f1", "roc_auc"],
        ascending=[True, False, False],
    ).drop_duplicates(["dataset"])

    vqc_mean_f1 = float(best_vqc["f1"].mean()) if not best_vqc.empty else 0.0
    non_vqc_mean_f1 = float(best_non_vqc["f1"].mean()) if not best_non_vqc.empty else 0.0
    vqc_dataset_wins = 0
    if not best_vqc.empty and not best_non_vqc.empty:
        merged_best = best_vqc[["dataset", "f1"]].merge(
            best_non_vqc[["dataset", "f1"]],
            on="dataset",
            suffixes=("_vqc", "_non_vqc"),
        )
        vqc_dataset_wins = int((merged_best["f1_vqc"] > merged_best["f1_non_vqc"]).sum())

    if qpca_feature_signal and non_vqc_mean_f1 >= vqc_mean_f1:
        return "hybrid quantum-classical IDS"
    if vqc_dataset_wins >= 2 and (optimizer_gain >= 0.10 or threshold_gain >= 0.10):
        return "calibrated shallow VQC for IDS"
    if qpca_feature_signal:
        return "hybrid quantum-classical IDS"
    return "limitations of current VQC pipelines in IDS"


def choose_swap_role(
    threshold_frame: pd.DataFrame,
    swap_frame: pd.DataFrame,
) -> str:
    swap_threshold = threshold_frame[threshold_frame["pipeline"] == "swap_vqc"]
    best_threshold_gain = float(swap_threshold["f1_gain_threshold"].max()) if not swap_threshold.empty else 0.0
    swap_classical = swap_frame[swap_frame["pipeline"].str.startswith("swap_selection->")]
    swap_vqc = swap_frame[swap_frame["pipeline"] == "swap_vqc"]
    if not swap_classical.empty and not swap_vqc.empty:
        best_classical = float(swap_classical["f1"].max())
        best_vqc = float(swap_vqc["f1"].max())
        if best_classical >= best_vqc + 0.05:
            return "secundario"
    if best_threshold_gain >= 0.10:
        return "secundario"
    return "ablacao"


def main() -> None:
    qpca_dir = PATH_TEST_ROOT / "qpca_classical_models"
    threshold_dir = PATH_TEST_ROOT / "threshold_calibration"
    vqc_dir = PATH_TEST_ROOT / "vqc_optimizer_depth"
    swap_dir = PATH_TEST_ROOT / "swap_diagnostics"
    final_dir = PATH_TEST_ROOT / "final_direction"
    final_dir.mkdir(parents=True, exist_ok=True)

    classical_frame = pd.read_csv(qpca_dir / "summary.csv")
    threshold_frame = pd.read_csv(threshold_dir / "summary.csv")
    optimizer_frame = pd.read_csv(vqc_dir / "optimizer_comparison.csv")
    depth_frame = pd.read_csv(vqc_dir / "depth_comparison.csv")
    swap_frame = pd.read_csv(swap_dir / "summary.csv")

    vqc_summary = pd.concat(
        [
            optimizer_frame.assign(experiment="optimizer"),
            depth_frame.assign(experiment="depth"),
        ],
        ignore_index=True,
        sort=False,
    )
    vqc_summary.to_csv(vqc_dir / "summary.csv", index=False)

    full_run_rows: list[pd.DataFrame] = []
    for dataset_name in ["nsl_kdd", "cicids2017"]:
        full_dir = latest_full_run_dir(dataset_name)
        full_frame = pd.read_csv(full_dir / "summary.csv")
        full_frame["dataset"] = dataset_name
        full_frame["source"] = "full_runs"
        full_run_rows.append(full_frame)
    full_runs = pd.concat(full_run_rows, ignore_index=True)

    classical_summary = classical_frame.copy()
    classical_summary["source"] = "qpca_classical_models"

    consolidated_rows: list[dict[str, Any]] = []
    for _, row in classical_summary.iterrows():
        consolidated_rows.append(
            {
                "dataset": row["dataset"],
                "pipeline": row["pipeline"],
                "source": row["source"],
                "accuracy": row["accuracy"],
                "precision": row["precision"],
                "recall": row["recall"],
                "f1": row["f1"],
                "roc_auc": row["roc_auc"],
                "pr_auc": row["pr_auc"],
                "balanced_accuracy": row["balanced_accuracy"],
                "train_time_seconds": row["train_time_seconds"],
            }
        )

    for _, row in full_runs.iterrows():
        consolidated_rows.append(
            {
                "dataset": row["dataset"],
                "pipeline": row["pipeline"],
                "source": row["source"],
                "accuracy": row["accuracy"],
                "precision": row["precision"],
                "recall": row["recall"],
                "f1": row["f1"],
                "roc_auc": row["roc_auc"],
                "pr_auc": None,
                "balanced_accuracy": None,
                "train_time_seconds": row["train_time_seconds"],
            }
        )

    for _, row in optimizer_frame.iterrows():
        consolidated_rows.append(
            {
                "dataset": row["dataset"],
                "pipeline": row["run_label"],
                "source": "vqc_optimizer_depth",
                "accuracy": row["accuracy"],
                "precision": row["precision"],
                "recall": row["recall"],
                "f1": row["f1"],
                "roc_auc": row["roc_auc"],
                "pr_auc": row["pr_auc"],
                "balanced_accuracy": row["balanced_accuracy"],
                "train_time_seconds": row["train_time_seconds"],
            }
        )

    for _, row in depth_frame.iterrows():
        consolidated_rows.append(
            {
                "dataset": row["dataset"],
                "pipeline": f"{row['pipeline']}_depth_{int(row['depth'])}",
                "source": "vqc_optimizer_depth",
                "accuracy": row["accuracy"],
                "precision": row["precision"],
                "recall": row["recall"],
                "f1": row["f1"],
                "roc_auc": row["roc_auc"],
                "pr_auc": row["pr_auc"],
                "balanced_accuracy": row["balanced_accuracy"],
                "train_time_seconds": row["train_time_seconds"],
            }
        )

    for _, row in swap_frame.iterrows():
        consolidated_rows.append(
            {
                "dataset": row["dataset"],
                "pipeline": row["pipeline"],
                "source": "swap_diagnostics",
                "accuracy": row["accuracy"],
                "precision": row["precision"],
                "recall": row["recall"],
                "f1": row["f1"],
                "roc_auc": row["roc_auc"],
                "pr_auc": row["pr_auc"],
                "balanced_accuracy": row["balanced_accuracy"],
                "train_time_seconds": row["train_time_seconds"],
            }
        )

    for _, row in threshold_frame.iterrows():
        consolidated_rows.append(
            {
                "dataset": row["dataset"],
                "pipeline": f"{row['pipeline']}_threshold_tuned",
                "source": "threshold_calibration",
                "accuracy": None,
                "precision": row["tuned_precision"],
                "recall": row["tuned_recall"],
                "f1": row["tuned_f1"],
                "roc_auc": row["roc_auc"],
                "pr_auc": row["pr_auc"],
                "balanced_accuracy": row["tuned_balanced_accuracy"],
                "train_time_seconds": row["train_time_seconds"],
            }
        )
        consolidated_rows.append(
            {
                "dataset": row["dataset"],
                "pipeline": f"{row['pipeline']}_platt",
                "source": "threshold_calibration",
                "accuracy": None,
                "precision": None,
                "recall": None,
                "f1": row["platt_f1"],
                "roc_auc": row["roc_auc"],
                "pr_auc": row["pr_auc"],
                "balanced_accuracy": row["platt_balanced_accuracy"],
                "train_time_seconds": row["train_time_seconds"],
            }
        )
        consolidated_rows.append(
            {
                "dataset": row["dataset"],
                "pipeline": f"{row['pipeline']}_isotonic",
                "source": "threshold_calibration",
                "accuracy": None,
                "precision": None,
                "recall": None,
                "f1": row["isotonic_f1"],
                "roc_auc": row["roc_auc"],
                "pr_auc": row["pr_auc"],
                "balanced_accuracy": row["isotonic_balanced_accuracy"],
                "train_time_seconds": row["train_time_seconds"],
            }
        )

    consolidated = pd.DataFrame(consolidated_rows).sort_values(
        by=["dataset", "f1", "roc_auc"],
        ascending=[True, False, False],
    )
    consolidated.to_csv(final_dir / "consolidated_summary.csv", index=False)

    frame_choice = choose_paper_frame(classical_frame, threshold_frame, optimizer_frame, consolidated)
    swap_role = choose_swap_role(threshold_frame, swap_frame)

    best_per_dataset = consolidated.dropna(subset=["f1"]).sort_values(
        by=["dataset", "f1", "roc_auc"],
        ascending=[True, False, False],
    ).drop_duplicates(["dataset"])

    memo_lines = [
        "# Decision Memo",
        "",
        f"Frame recomendado: **{frame_choice}**",
        "",
        f"Papel recomendado do swap-test: **{swap_role}**",
        "",
        "## Evidências principais",
        "",
    ]

    for _, row in best_per_dataset.iterrows():
        memo_lines.append(
            f"- `{row['dataset']}`: melhor pipeline observado = `{row['pipeline']}` "
            f"(F1={row['f1']:.4f}, ROC-AUC={row['roc_auc']:.4f}, fonte={row['source']})."
        )

    best_vqc_per_dataset = consolidated[
        consolidated["pipeline"].str.contains("vqc", case=False, na=False)
    ].dropna(subset=["f1"]).sort_values(
        by=["dataset", "f1", "roc_auc"],
        ascending=[True, False, False],
    ).drop_duplicates(["dataset"])
    for _, row in best_vqc_per_dataset.iterrows():
        memo_lines.append(
            f"- `{row['dataset']}`: melhor variante com VQC = `{row['pipeline']}` "
            f"(F1={row['f1']:.4f}, ROC-AUC={row['roc_auc']:.4f}, fonte={row['source']})."
        )

    qpca_svm = classical_frame[
        (classical_frame["reducer"] == "qpca") & (classical_frame["model"] == "svm")
    ][["dataset", "f1", "roc_auc"]]
    pca_svm = classical_frame[
        (classical_frame["reducer"] == "pca") & (classical_frame["model"] == "svm")
    ][["dataset", "f1", "roc_auc"]]
    merged_svm = qpca_svm.merge(pca_svm, on="dataset", suffixes=("_qpca_svm", "_pca_svm"))
    for _, row in merged_svm.iterrows():
        memo_lines.append(
            f"- `{row['dataset']}`: `QPCA->SVM` vs `PCA->SVM` => "
            f"F1 {row['f1_qpca_svm']:.4f} vs {row['f1_pca_svm']:.4f}, "
            f"ROC-AUC {row['roc_auc_qpca_svm']:.4f} vs {row['roc_auc_pca_svm']:.4f}."
        )

    qpca_lr = classical_frame[
        (classical_frame["reducer"] == "qpca") & (classical_frame["model"] == "logistic_regression")
    ][["dataset", "f1", "roc_auc"]]
    pca_lr = classical_frame[
        (classical_frame["reducer"] == "pca") & (classical_frame["model"] == "logistic_regression")
    ][["dataset", "f1", "roc_auc"]]
    merged_lr = qpca_lr.merge(pca_lr, on="dataset", suffixes=("_qpca_lr", "_pca_lr"))
    for _, row in merged_lr.iterrows():
        memo_lines.append(
            f"- `{row['dataset']}`: `QPCA->LR` vs `PCA->LR` => "
            f"F1 {row['f1_qpca_lr']:.4f} vs {row['f1_pca_lr']:.4f}, "
            f"ROC-AUC {row['roc_auc_qpca_lr']:.4f} vs {row['roc_auc_pca_lr']:.4f}."
        )

    max_threshold_gain = float(threshold_frame["f1_gain_threshold"].max())
    memo_lines.append(
        f"- Melhor ganho por threshold/calibração observado no ticket: ΔF1={max_threshold_gain:.4f}."
    )

    baseline_optimizer = optimizer_frame[optimizer_frame["maxiter"] == 60][["dataset", "pipeline", "f1"]]
    best_optimizer = optimizer_frame.sort_values("f1", ascending=False).drop_duplicates(["dataset", "pipeline"])
    merged_optimizer = best_optimizer.merge(
        baseline_optimizer,
        on=["dataset", "pipeline"],
        suffixes=("_best", "_baseline"),
    )
    for _, row in merged_optimizer.iterrows():
        memo_lines.append(
            f"- `{row['dataset']}` / `{row['pipeline']}`: melhor tuning de otimizador levou F1 de "
            f"{row['f1_baseline']:.4f} para {row['f1_best']:.4f}."
        )

    memo_lines.extend(
        [
            "",
            "## Decisão",
            "",
            f"- Seguir com frame **{frame_choice}**.",
            "- Tratar o VQC como componente experimental importante, mas não como eixo obrigatório da melhor performance, salvo se o tuning tiver revertido isso de forma clara.",
            f"- Tratar o swap-test como **{swap_role}**.",
        ]
    )
    (final_dir / "decision_memo.md").write_text("\n".join(memo_lines), encoding="utf-8")

    print(pd.read_csv(final_dir / "consolidated_summary.csv").to_string(index=False))


if __name__ == "__main__":
    main()
