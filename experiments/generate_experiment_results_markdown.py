from __future__ import annotations

import sys
from pathlib import Path
from typing import Iterable

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def format_value(value: object) -> str:
    if pd.isna(value):
        return ""
    if isinstance(value, float):
        return f"{value:.4f}"
    return str(value)


def dataframe_to_markdown(frame: pd.DataFrame) -> str:
    columns = [str(column) for column in frame.columns]
    header = "| " + " | ".join(columns) + " |"
    divider = "| " + " | ".join(["---"] * len(columns)) + " |"
    rows = [header, divider]
    for record in frame.itertuples(index=False, name=None):
        rows.append("| " + " | ".join(format_value(value) for value in record) + " |")
    return "\n".join(rows)


def section_for_csv(
    title: str,
    description_lines: Iterable[str],
    csv_path: Path,
) -> list[str]:
    frame = pd.read_csv(csv_path)
    lines = [f"## {title}", ""]
    lines.extend(description_lines)
    lines.extend(["", f"Fonte: `{csv_path.relative_to(ROOT)}`", ""])
    lines.append(dataframe_to_markdown(frame))
    lines.append("")
    return lines


def section_for_markdown(
    title: str,
    description_lines: Iterable[str],
    markdown_path: Path,
) -> list[str]:
    lines = [f"## {title}", ""]
    lines.extend(description_lines)
    lines.extend(["", f"Fonte: `{markdown_path.relative_to(ROOT)}`", ""])
    lines.append(markdown_path.read_text(encoding="utf-8").strip())
    lines.append("")
    return lines


def bullet_section(title: str, description_lines: Iterable[str], bullet_lines: Iterable[str]) -> list[str]:
    lines = [f"## {title}", ""]
    lines.extend(description_lines)
    lines.append("")
    lines.extend(f"- {line}" for line in bullet_lines)
    lines.append("")
    return lines


