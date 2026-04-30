from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.final_submission_utils import (  # noqa: E402
    FINAL_REGIMES,
    FINAL_RESULTS_ROOT,
    SEEDS,
    WRITING_DIR,
)


def main() -> None:
    aggregated = pd.read_csv(FINAL_RESULTS_ROOT / "aggregated_results.csv")
    stats = pd.read_csv(FINAL_RESULTS_ROOT / "statistics" / "statistical_tests.csv")
    effects = pd.read_csv(FINAL_RESULTS_ROOT / "statistics" / "effect_sizes.csv")
    WRITING_DIR.mkdir(parents=True, exist_ok=True)

    best_overall = aggregated.sort_values(
        by=["dataset", "regime", "f1_mean", "roc_auc_mean"],
        ascending=[True, True, False, False],
    ).drop_duplicates(["dataset", "regime"])
    best_hybrid = aggregated[
        aggregated["group"] == "hybrid_quantum_classical"
    ].sort_values(
        by=["dataset", "regime", "f1_mean", "roc_auc_mean"],
        ascending=[True, True, False, False],
    ).drop_duplicates(["dataset", "regime"])
    best_vqc = aggregated[
        aggregated["pipeline"] == "qpca_vqc"
    ].sort_values(
        by=["dataset", "regime", "f1_mean", "roc_auc_mean"],
        ascending=[True, True, False, False],
    )

    vqc_rows = aggregated[aggregated["pipeline"] == "qpca_vqc"]
    non_vqc_rows = aggregated[aggregated["pipeline"] != "qpca_vqc"]
    vqc_cost = float(vqc_rows["train_time_seconds_mean"].mean()) if not vqc_rows.empty else 0.0
    classical_cost = float(non_vqc_rows["train_time_seconds_mean"].mean()) if not non_vqc_rows.empty else 0.0

    protocol_lines = [
        "# Experimental Protocol",
        "",
        "## Frozen Hypothesis",
        "",
        "Representacoes quanticas podem melhorar o espaco de features para IDS em certos regimes,",
        "mas a configuracao mais robusta cross-dataset e hibrida, combinando transformacao quantica",
        "com camada de decisao classica.",
        "",
        "## Datasets",
        "",
        "- `NSL-KDD`: split oficial train/test, com subamostragem estratificada por seed.",
        "- `CICIDS2017`: subconjunto controlado dos CSVs padronizados, limitado a 25.000 linhas por arquivo para manter custo de preprocessamento e simulacao reprodutiveis.",
        "",
        "## Preprocessing",
        "",
        "- imputacao e `MinMaxScaler` para colunas numericas;",
        "- imputacao e `OneHotEncoder` para colunas categoricas;",
        "- `SelectKBest(mutual_info_classif)` com `random_state` preso a seed do experimento;",
        "- `initial_feature_cap = 16` antes da reducao/classificacao final.",
        "",
        "## Regimes Experimentais",
        "",
    ]
    for regime in FINAL_REGIMES.values():
        protocol_lines.append(
            f"- `{regime.name}`: {regime.description} "
            f"Validation split fixo de {regime.calibration_fraction:.0%} a partir do conjunto de treino amostrado."
        )
    protocol_lines.extend(
        [
            "",
            "## Pipelines",
            "",
            "- baselines classicos: `PCA -> SVM`, `PCA -> Logistic Regression`, `PCA -> Random Forest`;",
            "- frame vencedor hibrido: `QPCA -> SVM`, `QPCA -> Logistic Regression`, `QPCA -> Random Forest`;",
            "- braco quantico comparativo: `QPCA -> VQC`;",
            "- ablacoes auxiliares: `swap_selection -> Logistic Regression`, `swap_selection -> SVM`.",
            "",
            "## Quantum Configuration",
            "",
            "- encoding: angle encoding via `RY(pi * x_i)`;",
            "- `QPCA`: kernel PCA quantico aproximado;",
            "- `swap-selection`: filtro de relevancia e redundancia via fidelidade/swap similarity;",
            "- `VQC`: ansatz `RealAmplitudes`, `COBYLA`, `maxiter=120`, `8` qubits;",
            "- profundidade do VQC congelada por dataset: `reps=3` em `NSL-KDD` e `reps=2` em `CICIDS2017`.",
            "",
            "## Seeds",
            "",
            f"- seeds congeladas: {list(SEEDS)}.",
            "",
            "## Threshold Policy",
            "",
            "- tuning de threshold somente no validation split;",
            "- grid fixo de `0.05` a `0.95` com passo `0.01`;",
            "- o conjunto de teste permanece intocado ate a avaliacao final.",
            "",
            "## Metrics",
            "",
            "- accuracy, precision, recall, f1, roc_auc, pr_auc, balanced_accuracy;",
            "- tempo de treino, tempo de inferencia e complexidade via numero de parametros.",
        ]
    )
    (WRITING_DIR / "experiment_protocol.md").write_text("\n".join(protocol_lines), encoding="utf-8")

    nisq_lines = [
        "# NISQ Feasibility Note",
        "",
        "O preset `512/512 + 8 features quanticas` nao foi escolhido de forma arbitraria.",
        "Ele foi congelado como regime NISQ-feasible para manter o numero de qubits e o custo",
        "de treino variacional em uma faixa controlada e reproduzivel.",
        "",
        "A escolha de `8` features quanticas implica `8` qubits efetivos no encoding angular.",
        "Mesmo nesse regime, o custo do treino variacional cresce rapidamente com:",
        "",
        "- numero de qubits codificados;",
        "- profundidade do ansatz;",
        "- numero de iteracoes do otimizador;",
        "- numero de amostras avaliadas a cada chamada da funcao objetivo.",
        "",
        "Por isso, o preset reduzido serve como analise controlada do comportamento do pipeline.",
        "A rodada `scaled_preset` atua como reforco de robustez, nao como abandono do enquadramento NISQ.",
        "",
        "No benchmark final, o custo medio de treino do braco `QPCA -> VQC` foi de "
        f"`{vqc_cost:.2f}s`, contra `{classical_cost:.4f}s` para o conjunto nao-VQC agregado. "
        "Esse gap empirico reforca a necessidade de um protocolo reduzido para simulacao e depuracao.",
        "",
        "A leitura correta e pragmatica: o preset reduzido maximiza controle experimental,",
        "comparabilidade entre seeds e coerencia com restricoes NISQ, enquanto o preset ampliado",
        "confirma que a narrativa principal nao depende de um unico tamanho de amostra.",
    ]
    (WRITING_DIR / "nisq_feasibility_note.md").write_text("\n".join(nisq_lines), encoding="utf-8")

    limitation_lines = [
        "# Quantum Cost And NISQ Limitations",
        "",
        "## Quantum Cost",
        "",
        "- numero de qubits efetivo: `8` por amostra apos a reducao de features;",
        "- treino do `VQC` depende de avaliacoes repetidas da funcao objetivo em simulacao statevector;",
        "- cada aumento de profundidade ou de iteracoes amplia o custo total de forma material;",
        "- o custo do bloco quantico permanece varias ordens de grandeza acima dos classificadores classicos usados no paper.",
        "",
        "## NISQ Limitations",
        "",
        "- profundidade limitada para evitar circuitos excessivamente caros e instaveis;",
        "- sensibilidade do treino variacional a inicializacao e otimizacao;",
        "- risco de barren plateaus em arquiteturas mais profundas;",
        "- escalabilidade restrita com o aumento do numero de qubits/features;",
        "- overhead relevante de encoding e da simulacao classica do circuito quantico.",
        "",
        "## Correct Interpretation",
        "",
        "Este trabalho nao reivindica vantagem quantica geral nem superioridade ampla do VQC.",
        "A evidência experimental indica um papel promissor e controlado das representacoes quanticas,",
        "enquanto a camada de decisao classica fornece a robustez cross-dataset mais defensavel.",
        "",
        "Essa e exatamente a razao para o frame final ser `hybrid quantum-classical IDS`.",
    ]
    (WRITING_DIR / "quantum_cost_and_nisq_limitations.md").write_text(
        "\n".join(limitation_lines),
        encoding="utf-8",
    )

    guardrail_lines = [
        "# Framing Guardrails",
        "",
        "## Preferred Language",
        "",
        "- hybrid quantum-classical IDS",
        "- quantum feature representations",
        "- robust classical decision layer",
        "- NISQ-feasible experimental setting",
        "- controlled exploratory evidence",
        "",
        "## Avoid",
        "",
        "- quantum advantage",
        "- superiority of VQC",
        "- general dominance over classical IDS",
        "- scalable production-ready quantum IDS",
        "",
        "## Editorial Checklist",
        "",
        "- o abstract deve mencionar explicitamente o carater hibrido do melhor frame;",
        "- a introducao deve separar representacao quantica de classificacao quantica;",
        "- a conclusao deve enfatizar limitacoes NISQ e ausencia de overclaim;",
        "- o VQC entra como braco comparativo, nao como claim central de superioridade.",
    ]
    (WRITING_DIR / "framing_guardrails.md").write_text("\n".join(guardrail_lines), encoding="utf-8")

    memo_lines = [
        "# Submission Memo",
        "",
        "## Final Direction",
        "",
        "O frame principal permanece `hybrid quantum-classical IDS`.",
        "A representacao quantica e tratada como componente promissor e util,",
        "mas a robustez cross-dataset vem da combinacao com classificadores classicos.",
        "",
        "## Best Pipelines By Dataset And Regime",
        "",
    ]
    for _, row in best_overall.iterrows():
        memo_lines.append(
            f"- {row['dataset']} / {row['regime']}: `{row['display_name']}` "
            f"(F1={row['f1_mean']:.4f} ± {row['f1_std']:.4f}, ROC-AUC={row['roc_auc_mean']:.4f} ± {row['roc_auc_std']:.4f})."
        )
    memo_lines.extend(
        [
            "",
            "## Best Hybrid Pipelines",
            "",
        ]
    )
    for _, row in best_hybrid.iterrows():
        memo_lines.append(
            f"- {row['dataset']} / {row['regime']}: `{row['display_name']}` "
            f"(F1={row['f1_mean']:.4f}, ROC-AUC={row['roc_auc_mean']:.4f})."
        )
    memo_lines.extend(
        [
            "",
            "## Comparative Quantum Arm",
            "",
        ]
    )
    for _, row in best_vqc.iterrows():
        memo_lines.append(
            f"- {row['dataset']} / {row['regime']}: `QPCA -> VQC` "
            f"(F1={row['f1_mean']:.4f} ± {row['f1_std']:.4f}, ROC-AUC={row['roc_auc_mean']:.4f} ± {row['roc_auc_std']:.4f})."
        )
    memo_lines.extend(
        [
            "",
            "## Main Body Recommendations",
            "",
            "- corpo principal: comparacoes `PCA` vs `QPCA` com `SVM`, `LR` e `RF` nos dois regimes;",
            "- corpo principal: incluir `QPCA -> VQC` como braco quantico comparativo e metodologicamente controlado;",
            "- apendice: `swap-selection` completo, boxplots por seed e detalhes per-seed;",
            "- apendice: estatistica completa e tabelas de custo.",
            "",
            "## Statistical Note",
            "",
        ]
    )
    top_stats = stats.sort_values(by=["p_value_holm", "p_value"]).head(8)
    merged_top = top_stats.merge(
        effects,
        on=["dataset", "regime", "metric", "left_pipeline", "right_pipeline"],
        how="left",
    )
    for _, row in merged_top.iterrows():
        memo_lines.append(
            f"- {row['dataset']} / {row['regime']} / {row['metric']}: "
            f"{row['left_pipeline']} vs {row['right_pipeline']} -> "
            f"p_holm={row['p_value_holm']:.4f}, d={row['cohens_d_paired']:.4f}, "
            f"mean_diff={row['mean_difference']:.4f}."
        )
    memo_lines.extend(
        [
            "",
            "## Reviewer-Safe Claim",
            "",
            "A contribuicao central e demonstrar que representacoes quanticas podem ser integradas",
            "de forma util em IDS sob restricoes NISQ, com o melhor comportamento global aparecendo",
            "na configuracao hibrida e nao em um claim amplo de superioridade quantica.",
        ]
    )
    (FINAL_RESULTS_ROOT / "submission_memo.md").write_text("\n".join(memo_lines), encoding="utf-8")
    print("\n".join(memo_lines))


if __name__ == "__main__":
    main()
