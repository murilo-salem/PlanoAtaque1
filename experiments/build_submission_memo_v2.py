from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.final_submission_v2_utils import (  # noqa: E402
    ADDITIONAL_SEEDS,
    CENTRAL_COMPARISONS,
    V2_RESULTS_ROOT,
    WRITING_V2_DIR,
)


def row_for(aggregated: pd.DataFrame, dataset: str, regime: str, pipeline: str) -> pd.Series:
    row = aggregated[
        (aggregated["dataset"] == dataset)
        & (aggregated["regime"] == regime)
        & (aggregated["pipeline"] == pipeline)
    ]
    return row.iloc[0]


def comparison_row_for(
    frame: pd.DataFrame,
    dataset: str,
    regime: str,
    metric: str,
    left_pipeline: str,
    right_pipeline: str,
) -> pd.Series:
    row = frame[
        (frame["dataset"] == dataset)
        & (frame["regime"] == regime)
        & (frame["metric"] == metric)
        & (frame["left_pipeline"] == left_pipeline)
        & (frame["right_pipeline"] == right_pipeline)
    ]
    return row.iloc[0]


def main() -> None:
    aggregated = pd.read_csv(V2_RESULTS_ROOT / "aggregated_results.csv")
    stats = pd.read_csv(V2_RESULTS_ROOT / "statistics" / "statistical_tests.csv")
    effects = pd.read_csv(V2_RESULTS_ROOT / "statistics" / "effect_sizes.csv")
    cost = pd.read_csv(V2_RESULTS_ROOT / "final_tables" / "cost_table.csv")
    WRITING_V2_DIR.mkdir(parents=True, exist_ok=True)

    cic_scaled_qpca_rf = row_for(aggregated, "cicids2017", "scaled_preset", "qpca_random_forest")
    cic_scaled_pca_rf = row_for(aggregated, "cicids2017", "scaled_preset", "pca_random_forest")
    cic_scaled_qpca_lr = row_for(aggregated, "cicids2017", "scaled_preset", "qpca_logistic_regression")
    cic_scaled_pca_lr = row_for(aggregated, "cicids2017", "scaled_preset", "pca_logistic_regression")
    nsl_nisq_qpca_svm = row_for(aggregated, "nsl_kdd", "nisq_preset", "qpca_svm")
    nsl_nisq_pca_svm = row_for(aggregated, "nsl_kdd", "nisq_preset", "pca_svm")
    nsl_nisq_qpca_vqc = row_for(aggregated, "nsl_kdd", "nisq_preset", "qpca_vqc")
    nsl_scaled_qpca_svm = row_for(aggregated, "nsl_kdd", "scaled_preset", "qpca_svm")
    nsl_scaled_pca_svm = row_for(aggregated, "nsl_kdd", "scaled_preset", "pca_svm")
    nsl_scaled_qpca_vqc = row_for(aggregated, "nsl_kdd", "scaled_preset", "qpca_vqc")
    cic_scaled_lr_roc_stats = comparison_row_for(
        stats,
        "cicids2017",
        "scaled_preset",
        "roc_auc",
        "qpca_logistic_regression",
        "pca_logistic_regression",
    )
    nsl_scaled_svm_roc_stats = comparison_row_for(
        stats,
        "nsl_kdd",
        "scaled_preset",
        "roc_auc",
        "qpca_svm",
        "pca_svm",
    )

    vqc_rows = cost[cost["group"] == "quantum_comparative_arm"]
    non_vqc_rows = cost[cost["group"] != "quantum_comparative_arm"]
    vqc_cost = float(vqc_rows["train_time_seconds_mean"].mean())
    non_vqc_cost = float(non_vqc_rows["train_time_seconds_mean"].mean())

    protocol_lines = [
        "# Experimental Protocol V2",
        "",
        "## Scope",
        "",
        "Esta versao v2 preserva o benchmark final original e adiciona somente extensoes de baixo custo",
        "nas comparacoes centrais do paper.",
        "",
        "## Additional Seeds",
        "",
        "- seeds originais: `[7, 21, 42, 84, 168]`;",
        f"- seeds extras v2 apenas para comparacoes centrais: `{list(ADDITIONAL_SEEDS)}`.",
        "",
        "## Extended Comparisons",
        "",
    ]
    for dataset, regime, left_pipeline, right_pipeline in CENTRAL_COMPARISONS:
        protocol_lines.append(
            f"- `{dataset} / {regime}`: `{left_pipeline}` vs `{right_pipeline}`."
        )
    protocol_lines.extend(
        [
            "",
            "## Bootstrap Confidence Intervals",
            "",
            "- CI95 para `F1_mean` e `ROC-AUC_mean` por pipeline;",
            "- CI95 para `mean difference` nas comparacoes pareadas centrais;",
            "- `Wilcoxon signed-rank` preservado como teste principal.",
            "",
            "## Reporting Policy",
            "",
            "- corpo principal: apenas rodada final multi-seed, comparacoes `PCA` vs `QPCA`, `QPCA -> VQC`, tabela de custo e estatistica resumida;",
            "- apendice: smoke tests, full runs iniciais, path tests completos, swap detalhado e tabelas per-seed completas.",
        ]
    )
    (WRITING_V2_DIR / "experiment_protocol.md").write_text("\n".join(protocol_lines), encoding="utf-8")

    nisq_lines = [
        "# NISQ Feasibility Note V2",
        "",
        "A extensao v2 nao muda o enquadramento NISQ do estudo.",
        "Ela apenas fortalece as comparacoes centrais com mais seeds e bootstrap CI.",
        "",
        "O preset `512/512 + 8 features quanticas` continua sendo o regime controlado",
        "usado para manter custo de simulacao, numero de qubits e treino variacional",
        "em uma faixa reprodutivel e honesta para estudos NISQ.",
        "",
        f"No conjunto agregado v2, o custo medio do braco `QPCA -> VQC` foi `{vqc_cost:.2f}s`,",
        f"enquanto o restante dos pipelines ficou em `{non_vqc_cost:.4f}s` em media.",
        "Esse gap continua justificando o uso de um preset reduzido como parte central da metodologia.",
    ]
    (WRITING_V2_DIR / "nisq_feasibility_note.md").write_text("\n".join(nisq_lines), encoding="utf-8")

    limitation_lines = [
        "# Quantum Cost And NISQ Limitations V2",
        "",
        "- `QPCA -> VQC` continua sendo o bloco mais caro e mais variavel do benchmark;",
        "- o melhor comportamento cross-dataset nao aparece como vantagem quantica geral, e sim como compromisso pratico entre representacao quantica e decisao classica;",
        "- o aumento de seeds fortalece a leitura de robustez, mas nao altera o fato de que a escalabilidade do bloco variacional segue restrita.",
        "",
        "Interpretacao correta:",
        "o trabalho mostra sinal util de representacao quantica em IDS sob restricoes NISQ,",
        "nao uma superioridade geral do pipeline quantico puro.",
    ]
    (WRITING_V2_DIR / "quantum_cost_and_nisq_limitations.md").write_text(
        "\n".join(limitation_lines),
        encoding="utf-8",
    )

    guardrail_lines = [
        "# Framing Guardrails V2",
        "",
        "## Claim Discipline",
        "",
        "- para `CICIDS2017 / scaled_preset`, descrever `QPCA -> Random Forest` como competitivo com o baseline classico mais forte, sem alegar superioridade estatistica;",
        "- para `NSL-KDD / scaled_preset`, explicitar que `QPCA -> VQC` obteve a maior media bruta de F1, mas `QPCA -> SVM` permaneceu a escolha mais estavel e custo-eficiente;",
        "- usar `QPCA -> Logistic Regression` como evidencia de melhoria de representacao, nao como pipeline final de melhor desempenho;",
        "- evitar qualquer frase que soe como `QPCA superou PCA` sem qualificador estatistico e contextual.",
    ]
    (WRITING_V2_DIR / "framing_guardrails.md").write_text("\n".join(guardrail_lines), encoding="utf-8")

    memo_lines = [
        "# Submission Memo V2",
        "",
        "## Final Direction",
        "",
        "O frame principal permanece `hybrid quantum-classical IDS`.",
        "A versao v2 fortalece esse frame com seeds adicionais apenas nas comparacoes centrais,",
        "bootstrap CI e uma leitura mais disciplinada dos claims.",
        "",
        "## Main Reading",
        "",
        f"- `CICIDS2017 / scaled_preset`: `QPCA -> Random Forest` ficou com F1 medio {cic_scaled_qpca_rf['f1_mean']:.4f} "
        f"contra {cic_scaled_pca_rf['f1_mean']:.4f} do `PCA -> Random Forest`, enquanto o ROC-AUC medio foi "
        f"{cic_scaled_qpca_rf['roc_auc_mean']:.4f} contra {cic_scaled_pca_rf['roc_auc_mean']:.4f}. "
        "A leitura correta e de competitividade com desempenho global comparavel, sem alegar superioridade do `QPCA` nesse par.",
        f"- `NSL-KDD / nisq_preset`: `QPCA -> SVM` ficou em F1 medio {nsl_nisq_qpca_svm['f1_mean']:.4f} "
        f"contra {nsl_nisq_pca_svm['f1_mean']:.4f} de `PCA -> SVM`, mas com ROC-AUC medio {nsl_nisq_qpca_svm['roc_auc_mean']:.4f} "
        f"contra {nsl_nisq_pca_svm['roc_auc_mean']:.4f}. Nesse regime, o sinal de representacao aparece mais como melhoria de ranking do que de F1 final.",
        f"- `NSL-KDD / scaled_preset`: `QPCA -> VQC` obteve a maior media bruta de F1 ({nsl_scaled_qpca_vqc['f1_mean']:.4f}), "
        f"mas `QPCA -> SVM` manteve F1 {nsl_scaled_qpca_svm['f1_mean']:.4f} contra {nsl_scaled_pca_svm['f1_mean']:.4f} de `PCA -> SVM`, "
        "com custo e variancia mais defensaveis para o corpo principal.",
        f"- `CICIDS2017 / scaled_preset / LR`: `QPCA -> Logistic Regression` elevou o ROC-AUC medio para "
        f"{cic_scaled_qpca_lr['roc_auc_mean']:.4f}, acima de {cic_scaled_pca_lr['roc_auc_mean']:.4f} com `PCA -> Logistic Regression`. "
        "Esse braco conta bem a historia de representacao: um classificador linear simples passa a ver melhor a estrutura quando recebe features quanticamente transformadas.",
        "",
        "## Results / 5.2 Does QPCA Improve Representation?",
        "",
        "Figura obrigatoria desta subsecao:",
        "",
        "![Two-panel ROC-AUC grid for the strongest PCA vs QPCA representation results](final_plots/qpca_representation_roc_auc_grid.png)",
        "",
        f"- `CICIDS2017 / scaled_preset / LR`: ROC-AUC medio de {cic_scaled_pca_lr['roc_auc_mean']:.4f} para {cic_scaled_qpca_lr['roc_auc_mean']:.4f} "
        f"com `PCA -> Logistic Regression` vs `QPCA -> Logistic Regression`, `p_holm={cic_scaled_lr_roc_stats['p_value_holm']:.4f}`.",
        f"- `NSL-KDD / scaled_preset / SVM`: ROC-AUC medio de {nsl_scaled_pca_svm['roc_auc_mean']:.4f} para {nsl_scaled_qpca_svm['roc_auc_mean']:.4f} "
        f"com `PCA -> SVM` vs `QPCA -> SVM`, `p_holm={nsl_scaled_svm_roc_stats['p_value_holm']:.4f}`.",
        "- Cada painel mostra scores por seed, media e IC95 bootstrap em `ROC-AUC`, preservando a leitura pareada dos dois casos-chave em vez de diluir a evidencia em um grafico global.",
        "",
        "## Statistical Note",
        "",
    ]

    merged_stats = stats.merge(
        effects,
        on=["dataset", "regime", "metric", "left_pipeline", "right_pipeline"],
        how="left",
    ).sort_values(by=["dataset", "regime", "metric"])
    for _, row in merged_stats.iterrows():
        memo_lines.append(
            f"- {row['dataset']} / {row['regime']} / {row['metric']}: "
            f"{row['left_pipeline']} vs {row['right_pipeline']} -> "
            f"n={row['n_pairs']}, p={row['p_value']:.4f}, p_holm={row['p_value_holm']:.4f}, "
            f"mean_diff={row['mean_difference']:.4f}, CI95=[{row['mean_difference_ci95_low']:.4f}, {row['mean_difference_ci95_high']:.4f}], "
            f"d={row['cohens_d_paired']:.4f}."
        )

    memo_lines.extend(
        [
            "",
            "## Results / 5.4 Cost-Performance Trade-off",
            "",
            "Figura obrigatoria desta subsecao:",
            "",
            "![Single scatter plot for the cost-performance trade-off across core pipelines](final_plots/cost_performance_tradeoff.png)",
            "",
            "- O eixo x usa tempo medio de treino em escala log, o eixo y usa `F1_mean` e as barras verticais mostram `+/- 1 std` entre seeds para refletir estabilidade pratica.",
            f"- `NSL-KDD / scaled_preset`: `QPCA -> VQC` chega a `F1={nsl_scaled_qpca_vqc['f1_mean']:.4f}`, mas com custo medio de `{nsl_scaled_qpca_vqc['train_time_seconds_mean']:.2f}s` e desvio `{nsl_scaled_qpca_vqc['f1_std']:.4f}`, contra `F1={nsl_scaled_qpca_svm['f1_mean']:.4f}`, `{nsl_scaled_qpca_svm['train_time_seconds_mean']:.4f}s` e desvio `{nsl_scaled_qpca_svm['f1_std']:.4f}` para `QPCA -> SVM`.",
            f"- `NSL-KDD / nisq_preset` repete a mesma geometria: `QPCA -> VQC` permanece muito mais a direita (`{nsl_nisq_qpca_vqc['train_time_seconds_mean']:.2f}s`) do que `QPCA -> SVM` (`{nsl_nisq_qpca_svm['train_time_seconds_mean']:.4f}s`).",
            f"- `CICIDS2017 / scaled_preset`: `QPCA -> Random Forest` fica na faixa mais defensavel do grafico, com `F1={cic_scaled_qpca_rf['f1_mean']:.4f}` em `{cic_scaled_qpca_rf['train_time_seconds_mean']:.4f}s`, muito proximo do melhor baseline classico sem migrar para o regime de custo do `VQC`.",
            "- A leitura global favorece os hibridos como o compromisso mais defensavel entre desempenho, estabilidade pratica e custo; o braco `QPCA -> VQC` pode ser competitivo em `F1` bruto, mas aparece deslocado para a extrema direita do scatter.",
            "",
            "## Recommended Body/Main Appendix Split",
            "",
            "- corpo principal: apenas rodada final multi-seed, comparacoes `PCA` vs `QPCA` com `SVM/LR/RF`, `QPCA -> VQC`, tabela de custo, tabela estatistica resumida, grade de `5.2` e scatter unico de `5.4`;",
            "- apendice: smoke tests, full runs iniciais, path tests completos, swap detalhado e tabelas per-seed completas.",
            "",
            "## Reviewer-Safe Claim",
            "",
            "No regime escalado de `CICIDS2017`, `QPCA -> Random Forest` foi competitivo com o baseline classico mais forte,",
            "sem uma diferenca estatisticamente sustentada que justifique claim de superioridade.",
            "",
            "Although `QPCA -> VQC` achieved the highest raw mean F1 in one `NSL-KDD` regime,",
            "the hybrid `QPCA -> SVM` configuration remained the more stable and cost-efficient choice.",
        ]
    )
    (V2_RESULTS_ROOT / "submission_memo.md").write_text("\n".join(memo_lines), encoding="utf-8")
    print("\n".join(memo_lines))


if __name__ == "__main__":
    main()