def main() -> None:
    lines: list[str] = [
        "# Resultados dos Experimentos",
        "",
        "Este documento consolida todas as rodadas experimentais produzidas no projeto,",
        "desde as execucoes exploratorias iniciais ate a rodada final multi-seed para submissao e seu endurecimento experimental v2.",
        "As tabelas abaixo espelham os CSVs gerados pelo pipeline e devem ser lidas como registro completo dos resultados.",
        "",
        "## Estrutura Geral",
        "",
        "- Execucoes exploratorias iniciais do pipeline completo.",
        "- Full runs end-to-end usados como benchmark inicial consolidado.",
        "- Path tests usados para decidir o frame do paper.",
        "- Rodada final de submissao com seeds, media ± desvio, estatistica e custo.",
        "- Rodada final v2 com seeds extras nas comparacoes centrais, bootstrap CI e consolidacao editorial para submissao.",
        "",
    ]

    exploratory_summaries = sorted(
        path
        for path in (ROOT / "results").glob("*_*/summary.csv")
        if "full_runs" not in str(path)
        and "path_tests" not in str(path)
        and "final_submission_runs" not in str(path)
    )
    lines.extend(["# 1. Execucoes Exploratórias Iniciais", ""])
    for summary_path in exploratory_summaries:
        run_name = summary_path.parent.name
        lines.extend(
            section_for_csv(
                title=run_name,
                description_lines=[
                    "Descricao:",
                    "Rodada exploratoria ou smoke test do pipeline completo, usada para validar a execucao ponta a ponta e o comportamento inicial dos blocos quanticos e classicos.",
                ],
                csv_path=summary_path,
            )
        )

    lines.extend(["# 2. Full Runs End-to-End", ""])
    for summary_path in sorted((ROOT / "results" / "full_runs").glob("*_*/summary.csv")):
        run_name = summary_path.parent.name
        lines.extend(
            section_for_csv(
                title=run_name,
                description_lines=[
                    "Descricao:",
                    "Execucao end-to-end consolidada do pipeline base, usada como linha de partida antes dos path tests estrategicos.",
                ],
                csv_path=summary_path,
            )
        )

    lines.extend(["# 3. Path Tests para Escolha do Frame", ""])
    path_test_entries = [
        (
            "QPCA + Modelos Classicos",
            [
                "Descricao:",
                "Isolamento do valor da representacao quantica, comparando `PCA` e `QPCA` com classificadores classicos.",
            ],
            ROOT / "results" / "path_tests" / "qpca_classical_models" / "summary.csv",
        ),
        (
            "Threshold e Calibracao",
            [
                "Descricao:",
                "Diagnostico de calibracao e threshold para os modelos quanticos, com tuning em validation/test exploratorio para entender separabilidade e decisao.",
            ],
            ROOT / "results" / "path_tests" / "threshold_calibration" / "summary.csv",
        ),
        (
            "VQC Optimizer Comparison",
            [
                "Descricao:",
                "Comparacao de otimizadores e numero de iteracoes para verificar se o VQC estava subtreinado.",
            ],
            ROOT / "results" / "path_tests" / "vqc_optimizer_depth" / "optimizer_comparison.csv",
        ),
        (
            "VQC Depth Comparison",
            [
                "Descricao:",
                "Variacao da profundidade do ansatz para medir expressividade vs estabilidade.",
            ],
            ROOT / "results" / "path_tests" / "vqc_optimizer_depth" / "depth_comparison.csv",
        ),
        (
            "Swap Diagnostics",
            [
                "Descricao:",
                "Reposicionamento do swap-test como modulo auxiliar ou ablação, comparando selecao swap com modelos classicos e VQC.",
            ],
            ROOT / "results" / "path_tests" / "swap_diagnostics" / "summary.csv",
        ),
        (
            "Consolidado de Direcao",
            [
                "Descricao:",
                "Consolidado dos path tests para decisao de frame do paper.",
            ],
            ROOT / "results" / "path_tests" / "final_direction" / "consolidated_summary.csv",
        ),
    ]
    for title, description, csv_path in path_test_entries:
        lines.extend(section_for_csv(title, description, csv_path))
    decision_memo_path = ROOT / "results" / "path_tests" / "final_direction" / "decision_memo.md"
    lines.extend(
        [
            "## Memo de Decisao dos Path Tests",
            "",
            f"Fonte: `{decision_memo_path.relative_to(ROOT)}`",
            "",
            decision_memo_path.read_text(encoding="utf-8"),
            "",
        ]
    )

    lines.extend(["# 4. Rodada Final para Submissao", ""])
    final_entries = [
        (
            "Resultados por Seed",
            [
                "Descricao:",
                "Tabela completa de todas as execucoes da rodada final, cobrindo `2 regimes x 2 datasets x 5 seeds x 9 pipelines`.",
            ],
            ROOT / "results" / "final_submission_runs" / "per_seed_results.csv",
        ),
        (
            "Resultados Agregados Mean ± Std",
            [
                "Descricao:",
                "Agregacao final por `dataset`, `regime` e `pipeline`, com media, desvio e contagem de seeds.",
            ],
            ROOT / "results" / "final_submission_runs" / "aggregated_results.csv",
        ),
        (
            "Testes Estatisticos",
            [
                "Descricao:",
                "Comparacoes pareadas via `Wilcoxon signed-rank`, com correcao de Holm para as comparacoes prioritarias.",
            ],
            ROOT / "results" / "final_submission_runs" / "statistics" / "statistical_tests.csv",
        ),
        (
            "Tamanhos de Efeito",
            [
                "Descricao:",
                "Tamanhos de efeito pareados e diferencas medias das comparacoes prioritarias.",
            ],
            ROOT / "results" / "final_submission_runs" / "statistics" / "effect_sizes.csv",
        ),
        (
            "Tabela de Custo",
            [
                "Descricao:",
                "Custo medio de treino, inferencia e complexidade por pipeline na rodada final.",
            ],
            ROOT / "results" / "final_submission_runs" / "final_tables" / "cost_table.csv",
        ),
    ]
    for title, description, csv_path in final_entries:
        lines.extend(section_for_csv(title, description, csv_path))

    submission_memo_path = ROOT / "results" / "final_submission_runs" / "submission_memo.md"
    lines.extend(
        [
            "## Memo Final de Submissao",
            "",
            f"Fonte: `{submission_memo_path.relative_to(ROOT)}`",
            "",
            submission_memo_path.read_text(encoding="utf-8"),
            "",
        ]
    )

    v2_root = ROOT / "results" / "final_submission_runs_v2"
    v2_plot_files = [
        path.relative_to(ROOT).as_posix()
        for path in sorted((v2_root / "final_plots").glob("*.png"))
    ]
    lines.extend(
        [
            "# 5. Rodada Final para Submissao v2",
            "",
            "Descricao geral:",
            "A versao v2 preserva a rodada final original e adiciona apenas extensoes de baixo custo nas comparacoes centrais do paper.",
            "Os pares centrais receberam 5 seeds adicionais, elevando `n=5` para `n=10` somente onde a narrativa dependia de confirmacao estatistica mais robusta.",
            "A v2 tambem adiciona `bootstrap CI95` para `F1`, `ROC-AUC` e `mean difference`, alem de uma figura de custo x desempenho para o corpo principal do artigo.",
            "",
            "Comparacoes centrais estendidas na v2:",
            "- `cicids2017 / scaled_preset / qpca_random_forest vs pca_random_forest`",
            "- `cicids2017 / scaled_preset / qpca_logistic_regression vs pca_logistic_regression`",
            "- `nsl_kdd / nisq_preset / qpca_svm vs pca_svm`",
            "- `nsl_kdd / scaled_preset / qpca_svm vs pca_svm`",
            "",
            f"Manifesto da extensao: `results/final_submission_runs_v2/v2_extension_manifest.json`",
            "",
        ]
    )
    lines.extend(
        bullet_section(
            "Artefatos Graficos da v2",
            [
                "Descricao:",
                "Conjunto de figuras geradas para a submissao v2, incluindo curvas ROC/PR por regime, boxplots por seed, estabilidade e custo x desempenho.",
            ],
            v2_plot_files,
        )
    )

    final_v2_entries = [
        (
            "V2 - Resultados por Seed",
            [
                "Descricao:",
                "Tabela completa da rodada final v2, incluindo todos os `220` experimentos consolidados apos a extensao seletiva de seeds.",
                "Cada linha corresponde a uma execucao com `dataset`, `regime`, `seed`, `pipeline`, metrica e custo associados.",
            ],
            v2_root / "per_seed_results.csv",
        ),
        (
            "V2 - Resultados Agregados Consolidados",
            [
                "Descricao:",
                "Agregacao final por `dataset`, `regime` e `pipeline`, contendo media, desvio, contagem de seeds e os `CI95` por bootstrap para `F1` e `ROC-AUC`.",
            ],
            v2_root / "aggregated_results.csv",
        ),
        (
            "V2 - Resumo Mean ± Std do Regime NISQ",
            [
                "Descricao:",
                "Resumo restrito ao `nisq_preset`, preservando o enquadramento controlado `512/512 + 8 features quanticas`.",
            ],
            v2_root / "nisq_preset" / "aggregated" / "summary_mean_std.csv",
        ),
        (
            "V2 - Resumo Mean ± Std do Regime Escalado",
            [
                "Descricao:",
                "Resumo restrito ao `scaled_preset`, usado para verificar robustez do frame hibrido em escala superior ao preset NISQ.",
            ],
            v2_root / "scaled_preset" / "aggregated" / "summary_mean_std.csv",
        ),
        (
            "V2 - Tabela Principal de Performance",
            [
                "Descricao:",
                "Tabela principal com todos os pipelines mantidos na rodada final v2, pronta para montagem das tabelas do artigo.",
            ],
            v2_root / "final_tables" / "main_performance_table.csv",
        ),
        (
            "V2 - Tabela do Corpo Principal",
            [
                "Descricao:",
                "Subconjunto curado para o corpo principal do paper, priorizando baselines classicos, pipelines hibridos centrais e o braco comparativo `QPCA -> VQC`.",
            ],
            v2_root / "final_tables" / "core_body_table.csv",
        ),
        (
            "V2 - Comparacoes Centrais com IC95",
            [
                "Descricao:",
                "Resumo dos quatro pares centrais estendidos na v2, com `F1` e `ROC-AUC` medios e seus intervalos de confianca bootstrap.",
            ],
            v2_root / "final_tables" / "central_comparison_table.csv",
        ),
        (
            "V2 - Testes Estatisticos",
            [
                "Descricao:",
                "Resultados completos dos testes pareados `Wilcoxon signed-rank`, incluindo `p-value`, correcao de Holm e indicacao de significancia.",
            ],
            v2_root / "statistics" / "statistical_tests.csv",
        ),
        (
            "V2 - Tamanhos de Efeito",
            [
                "Descricao:",
                "Diferencas medias e medianas, `Cohen's d` pareado e `CI95` bootstrap para as comparacoes centrais.",
            ],
            v2_root / "statistics" / "effect_sizes.csv",
        ),
        (
            "V2 - Estatistica Consolidada das Comparacoes Centrais",
            [
                "Descricao:",
                "Tabela unificada combinando estatistica de teste e tamanho de efeito apenas para os pares centrais estendidos.",
            ],
            v2_root / "statistics" / "central_comparison_statistics.csv",
        ),
        (
            "V2 - Tabela Resumida de Estatistica",
            [
                "Descricao:",
                "Formato tabelado pronto para o paper, com os mesmos resultados estatisticos da v2 em layout editorial.",
            ],
            v2_root / "final_tables" / "statistics_table.csv",
        ),
        (
            "V2 - Tabela de Custo",
            [
                "Descricao:",
                "Custo medio de treino, inferencia e numero de parametros por pipeline, usado para a leitura custo x desempenho da submissao.",
            ],
            v2_root / "final_tables" / "cost_table.csv",
        ),
    ]
    for title, description, csv_path in final_v2_entries:
        lines.extend(section_for_csv(title, description, csv_path))

    lines.extend(
        section_for_markdown(
            "V2 - Resumo Estatistico Narrativo",
            [
                "Descricao:",
                "Resumo textual das comparacoes centrais apos a extensao para `n=10` seeds nos pares prioritarios.",
            ],
            v2_root / "statistics" / "summary.md",
        )
    )
    lines.extend(
        section_for_markdown(
            "V2 - Memo Final de Submissao",
            [
                "Descricao:",
                "Leitura consolidada da versao v2, com a interpretacao disciplinada dos claims e a divisao entre corpo principal e apendice.",
            ],
            v2_root / "submission_memo.md",
        )
    )

    lines.extend(
        [
            "# 6. Documentos Metodologicos e de Escrita",
            "",
            "## Documentos da Rodada Final Original",
            "",
            f"- Protocolo experimental: `writing/experiment_protocol.md`",
            f"- Justificativa NISQ: `writing/nisq_feasibility_note.md`",
            f"- Custo quantico e limitacoes: `writing/quantum_cost_and_nisq_limitations.md`",
            f"- Guardrails de framing: `writing/framing_guardrails.md`",
            "",
            "## Documentos da v2",
            "",
            f"- Protocolo experimental v2: `writing/v2/experiment_protocol.md`",
            f"- Justificativa NISQ v2: `writing/v2/nisq_feasibility_note.md`",
            f"- Custo quantico e limitacoes v2: `writing/v2/quantum_cost_and_nisq_limitations.md`",
            f"- Guardrails de framing v2: `writing/v2/framing_guardrails.md`",
            "",
            "Esses documentos complementam as tabelas e registram o enquadramento metodologico final do trabalho,",
            "incluindo a formalizacao do protocolo congelado, a justificativa NISQ e os limites editoriais de claim.",
            "",
        ]
    )
    for doc_path, doc_title, doc_description in [
        (
            ROOT / "writing" / "v2" / "experiment_protocol.md",
            "V2 - Protocolo Experimental",
            [
                "Descricao:",
                "Documento que congela o protocolo v2, registra os seeds extras e define o escopo editorial da rodada endurecida.",
            ],
        ),
        (
            ROOT / "writing" / "v2" / "nisq_feasibility_note.md",
            "V2 - Nota de Viabilidade NISQ",
            [
                "Descricao:",
                "Justificativa metodologica para a manutencao do preset reduzido e sua relacao com custo de simulacao e treino variacional.",
            ],
        ),
        (
            ROOT / "writing" / "v2" / "quantum_cost_and_nisq_limitations.md",
            "V2 - Custo Quantico e Limitacoes NISQ",
            [
                "Descricao:",
                "Discussao explicita de custo, escalabilidade restrita e posicao honesta do trabalho frente as limitacoes NISQ.",
            ],
        ),
        (
            ROOT / "writing" / "v2" / "framing_guardrails.md",
            "V2 - Guardrails de Framing",
            [
                "Descricao:",
                "Regras editoriais para evitar overclaim e manter o framing final alinhado com `hybrid quantum-classical IDS`.",
            ],
        ),
    ]:
        lines.extend(section_for_markdown(doc_title, doc_description, doc_path))

    destination = ROOT / "ResultadosExperimentos.md"
    destination.write_text("\n".join(lines), encoding="utf-8")
    print(destination)


if __name__ == "__main__":
    main()
