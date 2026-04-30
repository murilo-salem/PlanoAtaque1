# Resultados dos Experimentos

Este documento consolida todas as rodadas experimentais produzidas no projeto,
desde as execucoes exploratorias iniciais ate a rodada final multi-seed para submissao e seu endurecimento experimental v2.
As tabelas abaixo espelham os CSVs gerados pelo pipeline e devem ser lidas como registro completo dos resultados.

## Estrutura Geral

- Execucoes exploratorias iniciais do pipeline completo.
- Full runs end-to-end usados como benchmark inicial consolidado.
- Path tests usados para decidir o frame do paper.
- Rodada final de submissao com seeds, media ± desvio, estatistica e custo.
- Rodada final v2 com seeds extras nas comparacoes centrais, bootstrap CI e consolidacao editorial para submissao.

# 1. Execucoes Exploratórias Iniciais

## cicids2017_20260327_211114

Descricao:
Rodada exploratoria ou smoke test do pipeline completo, usada para validar a execucao ponta a ponta e o comportamento inicial dos blocos quanticos e classicos.

Fonte: `results/cicids2017_20260327_211114/summary.csv`

| pipeline | train_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc |
| --- | --- | --- | --- | --- | --- | --- | --- |
| swap_vqc | 0.3695 | 12 | 0.7500 | 0.0000 | 0.0000 | 0.0000 | 0.8000 |
| qpca_vqc | 0.3772 | 12 | 0.7500 | 0.0000 | 0.0000 | 0.0000 | 0.6667 |
| pca_svm | 0.0008 | 58 | 0.9375 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

## cicids2017_20260327_211340

Descricao:
Rodada exploratoria ou smoke test do pipeline completo, usada para validar a execucao ponta a ponta e o comportamento inicial dos blocos quanticos e classicos.

Fonte: `results/cicids2017_20260327_211340/summary.csv`

| pipeline | train_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pca_svm | 0.0010 | 53 | 0.9375 | 0.0000 | 0.0000 | 0.0000 | 0.7333 |
| swap_vqc | 0.3848 | 12 | 0.8125 | 0.0000 | 0.0000 | 0.0000 | 0.5333 |
| qpca_vqc | 0.3861 | 12 | 0.3750 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

## cicids2017_20260327_211617

Descricao:
Rodada exploratoria ou smoke test do pipeline completo, usada para validar a execucao ponta a ponta e o comportamento inicial dos blocos quanticos e classicos.

Fonte: `results/cicids2017_20260327_211617/summary.csv`

| pipeline | train_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pca_svm | 0.0010 | 53 | 0.9375 | 0.0000 | 0.0000 | 0.0000 | 0.7333 |
| swap_vqc | 0.3751 | 12 | 0.8125 | 0.0000 | 0.0000 | 0.0000 | 0.5333 |
| qpca_vqc | 0.3739 | 12 | 0.6875 | 0.0000 | 0.0000 | 0.0000 | 0.4667 |

## nsl_kdd_20260327_210442

Descricao:
Rodada exploratoria ou smoke test do pipeline completo, usada para validar a execucao ponta a ponta e o comportamento inicial dos blocos quanticos e classicos.

Fonte: `results/nsl_kdd_20260327_210442/summary.csv`

| pipeline | train_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pca_svm | 0.0008 | 113 | 0.7500 | 0.9333 | 0.6667 | 0.7778 | 0.7965 |
| swap_vqc | 0.6699 | 12 | 0.7500 | 1.0000 | 0.6190 | 0.7647 | 0.7056 |
| qpca_vqc | 0.6799 | 12 | 0.5938 | 1.0000 | 0.3810 | 0.5517 | 0.6364 |

## nsl_kdd_20260327_210556

Descricao:
Rodada exploratoria ou smoke test do pipeline completo, usada para validar a execucao ponta a ponta e o comportamento inicial dos blocos quanticos e classicos.

Fonte: `results/nsl_kdd_20260327_210556/summary.csv`

| pipeline | train_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pca_svm | 0.0011 | 113 | 0.7500 | 0.9333 | 0.6667 | 0.7778 | 0.7965 |
| swap_vqc | 0.7009 | 12 | 0.7500 | 1.0000 | 0.6190 | 0.7647 | 0.7056 |
| qpca_vqc | 0.6939 | 12 | 0.5938 | 1.0000 | 0.3810 | 0.5517 | 0.6364 |

## nsl_kdd_20260327_211525

Descricao:
Rodada exploratoria ou smoke test do pipeline completo, usada para validar a execucao ponta a ponta e o comportamento inicial dos blocos quanticos e classicos.

Fonte: `results/nsl_kdd_20260327_211525/summary.csv`

| pipeline | train_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pca_svm | 0.0008 | 93 | 0.5938 | 1.0000 | 0.3810 | 0.5517 | 0.9610 |
| swap_vqc | 0.6724 | 12 | 0.7188 | 1.0000 | 0.5714 | 0.7273 | 0.8268 |
| qpca_vqc | 0.6785 | 12 | 0.3750 | 0.5714 | 0.1905 | 0.2857 | 0.5584 |

# 2. Full Runs End-to-End

## cicids2017_20260327_215151

Descricao:
Execucao end-to-end consolidada do pipeline base, usada como linha de partida antes dos path tests estrategicos.

Fonte: `results/full_runs/cicids2017_20260327_215151/summary.csv`

| pipeline | train_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pca_svm | 0.0048 | 1434 | 0.8887 | 0.8143 | 0.5644 | 0.6667 | 0.9136 |
| qpca_vqc | 66.8165 | 32 | 0.8262 | 0.5732 | 0.4653 | 0.5137 | 0.8318 |
| swap_vqc | 66.4597 | 32 | 0.8809 | 0.8704 | 0.4653 | 0.6065 | 0.7042 |

## nsl_kdd_20260327_215151

Descricao:
Execucao end-to-end consolidada do pipeline base, usada como linha de partida antes dos path tests estrategicos.

Fonte: `results/full_runs/nsl_kdd_20260327_215151/summary.csv`

| pipeline | train_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc |
| --- | --- | --- | --- | --- | --- | --- | --- |
| swap_vqc | 67.3536 | 32 | 0.4297 | 0.9778 | 0.1313 | 0.2316 | 0.7571 |
| qpca_vqc | 66.4123 | 32 | 0.6562 | 0.7978 | 0.6358 | 0.7076 | 0.7453 |
| pca_svm | 0.0046 | 1155 | 0.6504 | 0.9756 | 0.4776 | 0.6413 | 0.6829 |

# 3. Path Tests para Escolha do Frame

## QPCA + Modelos Classicos

Descricao:
Isolamento do valor da representacao quantica, comparando `PCA` e `QPCA` com classificadores classicos.

Fonte: `results/path_tests/qpca_classical_models/summary.csv`

| dataset | reducer | model | pipeline | train_time_seconds | inference_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc | pr_auc | balanced_accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | pca | random_forest | pca->random_forest | 0.2167 | 0.0338 | 17416 | 0.9648 | 0.9560 | 0.8614 | 0.9062 | 0.9910 | 0.9701 | 0.9258 |
| cicids2017 | qpca | random_forest | qpca->random_forest | 0.2069 | 0.0334 | 16734 | 0.9492 | 0.8947 | 0.8416 | 0.8673 | 0.9736 | 0.9299 | 0.9086 |
| cicids2017 | pca | svm | pca->svm | 0.0047 | 0.0011 | 1306 | 0.8887 | 0.8143 | 0.5644 | 0.6667 | 0.9136 | 0.8007 | 0.7664 |
| cicids2017 | qpca | svm | qpca->svm | 0.0061 | 0.0014 | 1234 | 0.8809 | 0.7703 | 0.5644 | 0.6514 | 0.9206 | 0.8022 | 0.7615 |
| cicids2017 | pca | logistic_regression | pca->logistic_regression | 0.0015 | 0.0001 | 9 | 0.8926 | 1.0000 | 0.4554 | 0.6259 | 0.6276 | 0.5854 | 0.7277 |
| cicids2017 | qpca | logistic_regression | qpca->logistic_regression | 0.0024 | 0.0001 | 9 | 0.8848 | 1.0000 | 0.4158 | 0.5874 | 0.8852 | 0.7527 | 0.7079 |
| nsl_kdd | qpca | logistic_regression | qpca->logistic_regression | 0.0554 | 0.0001 | 9 | 0.7383 | 0.9427 | 0.6388 | 0.7616 | 0.8821 | 0.9304 | 0.7827 |
| nsl_kdd | pca | random_forest | pca->random_forest | 0.2132 | 0.0340 | 17604 | 0.6680 | 0.9104 | 0.5463 | 0.6828 | 0.8649 | 0.9170 | 0.7223 |
| nsl_kdd | pca | svm | pca->svm | 0.0045 | 0.0008 | 1027 | 0.6504 | 0.9756 | 0.4776 | 0.6413 | 0.6829 | 0.8606 | 0.7275 |
| nsl_kdd | pca | logistic_regression | pca->logistic_regression | 0.0019 | 0.0001 | 9 | 0.6348 | 0.9157 | 0.4866 | 0.6355 | 0.8360 | 0.9095 | 0.7009 |
| nsl_kdd | qpca | random_forest | qpca->random_forest | 0.3022 | 0.0337 | 22804 | 0.5762 | 0.8598 | 0.4209 | 0.5651 | 0.8017 | 0.8690 | 0.6455 |
| nsl_kdd | qpca | svm | qpca->svm | 0.0073 | 0.0013 | 1153 | 0.5625 | 0.9587 | 0.3463 | 0.5088 | 0.7303 | 0.8774 | 0.6590 |

## Threshold e Calibracao

Descricao:
Diagnostico de calibracao e threshold para os modelos quanticos, com tuning em validation/test exploratorio para entender separabilidade e decisao.

Fonte: `results/path_tests/threshold_calibration/summary.csv`

| dataset | pipeline | train_time_seconds | num_parameters | chosen_threshold | default_f1 | tuned_f1 | f1_gain_threshold | platt_f1 | isotonic_f1 | default_precision | default_recall | default_balanced_accuracy | tuned_precision | tuned_recall | tuned_balanced_accuracy | platt_balanced_accuracy | isotonic_balanced_accuracy | roc_auc | pr_auc |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | swap_vqc | 57.9730 | 32 | 0.4400 | 0.6053 | 0.5935 | -0.0117 | 0.2667 | 0.6013 | 0.9020 | 0.4554 | 0.7216 | 0.8519 | 0.4554 | 0.7180 | 0.5756 | 0.7204 | 0.6502 | 0.5291 |
| cicids2017 | qpca_vqc | 59.3182 | 32 | 0.1400 | 0.3396 | 0.4975 | 0.1579 | 0.0000 | 0.3291 | 0.4655 | 0.2673 | 0.5960 | 0.3333 | 0.9802 | 0.7492 | 0.5000 | 0.5910 | 0.7956 | 0.4587 |
| nsl_kdd | qpca_vqc | 58.6693 | 32 | 0.5800 | 0.8771 | 0.8613 | -0.0158 | 0.7628 | 0.7331 | 0.8241 | 0.9373 | 0.7794 | 0.8347 | 0.8896 | 0.7781 | 0.7112 | 0.7109 | 0.7996 | 0.8505 |
| nsl_kdd | swap_vqc | 54.9805 | 32 | 0.3500 | 0.6479 | 0.6796 | 0.0317 | 0.6614 | 0.6640 | 0.9938 | 0.4806 | 0.7375 | 0.9722 | 0.5224 | 0.7471 | 0.7366 | 0.7381 | 0.8136 | 0.9039 |

## VQC Optimizer Comparison

Descricao:
Comparacao de otimizadores e numero de iteracoes para verificar se o VQC estava subtreinado.

Fonte: `results/path_tests/vqc_optimizer_depth/optimizer_comparison.csv`

| dataset | pipeline | optimizer | maxiter | run_label | train_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc | pr_auc | balanced_accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | swap_vqc | cobyla | 120 | swap_vqc_cobyla_120 | 179.2119 | 32 | 0.8828 | 0.8868 | 0.4653 | 0.6104 | 0.7174 | 0.5599 | 0.7254 |
| cicids2017 | swap_vqc | cobyla | 200 | swap_vqc_cobyla_200 | 307.3315 | 32 | 0.8809 | 0.8704 | 0.4653 | 0.6065 | 0.7402 | 0.5744 | 0.7242 |
| cicids2017 | swap_vqc | cobyla | 60 | swap_vqc_cobyla_60 | 76.6039 | 32 | 0.8809 | 0.8704 | 0.4653 | 0.6065 | 0.7042 | 0.5618 | 0.7242 |
| cicids2017 | swap_vqc | spsa | 120 | swap_vqc_spsa_120 | 470.4857 | 32 | 0.8730 | 0.9091 | 0.3960 | 0.5517 | 0.7858 | 0.6203 | 0.6932 |
| cicids2017 | swap_vqc | spsa | 200 | swap_vqc_spsa_200 | 748.4486 | 32 | 0.8516 | 0.9630 | 0.2574 | 0.4062 | 0.8456 | 0.6938 | 0.6275 |
| nsl_kdd | qpca_vqc | cobyla | 120 | qpca_vqc_cobyla_120 | 181.2370 | 32 | 0.8379 | 0.8182 | 0.9672 | 0.8865 | 0.8400 | 0.8801 | 0.7802 |
| nsl_kdd | qpca_vqc | cobyla | 200 | qpca_vqc_cobyla_200 | 310.0237 | 32 | 0.8379 | 0.8198 | 0.9642 | 0.8861 | 0.8340 | 0.8728 | 0.7815 |
| nsl_kdd | qpca_vqc | cobyla | 60 | qpca_vqc_cobyla_60 | 80.6928 | 32 | 0.6562 | 0.7978 | 0.6358 | 0.7076 | 0.7453 | 0.8040 | 0.6654 |
| nsl_kdd | qpca_vqc | spsa | 120 | qpca_vqc_spsa_120 | 471.7466 | 32 | 0.6172 | 0.8601 | 0.4955 | 0.6288 | 0.8250 | 0.8605 | 0.6715 |
| nsl_kdd | qpca_vqc | spsa | 200 | qpca_vqc_spsa_200 | 747.4718 | 32 | 0.6055 | 0.9290 | 0.4299 | 0.5878 | 0.8622 | 0.9095 | 0.6839 |

## VQC Depth Comparison

Descricao:
Variacao da profundidade do ansatz para medir expressividade vs estabilidade.

Fonte: `results/path_tests/vqc_optimizer_depth/depth_comparison.csv`

| dataset | pipeline | depth | train_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc | pr_auc | balanced_accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | qpca_vqc | 2 | 158.6716 | 24 | 0.8848 | 0.9038 | 0.4653 | 0.6144 | 0.8663 | 0.6507 | 0.7266 |
| cicids2017 | qpca_vqc | 4 | 190.0548 | 40 | 0.8848 | 1.0000 | 0.4158 | 0.5874 | 0.8396 | 0.7037 | 0.7079 |
| cicids2017 | qpca_vqc | 6 | 204.9586 | 56 | 0.7910 | 0.4717 | 0.4950 | 0.4831 | 0.8210 | 0.6553 | 0.6794 |
| nsl_kdd | qpca_vqc | 2 | 168.7421 | 24 | 0.4707 | 0.8137 | 0.2478 | 0.3799 | 0.8217 | 0.8555 | 0.5702 |
| nsl_kdd | qpca_vqc | 4 | 183.0476 | 40 | 0.7930 | 0.8730 | 0.8000 | 0.8349 | 0.8140 | 0.8481 | 0.7898 |
| nsl_kdd | qpca_vqc | 6 | 203.0118 | 56 | 0.5781 | 0.8606 | 0.4239 | 0.5680 | 0.8281 | 0.8893 | 0.6470 |

## Swap Diagnostics

Descricao:
Reposicionamento do swap-test como modulo auxiliar ou ablação, comparando selecao swap com modelos classicos e VQC.

Fonte: `results/path_tests/swap_diagnostics/summary.csv`

| dataset | pipeline | train_time_seconds | num_parameters | accuracy | precision | recall | f1 | roc_auc | pr_auc | balanced_accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | swap_selection->svm | 0.0045 | 1252 | 0.8770 | 0.7500 | 0.5644 | 0.6441 | 0.9098 | 0.7967 | 0.7591 |
| cicids2017 | swap_selection->logistic_regression | 0.0016 | 9 | 0.8926 | 1.0000 | 0.4554 | 0.6259 | 0.6257 | 0.5855 | 0.7277 |
| cicids2017 | swap_vqc | 76.4757 | 32 | 0.8809 | 0.8704 | 0.4653 | 0.6065 | 0.7042 | 0.5618 | 0.7242 |
| nsl_kdd | swap_selection->logistic_regression | 0.0019 | 9 | 0.6738 | 0.9421 | 0.5343 | 0.6819 | 0.8543 | 0.9172 | 0.7361 |
| nsl_kdd | swap_selection->svm | 0.0042 | 1018 | 0.6641 | 0.9657 | 0.5045 | 0.6627 | 0.7422 | 0.8795 | 0.7353 |
| nsl_kdd | swap_vqc | 71.4728 | 32 | 0.4297 | 0.9778 | 0.1313 | 0.2316 | 0.7571 | 0.8422 | 0.5628 |

## Consolidado de Direcao

Descricao:
Consolidado dos path tests para decisao de frame do paper.

Fonte: `results/path_tests/final_direction/consolidated_summary.csv`

| dataset | pipeline | source | accuracy | precision | recall | f1 | roc_auc | pr_auc | balanced_accuracy | train_time_seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | pca->random_forest | qpca_classical_models | 0.9648 | 0.9560 | 0.8614 | 0.9062 | 0.9910 | 0.9701 | 0.9258 | 0.2167 |
| cicids2017 | qpca->random_forest | qpca_classical_models | 0.9492 | 0.8947 | 0.8416 | 0.8673 | 0.9736 | 0.9299 | 0.9086 | 0.2069 |
| cicids2017 | pca->svm | qpca_classical_models | 0.8887 | 0.8143 | 0.5644 | 0.6667 | 0.9136 | 0.8007 | 0.7664 | 0.0047 |
| cicids2017 | pca_svm | full_runs | 0.8887 | 0.8143 | 0.5644 | 0.6667 | 0.9136 |  |  | 0.0048 |
| cicids2017 | qpca->svm | qpca_classical_models | 0.8809 | 0.7703 | 0.5644 | 0.6514 | 0.9206 | 0.8022 | 0.7615 | 0.0061 |
| cicids2017 | swap_selection->svm | swap_diagnostics | 0.8770 | 0.7500 | 0.5644 | 0.6441 | 0.9098 | 0.7967 | 0.7591 | 0.0045 |
| cicids2017 | pca->logistic_regression | qpca_classical_models | 0.8926 | 1.0000 | 0.4554 | 0.6259 | 0.6276 | 0.5854 | 0.7277 | 0.0015 |
| cicids2017 | swap_selection->logistic_regression | swap_diagnostics | 0.8926 | 1.0000 | 0.4554 | 0.6259 | 0.6257 | 0.5855 | 0.7277 | 0.0016 |
| cicids2017 | qpca_vqc_depth_2 | vqc_optimizer_depth | 0.8848 | 0.9038 | 0.4653 | 0.6144 | 0.8663 | 0.6507 | 0.7266 | 158.6716 |
| cicids2017 | swap_vqc_cobyla_120 | vqc_optimizer_depth | 0.8828 | 0.8868 | 0.4653 | 0.6104 | 0.7174 | 0.5599 | 0.7254 | 179.2119 |
| cicids2017 | swap_vqc_cobyla_200 | vqc_optimizer_depth | 0.8809 | 0.8704 | 0.4653 | 0.6065 | 0.7402 | 0.5744 | 0.7242 | 307.3315 |
| cicids2017 | swap_vqc | full_runs | 0.8809 | 0.8704 | 0.4653 | 0.6065 | 0.7042 |  |  | 66.4597 |
| cicids2017 | swap_vqc_cobyla_60 | vqc_optimizer_depth | 0.8809 | 0.8704 | 0.4653 | 0.6065 | 0.7042 | 0.5618 | 0.7242 | 76.6039 |
| cicids2017 | swap_vqc | swap_diagnostics | 0.8809 | 0.8704 | 0.4653 | 0.6065 | 0.7042 | 0.5618 | 0.7242 | 76.4757 |
| cicids2017 | swap_vqc_isotonic | threshold_calibration |  |  |  | 0.6013 | 0.6502 | 0.5291 | 0.7204 | 57.9730 |
| cicids2017 | swap_vqc_threshold_tuned | threshold_calibration |  | 0.8519 | 0.4554 | 0.5935 | 0.6502 | 0.5291 | 0.7180 | 57.9730 |
| cicids2017 | qpca->logistic_regression | qpca_classical_models | 0.8848 | 1.0000 | 0.4158 | 0.5874 | 0.8852 | 0.7527 | 0.7079 | 0.0024 |
| cicids2017 | qpca_vqc_depth_4 | vqc_optimizer_depth | 0.8848 | 1.0000 | 0.4158 | 0.5874 | 0.8396 | 0.7037 | 0.7079 | 190.0548 |
| cicids2017 | swap_vqc_spsa_120 | vqc_optimizer_depth | 0.8730 | 0.9091 | 0.3960 | 0.5517 | 0.7858 | 0.6203 | 0.6932 | 470.4857 |
| cicids2017 | qpca_vqc | full_runs | 0.8262 | 0.5732 | 0.4653 | 0.5137 | 0.8318 |  |  | 66.8165 |
| cicids2017 | qpca_vqc_threshold_tuned | threshold_calibration |  | 0.3333 | 0.9802 | 0.4975 | 0.7956 | 0.4587 | 0.7492 | 59.3182 |
| cicids2017 | qpca_vqc_depth_6 | vqc_optimizer_depth | 0.7910 | 0.4717 | 0.4950 | 0.4831 | 0.8210 | 0.6553 | 0.6794 | 204.9586 |
| cicids2017 | swap_vqc_spsa_200 | vqc_optimizer_depth | 0.8516 | 0.9630 | 0.2574 | 0.4062 | 0.8456 | 0.6938 | 0.6275 | 748.4486 |
| cicids2017 | qpca_vqc_isotonic | threshold_calibration |  |  |  | 0.3291 | 0.7956 | 0.4587 | 0.5910 | 59.3182 |
| cicids2017 | swap_vqc_platt | threshold_calibration |  |  |  | 0.2667 | 0.6502 | 0.5291 | 0.5756 | 57.9730 |
| cicids2017 | qpca_vqc_platt | threshold_calibration |  |  |  | 0.0000 | 0.7956 | 0.4587 | 0.5000 | 59.3182 |
| nsl_kdd | qpca_vqc_cobyla_120 | vqc_optimizer_depth | 0.8379 | 0.8182 | 0.9672 | 0.8865 | 0.8400 | 0.8801 | 0.7802 | 181.2370 |
| nsl_kdd | qpca_vqc_cobyla_200 | vqc_optimizer_depth | 0.8379 | 0.8198 | 0.9642 | 0.8861 | 0.8340 | 0.8728 | 0.7815 | 310.0237 |
| nsl_kdd | qpca_vqc_threshold_tuned | threshold_calibration |  | 0.8347 | 0.8896 | 0.8613 | 0.7996 | 0.8505 | 0.7781 | 58.6693 |
| nsl_kdd | qpca_vqc_depth_4 | vqc_optimizer_depth | 0.7930 | 0.8730 | 0.8000 | 0.8349 | 0.8140 | 0.8481 | 0.7898 | 183.0476 |
| nsl_kdd | qpca_vqc_platt | threshold_calibration |  |  |  | 0.7628 | 0.7996 | 0.8505 | 0.7112 | 58.6693 |
| nsl_kdd | qpca->logistic_regression | qpca_classical_models | 0.7383 | 0.9427 | 0.6388 | 0.7616 | 0.8821 | 0.9304 | 0.7827 | 0.0554 |
| nsl_kdd | qpca_vqc_isotonic | threshold_calibration |  |  |  | 0.7331 | 0.7996 | 0.8505 | 0.7109 | 58.6693 |
| nsl_kdd | qpca_vqc | full_runs | 0.6562 | 0.7978 | 0.6358 | 0.7076 | 0.7453 |  |  | 66.4123 |
| nsl_kdd | qpca_vqc_cobyla_60 | vqc_optimizer_depth | 0.6562 | 0.7978 | 0.6358 | 0.7076 | 0.7453 | 0.8040 | 0.6654 | 80.6928 |
| nsl_kdd | pca->random_forest | qpca_classical_models | 0.6680 | 0.9104 | 0.5463 | 0.6828 | 0.8649 | 0.9170 | 0.7223 | 0.2132 |
| nsl_kdd | swap_selection->logistic_regression | swap_diagnostics | 0.6738 | 0.9421 | 0.5343 | 0.6819 | 0.8543 | 0.9172 | 0.7361 | 0.0019 |
| nsl_kdd | swap_vqc_threshold_tuned | threshold_calibration |  | 0.9722 | 0.5224 | 0.6796 | 0.8136 | 0.9039 | 0.7471 | 54.9805 |
| nsl_kdd | swap_vqc_isotonic | threshold_calibration |  |  |  | 0.6640 | 0.8136 | 0.9039 | 0.7381 | 54.9805 |
| nsl_kdd | swap_selection->svm | swap_diagnostics | 0.6641 | 0.9657 | 0.5045 | 0.6627 | 0.7422 | 0.8795 | 0.7353 | 0.0042 |
| nsl_kdd | swap_vqc_platt | threshold_calibration |  |  |  | 0.6614 | 0.8136 | 0.9039 | 0.7366 | 54.9805 |
| nsl_kdd | pca->svm | qpca_classical_models | 0.6504 | 0.9756 | 0.4776 | 0.6413 | 0.6829 | 0.8606 | 0.7275 | 0.0045 |
| nsl_kdd | pca_svm | full_runs | 0.6504 | 0.9756 | 0.4776 | 0.6413 | 0.6829 |  |  | 0.0046 |
| nsl_kdd | pca->logistic_regression | qpca_classical_models | 0.6348 | 0.9157 | 0.4866 | 0.6355 | 0.8360 | 0.9095 | 0.7009 | 0.0019 |
| nsl_kdd | qpca_vqc_spsa_120 | vqc_optimizer_depth | 0.6172 | 0.8601 | 0.4955 | 0.6288 | 0.8250 | 0.8605 | 0.6715 | 471.7466 |
| nsl_kdd | qpca_vqc_spsa_200 | vqc_optimizer_depth | 0.6055 | 0.9290 | 0.4299 | 0.5878 | 0.8622 | 0.9095 | 0.6839 | 747.4718 |
| nsl_kdd | qpca_vqc_depth_6 | vqc_optimizer_depth | 0.5781 | 0.8606 | 0.4239 | 0.5680 | 0.8281 | 0.8893 | 0.6470 | 203.0118 |
| nsl_kdd | qpca->random_forest | qpca_classical_models | 0.5762 | 0.8598 | 0.4209 | 0.5651 | 0.8017 | 0.8690 | 0.6455 | 0.3022 |
| nsl_kdd | qpca->svm | qpca_classical_models | 0.5625 | 0.9587 | 0.3463 | 0.5088 | 0.7303 | 0.8774 | 0.6590 | 0.0073 |
| nsl_kdd | qpca_vqc_depth_2 | vqc_optimizer_depth | 0.4707 | 0.8137 | 0.2478 | 0.3799 | 0.8217 | 0.8555 | 0.5702 | 168.7421 |
| nsl_kdd | swap_vqc | full_runs | 0.4297 | 0.9778 | 0.1313 | 0.2316 | 0.7571 |  |  | 67.3536 |
| nsl_kdd | swap_vqc | swap_diagnostics | 0.4297 | 0.9778 | 0.1313 | 0.2316 | 0.7571 | 0.8422 | 0.5628 | 71.4728 |

## Memo de Decisao dos Path Tests

Fonte: `results/path_tests/final_direction/decision_memo.md`

# Decision Memo

Frame recomendado: **hybrid quantum-classical IDS**

Papel recomendado do swap-test: **secundario**

## Evidências principais

- `cicids2017`: melhor pipeline observado = `pca->random_forest` (F1=0.9062, ROC-AUC=0.9910, fonte=qpca_classical_models).
- `nsl_kdd`: melhor pipeline observado = `qpca_vqc_cobyla_120` (F1=0.8865, ROC-AUC=0.8400, fonte=vqc_optimizer_depth).
- `cicids2017`: melhor variante com VQC = `qpca_vqc_depth_2` (F1=0.6144, ROC-AUC=0.8663, fonte=vqc_optimizer_depth).
- `nsl_kdd`: melhor variante com VQC = `qpca_vqc_cobyla_120` (F1=0.8865, ROC-AUC=0.8400, fonte=vqc_optimizer_depth).
- `cicids2017`: `QPCA->SVM` vs `PCA->SVM` => F1 0.6514 vs 0.6667, ROC-AUC 0.9206 vs 0.9136.
- `nsl_kdd`: `QPCA->SVM` vs `PCA->SVM` => F1 0.5088 vs 0.6413, ROC-AUC 0.7303 vs 0.6829.
- `cicids2017`: `QPCA->LR` vs `PCA->LR` => F1 0.5874 vs 0.6259, ROC-AUC 0.8852 vs 0.6276.
- `nsl_kdd`: `QPCA->LR` vs `PCA->LR` => F1 0.7616 vs 0.6355, ROC-AUC 0.8821 vs 0.8360.
- Melhor ganho por threshold/calibração observado no ticket: ΔF1=0.1579.
- `nsl_kdd` / `qpca_vqc`: melhor tuning de otimizador levou F1 de 0.7076 para 0.8865.
- `cicids2017` / `swap_vqc`: melhor tuning de otimizador levou F1 de 0.6065 para 0.6104.

## Decisão

- Seguir com frame **hybrid quantum-classical IDS**.
- Tratar o VQC como componente experimental importante, mas não como eixo obrigatório da melhor performance, salvo se o tuning tiver revertido isso de forma clara.
- Tratar o swap-test como **secundario**.

# 4. Rodada Final para Submissao

## Resultados por Seed

Descricao:
Tabela completa de todas as execucoes da rodada final, cobrindo `2 regimes x 2 datasets x 5 seeds x 9 pipelines`.

Fonte: `results/final_submission_runs/per_seed_results.csv`

| dataset | regime | seed | pipeline | display_name | group | train_samples | validation_samples | test_samples | quantum_features | threshold | threshold_source | accuracy | precision | recall | f1 | roc_auc | pr_auc | balanced_accuracy | train_time_seconds | inference_time_seconds | num_parameters |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | nisq_preset | 7 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2778 | 0.4348 | 0.5377 | 0.4624 | 0.6389 | 0.0015 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 7 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9863 | 1.0000 | 0.6111 | 0.7586 | 0.8393 | 0.6431 | 0.8056 | 0.1817 | 0.0339 | 5042 |
| cicids2017 | nisq_preset | 7 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2778 | 0.4348 | 0.8835 | 0.5110 | 0.6389 | 0.0017 | 0.0004 | 325 |
| cicids2017 | nisq_preset | 7 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9688 | 1.0000 | 0.1111 | 0.2000 | 0.8477 | 0.4966 | 0.5556 | 0.0273 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 7 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9824 | 1.0000 | 0.5000 | 0.6667 | 0.8555 | 0.6501 | 0.7500 | 0.1794 | 0.0341 | 5074 |
| cicids2017 | nisq_preset | 7 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 1.0000 | 0.3889 | 0.5600 | 0.8734 | 0.5074 | 0.6944 | 0.0023 | 0.0005 | 325 |
| cicids2017 | nisq_preset | 7 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.5800 | validation_f1_max | 0.9707 | 0.6154 | 0.4444 | 0.5161 | 0.8577 | 0.5013 | 0.7172 | 131.8179 | 1.0491 | 24 |
| cicids2017 | nisq_preset | 7 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2778 | 0.4348 | 0.5378 | 0.4624 | 0.6389 | 0.0020 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 7 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2778 | 0.4348 | 0.8848 | 0.5124 | 0.6389 | 0.0016 | 0.0003 | 298 |
| cicids2017 | nisq_preset | 21 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1667 | 0.2857 | 0.6885 | 0.6254 | 0.5833 | 0.0014 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 21 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9941 | 0.9412 | 0.8889 | 0.9143 | 0.9981 | 0.8885 | 0.9434 | 0.1986 | 0.0346 | 5370 |
| cicids2017 | nisq_preset | 21 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9824 | 1.0000 | 0.5000 | 0.6667 | 0.9082 | 0.6571 | 0.7500 | 0.0016 | 0.0003 | 298 |
| cicids2017 | nisq_preset | 21 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4444 | 0.6154 | 0.8970 | 0.6520 | 0.7222 | 0.0252 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 21 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9941 | 0.9412 | 0.8889 | 0.9143 | 0.9972 | 0.8718 | 0.9434 | 0.1789 | 0.0346 | 5546 |
| cicids2017 | nisq_preset | 21 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9844 | 1.0000 | 0.5556 | 0.7143 | 0.9074 | 0.6580 | 0.7778 | 0.0022 | 0.0004 | 289 |
| cicids2017 | nisq_preset | 21 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.4500 | validation_f1_max | 0.9355 | 0.2581 | 0.4444 | 0.3265 | 0.8599 | 0.1700 | 0.6989 | 128.0806 | 1.0551 | 24 |
| cicids2017 | nisq_preset | 21 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1667 | 0.2857 | 0.6879 | 0.6254 | 0.5833 | 0.0021 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 21 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9844 | 0.9167 | 0.6111 | 0.7333 | 0.9066 | 0.6515 | 0.8045 | 0.0016 | 0.0003 | 307 |
| cicids2017 | nisq_preset | 42 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1667 | 0.2857 | 0.5461 | 0.4623 | 0.5833 | 0.0019 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 42 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9844 | 0.7500 | 0.8333 | 0.7895 | 0.9617 | 0.8722 | 0.9116 | 0.1935 | 0.0338 | 5350 |
| cicids2017 | nisq_preset | 42 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9766 | 1.0000 | 0.3333 | 0.5000 | 0.8765 | 0.5066 | 0.6667 | 0.0017 | 0.0004 | 352 |
| cicids2017 | nisq_preset | 42 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9668 | 1.0000 | 0.0556 | 0.1053 | 0.8781 | 0.5065 | 0.5278 | 0.0358 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 42 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9824 | 0.7368 | 0.7778 | 0.7568 | 0.9632 | 0.8562 | 0.8838 | 0.1688 | 0.0337 | 5750 |
| cicids2017 | nisq_preset | 42 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 1.0000 | 0.3889 | 0.5600 | 0.8807 | 0.5106 | 0.6944 | 0.0025 | 0.0005 | 334 |
| cicids2017 | nisq_preset | 42 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.0500 | validation_f1_max | 0.7617 | 0.1176 | 0.8889 | 0.2078 | 0.8917 | 0.5127 | 0.8230 | 128.4777 | 1.0413 | 24 |
| cicids2017 | nisq_preset | 42 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1667 | 0.2857 | 0.5466 | 0.4623 | 0.5833 | 0.0016 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 42 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 1.0000 | 0.3889 | 0.5600 | 0.8806 | 0.5092 | 0.6944 | 0.0016 | 0.0003 | 325 |
| cicids2017 | nisq_preset | 84 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9688 | 1.0000 | 0.1111 | 0.2000 | 0.5521 | 0.4626 | 0.5556 | 0.0016 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 84 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.1897 | 0.0338 | 5582 |
| cicids2017 | nisq_preset | 84 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 0.8889 | 0.4444 | 0.5926 | 0.8599 | 0.4888 | 0.7212 | 0.0018 | 0.0004 | 397 |
| cicids2017 | nisq_preset | 84 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1667 | 0.2857 | 0.8653 | 0.4801 | 0.5833 | 0.0404 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 84 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9980 | 1.0000 | 0.9444 | 0.9714 | 1.0000 | 1.0000 | 0.9722 | 0.1937 | 0.0339 | 5430 |
| cicids2017 | nisq_preset | 84 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 0.8889 | 0.4444 | 0.5926 | 0.8692 | 0.4951 | 0.7212 | 0.0019 | 0.0004 | 343 |
| cicids2017 | nisq_preset | 84 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.6400 | validation_f1_max | 0.9570 | 0.3750 | 0.3333 | 0.3529 | 0.9059 | 0.3463 | 0.6565 | 128.9358 | 1.0437 | 24 |
| cicids2017 | nisq_preset | 84 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9688 | 1.0000 | 0.1111 | 0.2000 | 0.5524 | 0.4626 | 0.5556 | 0.0017 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 84 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 0.8889 | 0.4444 | 0.5926 | 0.8663 | 0.5026 | 0.7212 | 0.0019 | 0.0004 | 370 |
| cicids2017 | nisq_preset | 168 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9668 | 1.0000 | 0.0556 | 0.1053 | 0.6666 | 0.5555 | 0.5278 | 0.0021 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 168 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9902 | 0.8421 | 0.8889 | 0.8649 | 0.9626 | 0.8883 | 0.9414 | 0.1840 | 0.0347 | 5346 |
| cicids2017 | nisq_preset | 168 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 0.7692 | 0.5556 | 0.6452 | 0.9086 | 0.6414 | 0.7747 | 0.0018 | 0.0004 | 379 |
| cicids2017 | nisq_preset | 168 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9648 | 0.0000 | 0.0000 | 0.0000 | 0.9237 | 0.6278 | 0.5000 | 0.0337 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 168 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9805 | 0.7000 | 0.7778 | 0.7368 | 0.9597 | 0.7680 | 0.8828 | 0.1870 | 0.0241 | 5666 |
| cicids2017 | nisq_preset | 168 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2778 | 0.4348 | 0.8892 | 0.5294 | 0.6389 | 0.0020 | 0.0004 | 352 |
| cicids2017 | nisq_preset | 168 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.8300 | validation_f1_max | 0.9473 | 0.3043 | 0.3889 | 0.3415 | 0.8808 | 0.2289 | 0.6783 | 126.3469 | 1.0304 | 24 |
| cicids2017 | nisq_preset | 168 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9668 | 1.0000 | 0.0556 | 0.1053 | 0.6666 | 0.5532 | 0.5278 | 0.0020 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 168 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9766 | 0.7143 | 0.5556 | 0.6250 | 0.9133 | 0.6437 | 0.7737 | 0.0019 | 0.0004 | 352 |
| nsl_kdd | nisq_preset | 7 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6816 | 0.9479 | 0.5433 | 0.6907 | 0.8718 | 0.9277 | 0.7434 | 0.0021 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 7 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6934 | 0.8973 | 0.6000 | 0.7191 | 0.8581 | 0.9202 | 0.7350 | 0.1822 | 0.0346 | 17470 |
| nsl_kdd | nisq_preset | 7 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7188 | 0.9442 | 0.6060 | 0.7382 | 0.7396 | 0.8860 | 0.7691 | 0.0032 | 0.0008 | 1000 |
| nsl_kdd | nisq_preset | 7 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7695 | 0.9429 | 0.6896 | 0.7966 | 0.9056 | 0.9415 | 0.8052 | 0.0214 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 7 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7656 | 0.9119 | 0.7104 | 0.7987 | 0.8499 | 0.9119 | 0.7903 | 0.1893 | 0.0347 | 20330 |
| nsl_kdd | nisq_preset | 7 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7461 | 0.9116 | 0.6776 | 0.7774 | 0.8111 | 0.9066 | 0.7767 | 0.0038 | 0.0011 | 1279 |
| nsl_kdd | nisq_preset | 7 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.4500 | validation_f1_max | 0.8223 | 0.8885 | 0.8328 | 0.8598 | 0.8704 | 0.9007 | 0.8175 | 134.3095 | 1.1209 | 32 |
| nsl_kdd | nisq_preset | 7 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6895 | 0.9231 | 0.5731 | 0.7072 | 0.8847 | 0.9296 | 0.7414 | 0.0019 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 7 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6738 | 0.9615 | 0.5224 | 0.6770 | 0.7889 | 0.9025 | 0.7414 | 0.0030 | 0.0008 | 1000 |
| nsl_kdd | nisq_preset | 21 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6504 | 0.8750 | 0.5433 | 0.6703 | 0.8306 | 0.9080 | 0.6982 | 0.0019 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 21 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6777 | 0.8632 | 0.6030 | 0.7100 | 0.8421 | 0.9090 | 0.7111 | 0.1856 | 0.0239 | 14116 |
| nsl_kdd | nisq_preset | 21 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6543 | 0.9072 | 0.5254 | 0.6654 | 0.7268 | 0.8762 | 0.7118 | 0.0027 | 0.0007 | 865 |
| nsl_kdd | nisq_preset | 21 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.5918 | 0.8938 | 0.4269 | 0.5778 | 0.8505 | 0.9109 | 0.6654 | 0.0347 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 21 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6465 | 0.8348 | 0.5731 | 0.6796 | 0.8010 | 0.8759 | 0.6792 | 0.2030 | 0.0339 | 15794 |
| nsl_kdd | nisq_preset | 21 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7441 | 0.8696 | 0.7164 | 0.7856 | 0.8031 | 0.8676 | 0.7565 | 0.0044 | 0.0012 | 982 |
| nsl_kdd | nisq_preset | 21 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.5800 | validation_f1_max | 0.5508 | 1.0000 | 0.3134 | 0.4773 | 0.8303 | 0.8999 | 0.6567 | 130.6061 | 1.1261 | 32 |
| nsl_kdd | nisq_preset | 21 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6953 | 0.8978 | 0.6030 | 0.7214 | 0.8437 | 0.9158 | 0.7365 | 0.0017 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 21 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6875 | 0.9581 | 0.5463 | 0.6958 | 0.7854 | 0.8976 | 0.7505 | 0.0027 | 0.0007 | 820 |
| nsl_kdd | nisq_preset | 42 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6699 | 0.9663 | 0.5134 | 0.6706 | 0.8379 | 0.9116 | 0.7398 | 0.0018 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 42 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6758 | 0.9043 | 0.5642 | 0.6949 | 0.8612 | 0.9176 | 0.7256 | 0.1906 | 0.0338 | 14864 |
| nsl_kdd | nisq_preset | 42 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6504 | 0.9756 | 0.4776 | 0.6413 | 0.6955 | 0.8665 | 0.7275 | 0.0030 | 0.0008 | 946 |
| nsl_kdd | nisq_preset | 42 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7480 | 0.9402 | 0.6567 | 0.7733 | 0.8827 | 0.9314 | 0.7888 | 0.0336 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 42 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6973 | 0.9286 | 0.5821 | 0.7156 | 0.8578 | 0.9148 | 0.7487 | 0.1868 | 0.0336 | 19042 |
| nsl_kdd | nisq_preset | 42 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7441 | 0.9359 | 0.6537 | 0.7698 | 0.8035 | 0.8916 | 0.7845 | 0.0033 | 0.0008 | 1036 |
| nsl_kdd | nisq_preset | 42 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.4700 | validation_f1_max | 0.8301 | 0.8163 | 0.9552 | 0.8803 | 0.7292 | 0.7897 | 0.7742 | 139.4466 | 1.1333 | 32 |
| nsl_kdd | nisq_preset | 42 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6738 | 0.9421 | 0.5343 | 0.6819 | 0.8536 | 0.9172 | 0.7361 | 0.0019 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 42 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6602 | 0.9600 | 0.5015 | 0.6588 | 0.7709 | 0.8861 | 0.7310 | 0.0028 | 0.0008 | 892 |
| nsl_kdd | nisq_preset | 84 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6445 | 0.9422 | 0.4866 | 0.6417 | 0.8555 | 0.9201 | 0.7150 | 0.0020 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 84 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6699 | 0.9069 | 0.5522 | 0.6865 | 0.8703 | 0.9242 | 0.7224 | 0.1852 | 0.0232 | 15916 |
| nsl_kdd | nisq_preset | 84 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6445 | 0.9371 | 0.4896 | 0.6431 | 0.7659 | 0.8894 | 0.7137 | 0.0030 | 0.0008 | 946 |
| nsl_kdd | nisq_preset | 84 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7344 | 0.9198 | 0.6507 | 0.7622 | 0.8787 | 0.9240 | 0.7717 | 0.0328 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 84 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6719 | 0.8813 | 0.5761 | 0.6968 | 0.8584 | 0.9113 | 0.7146 | 0.1876 | 0.0338 | 19274 |
| nsl_kdd | nisq_preset | 84 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.5742 | 0.9091 | 0.3881 | 0.5439 | 0.7773 | 0.8828 | 0.6573 | 0.0037 | 0.0010 | 1180 |
| nsl_kdd | nisq_preset | 84 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.4400 | validation_f1_max | 0.8047 | 0.8827 | 0.8090 | 0.8442 | 0.8594 | 0.9045 | 0.8028 | 138.5828 | 1.1391 | 32 |
| nsl_kdd | nisq_preset | 84 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7012 | 0.9333 | 0.5851 | 0.7193 | 0.8631 | 0.9218 | 0.7530 | 0.0021 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 84 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6973 | 0.9286 | 0.5821 | 0.7156 | 0.8486 | 0.9151 | 0.7487 | 0.0028 | 0.0008 | 883 |
| nsl_kdd | nisq_preset | 168 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6582 | 0.9598 | 0.4985 | 0.6562 | 0.8563 | 0.9189 | 0.7295 | 0.0020 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 168 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6602 | 0.9005 | 0.5403 | 0.6754 | 0.8643 | 0.9120 | 0.7137 | 0.1942 | 0.0344 | 14564 |
| nsl_kdd | nisq_preset | 168 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6387 | 0.9573 | 0.4687 | 0.6293 | 0.7473 | 0.8781 | 0.7146 | 0.0028 | 0.0006 | 757 |
| nsl_kdd | nisq_preset | 168 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.4980 | 0.9239 | 0.2537 | 0.3981 | 0.8772 | 0.9199 | 0.6071 | 0.0260 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 168 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.5957 | 0.9051 | 0.4269 | 0.5801 | 0.8681 | 0.9091 | 0.6711 | 0.1860 | 0.0339 | 15880 |
| nsl_kdd | nisq_preset | 168 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7383 | 0.9036 | 0.6716 | 0.7705 | 0.8461 | 0.8645 | 0.7680 | 0.0044 | 0.0011 | 1018 |
| nsl_kdd | nisq_preset | 168 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.4700 | validation_f1_max | 0.5156 | 0.7771 | 0.3642 | 0.4959 | 0.7619 | 0.8032 | 0.5832 | 139.5151 | 1.1517 | 32 |
| nsl_kdd | nisq_preset | 168 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6504 | 0.9483 | 0.4925 | 0.6483 | 0.8814 | 0.9316 | 0.7208 | 0.0019 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 168 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6328 | 0.9682 | 0.4537 | 0.6179 | 0.6915 | 0.8633 | 0.7127 | 0.0029 | 0.0006 | 712 |
| cicids2017 | scaled_preset | 7 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9717 | 1.0000 | 0.2162 | 0.3556 | 0.5467 | 0.4272 | 0.6081 | 0.0021 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 7 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9932 | 0.8947 | 0.9189 | 0.9067 | 0.9924 | 0.8585 | 0.9574 | 0.1991 | 0.0339 | 8752 |
| cicids2017 | scaled_preset | 7 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 0.9375 | 0.4054 | 0.5660 | 0.8858 | 0.5069 | 0.7022 | 0.0050 | 0.0010 | 559 |
| cicids2017 | scaled_preset | 7 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2973 | 0.4583 | 0.8510 | 0.4596 | 0.6486 | 0.0022 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 7 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9893 | 0.8250 | 0.8919 | 0.8571 | 0.9907 | 0.8464 | 0.9424 | 0.2276 | 0.0348 | 8526 |
| cicids2017 | scaled_preset | 7 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9756 | 0.8333 | 0.4054 | 0.5455 | 0.8808 | 0.4946 | 0.7012 | 0.0078 | 0.0013 | 559 |
| cicids2017 | scaled_preset | 7 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.8200 | validation_f1_max | 0.9453 | 0.2564 | 0.2703 | 0.2632 | 0.7460 | 0.1957 | 0.6204 | 244.0772 | 2.1045 | 24 |
| cicids2017 | scaled_preset | 7 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9717 | 1.0000 | 0.2162 | 0.3556 | 0.5473 | 0.4273 | 0.6081 | 0.0019 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 7 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 0.9375 | 0.4054 | 0.5660 | 0.8892 | 0.5087 | 0.7022 | 0.0047 | 0.0009 | 532 |
| cicids2017 | scaled_preset | 21 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9717 | 1.0000 | 0.2162 | 0.3556 | 0.5531 | 0.4649 | 0.6081 | 0.0008 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 21 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9990 | 1.0000 | 0.9730 | 0.9863 | 0.9972 | 0.9783 | 0.9865 | 0.2096 | 0.0349 | 7764 |
| cicids2017 | scaled_preset | 21 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4595 | 0.6296 | 0.8846 | 0.5241 | 0.7297 | 0.0048 | 0.0010 | 595 |
| cicids2017 | scaled_preset | 21 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9756 | 1.0000 | 0.3243 | 0.4898 | 0.8895 | 0.5174 | 0.6622 | 0.0023 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 21 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9980 | 0.9730 | 0.9730 | 0.9730 | 0.9976 | 0.9758 | 0.9860 | 0.2140 | 0.0347 | 6862 |
| cicids2017 | scaled_preset | 21 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9795 | 0.9444 | 0.4595 | 0.6182 | 0.8827 | 0.5126 | 0.7292 | 0.0059 | 0.0012 | 487 |
| cicids2017 | scaled_preset | 21 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.3500 | validation_f1_max | 0.9189 | 0.2125 | 0.4595 | 0.2906 | 0.8708 | 0.1554 | 0.6978 | 257.9242 | 2.1158 | 24 |
| cicids2017 | scaled_preset | 21 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9717 | 1.0000 | 0.2162 | 0.3556 | 0.5532 | 0.4540 | 0.6081 | 0.0022 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 21 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4595 | 0.6296 | 0.8991 | 0.5342 | 0.7297 | 0.0046 | 0.0010 | 559 |
| cicids2017 | scaled_preset | 42 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9697 | 0.8750 | 0.1892 | 0.3111 | 0.4744 | 0.3597 | 0.5941 | 0.0009 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 42 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9932 | 0.9688 | 0.8378 | 0.8986 | 0.9768 | 0.8704 | 0.9184 | 0.2106 | 0.0242 | 6860 |
| cicids2017 | scaled_preset | 42 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 1.0000 | 0.3784 | 0.5490 | 0.8777 | 0.4590 | 0.6892 | 0.0047 | 0.0010 | 559 |
| cicids2017 | scaled_preset | 42 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9717 | 0.9000 | 0.2432 | 0.3830 | 0.8626 | 0.4320 | 0.6211 | 0.0019 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 42 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9922 | 0.9394 | 0.8378 | 0.8857 | 0.9708 | 0.8740 | 0.9179 | 0.2087 | 0.0342 | 6972 |
| cicids2017 | scaled_preset | 42 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9736 | 0.8125 | 0.3514 | 0.4906 | 0.8864 | 0.4322 | 0.6742 | 0.0044 | 0.0009 | 505 |
| cicids2017 | scaled_preset | 42 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.2400 | validation_f1_max | 0.9414 | 0.2745 | 0.3784 | 0.3182 | 0.8071 | 0.4099 | 0.6704 | 252.8690 | 2.0555 | 24 |
| cicids2017 | scaled_preset | 42 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9678 | 0.8333 | 0.1351 | 0.2326 | 0.4750 | 0.3582 | 0.5671 | 0.0019 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 42 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 1.0000 | 0.3784 | 0.5490 | 0.8885 | 0.4657 | 0.6892 | 0.0044 | 0.0009 | 523 |
| cicids2017 | scaled_preset | 84 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9658 | 0.7500 | 0.0811 | 0.1463 | 0.5281 | 0.3884 | 0.5400 | 0.0008 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 84 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9932 | 0.9688 | 0.8378 | 0.8986 | 0.9952 | 0.9032 | 0.9184 | 0.2307 | 0.0342 | 7038 |
| cicids2017 | scaled_preset | 84 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 1.0000 | 0.3784 | 0.5490 | 0.8727 | 0.4929 | 0.6892 | 0.0052 | 0.0011 | 649 |
| cicids2017 | scaled_preset | 84 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9688 | 1.0000 | 0.1351 | 0.2381 | 0.8797 | 0.4664 | 0.5676 | 0.0020 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 84 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9932 | 0.9688 | 0.8378 | 0.8986 | 0.9842 | 0.8662 | 0.9184 | 0.3268 | 0.0338 | 7084 |
| cicids2017 | scaled_preset | 84 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9746 | 0.9231 | 0.3243 | 0.4800 | 0.8084 | 0.4232 | 0.6617 | 0.0072 | 0.0014 | 577 |
| cicids2017 | scaled_preset | 84 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.4900 | validation_f1_max | 0.9150 | 0.1951 | 0.4324 | 0.2689 | 0.8244 | 0.3451 | 0.6828 | 269.0037 | 2.0600 | 24 |
| cicids2017 | scaled_preset | 84 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9658 | 0.7500 | 0.0811 | 0.1463 | 0.5366 | 0.3873 | 0.5400 | 0.0019 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 84 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 1.0000 | 0.3784 | 0.5490 | 0.8780 | 0.4799 | 0.6892 | 0.0049 | 0.0010 | 595 |
| cicids2017 | scaled_preset | 168 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9736 | 1.0000 | 0.2703 | 0.4255 | 0.5960 | 0.5300 | 0.6351 | 0.0008 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 168 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9902 | 1.0000 | 0.7297 | 0.8438 | 0.9967 | 0.9743 | 0.8649 | 0.2163 | 0.0338 | 7748 |
| cicids2017 | scaled_preset | 168 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4595 | 0.6296 | 0.9031 | 0.5789 | 0.7297 | 0.0043 | 0.0009 | 478 |
| cicids2017 | scaled_preset | 168 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9736 | 1.0000 | 0.2703 | 0.4255 | 0.9021 | 0.5774 | 0.6351 | 0.0017 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 168 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9951 | 1.0000 | 0.8649 | 0.9275 | 0.9971 | 0.9703 | 0.9324 | 0.2104 | 0.0231 | 7394 |
| cicids2017 | scaled_preset | 168 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4595 | 0.6296 | 0.9006 | 0.5804 | 0.7297 | 0.0070 | 0.0013 | 559 |
| cicids2017 | scaled_preset | 168 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.6500 | validation_f1_max | 0.9463 | 0.3333 | 0.4865 | 0.3956 | 0.8957 | 0.3007 | 0.7250 | 261.0938 | 2.0912 | 24 |
| cicids2017 | scaled_preset | 168 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9736 | 1.0000 | 0.2703 | 0.4255 | 0.5963 | 0.5301 | 0.6351 | 0.0019 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 168 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4595 | 0.6296 | 0.9041 | 0.5796 | 0.7297 | 0.0043 | 0.0009 | 496 |
| nsl_kdd | scaled_preset | 7 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6562 | 0.8997 | 0.5350 | 0.6710 | 0.8414 | 0.9112 | 0.7109 | 0.0014 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 7 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6709 | 0.8939 | 0.5648 | 0.6922 | 0.8444 | 0.8950 | 0.7187 | 0.2144 | 0.0339 | 26920 |
| nsl_kdd | scaled_preset | 7 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6758 | 0.9291 | 0.5469 | 0.6886 | 0.7032 | 0.8671 | 0.7338 | 0.0127 | 0.0036 | 1666 |
| nsl_kdd | scaled_preset | 7 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.5850 | 0.8994 | 0.4128 | 0.5659 | 0.8635 | 0.9125 | 0.6625 | 0.0023 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 7 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6387 | 0.8971 | 0.5067 | 0.6476 | 0.8373 | 0.8982 | 0.6981 | 0.2199 | 0.0337 | 32806 |
| nsl_kdd | scaled_preset | 7 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7227 | 0.9143 | 0.6364 | 0.7504 | 0.8131 | 0.8954 | 0.7615 | 0.0156 | 0.0045 | 2215 |
| nsl_kdd | scaled_preset | 7 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.4500 | validation_f1_max | 0.7920 | 0.8817 | 0.7884 | 0.8324 | 0.8730 | 0.9149 | 0.7936 | 264.0495 | 2.2661 | 32 |
| nsl_kdd | scaled_preset | 7 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6807 | 0.9365 | 0.5499 | 0.6930 | 0.8632 | 0.9222 | 0.7396 | 0.0020 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 7 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6455 | 0.9639 | 0.4769 | 0.6381 | 0.7331 | 0.8791 | 0.7215 | 0.0094 | 0.0024 | 1567 |
| nsl_kdd | scaled_preset | 21 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6523 | 0.9178 | 0.5156 | 0.6603 | 0.8404 | 0.9116 | 0.7139 | 0.0010 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 21 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7061 | 0.9469 | 0.5842 | 0.7226 | 0.8744 | 0.9287 | 0.7609 | 0.2373 | 0.0395 | 27420 |
| nsl_kdd | scaled_preset | 21 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6533 | 0.9158 | 0.5186 | 0.6622 | 0.7179 | 0.8699 | 0.7140 | 0.0090 | 0.0024 | 1558 |
| nsl_kdd | scaled_preset | 21 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.5449 | 0.9680 | 0.3159 | 0.4764 | 0.8879 | 0.9361 | 0.6481 | 0.0022 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 21 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6680 | 0.8931 | 0.5604 | 0.6886 | 0.8585 | 0.9114 | 0.7164 | 0.2217 | 0.0341 | 34484 |
| nsl_kdd | scaled_preset | 21 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7646 | 0.9011 | 0.7198 | 0.8003 | 0.8300 | 0.9087 | 0.7848 | 0.0114 | 0.0030 | 1990 |
| nsl_kdd | scaled_preset | 21 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.4000 | validation_f1_max | 0.7441 | 0.8425 | 0.7496 | 0.7934 | 0.8258 | 0.8675 | 0.7417 | 275.9339 | 2.3204 | 32 |
| nsl_kdd | scaled_preset | 21 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6895 | 0.9608 | 0.5484 | 0.6983 | 0.8606 | 0.9219 | 0.7530 | 0.0022 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 21 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6504 | 0.9563 | 0.4888 | 0.6469 | 0.7627 | 0.8895 | 0.7232 | 0.0089 | 0.0025 | 1540 |
| nsl_kdd | scaled_preset | 42 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6973 | 0.9093 | 0.5976 | 0.7212 | 0.8397 | 0.9132 | 0.7422 | 0.0010 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 42 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6748 | 0.9043 | 0.5633 | 0.6942 | 0.8346 | 0.9024 | 0.7250 | 0.2160 | 0.0342 | 25142 |
| nsl_kdd | scaled_preset | 42 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6699 | 0.9071 | 0.5529 | 0.6870 | 0.7270 | 0.8726 | 0.7226 | 0.0078 | 0.0023 | 1405 |
| nsl_kdd | scaled_preset | 42 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7539 | 0.9052 | 0.6975 | 0.7879 | 0.8509 | 0.9089 | 0.7793 | 0.0020 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 42 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6328 | 0.8438 | 0.5395 | 0.6582 | 0.8151 | 0.8858 | 0.6748 | 0.2105 | 0.1134 | 30340 |
| nsl_kdd | scaled_preset | 42 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.5547 | 0.9352 | 0.3443 | 0.5033 | 0.7764 | 0.8848 | 0.6495 | 0.0101 | 0.0029 | 1873 |
| nsl_kdd | scaled_preset | 42 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.5300 | validation_f1_max | 0.5371 | 0.9852 | 0.2981 | 0.4577 | 0.8571 | 0.9223 | 0.6448 | 266.2737 | 2.2712 | 32 |
| nsl_kdd | scaled_preset | 42 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7031 | 0.9087 | 0.6080 | 0.7286 | 0.8533 | 0.9166 | 0.7460 | 0.0021 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 42 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6865 | 0.8959 | 0.5902 | 0.7116 | 0.7644 | 0.8740 | 0.7299 | 0.0079 | 0.0022 | 1369 |
| nsl_kdd | scaled_preset | 84 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6357 | 0.9627 | 0.4620 | 0.6244 | 0.8230 | 0.9031 | 0.7140 | 0.0010 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 84 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7129 | 0.8839 | 0.6468 | 0.7470 | 0.8538 | 0.9141 | 0.7427 | 0.2208 | 0.0235 | 31140 |
| nsl_kdd | scaled_preset | 84 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6855 | 0.9486 | 0.5499 | 0.6962 | 0.7709 | 0.8955 | 0.7466 | 0.0098 | 0.0025 | 1666 |
| nsl_kdd | scaled_preset | 84 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7441 | 0.9575 | 0.6379 | 0.7657 | 0.8749 | 0.9316 | 0.7920 | 0.0021 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 84 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7412 | 0.8830 | 0.6975 | 0.7794 | 0.8430 | 0.9022 | 0.7609 | 0.2040 | 0.0340 | 35512 |
| nsl_kdd | scaled_preset | 84 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7471 | 0.8902 | 0.7004 | 0.7840 | 0.8210 | 0.9082 | 0.7681 | 0.0109 | 0.0030 | 1954 |
| nsl_kdd | scaled_preset | 84 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.5000 | validation_f1_max | 0.6611 | 0.9355 | 0.5186 | 0.6673 | 0.8715 | 0.9244 | 0.7253 | 272.4809 | 2.2500 | 32 |
| nsl_kdd | scaled_preset | 84 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6865 | 0.9557 | 0.5469 | 0.6957 | 0.8666 | 0.9254 | 0.7494 | 0.0021 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 84 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6592 | 0.9574 | 0.5022 | 0.6588 | 0.7399 | 0.8794 | 0.7299 | 0.0095 | 0.0024 | 1540 |
| nsl_kdd | scaled_preset | 168 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6494 | 0.9382 | 0.4978 | 0.6504 | 0.8428 | 0.9112 | 0.7177 | 0.0010 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 168 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6631 | 0.9528 | 0.5112 | 0.6654 | 0.8386 | 0.9110 | 0.7315 | 0.2176 | 0.0334 | 30270 |
| nsl_kdd | scaled_preset | 168 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6455 | 0.9118 | 0.5082 | 0.6526 | 0.6799 | 0.8556 | 0.7074 | 0.0092 | 0.0025 | 1576 |
| nsl_kdd | scaled_preset | 168 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6221 | 0.9610 | 0.4411 | 0.6047 | 0.8839 | 0.9318 | 0.7036 | 0.0020 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 168 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6562 | 0.8958 | 0.5380 | 0.6723 | 0.8160 | 0.8953 | 0.7095 | 0.3129 | 0.0335 | 35310 |
| nsl_kdd | scaled_preset | 168 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7080 | 0.8974 | 0.6259 | 0.7375 | 0.7617 | 0.8813 | 0.7450 | 0.0109 | 0.0031 | 1999 |
| nsl_kdd | scaled_preset | 168 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.2300 | validation_f1_max | 0.8203 | 0.8565 | 0.8718 | 0.8641 | 0.8423 | 0.8729 | 0.7971 | 268.7075 | 2.2365 | 32 |
| nsl_kdd | scaled_preset | 168 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6523 | 0.9513 | 0.4948 | 0.6510 | 0.8512 | 0.9114 | 0.7233 | 0.0024 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 168 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6240 | 0.9767 | 0.4367 | 0.6035 | 0.7859 | 0.8967 | 0.7084 | 0.0113 | 0.0025 | 1585 |

## Resultados Agregados Mean ± Std

Descricao:
Agregacao final por `dataset`, `regime` e `pipeline`, com media, desvio e contagem de seeds.

Fonte: `results/final_submission_runs/aggregated_results.csv`

| dataset | regime | pipeline | display_name | group | accuracy_mean | accuracy_std | n_runs | precision_mean | precision_std | precision_count | recall_mean | recall_std | recall_count | f1_mean | f1_std | f1_count | roc_auc_mean | roc_auc_std | roc_auc_count | pr_auc_mean | pr_auc_std | pr_auc_count | balanced_accuracy_mean | balanced_accuracy_std | balanced_accuracy_count | train_time_seconds_mean | train_time_seconds_std | train_time_seconds_count | inference_time_seconds_mean | inference_time_seconds_std | inference_time_seconds_count | num_parameters_mean | num_parameters_std | num_parameters_count | accuracy_mean_std | precision_mean_std | recall_mean_std | f1_mean_std | roc_auc_mean_std | pr_auc_mean_std | balanced_accuracy_mean_std |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.9910 | 0.0063 | 5 | 0.9067 | 0.1088 | 5 | 0.8444 | 0.1438 | 5 | 0.8654 | 0.0970 | 5 | 0.9524 | 0.0658 | 5 | 0.8584 | 0.1308 | 5 | 0.9204 | 0.0717 | 5 | 0.1895 | 0.0069 | 5 | 0.0342 | 0.0005 | 5 | 5338.0000 | 192.6032 | 5 | 0.9910 ± 0.0063 | 0.9067 ± 0.1088 | 0.8444 ± 0.1438 | 0.8654 ± 0.0970 | 0.9524 ± 0.0658 | 0.8584 ± 0.1308 | 0.9204 ± 0.0717 |
| cicids2017 | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.9875 | 0.0080 | 5 | 0.8756 | 0.1461 | 5 | 0.7778 | 0.1712 | 5 | 0.8092 | 0.1281 | 5 | 0.9551 | 0.0587 | 5 | 0.8292 | 0.1299 | 5 | 0.8865 | 0.0855 | 5 | 0.1816 | 0.0094 | 5 | 0.0321 | 0.0045 | 5 | 5493.2000 | 263.7787 | 5 | 0.9875 ± 0.0080 | 0.8756 ± 0.1461 | 0.7778 ± 0.1712 | 0.8092 ± 0.1281 | 0.9551 ± 0.0587 | 0.8292 ± 0.1299 | 0.8865 ± 0.0855 |
| cicids2017 | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.9785 | 0.0037 | 5 | 0.9040 | 0.1171 | 5 | 0.4556 | 0.1326 | 5 | 0.5891 | 0.1081 | 5 | 0.8903 | 0.0194 | 5 | 0.5639 | 0.0766 | 5 | 0.7266 | 0.0653 | 5 | 0.0017 | 0.0001 | 5 | 0.0004 | 0.0000 | 5 | 330.4000 | 30.2539 | 5 | 0.9785 ± 0.0037 | 0.9040 ± 0.1171 | 0.4556 ± 0.1326 | 0.5891 ± 0.1081 | 0.8903 ± 0.0194 | 0.5639 ± 0.0766 | 0.7266 ± 0.0653 |
| cicids2017 | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.9789 | 0.0035 | 5 | 0.9778 | 0.0497 | 5 | 0.4111 | 0.1009 | 5 | 0.5723 | 0.0997 | 5 | 0.8840 | 0.0151 | 5 | 0.5401 | 0.0670 | 5 | 0.7054 | 0.0504 | 5 | 0.0022 | 0.0002 | 5 | 0.0004 | 0.0000 | 5 | 328.6000 | 24.3167 | 5 | 0.9789 ± 0.0035 | 0.9778 ± 0.0497 | 0.4111 ± 0.1009 | 0.5723 ± 0.0997 | 0.8840 ± 0.0151 | 0.5401 ± 0.0670 | 0.7054 ± 0.0504 |
| cicids2017 | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 0.9781 | 0.0029 | 5 | 0.9316 | 0.1027 | 5 | 0.4222 | 0.1152 | 5 | 0.5678 | 0.0983 | 5 | 0.8873 | 0.0211 | 5 | 0.5610 | 0.0812 | 5 | 0.7103 | 0.0567 | 5 | 0.0017 | 0.0001 | 5 | 0.0004 | 0.0000 | 5 | 350.2000 | 39.9462 | 5 | 0.9781 ± 0.0029 | 0.9316 ± 0.1027 | 0.4222 ± 0.1152 | 0.5678 ± 0.0983 | 0.8873 ± 0.0211 | 0.5610 ± 0.0812 | 0.7103 ± 0.0567 |
| cicids2017 | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.9145 | 0.0864 | 5 | 0.3341 | 0.1832 | 5 | 0.5000 | 0.2222 | 5 | 0.3490 | 0.1101 | 5 | 0.8792 | 0.0207 | 5 | 0.3519 | 0.1553 | 5 | 0.7148 | 0.0646 | 5 | 128.7318 | 1.9838 | 5 | 1.0439 | 0.0092 | 5 | 24.0000 | 0.0000 | 5 | 0.9145 ± 0.0864 | 0.3341 ± 0.1832 | 0.5000 ± 0.2222 | 0.3490 ± 0.1101 | 0.8792 ± 0.0207 | 0.3519 ± 0.1553 | 0.7148 ± 0.0646 |
| cicids2017 | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.9703 | 0.0029 | 5 | 1.0000 | 0.0000 | 5 | 0.1556 | 0.0824 | 5 | 0.2623 | 0.1218 | 5 | 0.5982 | 0.0727 | 5 | 0.5132 | 0.0740 | 5 | 0.5778 | 0.0412 | 5 | 0.0019 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.9703 ± 0.0029 | 1.0000 ± 0.0000 | 0.1556 ± 0.0824 | 0.2623 ± 0.1218 | 0.5982 ± 0.0727 | 0.5132 ± 0.0740 | 0.5778 ± 0.0412 |
| cicids2017 | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.9703 | 0.0029 | 5 | 1.0000 | 0.0000 | 5 | 0.1556 | 0.0824 | 5 | 0.2623 | 0.1218 | 5 | 0.5982 | 0.0731 | 5 | 0.5136 | 0.0743 | 5 | 0.5778 | 0.0412 | 5 | 0.0017 | 0.0003 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.9703 ± 0.0029 | 1.0000 ± 0.0000 | 0.1556 ± 0.0824 | 0.2623 ± 0.1218 | 0.5982 ± 0.0731 | 0.5136 ± 0.0743 | 0.5778 ± 0.0412 |
| cicids2017 | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.9703 | 0.0061 | 5 | 0.8000 | 0.4472 | 5 | 0.1556 | 0.1730 | 5 | 0.2413 | 0.2347 | 5 | 0.8824 | 0.0293 | 5 | 0.5526 | 0.0807 | 5 | 0.5778 | 0.0865 | 5 | 0.0325 | 0.0062 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.9703 ± 0.0061 | 0.8000 ± 0.4472 | 0.1556 ± 0.1730 | 0.2413 ± 0.2347 | 0.8824 ± 0.0293 | 0.5526 ± 0.0807 | 0.5778 ± 0.0865 |
| cicids2017 | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.9936 | 0.0033 | 5 | 0.9412 | 0.0684 | 5 | 0.8811 | 0.0560 | 5 | 0.9084 | 0.0441 | 5 | 0.9881 | 0.0111 | 5 | 0.9065 | 0.0616 | 5 | 0.9394 | 0.0280 | 5 | 0.2375 | 0.0504 | 5 | 0.0321 | 0.0050 | 5 | 7367.6000 | 677.3380 | 5 | 0.9936 ± 0.0033 | 0.9412 ± 0.0684 | 0.8811 ± 0.0560 | 0.9084 ± 0.0441 | 0.9881 ± 0.0111 | 0.9065 ± 0.0616 | 0.9394 ± 0.0280 |
| cicids2017 | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.9938 | 0.0032 | 5 | 0.9664 | 0.0430 | 5 | 0.8595 | 0.0924 | 5 | 0.9068 | 0.0511 | 5 | 0.9917 | 0.0085 | 5 | 0.9169 | 0.0566 | 5 | 0.9291 | 0.0460 | 5 | 0.2133 | 0.0116 | 5 | 0.0322 | 0.0045 | 5 | 7632.4000 | 747.3452 | 5 | 0.9938 ± 0.0032 | 0.9664 ± 0.0430 | 0.8595 ± 0.0924 | 0.9068 ± 0.0511 | 0.9917 ± 0.0085 | 0.9169 ± 0.0566 | 0.9291 ± 0.0460 |
| cicids2017 | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.9787 | 0.0016 | 5 | 0.9875 | 0.0280 | 5 | 0.4162 | 0.0410 | 5 | 0.5847 | 0.0416 | 5 | 0.8918 | 0.0101 | 5 | 0.5136 | 0.0454 | 5 | 0.7080 | 0.0205 | 5 | 0.0046 | 0.0002 | 5 | 0.0009 | 0.0001 | 5 | 541.0000 | 37.6497 | 5 | 0.9787 ± 0.0016 | 0.9875 ± 0.0280 | 0.4162 ± 0.0410 | 0.5847 ± 0.0416 | 0.8918 ± 0.0101 | 0.5136 ± 0.0454 | 0.7080 ± 0.0205 |
| cicids2017 | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 0.9787 | 0.0016 | 5 | 0.9875 | 0.0280 | 5 | 0.4162 | 0.0410 | 5 | 0.5847 | 0.0416 | 5 | 0.8848 | 0.0115 | 5 | 0.5124 | 0.0442 | 5 | 0.7080 | 0.0205 | 5 | 0.0048 | 0.0003 | 5 | 0.0010 | 0.0001 | 5 | 568.0000 | 62.3538 | 5 | 0.9787 ± 0.0016 | 0.9875 ± 0.0280 | 0.4162 ± 0.0410 | 0.5847 ± 0.0416 | 0.8848 ± 0.0115 | 0.5124 ± 0.0442 | 0.7080 ± 0.0205 |
| cicids2017 | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.9768 | 0.0030 | 5 | 0.9027 | 0.0784 | 5 | 0.4000 | 0.0616 | 5 | 0.5528 | 0.0696 | 5 | 0.8718 | 0.0363 | 5 | 0.4886 | 0.0642 | 5 | 0.6992 | 0.0311 | 5 | 0.0065 | 0.0014 | 5 | 0.0012 | 0.0002 | 5 | 537.4000 | 39.0231 | 5 | 0.9768 ± 0.0030 | 0.9027 ± 0.0784 | 0.4000 ± 0.0616 | 0.5528 ± 0.0696 | 0.8718 ± 0.0363 | 0.4886 ± 0.0642 | 0.6992 ± 0.0311 |
| cicids2017 | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.9729 | 0.0027 | 5 | 0.9800 | 0.0447 | 5 | 0.2541 | 0.0730 | 5 | 0.3989 | 0.0983 | 5 | 0.8770 | 0.0205 | 5 | 0.4906 | 0.0575 | 5 | 0.6269 | 0.0365 | 5 | 0.0020 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.9729 ± 0.0027 | 0.9800 ± 0.0447 | 0.2541 ± 0.0730 | 0.3989 ± 0.0983 | 0.8770 ± 0.0205 | 0.4906 ± 0.0575 | 0.6269 ± 0.0365 |
| cicids2017 | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.9705 | 0.0030 | 5 | 0.9250 | 0.1118 | 5 | 0.1946 | 0.0700 | 5 | 0.3188 | 0.1048 | 5 | 0.5397 | 0.0442 | 5 | 0.4340 | 0.0668 | 5 | 0.5971 | 0.0352 | 5 | 0.0011 | 0.0006 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.9705 ± 0.0030 | 0.9250 ± 0.1118 | 0.1946 ± 0.0700 | 0.3188 ± 0.1048 | 0.5397 ± 0.0442 | 0.4340 ± 0.0668 | 0.5971 ± 0.0352 |
| cicids2017 | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.9334 | 0.0152 | 5 | 0.2544 | 0.0546 | 5 | 0.4054 | 0.0855 | 5 | 0.3073 | 0.0539 | 5 | 0.8288 | 0.0583 | 5 | 0.2814 | 0.1051 | 5 | 0.6793 | 0.0387 | 5 | 256.9936 | 9.2974 | 5 | 2.0854 | 0.0267 | 5 | 24.0000 | 0.0000 | 5 | 0.9334 ± 0.0152 | 0.2544 ± 0.0546 | 0.4054 ± 0.0855 | 0.3073 ± 0.0539 | 0.8288 ± 0.0583 | 0.2814 ± 0.1051 | 0.6793 ± 0.0387 |
| cicids2017 | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.9701 | 0.0032 | 5 | 0.9167 | 0.1179 | 5 | 0.1838 | 0.0750 | 5 | 0.3031 | 0.1119 | 5 | 0.5417 | 0.0437 | 5 | 0.4314 | 0.0662 | 5 | 0.5917 | 0.0378 | 5 | 0.0019 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.9701 ± 0.0032 | 0.9167 ± 0.1179 | 0.1838 ± 0.0750 | 0.3031 ± 0.1119 | 0.5417 ± 0.0437 | 0.4314 ± 0.0662 | 0.5917 ± 0.0378 |
| nsl_kdd | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.7094 | 0.0756 | 5 | 0.9060 | 0.0238 | 5 | 0.6215 | 0.1325 | 5 | 0.7294 | 0.1039 | 5 | 0.8082 | 0.0247 | 5 | 0.8826 | 0.0174 | 5 | 0.7486 | 0.0521 | 5 | 0.0039 | 0.0005 | 5 | 0.0010 | 0.0001 | 5 | 1099.0000 | 125.6782 | 5 | 0.7094 ± 0.0756 | 0.9060 ± 0.0238 | 0.6215 ± 0.1325 | 0.7294 ± 0.1039 | 0.8082 ± 0.0247 | 0.8826 ± 0.0174 | 0.7486 ± 0.0521 |
| nsl_kdd | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.7047 | 0.1573 | 5 | 0.8729 | 0.0850 | 5 | 0.6549 | 0.2944 | 5 | 0.7115 | 0.2058 | 5 | 0.8102 | 0.0620 | 5 | 0.8596 | 0.0579 | 5 | 0.7269 | 0.1022 | 5 | 136.4920 | 3.9258 | 5 | 1.1342 | 0.0120 | 5 | 32.0000 | 0.0000 | 5 | 0.7047 ± 0.1573 | 0.8729 ± 0.0850 | 0.6549 ± 0.2944 | 0.7115 ± 0.2058 | 0.8102 ± 0.0620 | 0.8596 ± 0.0579 | 0.7269 ± 0.1022 |
| nsl_kdd | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.6754 | 0.0122 | 5 | 0.8944 | 0.0178 | 5 | 0.5719 | 0.0283 | 5 | 0.6972 | 0.0176 | 5 | 0.8592 | 0.0106 | 5 | 0.9166 | 0.0061 | 5 | 0.7216 | 0.0096 | 5 | 0.1875 | 0.0048 | 5 | 0.0300 | 0.0059 | 5 | 15386.0000 | 1340.2448 | 5 | 0.6754 ± 0.0122 | 0.8944 ± 0.0178 | 0.5719 ± 0.0283 | 0.6972 ± 0.0176 | 0.8592 ± 0.0106 | 0.9166 ± 0.0061 | 0.7216 ± 0.0096 |
| nsl_kdd | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.6820 | 0.0204 | 5 | 0.9289 | 0.0198 | 5 | 0.5576 | 0.0442 | 5 | 0.6956 | 0.0308 | 5 | 0.8653 | 0.0176 | 5 | 0.9232 | 0.0071 | 5 | 0.7376 | 0.0116 | 5 | 0.0019 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6820 ± 0.0204 | 0.9289 ± 0.0198 | 0.5576 ± 0.0442 | 0.6956 ± 0.0308 | 0.8653 ± 0.0176 | 0.9232 ± 0.0071 | 0.7376 ± 0.0116 |
| nsl_kdd | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.6754 | 0.0629 | 5 | 0.8923 | 0.0364 | 5 | 0.5737 | 0.1004 | 5 | 0.6942 | 0.0784 | 5 | 0.8471 | 0.0266 | 5 | 0.9046 | 0.0162 | 5 | 0.7208 | 0.0496 | 5 | 0.1905 | 0.0071 | 5 | 0.0340 | 0.0004 | 5 | 18064.0000 | 2090.3406 | 5 | 0.6754 ± 0.0629 | 0.8923 ± 0.0364 | 0.5737 ± 0.1004 | 0.6942 ± 0.0784 | 0.8471 ± 0.0266 | 0.9046 ± 0.0162 | 0.7208 ± 0.0496 |
| nsl_kdd | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.6703 | 0.0252 | 5 | 0.9553 | 0.0154 | 5 | 0.5212 | 0.0482 | 5 | 0.6730 | 0.0374 | 5 | 0.7770 | 0.0563 | 5 | 0.8929 | 0.0196 | 5 | 0.7369 | 0.0155 | 5 | 0.0028 | 0.0001 | 5 | 0.0007 | 0.0001 | 5 | 861.4000 | 105.6494 | 5 | 0.6703 ± 0.0252 | 0.9553 ± 0.0154 | 0.5212 ± 0.0482 | 0.6730 ± 0.0374 | 0.7770 ± 0.0563 | 0.8929 ± 0.0196 | 0.7369 ± 0.0155 |
| nsl_kdd | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.6609 | 0.0150 | 5 | 0.9382 | 0.0366 | 5 | 0.5170 | 0.0258 | 5 | 0.6659 | 0.0183 | 5 | 0.8504 | 0.0163 | 5 | 0.9173 | 0.0077 | 5 | 0.7252 | 0.0187 | 5 | 0.0020 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6609 ± 0.0150 | 0.9382 ± 0.0366 | 0.5170 ± 0.0258 | 0.6659 ± 0.0183 | 0.8504 ± 0.0163 | 0.9173 ± 0.0077 | 0.7252 ± 0.0187 |
| nsl_kdd | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 0.6613 | 0.0326 | 5 | 0.9443 | 0.0254 | 5 | 0.5134 | 0.0560 | 5 | 0.6635 | 0.0438 | 5 | 0.7350 | 0.0262 | 5 | 0.8792 | 0.0089 | 5 | 0.7273 | 0.0241 | 5 | 0.0030 | 0.0002 | 5 | 0.0008 | 0.0001 | 5 | 902.8000 | 94.6927 | 5 | 0.6613 ± 0.0326 | 0.9443 ± 0.0254 | 0.5134 ± 0.0560 | 0.6635 ± 0.0438 | 0.7350 ± 0.0262 | 0.8792 ± 0.0089 | 0.7273 ± 0.0241 |
| nsl_kdd | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.6684 | 0.1181 | 5 | 0.9241 | 0.0197 | 5 | 0.5355 | 0.1890 | 5 | 0.6616 | 0.1712 | 5 | 0.8790 | 0.0196 | 5 | 0.9256 | 0.0116 | 5 | 0.7276 | 0.0868 | 5 | 0.0297 | 0.0058 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6684 ± 0.1181 | 0.9241 ± 0.0197 | 0.5355 ± 0.1890 | 0.6616 ± 0.1712 | 0.8790 ± 0.0196 | 0.9256 ± 0.0116 | 0.7276 ± 0.0868 |
| nsl_kdd | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.7109 | 0.1144 | 5 | 0.9003 | 0.0593 | 5 | 0.6453 | 0.2341 | 5 | 0.7230 | 0.1661 | 5 | 0.8539 | 0.0200 | 5 | 0.9004 | 0.0279 | 5 | 0.7405 | 0.0621 | 5 | 269.4891 | 4.7704 | 5 | 2.2689 | 0.0319 | 5 | 32.0000 | 0.0000 | 5 | 0.7109 ± 0.1144 | 0.9003 ± 0.0593 | 0.6453 ± 0.2341 | 0.7230 ± 0.1661 | 0.8539 ± 0.0200 | 0.9004 ± 0.0279 | 0.7405 ± 0.0621 |
| nsl_kdd | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.6994 | 0.0838 | 5 | 0.9077 | 0.0177 | 5 | 0.6054 | 0.1514 | 5 | 0.7151 | 0.1211 | 5 | 0.8004 | 0.0297 | 5 | 0.8957 | 0.0128 | 5 | 0.7418 | 0.0535 | 5 | 0.0118 | 0.0022 | 5 | 0.0033 | 0.0007 | 5 | 2006.2000 | 126.8649 | 5 | 0.6994 ± 0.0838 | 0.9077 ± 0.0177 | 0.6054 ± 0.1514 | 0.7151 ± 0.1211 | 0.8004 ± 0.0297 | 0.8957 ± 0.0128 | 0.7418 ± 0.0535 |
| nsl_kdd | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.6855 | 0.0224 | 5 | 0.9163 | 0.0315 | 5 | 0.5741 | 0.0489 | 5 | 0.7043 | 0.0313 | 5 | 0.8491 | 0.0159 | 5 | 0.9103 | 0.0127 | 5 | 0.7358 | 0.0166 | 5 | 0.2212 | 0.0093 | 5 | 0.0329 | 0.0058 | 5 | 28178.4000 | 2476.1023 | 5 | 0.6855 ± 0.0224 | 0.9163 ± 0.0315 | 0.5741 ± 0.0489 | 0.7043 ± 0.0313 | 0.8491 ± 0.0159 | 0.9103 ± 0.0127 | 0.7358 ± 0.0166 |
| nsl_kdd | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.6824 | 0.0187 | 5 | 0.9426 | 0.0210 | 5 | 0.5496 | 0.0401 | 5 | 0.6933 | 0.0277 | 5 | 0.8590 | 0.0066 | 5 | 0.9195 | 0.0055 | 5 | 0.7422 | 0.0117 | 5 | 0.0022 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6824 ± 0.0187 | 0.9426 ± 0.0210 | 0.5496 ± 0.0401 | 0.6933 ± 0.0277 | 0.8590 ± 0.0066 | 0.9195 ± 0.0055 | 0.7422 ± 0.0117 |
| nsl_kdd | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.6674 | 0.0436 | 5 | 0.8826 | 0.0224 | 5 | 0.5684 | 0.0746 | 5 | 0.6892 | 0.0527 | 5 | 0.8340 | 0.0185 | 5 | 0.8986 | 0.0094 | 5 | 0.7120 | 0.0316 | 5 | 0.2338 | 0.0448 | 5 | 0.0497 | 0.0356 | 5 | 33690.4000 | 2155.1378 | 5 | 0.6674 ± 0.0436 | 0.8826 ± 0.0224 | 0.5684 ± 0.0746 | 0.6892 ± 0.0527 | 0.8340 ± 0.0185 | 0.8986 ± 0.0094 | 0.7120 ± 0.0316 |
| nsl_kdd | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 0.6660 | 0.0164 | 5 | 0.9225 | 0.0167 | 5 | 0.5353 | 0.0204 | 5 | 0.6773 | 0.0188 | 5 | 0.7198 | 0.0336 | 5 | 0.8721 | 0.0146 | 5 | 0.7249 | 0.0157 | 5 | 0.0097 | 0.0018 | 5 | 0.0027 | 0.0005 | 5 | 1574.2000 | 106.9448 | 5 | 0.6660 ± 0.0164 | 0.9225 ± 0.0167 | 0.5353 ± 0.0204 | 0.6773 ± 0.0188 | 0.7198 ± 0.0336 | 0.8721 ± 0.0146 | 0.7249 ± 0.0157 |
| nsl_kdd | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.6582 | 0.0232 | 5 | 0.9256 | 0.0252 | 5 | 0.5216 | 0.0503 | 5 | 0.6655 | 0.0356 | 5 | 0.8375 | 0.0082 | 5 | 0.9101 | 0.0040 | 5 | 0.7197 | 0.0128 | 5 | 0.0011 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6582 ± 0.0232 | 0.9256 ± 0.0252 | 0.5216 ± 0.0503 | 0.6655 ± 0.0356 | 0.8375 ± 0.0082 | 0.9101 ± 0.0040 | 0.7197 ± 0.0128 |
| nsl_kdd | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.6531 | 0.0227 | 5 | 0.9500 | 0.0313 | 5 | 0.4990 | 0.0566 | 5 | 0.6518 | 0.0393 | 5 | 0.7572 | 0.0211 | 5 | 0.8837 | 0.0092 | 5 | 0.7226 | 0.0088 | 5 | 0.0094 | 0.0012 | 5 | 0.0024 | 0.0001 | 5 | 1520.2000 | 86.6528 | 5 | 0.6531 ± 0.0227 | 0.9500 ± 0.0313 | 0.4990 ± 0.0566 | 0.6518 ± 0.0393 | 0.7572 ± 0.0211 | 0.8837 ± 0.0092 | 0.7226 ± 0.0088 |
| nsl_kdd | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.6500 | 0.0945 | 5 | 0.9382 | 0.0331 | 5 | 0.5010 | 0.1604 | 5 | 0.6401 | 0.1334 | 5 | 0.8722 | 0.0152 | 5 | 0.9242 | 0.0125 | 5 | 0.7171 | 0.0660 | 5 | 0.0021 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6500 ± 0.0945 | 0.9382 ± 0.0331 | 0.5010 ± 0.1604 | 0.6401 ± 0.1334 | 0.8722 ± 0.0152 | 0.9242 ± 0.0125 | 0.7171 ± 0.0660 |

## Testes Estatisticos

Descricao:
Comparacoes pareadas via `Wilcoxon signed-rank`, com correcao de Holm para as comparacoes prioritarias.

Fonte: `results/final_submission_runs/statistics/statistical_tests.csv`

| dataset | regime | metric | left_pipeline | right_pipeline | test_name | n_pairs | statistic | p_value | p_value_holm | significant_0_05 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | nisq_preset | f1 | qpca_svm | pca_svm | wilcoxon_signed_rank | 5 | 4.0000 | 0.8750 | 1.0000 | False |
| cicids2017 | nisq_preset | f1 | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 5 | 6.0000 | 0.8125 | 1.0000 | False |
| cicids2017 | nisq_preset | f1 | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 5 | 0.0000 | 0.1250 | 1.0000 | False |
| cicids2017 | nisq_preset | f1 | qpca_vqc | pca_random_forest | wilcoxon_signed_rank | 5 | 0.0000 | 0.0625 | 1.0000 | False |
| cicids2017 | nisq_preset | roc_auc | qpca_svm | pca_svm | wilcoxon_signed_rank | 5 | 5.0000 | 0.6250 | 1.0000 | False |
| cicids2017 | nisq_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 5 | 0.0000 | 0.0625 | 1.0000 | False |
| cicids2017 | nisq_preset | roc_auc | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 5 | 4.0000 | 0.8750 | 1.0000 | False |
| cicids2017 | nisq_preset | roc_auc | qpca_vqc | pca_random_forest | wilcoxon_signed_rank | 5 | 1.0000 | 0.1250 | 1.0000 | False |
| cicids2017 | scaled_preset | f1 | qpca_svm | pca_svm | wilcoxon_signed_rank | 5 | 0.0000 | 0.1250 | 1.0000 | False |
| cicids2017 | scaled_preset | f1 | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 5 | 0.0000 | 0.1250 | 1.0000 | False |
| cicids2017 | scaled_preset | f1 | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 5 | 4.0000 | 0.8750 | 1.0000 | False |
| cicids2017 | scaled_preset | f1 | qpca_vqc | pca_random_forest | wilcoxon_signed_rank | 5 | 0.0000 | 0.0625 | 1.0000 | False |
| cicids2017 | scaled_preset | roc_auc | qpca_svm | pca_svm | wilcoxon_signed_rank | 5 | 4.0000 | 0.4375 | 1.0000 | False |
| cicids2017 | scaled_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 5 | 0.0000 | 0.0625 | 1.0000 | False |
| cicids2017 | scaled_preset | roc_auc | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 5 | 3.0000 | 0.3125 | 1.0000 | False |
| cicids2017 | scaled_preset | roc_auc | qpca_vqc | pca_random_forest | wilcoxon_signed_rank | 5 | 0.0000 | 0.0625 | 1.0000 | False |
| nsl_kdd | nisq_preset | f1 | qpca_svm | pca_svm | wilcoxon_signed_rank | 5 | 2.0000 | 0.1875 | 1.0000 | False |
| nsl_kdd | nisq_preset | f1 | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 5 | 6.0000 | 0.8125 | 1.0000 | False |
| nsl_kdd | nisq_preset | f1 | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 5 | 7.0000 | 1.0000 | 1.0000 | False |
| nsl_kdd | nisq_preset | f1 | qpca_vqc | pca_random_forest | wilcoxon_signed_rank | 5 | 7.0000 | 1.0000 | 1.0000 | False |
| nsl_kdd | nisq_preset | roc_auc | qpca_svm | pca_svm | wilcoxon_signed_rank | 5 | 0.0000 | 0.0625 | 1.0000 | False |
| nsl_kdd | nisq_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 5 | 0.0000 | 0.0625 | 1.0000 | False |
| nsl_kdd | nisq_preset | roc_auc | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 5 | 2.0000 | 0.1875 | 1.0000 | False |
| nsl_kdd | nisq_preset | roc_auc | qpca_vqc | pca_random_forest | wilcoxon_signed_rank | 5 | 3.0000 | 0.3125 | 1.0000 | False |
| nsl_kdd | scaled_preset | f1 | qpca_svm | pca_svm | wilcoxon_signed_rank | 5 | 5.0000 | 0.6250 | 1.0000 | False |
| nsl_kdd | scaled_preset | f1 | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 5 | 6.0000 | 0.8125 | 1.0000 | False |
| nsl_kdd | scaled_preset | f1 | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 5 | 3.0000 | 0.3125 | 1.0000 | False |
| nsl_kdd | scaled_preset | f1 | qpca_vqc | pca_random_forest | wilcoxon_signed_rank | 5 | 7.0000 | 1.0000 | 1.0000 | False |
| nsl_kdd | scaled_preset | roc_auc | qpca_svm | pca_svm | wilcoxon_signed_rank | 5 | 0.0000 | 0.0625 | 1.0000 | False |
| nsl_kdd | scaled_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 5 | 0.0000 | 0.0625 | 1.0000 | False |
| nsl_kdd | scaled_preset | roc_auc | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 5 | 0.0000 | 0.0625 | 1.0000 | False |
| nsl_kdd | scaled_preset | roc_auc | qpca_vqc | pca_random_forest | wilcoxon_signed_rank | 5 | 5.0000 | 0.6250 | 1.0000 | False |

## Tamanhos de Efeito

Descricao:
Tamanhos de efeito pareados e diferencas medias das comparacoes prioritarias.

Fonte: `results/final_submission_runs/statistics/effect_sizes.csv`

| dataset | regime | metric | left_pipeline | right_pipeline | mean_difference | median_difference | cohens_d_paired |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | nisq_preset | f1 | qpca_svm | pca_svm | 0.0045 | 0.0476 | 0.0350 |
| cicids2017 | nisq_preset | f1 | qpca_logistic_regression | pca_logistic_regression | -0.0210 | -0.1053 | -0.0912 |
| cicids2017 | nisq_preset | f1 | qpca_random_forest | pca_random_forest | -0.0563 | -0.0327 | -1.0771 |
| cicids2017 | nisq_preset | f1 | qpca_vqc | pca_random_forest | -0.5165 | -0.5817 | -3.2423 |
| cicids2017 | nisq_preset | roc_auc | qpca_svm | pca_svm | -0.0034 | -0.0008 | -0.2933 |
| cicids2017 | nisq_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | 0.2842 | 0.3101 | 5.6113 |
| cicids2017 | nisq_preset | roc_auc | qpca_random_forest | pca_random_forest | 0.0028 | 0.0000 | 0.3603 |
| cicids2017 | nisq_preset | roc_auc | qpca_vqc | pca_random_forest | -0.0731 | -0.0818 | -1.2770 |
| cicids2017 | scaled_preset | f1 | qpca_svm | pca_svm | -0.0319 | -0.0206 | -1.0565 |
| cicids2017 | scaled_preset | f1 | qpca_logistic_regression | pca_logistic_regression | 0.0801 | 0.0918 | 1.5974 |
| cicids2017 | scaled_preset | f1 | qpca_random_forest | pca_random_forest | 0.0016 | -0.0128 | 0.0327 |
| cicids2017 | scaled_preset | f1 | qpca_vqc | pca_random_forest | -0.5995 | -0.6296 | -6.3746 |
| cicids2017 | scaled_preset | roc_auc | qpca_svm | pca_svm | -0.0130 | -0.0025 | -0.4452 |
| cicids2017 | scaled_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | 0.3373 | 0.3364 | 9.6694 |
| cicids2017 | scaled_preset | roc_auc | qpca_random_forest | pca_random_forest | -0.0036 | -0.0017 | -0.7293 |
| cicids2017 | scaled_preset | roc_auc | qpca_vqc | pca_random_forest | -0.1628 | -0.1697 | -2.9435 |
| nsl_kdd | nisq_preset | f1 | qpca_svm | pca_svm | 0.0660 | 0.1202 | 0.6557 |
| nsl_kdd | nisq_preset | f1 | qpca_logistic_regression | pca_logistic_regression | -0.0043 | 0.1027 | -0.0258 |
| nsl_kdd | nisq_preset | f1 | qpca_random_forest | pca_random_forest | -0.0030 | 0.0103 | -0.0465 |
| nsl_kdd | nisq_preset | f1 | qpca_vqc | pca_random_forest | 0.0143 | 0.1406 | 0.0707 |
| nsl_kdd | nisq_preset | roc_auc | qpca_svm | pca_svm | 0.0732 | 0.0763 | 1.9385 |
| nsl_kdd | nisq_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | 0.0285 | 0.0232 | 2.6870 |
| nsl_kdd | nisq_preset | roc_auc | qpca_random_forest | pca_random_forest | -0.0121 | -0.0082 | -0.7039 |
| nsl_kdd | nisq_preset | roc_auc | qpca_vqc | pca_random_forest | -0.0489 | -0.0118 | -0.7657 |
| nsl_kdd | scaled_preset | f1 | qpca_svm | pca_svm | 0.0378 | 0.0849 | 0.2975 |
| nsl_kdd | scaled_preset | f1 | qpca_logistic_regression | pca_logistic_regression | -0.0254 | -0.0457 | -0.1944 |
| nsl_kdd | scaled_preset | f1 | qpca_random_forest | pca_random_forest | -0.0151 | -0.0339 | -0.4543 |
| nsl_kdd | scaled_preset | f1 | qpca_vqc | pca_random_forest | 0.0187 | 0.0708 | 0.1059 |
| nsl_kdd | scaled_preset | roc_auc | qpca_svm | pca_svm | 0.0807 | 0.0817 | 2.6329 |
| nsl_kdd | scaled_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | 0.0348 | 0.0411 | 1.9916 |
| nsl_kdd | scaled_preset | roc_auc | qpca_random_forest | pca_random_forest | -0.0152 | -0.0159 | -2.4192 |
| nsl_kdd | scaled_preset | roc_auc | qpca_vqc | pca_random_forest | 0.0048 | 0.0177 | 0.1537 |

## Tabela de Custo

Descricao:
Custo medio de treino, inferencia e complexidade por pipeline na rodada final.

Fonte: `results/final_submission_runs/final_tables/cost_table.csv`

| dataset | regime | pipeline | display_name | group | n_runs | train_time_seconds_mean | train_time_seconds_std | inference_time_seconds_mean | inference_time_seconds_std | num_parameters_mean | num_parameters_std |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 5 | 0.1895 | 0.0069 | 0.0342 | 0.0005 | 5338.0000 | 192.6032 |
| cicids2017 | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 5 | 0.1816 | 0.0094 | 0.0321 | 0.0045 | 5493.2000 | 263.7787 |
| cicids2017 | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 5 | 0.0017 | 0.0001 | 0.0004 | 0.0000 | 330.4000 | 30.2539 |
| cicids2017 | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 5 | 0.0022 | 0.0002 | 0.0004 | 0.0000 | 328.6000 | 24.3167 |
| cicids2017 | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 5 | 0.0017 | 0.0001 | 0.0004 | 0.0000 | 350.2000 | 39.9462 |
| cicids2017 | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 5 | 128.7318 | 1.9838 | 1.0439 | 0.0092 | 24.0000 | 0.0000 |
| cicids2017 | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 5 | 0.0019 | 0.0002 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| cicids2017 | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 5 | 0.0017 | 0.0003 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| cicids2017 | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 5 | 0.0325 | 0.0062 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| cicids2017 | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 5 | 0.2375 | 0.0504 | 0.0321 | 0.0050 | 7367.6000 | 677.3380 |
| cicids2017 | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 5 | 0.2133 | 0.0116 | 0.0322 | 0.0045 | 7632.4000 | 747.3452 |
| cicids2017 | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 5 | 0.0046 | 0.0002 | 0.0009 | 0.0001 | 541.0000 | 37.6497 |
| cicids2017 | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 5 | 0.0048 | 0.0003 | 0.0010 | 0.0001 | 568.0000 | 62.3538 |
| cicids2017 | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 5 | 0.0065 | 0.0014 | 0.0012 | 0.0002 | 537.4000 | 39.0231 |
| cicids2017 | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 5 | 0.0020 | 0.0002 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| cicids2017 | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 5 | 0.0011 | 0.0006 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| cicids2017 | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 5 | 256.9936 | 9.2974 | 2.0854 | 0.0267 | 24.0000 | 0.0000 |
| cicids2017 | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 5 | 0.0019 | 0.0002 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 5 | 0.0039 | 0.0005 | 0.0010 | 0.0001 | 1099.0000 | 125.6782 |
| nsl_kdd | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 5 | 136.4920 | 3.9258 | 1.1342 | 0.0120 | 32.0000 | 0.0000 |
| nsl_kdd | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 5 | 0.1875 | 0.0048 | 0.0300 | 0.0059 | 15386.0000 | 1340.2448 |
| nsl_kdd | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 5 | 0.0019 | 0.0001 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 5 | 0.1905 | 0.0071 | 0.0340 | 0.0004 | 18064.0000 | 2090.3406 |
| nsl_kdd | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 5 | 0.0028 | 0.0001 | 0.0007 | 0.0001 | 861.4000 | 105.6494 |
| nsl_kdd | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 5 | 0.0020 | 0.0001 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 5 | 0.0030 | 0.0002 | 0.0008 | 0.0001 | 902.8000 | 94.6927 |
| nsl_kdd | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 5 | 0.0297 | 0.0058 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 5 | 269.4891 | 4.7704 | 2.2689 | 0.0319 | 32.0000 | 0.0000 |
| nsl_kdd | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 5 | 0.0118 | 0.0022 | 0.0033 | 0.0007 | 2006.2000 | 126.8649 |
| nsl_kdd | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 5 | 0.2212 | 0.0093 | 0.0329 | 0.0058 | 28178.4000 | 2476.1023 |
| nsl_kdd | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 5 | 0.0022 | 0.0002 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 5 | 0.2338 | 0.0448 | 0.0497 | 0.0356 | 33690.4000 | 2155.1378 |
| nsl_kdd | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 5 | 0.0097 | 0.0018 | 0.0027 | 0.0005 | 1574.2000 | 106.9448 |
| nsl_kdd | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 5 | 0.0011 | 0.0002 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 5 | 0.0094 | 0.0012 | 0.0024 | 0.0001 | 1520.2000 | 86.6528 |
| nsl_kdd | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 5 | 0.0021 | 0.0001 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |

## Memo Final de Submissao

Fonte: `results/final_submission_runs/submission_memo.md`

# Submission Memo

## Final Direction

O frame principal permanece `hybrid quantum-classical IDS`.
A representacao quantica e tratada como componente promissor e util,
mas a robustez cross-dataset vem da combinacao com classificadores classicos.

## Best Pipelines By Dataset And Regime

- cicids2017 / nisq_preset: `PCA -> Random Forest` (F1=0.8654 ± 0.0970, ROC-AUC=0.9524 ± 0.0658).
- cicids2017 / scaled_preset: `QPCA -> Random Forest` (F1=0.9084 ± 0.0441, ROC-AUC=0.9881 ± 0.0111).
- nsl_kdd / nisq_preset: `QPCA -> SVM` (F1=0.7294 ± 0.1039, ROC-AUC=0.8082 ± 0.0247).
- nsl_kdd / scaled_preset: `QPCA -> VQC` (F1=0.7230 ± 0.1661, ROC-AUC=0.8539 ± 0.0200).

## Best Hybrid Pipelines

- cicids2017 / nisq_preset: `QPCA -> Random Forest` (F1=0.8092, ROC-AUC=0.9551).
- cicids2017 / scaled_preset: `QPCA -> Random Forest` (F1=0.9084, ROC-AUC=0.9881).
- nsl_kdd / nisq_preset: `QPCA -> SVM` (F1=0.7294, ROC-AUC=0.8082).
- nsl_kdd / scaled_preset: `QPCA -> SVM` (F1=0.7151, ROC-AUC=0.8004).

## Comparative Quantum Arm

- cicids2017 / nisq_preset: `QPCA -> VQC` (F1=0.3490 ± 0.1101, ROC-AUC=0.8792 ± 0.0207).
- cicids2017 / scaled_preset: `QPCA -> VQC` (F1=0.3073 ± 0.0539, ROC-AUC=0.8288 ± 0.0583).
- nsl_kdd / nisq_preset: `QPCA -> VQC` (F1=0.7115 ± 0.2058, ROC-AUC=0.8102 ± 0.0620).
- nsl_kdd / scaled_preset: `QPCA -> VQC` (F1=0.7230 ± 0.1661, ROC-AUC=0.8539 ± 0.0200).

## Main Body Recommendations

- corpo principal: comparacoes `PCA` vs `QPCA` com `SVM`, `LR` e `RF` nos dois regimes;
- corpo principal: incluir `QPCA -> VQC` como braco quantico comparativo e metodologicamente controlado;
- apendice: `swap-selection` completo, boxplots por seed e detalhes per-seed;
- apendice: estatistica completa e tabelas de custo.

## Statistical Note

- cicids2017 / nisq_preset / f1: qpca_vqc vs pca_random_forest -> p_holm=1.0000, d=-3.2423, mean_diff=-0.5165.
- cicids2017 / nisq_preset / roc_auc: qpca_logistic_regression vs pca_logistic_regression -> p_holm=1.0000, d=5.6113, mean_diff=0.2842.
- cicids2017 / scaled_preset / f1: qpca_vqc vs pca_random_forest -> p_holm=1.0000, d=-6.3746, mean_diff=-0.5995.
- cicids2017 / scaled_preset / roc_auc: qpca_logistic_regression vs pca_logistic_regression -> p_holm=1.0000, d=9.6694, mean_diff=0.3373.
- cicids2017 / scaled_preset / roc_auc: qpca_vqc vs pca_random_forest -> p_holm=1.0000, d=-2.9435, mean_diff=-0.1628.
- nsl_kdd / nisq_preset / roc_auc: qpca_svm vs pca_svm -> p_holm=1.0000, d=1.9385, mean_diff=0.0732.
- nsl_kdd / nisq_preset / roc_auc: qpca_logistic_regression vs pca_logistic_regression -> p_holm=1.0000, d=2.6870, mean_diff=0.0285.
- nsl_kdd / scaled_preset / roc_auc: qpca_svm vs pca_svm -> p_holm=1.0000, d=2.6329, mean_diff=0.0807.

## Reviewer-Safe Claim

A contribuicao central e demonstrar que representacoes quanticas podem ser integradas
de forma util em IDS sob restricoes NISQ, com o melhor comportamento global aparecendo
na configuracao hibrida e nao em um claim amplo de superioridade quantica.

# 5. Rodada Final para Submissao v2

Descricao geral:
A versao v2 preserva a rodada final original e adiciona apenas extensoes de baixo custo nas comparacoes centrais do paper.
Os pares centrais receberam 5 seeds adicionais, elevando `n=5` para `n=10` somente onde a narrativa dependia de confirmacao estatistica mais robusta.
A v2 tambem adiciona `bootstrap CI95` para `F1`, `ROC-AUC` e `mean difference`, alem de uma figura de custo x desempenho para o corpo principal do artigo.

Comparacoes centrais estendidas na v2:
- `cicids2017 / scaled_preset / qpca_random_forest vs pca_random_forest`
- `cicids2017 / scaled_preset / qpca_logistic_regression vs pca_logistic_regression`
- `nsl_kdd / nisq_preset / qpca_svm vs pca_svm`
- `nsl_kdd / scaled_preset / qpca_svm vs pca_svm`

Manifesto da extensao: `results/final_submission_runs_v2/v2_extension_manifest.json`

## Artefatos Graficos da v2

Descricao:
Conjunto de figuras geradas para a submissao v2, incluindo curvas ROC/PR por regime, boxplots por seed, estabilidade e custo x desempenho.

- results/final_submission_runs_v2/final_plots/cicids2017_nisq_preset_pr.png
- results/final_submission_runs_v2/final_plots/cicids2017_nisq_preset_roc.png
- results/final_submission_runs_v2/final_plots/cicids2017_scaled_preset_pr.png
- results/final_submission_runs_v2/final_plots/cicids2017_scaled_preset_roc.png
- results/final_submission_runs_v2/final_plots/cost_vs_f1_all.png
- results/final_submission_runs_v2/final_plots/cost_vs_f1_main.png
- results/final_submission_runs_v2/final_plots/cost_vs_performance.png
- results/final_submission_runs_v2/final_plots/cost_vs_roc_auc_all.png
- results/final_submission_runs_v2/final_plots/cost_vs_roc_auc_main.png
- results/final_submission_runs_v2/final_plots/f1_boxplot_by_seed.png
- results/final_submission_runs_v2/final_plots/f1_by_pipeline.png
- results/final_submission_runs_v2/final_plots/nsl_kdd_nisq_preset_pr.png
- results/final_submission_runs_v2/final_plots/nsl_kdd_nisq_preset_roc.png
- results/final_submission_runs_v2/final_plots/nsl_kdd_scaled_preset_pr.png
- results/final_submission_runs_v2/final_plots/nsl_kdd_scaled_preset_roc.png
- results/final_submission_runs_v2/final_plots/roc_auc_boxplot_by_seed.png
- results/final_submission_runs_v2/final_plots/roc_auc_by_pipeline.png
- results/final_submission_runs_v2/final_plots/stability_summary.png

## V2 - Resultados por Seed

Descricao:
Tabela completa da rodada final v2, incluindo todos os `220` experimentos consolidados apos a extensao seletiva de seeds.
Cada linha corresponde a uma execucao com `dataset`, `regime`, `seed`, `pipeline`, metrica e custo associados.

Fonte: `results/final_submission_runs_v2/per_seed_results.csv`

| dataset | regime | seed | pipeline | display_name | group | train_samples | validation_samples | test_samples | quantum_features | threshold | threshold_source | accuracy | precision | recall | f1 | roc_auc | pr_auc | balanced_accuracy | train_time_seconds | inference_time_seconds | num_parameters |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | nisq_preset | 7 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2778 | 0.4348 | 0.5377 | 0.4624 | 0.6389 | 0.0015 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 7 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9863 | 1.0000 | 0.6111 | 0.7586 | 0.8393 | 0.6431 | 0.8056 | 0.1817 | 0.0339 | 5042 |
| cicids2017 | nisq_preset | 7 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2778 | 0.4348 | 0.8835 | 0.5110 | 0.6389 | 0.0017 | 0.0004 | 325 |
| cicids2017 | nisq_preset | 7 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9688 | 1.0000 | 0.1111 | 0.2000 | 0.8477 | 0.4966 | 0.5556 | 0.0273 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 7 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9824 | 1.0000 | 0.5000 | 0.6667 | 0.8555 | 0.6501 | 0.7500 | 0.1794 | 0.0341 | 5074 |
| cicids2017 | nisq_preset | 7 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 1.0000 | 0.3889 | 0.5600 | 0.8734 | 0.5074 | 0.6944 | 0.0023 | 0.0005 | 325 |
| cicids2017 | nisq_preset | 7 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.5800 | validation_f1_max | 0.9707 | 0.6154 | 0.4444 | 0.5161 | 0.8577 | 0.5013 | 0.7172 | 131.8179 | 1.0491 | 24 |
| cicids2017 | nisq_preset | 7 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2778 | 0.4348 | 0.5378 | 0.4624 | 0.6389 | 0.0020 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 7 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2778 | 0.4348 | 0.8848 | 0.5124 | 0.6389 | 0.0016 | 0.0003 | 298 |
| cicids2017 | nisq_preset | 21 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1667 | 0.2857 | 0.6885 | 0.6254 | 0.5833 | 0.0014 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 21 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9941 | 0.9412 | 0.8889 | 0.9143 | 0.9981 | 0.8885 | 0.9434 | 0.1986 | 0.0346 | 5370 |
| cicids2017 | nisq_preset | 21 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9824 | 1.0000 | 0.5000 | 0.6667 | 0.9082 | 0.6571 | 0.7500 | 0.0016 | 0.0003 | 298 |
| cicids2017 | nisq_preset | 21 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4444 | 0.6154 | 0.8970 | 0.6520 | 0.7222 | 0.0252 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 21 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9941 | 0.9412 | 0.8889 | 0.9143 | 0.9972 | 0.8718 | 0.9434 | 0.1789 | 0.0346 | 5546 |
| cicids2017 | nisq_preset | 21 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9844 | 1.0000 | 0.5556 | 0.7143 | 0.9074 | 0.6580 | 0.7778 | 0.0022 | 0.0004 | 289 |
| cicids2017 | nisq_preset | 21 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.4500 | validation_f1_max | 0.9355 | 0.2581 | 0.4444 | 0.3265 | 0.8599 | 0.1700 | 0.6989 | 128.0806 | 1.0551 | 24 |
| cicids2017 | nisq_preset | 21 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1667 | 0.2857 | 0.6879 | 0.6254 | 0.5833 | 0.0021 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 21 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9844 | 0.9167 | 0.6111 | 0.7333 | 0.9066 | 0.6515 | 0.8045 | 0.0016 | 0.0003 | 307 |
| cicids2017 | nisq_preset | 42 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1667 | 0.2857 | 0.5461 | 0.4623 | 0.5833 | 0.0019 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 42 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9844 | 0.7500 | 0.8333 | 0.7895 | 0.9617 | 0.8722 | 0.9116 | 0.1935 | 0.0338 | 5350 |
| cicids2017 | nisq_preset | 42 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9766 | 1.0000 | 0.3333 | 0.5000 | 0.8765 | 0.5066 | 0.6667 | 0.0017 | 0.0004 | 352 |
| cicids2017 | nisq_preset | 42 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9668 | 1.0000 | 0.0556 | 0.1053 | 0.8781 | 0.5065 | 0.5278 | 0.0358 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 42 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9824 | 0.7368 | 0.7778 | 0.7568 | 0.9632 | 0.8562 | 0.8838 | 0.1688 | 0.0337 | 5750 |
| cicids2017 | nisq_preset | 42 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 1.0000 | 0.3889 | 0.5600 | 0.8807 | 0.5106 | 0.6944 | 0.0025 | 0.0005 | 334 |
| cicids2017 | nisq_preset | 42 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.0500 | validation_f1_max | 0.7617 | 0.1176 | 0.8889 | 0.2078 | 0.8917 | 0.5127 | 0.8230 | 128.4777 | 1.0413 | 24 |
| cicids2017 | nisq_preset | 42 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1667 | 0.2857 | 0.5466 | 0.4623 | 0.5833 | 0.0016 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 42 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 1.0000 | 0.3889 | 0.5600 | 0.8806 | 0.5092 | 0.6944 | 0.0016 | 0.0003 | 325 |
| cicids2017 | nisq_preset | 84 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9688 | 1.0000 | 0.1111 | 0.2000 | 0.5521 | 0.4626 | 0.5556 | 0.0016 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 84 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.1897 | 0.0338 | 5582 |
| cicids2017 | nisq_preset | 84 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 0.8889 | 0.4444 | 0.5926 | 0.8599 | 0.4888 | 0.7212 | 0.0018 | 0.0004 | 397 |
| cicids2017 | nisq_preset | 84 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1667 | 0.2857 | 0.8653 | 0.4801 | 0.5833 | 0.0404 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 84 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9980 | 1.0000 | 0.9444 | 0.9714 | 1.0000 | 1.0000 | 0.9722 | 0.1937 | 0.0339 | 5430 |
| cicids2017 | nisq_preset | 84 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 0.8889 | 0.4444 | 0.5926 | 0.8692 | 0.4951 | 0.7212 | 0.0019 | 0.0004 | 343 |
| cicids2017 | nisq_preset | 84 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.6400 | validation_f1_max | 0.9570 | 0.3750 | 0.3333 | 0.3529 | 0.9059 | 0.3463 | 0.6565 | 128.9358 | 1.0437 | 24 |
| cicids2017 | nisq_preset | 84 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9688 | 1.0000 | 0.1111 | 0.2000 | 0.5524 | 0.4626 | 0.5556 | 0.0017 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 84 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 0.8889 | 0.4444 | 0.5926 | 0.8663 | 0.5026 | 0.7212 | 0.0019 | 0.0004 | 370 |
| cicids2017 | nisq_preset | 168 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9668 | 1.0000 | 0.0556 | 0.1053 | 0.6666 | 0.5555 | 0.5278 | 0.0021 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 168 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9902 | 0.8421 | 0.8889 | 0.8649 | 0.9626 | 0.8883 | 0.9414 | 0.1840 | 0.0347 | 5346 |
| cicids2017 | nisq_preset | 168 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9785 | 0.7692 | 0.5556 | 0.6452 | 0.9086 | 0.6414 | 0.7747 | 0.0018 | 0.0004 | 379 |
| cicids2017 | nisq_preset | 168 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9648 | 0.0000 | 0.0000 | 0.0000 | 0.9237 | 0.6278 | 0.5000 | 0.0337 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 168 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9805 | 0.7000 | 0.7778 | 0.7368 | 0.9597 | 0.7680 | 0.8828 | 0.1870 | 0.0241 | 5666 |
| cicids2017 | nisq_preset | 168 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2778 | 0.4348 | 0.8892 | 0.5294 | 0.6389 | 0.0020 | 0.0004 | 352 |
| cicids2017 | nisq_preset | 168 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.8300 | validation_f1_max | 0.9473 | 0.3043 | 0.3889 | 0.3415 | 0.8808 | 0.2289 | 0.6783 | 126.3469 | 1.0304 | 24 |
| cicids2017 | nisq_preset | 168 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9668 | 1.0000 | 0.0556 | 0.1053 | 0.6666 | 0.5532 | 0.5278 | 0.0020 | 0.0001 | 9 |
| cicids2017 | nisq_preset | 168 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.9766 | 0.7143 | 0.5556 | 0.6250 | 0.9133 | 0.6437 | 0.7737 | 0.0019 | 0.0004 | 352 |
| cicids2017 | scaled_preset | 7 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9717 | 1.0000 | 0.2162 | 0.3556 | 0.5467 | 0.4272 | 0.6081 | 0.0021 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 7 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9932 | 0.8947 | 0.9189 | 0.9067 | 0.9924 | 0.8585 | 0.9574 | 0.1991 | 0.0339 | 8752 |
| cicids2017 | scaled_preset | 7 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 0.9375 | 0.4054 | 0.5660 | 0.8858 | 0.5069 | 0.7022 | 0.0050 | 0.0010 | 559 |
| cicids2017 | scaled_preset | 7 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9746 | 1.0000 | 0.2973 | 0.4583 | 0.8510 | 0.4596 | 0.6486 | 0.0022 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 7 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9893 | 0.8250 | 0.8919 | 0.8571 | 0.9907 | 0.8464 | 0.9424 | 0.2276 | 0.0348 | 8526 |
| cicids2017 | scaled_preset | 7 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9756 | 0.8333 | 0.4054 | 0.5455 | 0.8808 | 0.4946 | 0.7012 | 0.0078 | 0.0013 | 559 |
| cicids2017 | scaled_preset | 7 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.8200 | validation_f1_max | 0.9453 | 0.2564 | 0.2703 | 0.2632 | 0.7460 | 0.1957 | 0.6204 | 244.0772 | 2.1045 | 24 |
| cicids2017 | scaled_preset | 7 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9717 | 1.0000 | 0.2162 | 0.3556 | 0.5473 | 0.4273 | 0.6081 | 0.0019 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 7 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 0.9375 | 0.4054 | 0.5660 | 0.8892 | 0.5087 | 0.7022 | 0.0047 | 0.0009 | 532 |
| cicids2017 | scaled_preset | 21 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9717 | 1.0000 | 0.2162 | 0.3556 | 0.5531 | 0.4649 | 0.6081 | 0.0008 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 21 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9990 | 1.0000 | 0.9730 | 0.9863 | 0.9972 | 0.9783 | 0.9865 | 0.2096 | 0.0349 | 7764 |
| cicids2017 | scaled_preset | 21 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4595 | 0.6296 | 0.8846 | 0.5241 | 0.7297 | 0.0048 | 0.0010 | 595 |
| cicids2017 | scaled_preset | 21 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9756 | 1.0000 | 0.3243 | 0.4898 | 0.8895 | 0.5174 | 0.6622 | 0.0023 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 21 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9980 | 0.9730 | 0.9730 | 0.9730 | 0.9976 | 0.9758 | 0.9860 | 0.2140 | 0.0347 | 6862 |
| cicids2017 | scaled_preset | 21 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9795 | 0.9444 | 0.4595 | 0.6182 | 0.8827 | 0.5126 | 0.7292 | 0.0059 | 0.0012 | 487 |
| cicids2017 | scaled_preset | 21 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.3500 | validation_f1_max | 0.9189 | 0.2125 | 0.4595 | 0.2906 | 0.8708 | 0.1554 | 0.6978 | 257.9242 | 2.1158 | 24 |
| cicids2017 | scaled_preset | 21 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9717 | 1.0000 | 0.2162 | 0.3556 | 0.5532 | 0.4540 | 0.6081 | 0.0022 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 21 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4595 | 0.6296 | 0.8991 | 0.5342 | 0.7297 | 0.0046 | 0.0010 | 559 |
| cicids2017 | scaled_preset | 42 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9697 | 0.8750 | 0.1892 | 0.3111 | 0.4744 | 0.3597 | 0.5941 | 0.0009 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 42 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9932 | 0.9688 | 0.8378 | 0.8986 | 0.9768 | 0.8704 | 0.9184 | 0.2106 | 0.0242 | 6860 |
| cicids2017 | scaled_preset | 42 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 1.0000 | 0.3784 | 0.5490 | 0.8777 | 0.4590 | 0.6892 | 0.0047 | 0.0010 | 559 |
| cicids2017 | scaled_preset | 42 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9717 | 0.9000 | 0.2432 | 0.3830 | 0.8626 | 0.4320 | 0.6211 | 0.0019 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 42 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9922 | 0.9394 | 0.8378 | 0.8857 | 0.9708 | 0.8740 | 0.9179 | 0.2087 | 0.0342 | 6972 |
| cicids2017 | scaled_preset | 42 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9736 | 0.8125 | 0.3514 | 0.4906 | 0.8864 | 0.4322 | 0.6742 | 0.0044 | 0.0009 | 505 |
| cicids2017 | scaled_preset | 42 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.2400 | validation_f1_max | 0.9414 | 0.2745 | 0.3784 | 0.3182 | 0.8071 | 0.4099 | 0.6704 | 252.8690 | 2.0555 | 24 |
| cicids2017 | scaled_preset | 42 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9678 | 0.8333 | 0.1351 | 0.2326 | 0.4750 | 0.3582 | 0.5671 | 0.0019 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 42 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 1.0000 | 0.3784 | 0.5490 | 0.8885 | 0.4657 | 0.6892 | 0.0044 | 0.0009 | 523 |
| cicids2017 | scaled_preset | 84 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9658 | 0.7500 | 0.0811 | 0.1463 | 0.5281 | 0.3884 | 0.5400 | 0.0008 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 84 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9932 | 0.9688 | 0.8378 | 0.8986 | 0.9952 | 0.9032 | 0.9184 | 0.2307 | 0.0342 | 7038 |
| cicids2017 | scaled_preset | 84 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 1.0000 | 0.3784 | 0.5490 | 0.8727 | 0.4929 | 0.6892 | 0.0052 | 0.0011 | 649 |
| cicids2017 | scaled_preset | 84 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9688 | 1.0000 | 0.1351 | 0.2381 | 0.8797 | 0.4664 | 0.5676 | 0.0020 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 84 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9932 | 0.9688 | 0.8378 | 0.8986 | 0.9842 | 0.8662 | 0.9184 | 0.3268 | 0.0338 | 7084 |
| cicids2017 | scaled_preset | 84 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9746 | 0.9231 | 0.3243 | 0.4800 | 0.8084 | 0.4232 | 0.6617 | 0.0072 | 0.0014 | 577 |
| cicids2017 | scaled_preset | 84 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.4900 | validation_f1_max | 0.9150 | 0.1951 | 0.4324 | 0.2689 | 0.8244 | 0.3451 | 0.6828 | 269.0037 | 2.0600 | 24 |
| cicids2017 | scaled_preset | 84 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9658 | 0.7500 | 0.0811 | 0.1463 | 0.5366 | 0.3873 | 0.5400 | 0.0019 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 84 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9775 | 1.0000 | 0.3784 | 0.5490 | 0.8780 | 0.4799 | 0.6892 | 0.0049 | 0.0010 | 595 |
| cicids2017 | scaled_preset | 101 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9688 | 1.0000 | 0.1351 | 0.2381 | 0.4850 | 0.3865 | 0.5676 | 0.0017 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 101 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9912 | 0.9118 | 0.8378 | 0.8732 | 0.9661 | 0.9101 | 0.9174 | 0.2261 | 0.0334 | 7328 |
| cicids2017 | scaled_preset | 101 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9727 | 1.0000 | 0.2432 | 0.3913 | 0.8696 | 0.4370 | 0.6216 | 0.0017 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 101 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9912 | 0.9118 | 0.8378 | 0.8732 | 0.9669 | 0.9082 | 0.9174 | 0.2205 | 0.0341 | 6554 |
| cicids2017 | scaled_preset | 168 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9736 | 1.0000 | 0.2703 | 0.4255 | 0.5960 | 0.5300 | 0.6351 | 0.0008 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 168 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9902 | 1.0000 | 0.7297 | 0.8438 | 0.9967 | 0.9743 | 0.8649 | 0.2163 | 0.0338 | 7748 |
| cicids2017 | scaled_preset | 168 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4595 | 0.6296 | 0.9031 | 0.5789 | 0.7297 | 0.0043 | 0.0009 | 478 |
| cicids2017 | scaled_preset | 168 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9736 | 1.0000 | 0.2703 | 0.4255 | 0.9021 | 0.5774 | 0.6351 | 0.0017 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 168 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9951 | 1.0000 | 0.8649 | 0.9275 | 0.9971 | 0.9703 | 0.9324 | 0.2104 | 0.0231 | 7394 |
| cicids2017 | scaled_preset | 168 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4595 | 0.6296 | 0.9006 | 0.5804 | 0.7297 | 0.0070 | 0.0013 | 559 |
| cicids2017 | scaled_preset | 168 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.6500 | validation_f1_max | 0.9463 | 0.3333 | 0.4865 | 0.3956 | 0.8957 | 0.3007 | 0.7250 | 261.0938 | 2.0912 | 24 |
| cicids2017 | scaled_preset | 168 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9736 | 1.0000 | 0.2703 | 0.4255 | 0.5963 | 0.5301 | 0.6351 | 0.0019 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 168 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9805 | 1.0000 | 0.4595 | 0.6296 | 0.9041 | 0.5796 | 0.7297 | 0.0043 | 0.0009 | 496 |
| cicids2017 | scaled_preset | 202 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1892 | 0.3182 | 0.6200 | 0.5565 | 0.5946 | 0.0016 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 202 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9941 | 0.9697 | 0.8649 | 0.9143 | 0.9895 | 0.9248 | 0.9319 | 0.2780 | 0.0338 | 7006 |
| cicids2017 | scaled_preset | 202 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9707 | 1.0000 | 0.1892 | 0.3182 | 0.9030 | 0.6001 | 0.5946 | 0.0025 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 202 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9941 | 0.9429 | 0.8919 | 0.9167 | 0.9903 | 0.9252 | 0.9449 | 0.2309 | 0.0339 | 6800 |
| cicids2017 | scaled_preset | 303 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9678 | 1.0000 | 0.1081 | 0.1951 | 0.4629 | 0.3236 | 0.5541 | 0.0015 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 303 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9883 | 0.8571 | 0.8108 | 0.8333 | 0.9917 | 0.8989 | 0.9029 | 0.2382 | 0.0346 | 7010 |
| cicids2017 | scaled_preset | 303 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9707 | 0.8889 | 0.2162 | 0.3478 | 0.8391 | 0.3782 | 0.6076 | 0.0025 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 303 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9844 | 0.8000 | 0.7568 | 0.7778 | 0.9893 | 0.8712 | 0.8748 | 0.2125 | 0.0338 | 7282 |
| cicids2017 | scaled_preset | 404 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9756 | 1.0000 | 0.3243 | 0.4898 | 0.5860 | 0.5040 | 0.6622 | 0.0018 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 404 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9980 | 1.0000 | 0.9459 | 0.9722 | 0.9845 | 0.9739 | 0.9730 | 0.2297 | 0.0232 | 6528 |
| cicids2017 | scaled_preset | 404 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9736 | 1.0000 | 0.2703 | 0.4255 | 0.8773 | 0.5426 | 0.6351 | 0.0019 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 404 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9971 | 0.9474 | 0.9730 | 0.9600 | 0.9847 | 0.9725 | 0.9855 | 0.2328 | 0.0339 | 6668 |
| cicids2017 | scaled_preset | 505 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9736 | 1.0000 | 0.2703 | 0.4255 | 0.5448 | 0.4674 | 0.6351 | 0.0021 | 0.0001 | 9 |
| cicids2017 | scaled_preset | 505 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9902 | 0.9355 | 0.7838 | 0.8529 | 0.9510 | 0.9053 | 0.8909 | 0.2253 | 0.0236 | 6834 |
| cicids2017 | scaled_preset | 505 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9736 | 0.9167 | 0.2973 | 0.4490 | 0.8979 | 0.5143 | 0.6481 | 0.0024 | 0.0002 | 9 |
| cicids2017 | scaled_preset | 505 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.9883 | 0.8788 | 0.7838 | 0.8286 | 0.9536 | 0.8975 | 0.8899 | 0.2215 | 0.0344 | 6476 |
| nsl_kdd | nisq_preset | 7 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6816 | 0.9479 | 0.5433 | 0.6907 | 0.8718 | 0.9277 | 0.7434 | 0.0021 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 7 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6934 | 0.8973 | 0.6000 | 0.7191 | 0.8581 | 0.9202 | 0.7350 | 0.1822 | 0.0346 | 17470 |
| nsl_kdd | nisq_preset | 7 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7188 | 0.9442 | 0.6060 | 0.7382 | 0.7396 | 0.8860 | 0.7691 | 0.0032 | 0.0008 | 1000 |
| nsl_kdd | nisq_preset | 7 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7695 | 0.9429 | 0.6896 | 0.7966 | 0.9056 | 0.9415 | 0.8052 | 0.0214 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 7 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7656 | 0.9119 | 0.7104 | 0.7987 | 0.8499 | 0.9119 | 0.7903 | 0.1893 | 0.0347 | 20330 |
| nsl_kdd | nisq_preset | 7 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7461 | 0.9116 | 0.6776 | 0.7774 | 0.8111 | 0.9066 | 0.7767 | 0.0038 | 0.0011 | 1279 |
| nsl_kdd | nisq_preset | 7 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.4500 | validation_f1_max | 0.8223 | 0.8885 | 0.8328 | 0.8598 | 0.8704 | 0.9007 | 0.8175 | 134.3095 | 1.1209 | 32 |
| nsl_kdd | nisq_preset | 7 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6895 | 0.9231 | 0.5731 | 0.7072 | 0.8847 | 0.9296 | 0.7414 | 0.0019 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 7 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6738 | 0.9615 | 0.5224 | 0.6770 | 0.7889 | 0.9025 | 0.7414 | 0.0030 | 0.0008 | 1000 |
| nsl_kdd | nisq_preset | 21 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6504 | 0.8750 | 0.5433 | 0.6703 | 0.8306 | 0.9080 | 0.6982 | 0.0019 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 21 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6777 | 0.8632 | 0.6030 | 0.7100 | 0.8421 | 0.9090 | 0.7111 | 0.1856 | 0.0239 | 14116 |
| nsl_kdd | nisq_preset | 21 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6543 | 0.9072 | 0.5254 | 0.6654 | 0.7268 | 0.8762 | 0.7118 | 0.0027 | 0.0007 | 865 |
| nsl_kdd | nisq_preset | 21 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.5918 | 0.8938 | 0.4269 | 0.5778 | 0.8505 | 0.9109 | 0.6654 | 0.0347 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 21 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6465 | 0.8348 | 0.5731 | 0.6796 | 0.8010 | 0.8759 | 0.6792 | 0.2030 | 0.0339 | 15794 |
| nsl_kdd | nisq_preset | 21 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7441 | 0.8696 | 0.7164 | 0.7856 | 0.8031 | 0.8676 | 0.7565 | 0.0044 | 0.0012 | 982 |
| nsl_kdd | nisq_preset | 21 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.5800 | validation_f1_max | 0.5508 | 1.0000 | 0.3134 | 0.4773 | 0.8303 | 0.8999 | 0.6567 | 130.6061 | 1.1261 | 32 |
| nsl_kdd | nisq_preset | 21 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6953 | 0.8978 | 0.6030 | 0.7214 | 0.8437 | 0.9158 | 0.7365 | 0.0017 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 21 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6875 | 0.9581 | 0.5463 | 0.6958 | 0.7854 | 0.8976 | 0.7505 | 0.0027 | 0.0007 | 820 |
| nsl_kdd | nisq_preset | 42 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6699 | 0.9663 | 0.5134 | 0.6706 | 0.8379 | 0.9116 | 0.7398 | 0.0018 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 42 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6758 | 0.9043 | 0.5642 | 0.6949 | 0.8612 | 0.9176 | 0.7256 | 0.1906 | 0.0338 | 14864 |
| nsl_kdd | nisq_preset | 42 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6504 | 0.9756 | 0.4776 | 0.6413 | 0.6955 | 0.8665 | 0.7275 | 0.0030 | 0.0008 | 946 |
| nsl_kdd | nisq_preset | 42 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7480 | 0.9402 | 0.6567 | 0.7733 | 0.8827 | 0.9314 | 0.7888 | 0.0336 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 42 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6973 | 0.9286 | 0.5821 | 0.7156 | 0.8578 | 0.9148 | 0.7487 | 0.1868 | 0.0336 | 19042 |
| nsl_kdd | nisq_preset | 42 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7441 | 0.9359 | 0.6537 | 0.7698 | 0.8035 | 0.8916 | 0.7845 | 0.0033 | 0.0008 | 1036 |
| nsl_kdd | nisq_preset | 42 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.4700 | validation_f1_max | 0.8301 | 0.8163 | 0.9552 | 0.8803 | 0.7292 | 0.7897 | 0.7742 | 139.4466 | 1.1333 | 32 |
| nsl_kdd | nisq_preset | 42 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6738 | 0.9421 | 0.5343 | 0.6819 | 0.8536 | 0.9172 | 0.7361 | 0.0019 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 42 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6602 | 0.9600 | 0.5015 | 0.6588 | 0.7709 | 0.8861 | 0.7310 | 0.0028 | 0.0008 | 892 |
| nsl_kdd | nisq_preset | 84 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6445 | 0.9422 | 0.4866 | 0.6417 | 0.8555 | 0.9201 | 0.7150 | 0.0020 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 84 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6699 | 0.9069 | 0.5522 | 0.6865 | 0.8703 | 0.9242 | 0.7224 | 0.1852 | 0.0232 | 15916 |
| nsl_kdd | nisq_preset | 84 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6445 | 0.9371 | 0.4896 | 0.6431 | 0.7659 | 0.8894 | 0.7137 | 0.0030 | 0.0008 | 946 |
| nsl_kdd | nisq_preset | 84 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7344 | 0.9198 | 0.6507 | 0.7622 | 0.8787 | 0.9240 | 0.7717 | 0.0328 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 84 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6719 | 0.8813 | 0.5761 | 0.6968 | 0.8584 | 0.9113 | 0.7146 | 0.1876 | 0.0338 | 19274 |
| nsl_kdd | nisq_preset | 84 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.5742 | 0.9091 | 0.3881 | 0.5439 | 0.7773 | 0.8828 | 0.6573 | 0.0037 | 0.0010 | 1180 |
| nsl_kdd | nisq_preset | 84 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.4400 | validation_f1_max | 0.8047 | 0.8827 | 0.8090 | 0.8442 | 0.8594 | 0.9045 | 0.8028 | 138.5828 | 1.1391 | 32 |
| nsl_kdd | nisq_preset | 84 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7012 | 0.9333 | 0.5851 | 0.7193 | 0.8631 | 0.9218 | 0.7530 | 0.0021 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 84 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6973 | 0.9286 | 0.5821 | 0.7156 | 0.8486 | 0.9151 | 0.7487 | 0.0028 | 0.0008 | 883 |
| nsl_kdd | nisq_preset | 101 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6758 | 0.9204 | 0.5522 | 0.6903 | 0.7572 | 0.8875 | 0.7309 | 0.0029 | 0.0007 | 892 |
| nsl_kdd | nisq_preset | 101 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7617 | 0.8930 | 0.7224 | 0.7987 | 0.8009 | 0.8754 | 0.7793 | 0.0049 | 0.0013 | 1117 |
| nsl_kdd | nisq_preset | 168 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6582 | 0.9598 | 0.4985 | 0.6562 | 0.8563 | 0.9189 | 0.7295 | 0.0020 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 168 | pca_random_forest | PCA -> Random Forest | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6602 | 0.9005 | 0.5403 | 0.6754 | 0.8643 | 0.9120 | 0.7137 | 0.1942 | 0.0344 | 14564 |
| nsl_kdd | nisq_preset | 168 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6387 | 0.9573 | 0.4687 | 0.6293 | 0.7473 | 0.8781 | 0.7146 | 0.0028 | 0.0006 | 757 |
| nsl_kdd | nisq_preset | 168 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.4980 | 0.9239 | 0.2537 | 0.3981 | 0.8772 | 0.9199 | 0.6071 | 0.0260 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 168 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.5957 | 0.9051 | 0.4269 | 0.5801 | 0.8681 | 0.9091 | 0.6711 | 0.1860 | 0.0339 | 15880 |
| nsl_kdd | nisq_preset | 168 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.7383 | 0.9036 | 0.6716 | 0.7705 | 0.8461 | 0.8645 | 0.7680 | 0.0044 | 0.0011 | 1018 |
| nsl_kdd | nisq_preset | 168 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 409 | 103 | 512 | 8 | 0.4700 | validation_f1_max | 0.5156 | 0.7771 | 0.3642 | 0.4959 | 0.7619 | 0.8032 | 0.5832 | 139.5151 | 1.1517 | 32 |
| nsl_kdd | nisq_preset | 168 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6504 | 0.9483 | 0.4925 | 0.6483 | 0.8814 | 0.9316 | 0.7208 | 0.0019 | 0.0001 | 9 |
| nsl_kdd | nisq_preset | 168 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6328 | 0.9682 | 0.4537 | 0.6179 | 0.6915 | 0.8633 | 0.7127 | 0.0029 | 0.0006 | 712 |
| nsl_kdd | nisq_preset | 202 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6855 | 0.9833 | 0.5284 | 0.6874 | 0.7626 | 0.8998 | 0.7557 | 0.0031 | 0.0008 | 946 |
| nsl_kdd | nisq_preset | 202 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.5391 | 0.9806 | 0.3015 | 0.4612 | 0.7898 | 0.9052 | 0.6451 | 0.0035 | 0.0008 | 946 |
| nsl_kdd | nisq_preset | 303 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6816 | 0.9135 | 0.5672 | 0.6998 | 0.7596 | 0.8890 | 0.7327 | 0.0029 | 0.0008 | 946 |
| nsl_kdd | nisq_preset | 303 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.5898 | 0.9845 | 0.3791 | 0.5474 | 0.8331 | 0.9219 | 0.6839 | 0.0036 | 0.0010 | 1162 |
| nsl_kdd | nisq_preset | 404 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6680 | 0.9275 | 0.5343 | 0.6780 | 0.7290 | 0.8727 | 0.7276 | 0.0032 | 0.0008 | 1000 |
| nsl_kdd | nisq_preset | 404 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.5039 | 0.9263 | 0.2627 | 0.4093 | 0.6858 | 0.8380 | 0.6116 | 0.0038 | 0.0009 | 1045 |
| nsl_kdd | nisq_preset | 505 | pca_svm | PCA -> SVM | classical_baseline | 409 | 103 | 512 | 8 |  | default_0.5 | 0.6621 | 0.9655 | 0.5015 | 0.6601 | 0.7039 | 0.8652 | 0.7338 | 0.0028 | 0.0007 | 865 |
| nsl_kdd | nisq_preset | 505 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 409 | 103 | 512 | 8 |  | default_0.5 | 0.5195 | 0.9684 | 0.2746 | 0.4279 | 0.7626 | 0.8814 | 0.6288 | 0.0034 | 0.0009 | 1027 |
| nsl_kdd | scaled_preset | 7 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6562 | 0.8997 | 0.5350 | 0.6710 | 0.8414 | 0.9112 | 0.7109 | 0.0014 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 7 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6709 | 0.8939 | 0.5648 | 0.6922 | 0.8444 | 0.8950 | 0.7187 | 0.2144 | 0.0339 | 26920 |
| nsl_kdd | scaled_preset | 7 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6758 | 0.9291 | 0.5469 | 0.6886 | 0.7032 | 0.8671 | 0.7338 | 0.0127 | 0.0036 | 1666 |
| nsl_kdd | scaled_preset | 7 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.5850 | 0.8994 | 0.4128 | 0.5659 | 0.8635 | 0.9125 | 0.6625 | 0.0023 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 7 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6387 | 0.8971 | 0.5067 | 0.6476 | 0.8373 | 0.8982 | 0.6981 | 0.2199 | 0.0337 | 32806 |
| nsl_kdd | scaled_preset | 7 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7227 | 0.9143 | 0.6364 | 0.7504 | 0.8131 | 0.8954 | 0.7615 | 0.0156 | 0.0045 | 2215 |
| nsl_kdd | scaled_preset | 7 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.4500 | validation_f1_max | 0.7920 | 0.8817 | 0.7884 | 0.8324 | 0.8730 | 0.9149 | 0.7936 | 264.0495 | 2.2661 | 32 |
| nsl_kdd | scaled_preset | 7 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6807 | 0.9365 | 0.5499 | 0.6930 | 0.8632 | 0.9222 | 0.7396 | 0.0020 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 7 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6455 | 0.9639 | 0.4769 | 0.6381 | 0.7331 | 0.8791 | 0.7215 | 0.0094 | 0.0024 | 1567 |
| nsl_kdd | scaled_preset | 21 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6523 | 0.9178 | 0.5156 | 0.6603 | 0.8404 | 0.9116 | 0.7139 | 0.0010 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 21 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7061 | 0.9469 | 0.5842 | 0.7226 | 0.8744 | 0.9287 | 0.7609 | 0.2373 | 0.0395 | 27420 |
| nsl_kdd | scaled_preset | 21 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6533 | 0.9158 | 0.5186 | 0.6622 | 0.7179 | 0.8699 | 0.7140 | 0.0090 | 0.0024 | 1558 |
| nsl_kdd | scaled_preset | 21 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.5449 | 0.9680 | 0.3159 | 0.4764 | 0.8879 | 0.9361 | 0.6481 | 0.0022 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 21 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6680 | 0.8931 | 0.5604 | 0.6886 | 0.8585 | 0.9114 | 0.7164 | 0.2217 | 0.0341 | 34484 |
| nsl_kdd | scaled_preset | 21 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7646 | 0.9011 | 0.7198 | 0.8003 | 0.8300 | 0.9087 | 0.7848 | 0.0114 | 0.0030 | 1990 |
| nsl_kdd | scaled_preset | 21 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.4000 | validation_f1_max | 0.7441 | 0.8425 | 0.7496 | 0.7934 | 0.8258 | 0.8675 | 0.7417 | 275.9339 | 2.3204 | 32 |
| nsl_kdd | scaled_preset | 21 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6895 | 0.9608 | 0.5484 | 0.6983 | 0.8606 | 0.9219 | 0.7530 | 0.0022 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 21 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6504 | 0.9563 | 0.4888 | 0.6469 | 0.7627 | 0.8895 | 0.7232 | 0.0089 | 0.0025 | 1540 |
| nsl_kdd | scaled_preset | 42 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6973 | 0.9093 | 0.5976 | 0.7212 | 0.8397 | 0.9132 | 0.7422 | 0.0010 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 42 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6748 | 0.9043 | 0.5633 | 0.6942 | 0.8346 | 0.9024 | 0.7250 | 0.2160 | 0.0342 | 25142 |
| nsl_kdd | scaled_preset | 42 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6699 | 0.9071 | 0.5529 | 0.6870 | 0.7270 | 0.8726 | 0.7226 | 0.0078 | 0.0023 | 1405 |
| nsl_kdd | scaled_preset | 42 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7539 | 0.9052 | 0.6975 | 0.7879 | 0.8509 | 0.9089 | 0.7793 | 0.0020 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 42 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6328 | 0.8438 | 0.5395 | 0.6582 | 0.8151 | 0.8858 | 0.6748 | 0.2105 | 0.1134 | 30340 |
| nsl_kdd | scaled_preset | 42 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.5547 | 0.9352 | 0.3443 | 0.5033 | 0.7764 | 0.8848 | 0.6495 | 0.0101 | 0.0029 | 1873 |
| nsl_kdd | scaled_preset | 42 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.5300 | validation_f1_max | 0.5371 | 0.9852 | 0.2981 | 0.4577 | 0.8571 | 0.9223 | 0.6448 | 266.2737 | 2.2712 | 32 |
| nsl_kdd | scaled_preset | 42 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7031 | 0.9087 | 0.6080 | 0.7286 | 0.8533 | 0.9166 | 0.7460 | 0.0021 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 42 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6865 | 0.8959 | 0.5902 | 0.7116 | 0.7644 | 0.8740 | 0.7299 | 0.0079 | 0.0022 | 1369 |
| nsl_kdd | scaled_preset | 84 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6357 | 0.9627 | 0.4620 | 0.6244 | 0.8230 | 0.9031 | 0.7140 | 0.0010 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 84 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7129 | 0.8839 | 0.6468 | 0.7470 | 0.8538 | 0.9141 | 0.7427 | 0.2208 | 0.0235 | 31140 |
| nsl_kdd | scaled_preset | 84 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6855 | 0.9486 | 0.5499 | 0.6962 | 0.7709 | 0.8955 | 0.7466 | 0.0098 | 0.0025 | 1666 |
| nsl_kdd | scaled_preset | 84 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7441 | 0.9575 | 0.6379 | 0.7657 | 0.8749 | 0.9316 | 0.7920 | 0.0021 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 84 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7412 | 0.8830 | 0.6975 | 0.7794 | 0.8430 | 0.9022 | 0.7609 | 0.2040 | 0.0340 | 35512 |
| nsl_kdd | scaled_preset | 84 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7471 | 0.8902 | 0.7004 | 0.7840 | 0.8210 | 0.9082 | 0.7681 | 0.0109 | 0.0030 | 1954 |
| nsl_kdd | scaled_preset | 84 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.5000 | validation_f1_max | 0.6611 | 0.9355 | 0.5186 | 0.6673 | 0.8715 | 0.9244 | 0.7253 | 272.4809 | 2.2500 | 32 |
| nsl_kdd | scaled_preset | 84 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6865 | 0.9557 | 0.5469 | 0.6957 | 0.8666 | 0.9254 | 0.7494 | 0.0021 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 84 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6592 | 0.9574 | 0.5022 | 0.6588 | 0.7399 | 0.8794 | 0.7299 | 0.0095 | 0.0024 | 1540 |
| nsl_kdd | scaled_preset | 101 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6963 | 0.9615 | 0.5589 | 0.7069 | 0.7263 | 0.8825 | 0.7582 | 0.0090 | 0.0024 | 1540 |
| nsl_kdd | scaled_preset | 101 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.5615 | 0.9549 | 0.3472 | 0.5093 | 0.7802 | 0.8854 | 0.6580 | 0.0109 | 0.0031 | 1873 |
| nsl_kdd | scaled_preset | 168 | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6494 | 0.9382 | 0.4978 | 0.6504 | 0.8428 | 0.9112 | 0.7177 | 0.0010 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 168 | pca_random_forest | PCA -> Random Forest | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6631 | 0.9528 | 0.5112 | 0.6654 | 0.8386 | 0.9110 | 0.7315 | 0.2176 | 0.0334 | 30270 |
| nsl_kdd | scaled_preset | 168 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6455 | 0.9118 | 0.5082 | 0.6526 | 0.6799 | 0.8556 | 0.7074 | 0.0092 | 0.0025 | 1576 |
| nsl_kdd | scaled_preset | 168 | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6221 | 0.9610 | 0.4411 | 0.6047 | 0.8839 | 0.9318 | 0.7036 | 0.0020 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 168 | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6562 | 0.8958 | 0.5380 | 0.6723 | 0.8160 | 0.8953 | 0.7095 | 0.3129 | 0.0335 | 35310 |
| nsl_kdd | scaled_preset | 168 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7080 | 0.8974 | 0.6259 | 0.7375 | 0.7617 | 0.8813 | 0.7450 | 0.0109 | 0.0031 | 1999 |
| nsl_kdd | scaled_preset | 168 | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 819 | 205 | 1024 | 8 | 0.2300 | validation_f1_max | 0.8203 | 0.8565 | 0.8718 | 0.8641 | 0.8423 | 0.8729 | 0.7971 | 268.7075 | 2.2365 | 32 |
| nsl_kdd | scaled_preset | 168 | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6523 | 0.9513 | 0.4948 | 0.6510 | 0.8512 | 0.9114 | 0.7233 | 0.0024 | 0.0001 | 9 |
| nsl_kdd | scaled_preset | 168 | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6240 | 0.9767 | 0.4367 | 0.6035 | 0.7859 | 0.8967 | 0.7084 | 0.0113 | 0.0025 | 1585 |
| nsl_kdd | scaled_preset | 202 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6533 | 0.9270 | 0.5112 | 0.6590 | 0.7221 | 0.8758 | 0.7173 | 0.0093 | 0.0026 | 1666 |
| nsl_kdd | scaled_preset | 202 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7422 | 0.9062 | 0.6766 | 0.7747 | 0.7779 | 0.8882 | 0.7717 | 0.0113 | 0.0035 | 2116 |
| nsl_kdd | scaled_preset | 303 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6768 | 0.9229 | 0.5529 | 0.6915 | 0.8653 | 0.9288 | 0.7325 | 0.0085 | 0.0024 | 1540 |
| nsl_kdd | scaled_preset | 303 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7686 | 0.9110 | 0.7168 | 0.8023 | 0.9063 | 0.9384 | 0.7918 | 0.0101 | 0.0033 | 1972 |
| nsl_kdd | scaled_preset | 404 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7051 | 0.9261 | 0.5976 | 0.7264 | 0.8094 | 0.9139 | 0.7535 | 0.0084 | 0.0024 | 1522 |
| nsl_kdd | scaled_preset | 404 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.7363 | 0.8790 | 0.6930 | 0.7750 | 0.7895 | 0.8927 | 0.7558 | 0.0100 | 0.0030 | 1792 |
| nsl_kdd | scaled_preset | 505 | pca_svm | PCA -> SVM | classical_baseline | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.6787 | 0.9858 | 0.5171 | 0.6784 | 0.7310 | 0.8809 | 0.7515 | 0.0088 | 0.0024 | 1513 |
| nsl_kdd | scaled_preset | 505 | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 819 | 205 | 1024 | 8 |  | default_0.5 | 0.5713 | 0.9715 | 0.3562 | 0.5213 | 0.8069 | 0.9100 | 0.6682 | 0.0104 | 0.0030 | 1774 |

## V2 - Resultados Agregados Consolidados

Descricao:
Agregacao final por `dataset`, `regime` e `pipeline`, contendo media, desvio, contagem de seeds e os `CI95` por bootstrap para `F1` e `ROC-AUC`.

Fonte: `results/final_submission_runs_v2/aggregated_results.csv`

| dataset | regime | pipeline | display_name | group | accuracy_mean | accuracy_std | n_runs | precision_mean | precision_std | precision_count | recall_mean | recall_std | recall_count | f1_mean | f1_std | f1_count | roc_auc_mean | roc_auc_std | roc_auc_count | pr_auc_mean | pr_auc_std | pr_auc_count | balanced_accuracy_mean | balanced_accuracy_std | balanced_accuracy_count | train_time_seconds_mean | train_time_seconds_std | train_time_seconds_count | inference_time_seconds_mean | inference_time_seconds_std | inference_time_seconds_count | num_parameters_mean | num_parameters_std | num_parameters_count | f1_ci95_low | f1_ci95_high | roc_auc_ci95_low | roc_auc_ci95_high | f1_mean_ci95 | roc_auc_mean_ci95 | accuracy_mean_std | precision_mean_std | recall_mean_std | f1_mean_std | roc_auc_mean_std | pr_auc_mean_std | balanced_accuracy_mean_std |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.9910 | 0.0063 | 5 | 0.9067 | 0.1088 | 5 | 0.8444 | 0.1438 | 5 | 0.8654 | 0.0970 | 5 | 0.9524 | 0.0658 | 5 | 0.8584 | 0.1308 | 5 | 0.9204 | 0.0717 | 5 | 0.1895 | 0.0069 | 5 | 0.0342 | 0.0005 | 5 | 5338.0000 | 192.6032 | 5 | 0.7922 | 0.9459 | 0.8956 | 0.9920 | 0.8654 ± 0.0970 [0.7922, 0.9459] | 0.9524 ± 0.0658 [0.8956, 0.9920] | 0.9910 ± 0.0063 | 0.9067 ± 0.1088 | 0.8444 ± 0.1438 | 0.8654 ± 0.0970 | 0.9524 ± 0.0658 | 0.8584 ± 0.1308 | 0.9204 ± 0.0717 |
| cicids2017 | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.9875 | 0.0080 | 5 | 0.8756 | 0.1461 | 5 | 0.7778 | 0.1712 | 5 | 0.8092 | 0.1281 | 5 | 0.9551 | 0.0587 | 5 | 0.8292 | 0.1299 | 5 | 0.8865 | 0.0855 | 5 | 0.1816 | 0.0094 | 5 | 0.0321 | 0.0045 | 5 | 5493.2000 | 263.7787 | 5 | 0.7128 | 0.9131 | 0.9047 | 0.9915 | 0.8092 ± 0.1281 [0.7128, 0.9131] | 0.9551 ± 0.0587 [0.9047, 0.9915] | 0.9875 ± 0.0080 | 0.8756 ± 0.1461 | 0.7778 ± 0.1712 | 0.8092 ± 0.1281 | 0.9551 ± 0.0587 | 0.8292 ± 0.1299 | 0.8865 ± 0.0855 |
| cicids2017 | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.9785 | 0.0037 | 5 | 0.9040 | 0.1171 | 5 | 0.4556 | 0.1326 | 5 | 0.5891 | 0.1081 | 5 | 0.8903 | 0.0194 | 5 | 0.5639 | 0.0766 | 5 | 0.7266 | 0.0653 | 5 | 0.0017 | 0.0001 | 5 | 0.0004 | 0.0000 | 5 | 330.4000 | 30.2539 | 5 | 0.4979 | 0.6770 | 0.8757 | 0.9054 | 0.5891 ± 0.1081 [0.4979, 0.6770] | 0.8903 ± 0.0194 [0.8757, 0.9054] | 0.9785 ± 0.0037 | 0.9040 ± 0.1171 | 0.4556 ± 0.1326 | 0.5891 ± 0.1081 | 0.8903 ± 0.0194 | 0.5639 ± 0.0766 | 0.7266 ± 0.0653 |
| cicids2017 | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.9789 | 0.0035 | 5 | 0.9778 | 0.0497 | 5 | 0.4111 | 0.1009 | 5 | 0.5723 | 0.0997 | 5 | 0.8840 | 0.0151 | 5 | 0.5401 | 0.0670 | 5 | 0.7054 | 0.0504 | 5 | 0.0022 | 0.0002 | 5 | 0.0004 | 0.0000 | 5 | 328.6000 | 24.3167 | 5 | 0.4914 | 0.6526 | 0.8732 | 0.8967 | 0.5723 ± 0.0997 [0.4914, 0.6526] | 0.8840 ± 0.0151 [0.8732, 0.8967] | 0.9789 ± 0.0035 | 0.9778 ± 0.0497 | 0.4111 ± 0.1009 | 0.5723 ± 0.0997 | 0.8840 ± 0.0151 | 0.5401 ± 0.0670 | 0.7054 ± 0.0504 |
| cicids2017 | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 0.9781 | 0.0029 | 5 | 0.9316 | 0.1027 | 5 | 0.4222 | 0.1152 | 5 | 0.5678 | 0.0983 | 5 | 0.8873 | 0.0211 | 5 | 0.5610 | 0.0812 | 5 | 0.7103 | 0.0567 | 5 | 0.0017 | 0.0001 | 5 | 0.0004 | 0.0000 | 5 | 350.2000 | 39.9462 | 5 | 0.4899 | 0.6432 | 0.8699 | 0.9034 | 0.5678 ± 0.0983 [0.4899, 0.6432] | 0.8873 ± 0.0211 [0.8699, 0.9034] | 0.9781 ± 0.0029 | 0.9316 ± 0.1027 | 0.4222 ± 0.1152 | 0.5678 ± 0.0983 | 0.8873 ± 0.0211 | 0.5610 ± 0.0812 | 0.7103 ± 0.0567 |
| cicids2017 | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.9145 | 0.0864 | 5 | 0.3341 | 0.1832 | 5 | 0.5000 | 0.2222 | 5 | 0.3490 | 0.1101 | 5 | 0.8792 | 0.0207 | 5 | 0.3519 | 0.1553 | 5 | 0.7148 | 0.0646 | 5 | 128.7318 | 1.9838 | 5 | 1.0439 | 0.0092 | 5 | 24.0000 | 0.0000 | 5 | 0.2636 | 0.4433 | 0.8632 | 0.8952 | 0.3490 ± 0.1101 [0.2636, 0.4433] | 0.8792 ± 0.0207 [0.8632, 0.8952] | 0.9145 ± 0.0864 | 0.3341 ± 0.1832 | 0.5000 ± 0.2222 | 0.3490 ± 0.1101 | 0.8792 ± 0.0207 | 0.3519 ± 0.1553 | 0.7148 ± 0.0646 |
| cicids2017 | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.9703 | 0.0029 | 5 | 1.0000 | 0.0000 | 5 | 0.1556 | 0.0824 | 5 | 0.2623 | 0.1218 | 5 | 0.5982 | 0.0727 | 5 | 0.5132 | 0.0740 | 5 | 0.5778 | 0.0412 | 5 | 0.0019 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.1712 | 0.3580 | 0.5442 | 0.6554 | 0.2623 ± 0.1218 [0.1712, 0.3580] | 0.5982 ± 0.0727 [0.5442, 0.6554] | 0.9703 ± 0.0029 | 1.0000 ± 0.0000 | 0.1556 ± 0.0824 | 0.2623 ± 0.1218 | 0.5982 ± 0.0727 | 0.5132 ± 0.0740 | 0.5778 ± 0.0412 |
| cicids2017 | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.9703 | 0.0029 | 5 | 1.0000 | 0.0000 | 5 | 0.1556 | 0.0824 | 5 | 0.2623 | 0.1218 | 5 | 0.5982 | 0.0731 | 5 | 0.5136 | 0.0743 | 5 | 0.5778 | 0.0412 | 5 | 0.0017 | 0.0003 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.1712 | 0.3580 | 0.5439 | 0.6557 | 0.2623 ± 0.1218 [0.1712, 0.3580] | 0.5982 ± 0.0731 [0.5439, 0.6557] | 0.9703 ± 0.0029 | 1.0000 ± 0.0000 | 0.1556 ± 0.0824 | 0.2623 ± 0.1218 | 0.5982 ± 0.0731 | 0.5136 ± 0.0743 | 0.5778 ± 0.0412 |
| cicids2017 | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.9703 | 0.0061 | 5 | 0.8000 | 0.4472 | 5 | 0.1556 | 0.1730 | 5 | 0.2413 | 0.2347 | 5 | 0.8824 | 0.0293 | 5 | 0.5526 | 0.0807 | 5 | 0.5778 | 0.0865 | 5 | 0.0325 | 0.0062 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.0821 | 0.4474 | 0.8608 | 0.9067 | 0.2413 ± 0.2347 [0.0821, 0.4474] | 0.8824 ± 0.0293 [0.8608, 0.9067] | 0.9703 ± 0.0061 | 0.8000 ± 0.4472 | 0.1556 ± 0.1730 | 0.2413 ± 0.2347 | 0.8824 ± 0.0293 | 0.5526 ± 0.0807 | 0.5778 ± 0.0865 |
| cicids2017 | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.9931 | 0.0034 | 10 | 0.9506 | 0.0494 | 10 | 0.8541 | 0.0745 | 10 | 0.8980 | 0.0510 | 10 | 0.9841 | 0.0152 | 10 | 0.9198 | 0.0429 | 10 | 0.9262 | 0.0374 | 10 | 0.2264 | 0.0216 | 10 | 0.0309 | 0.0051 | 10 | 7286.8000 | 647.1532 | 10 | 0.8690 | 0.9287 | 0.9746 | 0.9921 | 0.8980 ± 0.0510 [0.8690, 0.9287] | 0.9841 ± 0.0152 [0.9746, 0.9921] | 0.9931 ± 0.0034 | 0.9506 ± 0.0494 | 0.8541 ± 0.0745 | 0.8980 ± 0.0510 | 0.9841 ± 0.0152 | 0.9198 ± 0.0429 | 0.9262 ± 0.0374 |
| cicids2017 | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.9923 | 0.0042 | 10 | 0.9187 | 0.0653 | 10 | 0.8649 | 0.0709 | 10 | 0.8898 | 0.0594 | 10 | 0.9825 | 0.0143 | 10 | 0.9107 | 0.0483 | 10 | 0.9310 | 0.0360 | 10 | 0.2306 | 0.0349 | 10 | 0.0331 | 0.0035 | 10 | 7061.8000 | 594.0299 | 10 | 0.8540 | 0.9226 | 0.9739 | 0.9902 | 0.8898 ± 0.0594 [0.8540, 0.9226] | 0.9825 ± 0.0143 [0.9739, 0.9902] | 0.9923 ± 0.0042 | 0.9187 ± 0.0653 | 0.8649 ± 0.0709 | 0.8898 ± 0.0594 | 0.9825 ± 0.0143 | 0.9107 ± 0.0483 | 0.9310 ± 0.0360 |
| cicids2017 | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.9787 | 0.0016 | 5 | 0.9875 | 0.0280 | 5 | 0.4162 | 0.0410 | 5 | 0.5847 | 0.0416 | 5 | 0.8918 | 0.0101 | 5 | 0.5136 | 0.0454 | 5 | 0.7080 | 0.0205 | 5 | 0.0046 | 0.0002 | 5 | 0.0009 | 0.0001 | 5 | 541.0000 | 37.6497 | 5 | 0.5524 | 0.6169 | 0.8843 | 0.9000 | 0.5847 ± 0.0416 [0.5524, 0.6169] | 0.8918 ± 0.0101 [0.8843, 0.9000] | 0.9787 ± 0.0016 | 0.9875 ± 0.0280 | 0.4162 ± 0.0410 | 0.5847 ± 0.0416 | 0.8918 ± 0.0101 | 0.5136 ± 0.0454 | 0.7080 ± 0.0205 |
| cicids2017 | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 0.9787 | 0.0016 | 5 | 0.9875 | 0.0280 | 5 | 0.4162 | 0.0410 | 5 | 0.5847 | 0.0416 | 5 | 0.8848 | 0.0115 | 5 | 0.5124 | 0.0442 | 5 | 0.7080 | 0.0205 | 5 | 0.0048 | 0.0003 | 5 | 0.0010 | 0.0001 | 5 | 568.0000 | 62.3538 | 5 | 0.5524 | 0.6169 | 0.8767 | 0.8943 | 0.5847 ± 0.0416 [0.5524, 0.6169] | 0.8848 ± 0.0115 [0.8767, 0.8943] | 0.9787 ± 0.0016 | 0.9875 ± 0.0280 | 0.4162 ± 0.0410 | 0.5847 ± 0.0416 | 0.8848 ± 0.0115 | 0.5124 ± 0.0442 | 0.7080 ± 0.0205 |
| cicids2017 | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.9768 | 0.0030 | 5 | 0.9027 | 0.0784 | 5 | 0.4000 | 0.0616 | 5 | 0.5528 | 0.0696 | 5 | 0.8718 | 0.0363 | 5 | 0.4886 | 0.0642 | 5 | 0.6992 | 0.0311 | 5 | 0.0065 | 0.0014 | 5 | 0.0012 | 0.0002 | 5 | 537.4000 | 39.0231 | 5 | 0.4973 | 0.6082 | 0.8385 | 0.8931 | 0.5528 ± 0.0696 [0.4973, 0.6082] | 0.8718 ± 0.0363 [0.8385, 0.8931] | 0.9768 ± 0.0030 | 0.9027 ± 0.0784 | 0.4000 ± 0.0616 | 0.5528 ± 0.0696 | 0.8718 ± 0.0363 | 0.4886 ± 0.0642 | 0.6992 ± 0.0311 |
| cicids2017 | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.9726 | 0.0021 | 10 | 0.9706 | 0.0479 | 10 | 0.2486 | 0.0567 | 10 | 0.3927 | 0.0750 | 10 | 0.8772 | 0.0218 | 10 | 0.4925 | 0.0699 | 10 | 0.6242 | 0.0283 | 10 | 0.0021 | 0.0003 | 10 | 0.0001 | 0.0000 | 10 | 9.0000 | 0.0000 | 10 | 0.3453 | 0.4333 | 0.8638 | 0.8895 | 0.3927 ± 0.0750 [0.3453, 0.4333] | 0.8772 ± 0.0218 [0.8638, 0.8895] | 0.9726 ± 0.0021 | 0.9706 ± 0.0479 | 0.2486 ± 0.0567 | 0.3927 ± 0.0750 | 0.8772 ± 0.0218 | 0.4925 ± 0.0699 | 0.6242 ± 0.0283 |
| cicids2017 | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.9709 | 0.0030 | 10 | 0.9625 | 0.0844 | 10 | 0.2000 | 0.0767 | 10 | 0.3261 | 0.1084 | 10 | 0.5397 | 0.0530 | 10 | 0.4408 | 0.0766 | 10 | 0.5999 | 0.0384 | 10 | 0.0014 | 0.0005 | 10 | 0.0001 | 0.0000 | 10 | 9.0000 | 0.0000 | 10 | 0.2609 | 0.3890 | 0.5086 | 0.5707 | 0.3261 ± 0.1084 [0.2609, 0.3890] | 0.5397 ± 0.0530 [0.5086, 0.5707] | 0.9709 ± 0.0030 | 0.9625 ± 0.0844 | 0.2000 ± 0.0767 | 0.3261 ± 0.1084 | 0.5397 ± 0.0530 | 0.4408 ± 0.0766 | 0.5999 ± 0.0384 |
| cicids2017 | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.9334 | 0.0152 | 5 | 0.2544 | 0.0546 | 5 | 0.4054 | 0.0855 | 5 | 0.3073 | 0.0539 | 5 | 0.8288 | 0.0583 | 5 | 0.2814 | 0.1051 | 5 | 0.6793 | 0.0387 | 5 | 256.9936 | 9.2974 | 5 | 2.0854 | 0.0267 | 5 | 24.0000 | 0.0000 | 5 | 0.2709 | 0.3536 | 0.7832 | 0.8730 | 0.3073 ± 0.0539 [0.2709, 0.3536] | 0.8288 ± 0.0583 [0.7832, 0.8730] | 0.9334 ± 0.0152 | 0.2544 ± 0.0546 | 0.4054 ± 0.0855 | 0.3073 ± 0.0539 | 0.8288 ± 0.0583 | 0.2814 ± 0.1051 | 0.6793 ± 0.0387 |
| cicids2017 | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.9701 | 0.0032 | 5 | 0.9167 | 0.1179 | 5 | 0.1838 | 0.0750 | 5 | 0.3031 | 0.1119 | 5 | 0.5417 | 0.0437 | 5 | 0.4314 | 0.0662 | 5 | 0.5917 | 0.0378 | 5 | 0.0019 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.2054 | 0.3835 | 0.5039 | 0.5745 | 0.3031 ± 0.1119 [0.2054, 0.3835] | 0.5417 ± 0.0437 [0.5039, 0.5745] | 0.9701 ± 0.0032 | 0.9167 ± 0.1179 | 0.1838 ± 0.0750 | 0.3031 ± 0.1119 | 0.5417 ± 0.0437 | 0.4314 ± 0.0662 | 0.5917 ± 0.0378 |
| nsl_kdd | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.7047 | 0.1573 | 5 | 0.8729 | 0.0850 | 5 | 0.6549 | 0.2944 | 5 | 0.7115 | 0.2058 | 5 | 0.8102 | 0.0620 | 5 | 0.8596 | 0.0579 | 5 | 0.7269 | 0.1022 | 5 | 136.4920 | 3.9258 | 5 | 1.1342 | 0.0120 | 5 | 32.0000 | 0.0000 | 5 | 0.5579 | 0.8649 | 0.7618 | 0.8580 | 0.7115 ± 0.2058 [0.5579, 0.8649] | 0.8102 ± 0.0620 [0.7618, 0.8580] | 0.7047 ± 0.1573 | 0.8729 ± 0.0850 | 0.6549 ± 0.2944 | 0.7115 ± 0.2058 | 0.8102 ± 0.0620 | 0.8596 ± 0.0579 | 0.7269 ± 0.1022 |
| nsl_kdd | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.6754 | 0.0122 | 5 | 0.8944 | 0.0178 | 5 | 0.5719 | 0.0283 | 5 | 0.6972 | 0.0176 | 5 | 0.8592 | 0.0106 | 5 | 0.9166 | 0.0061 | 5 | 0.7216 | 0.0096 | 5 | 0.1875 | 0.0048 | 5 | 0.0300 | 0.0059 | 5 | 15386.0000 | 1340.2448 | 5 | 0.6837 | 0.7106 | 0.8503 | 0.8666 | 0.6972 ± 0.0176 [0.6837, 0.7106] | 0.8592 ± 0.0106 [0.8503, 0.8666] | 0.6754 ± 0.0122 | 0.8944 ± 0.0178 | 0.5719 ± 0.0283 | 0.6972 ± 0.0176 | 0.8592 ± 0.0106 | 0.9166 ± 0.0061 | 0.7216 ± 0.0096 |
| nsl_kdd | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.6820 | 0.0204 | 5 | 0.9289 | 0.0198 | 5 | 0.5576 | 0.0442 | 5 | 0.6956 | 0.0308 | 5 | 0.8653 | 0.0176 | 5 | 0.9232 | 0.0071 | 5 | 0.7376 | 0.0116 | 5 | 0.0019 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6697 | 0.7177 | 0.8515 | 0.8791 | 0.6956 ± 0.0308 [0.6697, 0.7177] | 0.8653 ± 0.0176 [0.8515, 0.8791] | 0.6820 ± 0.0204 | 0.9289 ± 0.0198 | 0.5576 ± 0.0442 | 0.6956 ± 0.0308 | 0.8653 ± 0.0176 | 0.9232 ± 0.0071 | 0.7376 ± 0.0116 |
| nsl_kdd | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.6754 | 0.0629 | 5 | 0.8923 | 0.0364 | 5 | 0.5737 | 0.1004 | 5 | 0.6942 | 0.0784 | 5 | 0.8471 | 0.0266 | 5 | 0.9046 | 0.0162 | 5 | 0.7208 | 0.0496 | 5 | 0.1905 | 0.0071 | 5 | 0.0340 | 0.0004 | 5 | 18064.0000 | 2090.3406 | 5 | 0.6271 | 0.7550 | 0.8237 | 0.8624 | 0.6942 ± 0.0784 [0.6271, 0.7550] | 0.8471 ± 0.0266 [0.8237, 0.8624] | 0.6754 ± 0.0629 | 0.8923 ± 0.0364 | 0.5737 ± 0.1004 | 0.6942 ± 0.0784 | 0.8471 ± 0.0266 | 0.9046 ± 0.0162 | 0.7208 ± 0.0496 |
| nsl_kdd | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 0.6680 | 0.0237 | 10 | 0.9432 | 0.0265 | 10 | 0.5251 | 0.0427 | 10 | 0.6733 | 0.0325 | 10 | 0.7387 | 0.0247 | 10 | 0.8810 | 0.0111 | 10 | 0.7317 | 0.0183 | 10 | 0.0030 | 0.0002 | 10 | 0.0008 | 0.0001 | 10 | 916.3000 | 73.6132 | 10 | 0.6551 | 0.6932 | 0.7238 | 0.7528 | 0.6733 ± 0.0325 [0.6551, 0.6932] | 0.7387 ± 0.0247 [0.7238, 0.7528] | 0.6680 ± 0.0237 | 0.9432 ± 0.0265 | 0.5251 ± 0.0427 | 0.6733 ± 0.0325 | 0.7387 ± 0.0247 | 0.8810 ± 0.0111 | 0.7317 ± 0.0183 |
| nsl_kdd | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.6703 | 0.0252 | 5 | 0.9553 | 0.0154 | 5 | 0.5212 | 0.0482 | 5 | 0.6730 | 0.0374 | 5 | 0.7770 | 0.0563 | 5 | 0.8929 | 0.0196 | 5 | 0.7369 | 0.0155 | 5 | 0.0028 | 0.0001 | 5 | 0.0007 | 0.0001 | 5 | 861.4000 | 105.6494 | 5 | 0.6424 | 0.7002 | 0.7297 | 0.8211 | 0.6730 ± 0.0374 [0.6424, 0.7002] | 0.7770 ± 0.0563 [0.7297, 0.8211] | 0.6703 ± 0.0252 | 0.9553 ± 0.0154 | 0.5212 ± 0.0482 | 0.6730 ± 0.0374 | 0.7770 ± 0.0563 | 0.8929 ± 0.0196 | 0.7369 ± 0.0155 |
| nsl_kdd | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.6609 | 0.0150 | 5 | 0.9382 | 0.0366 | 5 | 0.5170 | 0.0258 | 5 | 0.6659 | 0.0183 | 5 | 0.8504 | 0.0163 | 5 | 0.9173 | 0.0077 | 5 | 0.7252 | 0.0187 | 5 | 0.0020 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6504 | 0.6798 | 0.8372 | 0.8623 | 0.6659 ± 0.0183 [0.6504, 0.6798] | 0.8504 ± 0.0163 [0.8372, 0.8623] | 0.6609 ± 0.0150 | 0.9382 ± 0.0366 | 0.5170 ± 0.0258 | 0.6659 ± 0.0183 | 0.8504 ± 0.0163 | 0.9173 ± 0.0077 | 0.7252 ± 0.0187 |
| nsl_kdd | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.6684 | 0.1181 | 5 | 0.9241 | 0.0197 | 5 | 0.5355 | 0.1890 | 5 | 0.6616 | 0.1712 | 5 | 0.8790 | 0.0196 | 5 | 0.9256 | 0.0116 | 5 | 0.7276 | 0.0868 | 5 | 0.0297 | 0.0058 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.5091 | 0.7804 | 0.8623 | 0.8946 | 0.6616 ± 0.1712 [0.5091, 0.7804] | 0.8790 ± 0.0196 [0.8623, 0.8946] | 0.6684 ± 0.1181 | 0.9241 ± 0.0197 | 0.5355 ± 0.1890 | 0.6616 ± 0.1712 | 0.8790 ± 0.0196 | 0.9256 ± 0.0116 | 0.7276 ± 0.0868 |
| nsl_kdd | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.6461 | 0.1091 | 10 | 0.9283 | 0.0388 | 10 | 0.5048 | 0.1984 | 10 | 0.6292 | 0.1653 | 10 | 0.7913 | 0.0443 | 10 | 0.8835 | 0.0243 | 10 | 0.7092 | 0.0701 | 10 | 0.0039 | 0.0005 | 10 | 0.0010 | 0.0001 | 10 | 1079.2000 | 102.7735 | 10 | 0.5289 | 0.7246 | 0.7623 | 0.8145 | 0.6292 ± 0.1653 [0.5289, 0.7246] | 0.7913 ± 0.0443 [0.7623, 0.8145] | 0.6461 ± 0.1091 | 0.9283 ± 0.0388 | 0.5048 ± 0.1984 | 0.6292 ± 0.1653 | 0.7913 ± 0.0443 | 0.8835 ± 0.0243 | 0.7092 ± 0.0701 |
| nsl_kdd | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.7109 | 0.1144 | 5 | 0.9003 | 0.0593 | 5 | 0.6453 | 0.2341 | 5 | 0.7230 | 0.1661 | 5 | 0.8539 | 0.0200 | 5 | 0.9004 | 0.0279 | 5 | 0.7405 | 0.0621 | 5 | 269.4891 | 4.7704 | 5 | 2.2689 | 0.0319 | 5 | 32.0000 | 0.0000 | 5 | 0.5809 | 0.8373 | 0.8382 | 0.8692 | 0.7230 ± 0.1661 [0.5809, 0.8373] | 0.8539 ± 0.0200 [0.8382, 0.8692] | 0.7109 ± 0.1144 | 0.9003 ± 0.0593 | 0.6453 ± 0.2341 | 0.7230 ± 0.1661 | 0.8539 ± 0.0200 | 0.9004 ± 0.0279 | 0.7405 ± 0.0621 |
| nsl_kdd | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.6855 | 0.0224 | 5 | 0.9163 | 0.0315 | 5 | 0.5741 | 0.0489 | 5 | 0.7043 | 0.0313 | 5 | 0.8491 | 0.0159 | 5 | 0.9103 | 0.0127 | 5 | 0.7358 | 0.0166 | 5 | 0.2212 | 0.0093 | 5 | 0.0329 | 0.0058 | 5 | 28178.4000 | 2476.1023 | 5 | 0.6819 | 0.7307 | 0.8381 | 0.8624 | 0.7043 ± 0.0313 [0.6819, 0.7307] | 0.8491 ± 0.0159 [0.8381, 0.8624] | 0.6855 ± 0.0224 | 0.9163 ± 0.0315 | 0.5741 ± 0.0489 | 0.7043 ± 0.0313 | 0.8491 ± 0.0159 | 0.9103 ± 0.0127 | 0.7358 ± 0.0166 |
| nsl_kdd | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.6877 | 0.0883 | 10 | 0.9161 | 0.0292 | 10 | 0.5817 | 0.1633 | 10 | 0.6958 | 0.1289 | 10 | 0.8063 | 0.0415 | 10 | 0.8993 | 0.0174 | 10 | 0.7355 | 0.0549 | 10 | 0.0112 | 0.0016 | 10 | 0.0032 | 0.0005 | 10 | 1955.8000 | 137.3332 | 10 | 0.6167 | 0.7653 | 0.7851 | 0.8338 | 0.6958 ± 0.1289 [0.6167, 0.7653] | 0.8063 ± 0.0415 [0.7851, 0.8338] | 0.6877 ± 0.0883 | 0.9161 ± 0.0292 | 0.5817 ± 0.1633 | 0.6958 ± 0.1289 | 0.8063 ± 0.0415 | 0.8993 ± 0.0174 | 0.7355 ± 0.0549 |
| nsl_kdd | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.6824 | 0.0187 | 5 | 0.9426 | 0.0210 | 5 | 0.5496 | 0.0401 | 5 | 0.6933 | 0.0277 | 5 | 0.8590 | 0.0066 | 5 | 0.9195 | 0.0055 | 5 | 0.7422 | 0.0117 | 5 | 0.0022 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6689 | 0.7149 | 0.8539 | 0.8640 | 0.6933 ± 0.0277 [0.6689, 0.7149] | 0.8590 ± 0.0066 [0.8539, 0.8640] | 0.6824 ± 0.0187 | 0.9426 ± 0.0210 | 0.5496 ± 0.0401 | 0.6933 ± 0.0277 | 0.8590 ± 0.0066 | 0.9195 ± 0.0055 | 0.7422 ± 0.0117 |
| nsl_kdd | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.6674 | 0.0436 | 5 | 0.8826 | 0.0224 | 5 | 0.5684 | 0.0746 | 5 | 0.6892 | 0.0527 | 5 | 0.8340 | 0.0185 | 5 | 0.8986 | 0.0094 | 5 | 0.7120 | 0.0316 | 5 | 0.2338 | 0.0448 | 5 | 0.0497 | 0.0356 | 5 | 33690.4000 | 2155.1378 | 5 | 0.6568 | 0.7365 | 0.8199 | 0.8481 | 0.6892 ± 0.0527 [0.6568, 0.7365] | 0.8340 ± 0.0185 [0.8199, 0.8481] | 0.6674 ± 0.0436 | 0.8826 ± 0.0224 | 0.5684 ± 0.0746 | 0.6892 ± 0.0527 | 0.8340 ± 0.0185 | 0.8986 ± 0.0094 | 0.7120 ± 0.0316 |
| nsl_kdd | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 0.6740 | 0.0192 | 10 | 0.9336 | 0.0246 | 10 | 0.5414 | 0.0278 | 10 | 0.6849 | 0.0228 | 10 | 0.7453 | 0.0552 | 10 | 0.8842 | 0.0224 | 10 | 0.7337 | 0.0181 | 10 | 0.0092 | 0.0013 | 10 | 0.0026 | 0.0004 | 10 | 1565.2000 | 83.1168 | 10 | 0.6717 | 0.6986 | 0.7159 | 0.7809 | 0.6849 ± 0.0228 [0.6717, 0.6986] | 0.7453 ± 0.0552 [0.7159, 0.7809] | 0.6740 ± 0.0192 | 0.9336 ± 0.0246 | 0.5414 ± 0.0278 | 0.6849 ± 0.0228 | 0.7453 ± 0.0552 | 0.8842 ± 0.0224 | 0.7337 ± 0.0181 |
| nsl_kdd | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.6582 | 0.0232 | 5 | 0.9256 | 0.0252 | 5 | 0.5216 | 0.0503 | 5 | 0.6655 | 0.0356 | 5 | 0.8375 | 0.0082 | 5 | 0.9101 | 0.0040 | 5 | 0.7197 | 0.0128 | 5 | 0.0011 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6389 | 0.6969 | 0.8300 | 0.8418 | 0.6655 ± 0.0356 [0.6389, 0.6969] | 0.8375 ± 0.0082 [0.8300, 0.8418] | 0.6582 ± 0.0232 | 0.9256 ± 0.0252 | 0.5216 ± 0.0503 | 0.6655 ± 0.0356 | 0.8375 ± 0.0082 | 0.9101 ± 0.0040 | 0.7197 ± 0.0128 |
| nsl_kdd | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.6531 | 0.0227 | 5 | 0.9500 | 0.0313 | 5 | 0.4990 | 0.0566 | 5 | 0.6518 | 0.0393 | 5 | 0.7572 | 0.0211 | 5 | 0.8837 | 0.0092 | 5 | 0.7226 | 0.0088 | 5 | 0.0094 | 0.0012 | 5 | 0.0024 | 0.0001 | 5 | 1520.2000 | 86.6528 | 5 | 0.6215 | 0.6840 | 0.7407 | 0.7727 | 0.6518 ± 0.0393 [0.6215, 0.6840] | 0.7572 ± 0.0211 [0.7407, 0.7727] | 0.6531 ± 0.0227 | 0.9500 ± 0.0313 | 0.4990 ± 0.0566 | 0.6518 ± 0.0393 | 0.7572 ± 0.0211 | 0.8837 ± 0.0092 | 0.7226 ± 0.0088 |
| nsl_kdd | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.6500 | 0.0945 | 5 | 0.9382 | 0.0331 | 5 | 0.5010 | 0.1604 | 5 | 0.6401 | 0.1334 | 5 | 0.8722 | 0.0152 | 5 | 0.9242 | 0.0125 | 5 | 0.7171 | 0.0660 | 5 | 0.0021 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.5379 | 0.7424 | 0.8600 | 0.8837 | 0.6401 ± 0.1334 [0.5379, 0.7424] | 0.8722 ± 0.0152 [0.8600, 0.8837] | 0.6500 ± 0.0945 | 0.9382 ± 0.0331 | 0.5010 ± 0.1604 | 0.6401 ± 0.1334 | 0.8722 ± 0.0152 | 0.9242 ± 0.0125 | 0.7171 ± 0.0660 |

## V2 - Resumo Mean ± Std do Regime NISQ

Descricao:
Resumo restrito ao `nisq_preset`, preservando o enquadramento controlado `512/512 + 8 features quanticas`.

Fonte: `results/final_submission_runs_v2/nisq_preset/aggregated/summary_mean_std.csv`

| dataset | regime | pipeline | display_name | group | accuracy_mean | accuracy_std | n_runs | precision_mean | precision_std | precision_count | recall_mean | recall_std | recall_count | f1_mean | f1_std | f1_count | roc_auc_mean | roc_auc_std | roc_auc_count | pr_auc_mean | pr_auc_std | pr_auc_count | balanced_accuracy_mean | balanced_accuracy_std | balanced_accuracy_count | train_time_seconds_mean | train_time_seconds_std | train_time_seconds_count | inference_time_seconds_mean | inference_time_seconds_std | inference_time_seconds_count | num_parameters_mean | num_parameters_std | num_parameters_count | f1_ci95_low | f1_ci95_high | roc_auc_ci95_low | roc_auc_ci95_high | f1_mean_ci95 | roc_auc_mean_ci95 | accuracy_mean_std | precision_mean_std | recall_mean_std | f1_mean_std | roc_auc_mean_std | pr_auc_mean_std | balanced_accuracy_mean_std |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.9703 | 0.0029 | 5 | 1.0000 | 0.0000 | 5 | 0.1556 | 0.0824 | 5 | 0.2623 | 0.1218 | 5 | 0.5982 | 0.0731 | 5 | 0.5136 | 0.0743 | 5 | 0.5778 | 0.0412 | 5 | 0.0017 | 0.0003 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.1712 | 0.3580 | 0.5439 | 0.6557 | 0.2623 ± 0.1218 [0.1712, 0.3580] | 0.5982 ± 0.0731 [0.5439, 0.6557] | 0.9703 ± 0.0029 | 1.0000 ± 0.0000 | 0.1556 ± 0.0824 | 0.2623 ± 0.1218 | 0.5982 ± 0.0731 | 0.5136 ± 0.0743 | 0.5778 ± 0.0412 |
| cicids2017 | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.9910 | 0.0063 | 5 | 0.9067 | 0.1088 | 5 | 0.8444 | 0.1438 | 5 | 0.8654 | 0.0970 | 5 | 0.9524 | 0.0658 | 5 | 0.8584 | 0.1308 | 5 | 0.9204 | 0.0717 | 5 | 0.1895 | 0.0069 | 5 | 0.0342 | 0.0005 | 5 | 5338.0000 | 192.6032 | 5 | 0.7922 | 0.9459 | 0.8956 | 0.9920 | 0.8654 ± 0.0970 [0.7922, 0.9459] | 0.9524 ± 0.0658 [0.8956, 0.9920] | 0.9910 ± 0.0063 | 0.9067 ± 0.1088 | 0.8444 ± 0.1438 | 0.8654 ± 0.0970 | 0.9524 ± 0.0658 | 0.8584 ± 0.1308 | 0.9204 ± 0.0717 |
| cicids2017 | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 0.9781 | 0.0029 | 5 | 0.9316 | 0.1027 | 5 | 0.4222 | 0.1152 | 5 | 0.5678 | 0.0983 | 5 | 0.8873 | 0.0211 | 5 | 0.5610 | 0.0812 | 5 | 0.7103 | 0.0567 | 5 | 0.0017 | 0.0001 | 5 | 0.0004 | 0.0000 | 5 | 350.2000 | 39.9462 | 5 | 0.4899 | 0.6432 | 0.8699 | 0.9034 | 0.5678 ± 0.0983 [0.4899, 0.6432] | 0.8873 ± 0.0211 [0.8699, 0.9034] | 0.9781 ± 0.0029 | 0.9316 ± 0.1027 | 0.4222 ± 0.1152 | 0.5678 ± 0.0983 | 0.8873 ± 0.0211 | 0.5610 ± 0.0812 | 0.7103 ± 0.0567 |
| cicids2017 | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.9703 | 0.0061 | 5 | 0.8000 | 0.4472 | 5 | 0.1556 | 0.1730 | 5 | 0.2413 | 0.2347 | 5 | 0.8824 | 0.0293 | 5 | 0.5526 | 0.0807 | 5 | 0.5778 | 0.0865 | 5 | 0.0325 | 0.0062 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.0821 | 0.4474 | 0.8608 | 0.9067 | 0.2413 ± 0.2347 [0.0821, 0.4474] | 0.8824 ± 0.0293 [0.8608, 0.9067] | 0.9703 ± 0.0061 | 0.8000 ± 0.4472 | 0.1556 ± 0.1730 | 0.2413 ± 0.2347 | 0.8824 ± 0.0293 | 0.5526 ± 0.0807 | 0.5778 ± 0.0865 |
| cicids2017 | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.9875 | 0.0080 | 5 | 0.8756 | 0.1461 | 5 | 0.7778 | 0.1712 | 5 | 0.8092 | 0.1281 | 5 | 0.9551 | 0.0587 | 5 | 0.8292 | 0.1299 | 5 | 0.8865 | 0.0855 | 5 | 0.1816 | 0.0094 | 5 | 0.0321 | 0.0045 | 5 | 5493.2000 | 263.7787 | 5 | 0.7128 | 0.9131 | 0.9047 | 0.9915 | 0.8092 ± 0.1281 [0.7128, 0.9131] | 0.9551 ± 0.0587 [0.9047, 0.9915] | 0.9875 ± 0.0080 | 0.8756 ± 0.1461 | 0.7778 ± 0.1712 | 0.8092 ± 0.1281 | 0.9551 ± 0.0587 | 0.8292 ± 0.1299 | 0.8865 ± 0.0855 |
| cicids2017 | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.9789 | 0.0035 | 5 | 0.9778 | 0.0497 | 5 | 0.4111 | 0.1009 | 5 | 0.5723 | 0.0997 | 5 | 0.8840 | 0.0151 | 5 | 0.5401 | 0.0670 | 5 | 0.7054 | 0.0504 | 5 | 0.0022 | 0.0002 | 5 | 0.0004 | 0.0000 | 5 | 328.6000 | 24.3167 | 5 | 0.4914 | 0.6526 | 0.8732 | 0.8967 | 0.5723 ± 0.0997 [0.4914, 0.6526] | 0.8840 ± 0.0151 [0.8732, 0.8967] | 0.9789 ± 0.0035 | 0.9778 ± 0.0497 | 0.4111 ± 0.1009 | 0.5723 ± 0.0997 | 0.8840 ± 0.0151 | 0.5401 ± 0.0670 | 0.7054 ± 0.0504 |
| cicids2017 | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.9145 | 0.0864 | 5 | 0.3341 | 0.1832 | 5 | 0.5000 | 0.2222 | 5 | 0.3490 | 0.1101 | 5 | 0.8792 | 0.0207 | 5 | 0.3519 | 0.1553 | 5 | 0.7148 | 0.0646 | 5 | 128.7318 | 1.9838 | 5 | 1.0439 | 0.0092 | 5 | 24.0000 | 0.0000 | 5 | 0.2636 | 0.4433 | 0.8632 | 0.8952 | 0.3490 ± 0.1101 [0.2636, 0.4433] | 0.8792 ± 0.0207 [0.8632, 0.8952] | 0.9145 ± 0.0864 | 0.3341 ± 0.1832 | 0.5000 ± 0.2222 | 0.3490 ± 0.1101 | 0.8792 ± 0.0207 | 0.3519 ± 0.1553 | 0.7148 ± 0.0646 |
| cicids2017 | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.9703 | 0.0029 | 5 | 1.0000 | 0.0000 | 5 | 0.1556 | 0.0824 | 5 | 0.2623 | 0.1218 | 5 | 0.5982 | 0.0727 | 5 | 0.5132 | 0.0740 | 5 | 0.5778 | 0.0412 | 5 | 0.0019 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.1712 | 0.3580 | 0.5442 | 0.6554 | 0.2623 ± 0.1218 [0.1712, 0.3580] | 0.5982 ± 0.0727 [0.5442, 0.6554] | 0.9703 ± 0.0029 | 1.0000 ± 0.0000 | 0.1556 ± 0.0824 | 0.2623 ± 0.1218 | 0.5982 ± 0.0727 | 0.5132 ± 0.0740 | 0.5778 ± 0.0412 |
| cicids2017 | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.9785 | 0.0037 | 5 | 0.9040 | 0.1171 | 5 | 0.4556 | 0.1326 | 5 | 0.5891 | 0.1081 | 5 | 0.8903 | 0.0194 | 5 | 0.5639 | 0.0766 | 5 | 0.7266 | 0.0653 | 5 | 0.0017 | 0.0001 | 5 | 0.0004 | 0.0000 | 5 | 330.4000 | 30.2539 | 5 | 0.4979 | 0.6770 | 0.8757 | 0.9054 | 0.5891 ± 0.1081 [0.4979, 0.6770] | 0.8903 ± 0.0194 [0.8757, 0.9054] | 0.9785 ± 0.0037 | 0.9040 ± 0.1171 | 0.4556 ± 0.1326 | 0.5891 ± 0.1081 | 0.8903 ± 0.0194 | 0.5639 ± 0.0766 | 0.7266 ± 0.0653 |
| nsl_kdd | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.6609 | 0.0150 | 5 | 0.9382 | 0.0366 | 5 | 0.5170 | 0.0258 | 5 | 0.6659 | 0.0183 | 5 | 0.8504 | 0.0163 | 5 | 0.9173 | 0.0077 | 5 | 0.7252 | 0.0187 | 5 | 0.0020 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6504 | 0.6798 | 0.8372 | 0.8623 | 0.6659 ± 0.0183 [0.6504, 0.6798] | 0.8504 ± 0.0163 [0.8372, 0.8623] | 0.6609 ± 0.0150 | 0.9382 ± 0.0366 | 0.5170 ± 0.0258 | 0.6659 ± 0.0183 | 0.8504 ± 0.0163 | 0.9173 ± 0.0077 | 0.7252 ± 0.0187 |
| nsl_kdd | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.6754 | 0.0122 | 5 | 0.8944 | 0.0178 | 5 | 0.5719 | 0.0283 | 5 | 0.6972 | 0.0176 | 5 | 0.8592 | 0.0106 | 5 | 0.9166 | 0.0061 | 5 | 0.7216 | 0.0096 | 5 | 0.1875 | 0.0048 | 5 | 0.0300 | 0.0059 | 5 | 15386.0000 | 1340.2448 | 5 | 0.6837 | 0.7106 | 0.8503 | 0.8666 | 0.6972 ± 0.0176 [0.6837, 0.7106] | 0.8592 ± 0.0106 [0.8503, 0.8666] | 0.6754 ± 0.0122 | 0.8944 ± 0.0178 | 0.5719 ± 0.0283 | 0.6972 ± 0.0176 | 0.8592 ± 0.0106 | 0.9166 ± 0.0061 | 0.7216 ± 0.0096 |
| nsl_kdd | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 0.6680 | 0.0237 | 10 | 0.9432 | 0.0265 | 10 | 0.5251 | 0.0427 | 10 | 0.6733 | 0.0325 | 10 | 0.7387 | 0.0247 | 10 | 0.8810 | 0.0111 | 10 | 0.7317 | 0.0183 | 10 | 0.0030 | 0.0002 | 10 | 0.0008 | 0.0001 | 10 | 916.3000 | 73.6132 | 10 | 0.6551 | 0.6932 | 0.7238 | 0.7528 | 0.6733 ± 0.0325 [0.6551, 0.6932] | 0.7387 ± 0.0247 [0.7238, 0.7528] | 0.6680 ± 0.0237 | 0.9432 ± 0.0265 | 0.5251 ± 0.0427 | 0.6733 ± 0.0325 | 0.7387 ± 0.0247 | 0.8810 ± 0.0111 | 0.7317 ± 0.0183 |
| nsl_kdd | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.6684 | 0.1181 | 5 | 0.9241 | 0.0197 | 5 | 0.5355 | 0.1890 | 5 | 0.6616 | 0.1712 | 5 | 0.8790 | 0.0196 | 5 | 0.9256 | 0.0116 | 5 | 0.7276 | 0.0868 | 5 | 0.0297 | 0.0058 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.5091 | 0.7804 | 0.8623 | 0.8946 | 0.6616 ± 0.1712 [0.5091, 0.7804] | 0.8790 ± 0.0196 [0.8623, 0.8946] | 0.6684 ± 0.1181 | 0.9241 ± 0.0197 | 0.5355 ± 0.1890 | 0.6616 ± 0.1712 | 0.8790 ± 0.0196 | 0.9256 ± 0.0116 | 0.7276 ± 0.0868 |
| nsl_kdd | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.6754 | 0.0629 | 5 | 0.8923 | 0.0364 | 5 | 0.5737 | 0.1004 | 5 | 0.6942 | 0.0784 | 5 | 0.8471 | 0.0266 | 5 | 0.9046 | 0.0162 | 5 | 0.7208 | 0.0496 | 5 | 0.1905 | 0.0071 | 5 | 0.0340 | 0.0004 | 5 | 18064.0000 | 2090.3406 | 5 | 0.6271 | 0.7550 | 0.8237 | 0.8624 | 0.6942 ± 0.0784 [0.6271, 0.7550] | 0.8471 ± 0.0266 [0.8237, 0.8624] | 0.6754 ± 0.0629 | 0.8923 ± 0.0364 | 0.5737 ± 0.1004 | 0.6942 ± 0.0784 | 0.8471 ± 0.0266 | 0.9046 ± 0.0162 | 0.7208 ± 0.0496 |
| nsl_kdd | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.6461 | 0.1091 | 10 | 0.9283 | 0.0388 | 10 | 0.5048 | 0.1984 | 10 | 0.6292 | 0.1653 | 10 | 0.7913 | 0.0443 | 10 | 0.8835 | 0.0243 | 10 | 0.7092 | 0.0701 | 10 | 0.0039 | 0.0005 | 10 | 0.0010 | 0.0001 | 10 | 1079.2000 | 102.7735 | 10 | 0.5289 | 0.7246 | 0.7623 | 0.8145 | 0.6292 ± 0.1653 [0.5289, 0.7246] | 0.7913 ± 0.0443 [0.7623, 0.8145] | 0.6461 ± 0.1091 | 0.9283 ± 0.0388 | 0.5048 ± 0.1984 | 0.6292 ± 0.1653 | 0.7913 ± 0.0443 | 0.8835 ± 0.0243 | 0.7092 ± 0.0701 |
| nsl_kdd | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.7047 | 0.1573 | 5 | 0.8729 | 0.0850 | 5 | 0.6549 | 0.2944 | 5 | 0.7115 | 0.2058 | 5 | 0.8102 | 0.0620 | 5 | 0.8596 | 0.0579 | 5 | 0.7269 | 0.1022 | 5 | 136.4920 | 3.9258 | 5 | 1.1342 | 0.0120 | 5 | 32.0000 | 0.0000 | 5 | 0.5579 | 0.8649 | 0.7618 | 0.8580 | 0.7115 ± 0.2058 [0.5579, 0.8649] | 0.8102 ± 0.0620 [0.7618, 0.8580] | 0.7047 ± 0.1573 | 0.8729 ± 0.0850 | 0.6549 ± 0.2944 | 0.7115 ± 0.2058 | 0.8102 ± 0.0620 | 0.8596 ± 0.0579 | 0.7269 ± 0.1022 |
| nsl_kdd | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.6820 | 0.0204 | 5 | 0.9289 | 0.0198 | 5 | 0.5576 | 0.0442 | 5 | 0.6956 | 0.0308 | 5 | 0.8653 | 0.0176 | 5 | 0.9232 | 0.0071 | 5 | 0.7376 | 0.0116 | 5 | 0.0019 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6697 | 0.7177 | 0.8515 | 0.8791 | 0.6956 ± 0.0308 [0.6697, 0.7177] | 0.8653 ± 0.0176 [0.8515, 0.8791] | 0.6820 ± 0.0204 | 0.9289 ± 0.0198 | 0.5576 ± 0.0442 | 0.6956 ± 0.0308 | 0.8653 ± 0.0176 | 0.9232 ± 0.0071 | 0.7376 ± 0.0116 |
| nsl_kdd | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.6703 | 0.0252 | 5 | 0.9553 | 0.0154 | 5 | 0.5212 | 0.0482 | 5 | 0.6730 | 0.0374 | 5 | 0.7770 | 0.0563 | 5 | 0.8929 | 0.0196 | 5 | 0.7369 | 0.0155 | 5 | 0.0028 | 0.0001 | 5 | 0.0007 | 0.0001 | 5 | 861.4000 | 105.6494 | 5 | 0.6424 | 0.7002 | 0.7297 | 0.8211 | 0.6730 ± 0.0374 [0.6424, 0.7002] | 0.7770 ± 0.0563 [0.7297, 0.8211] | 0.6703 ± 0.0252 | 0.9553 ± 0.0154 | 0.5212 ± 0.0482 | 0.6730 ± 0.0374 | 0.7770 ± 0.0563 | 0.8929 ± 0.0196 | 0.7369 ± 0.0155 |

## V2 - Resumo Mean ± Std do Regime Escalado

Descricao:
Resumo restrito ao `scaled_preset`, usado para verificar robustez do frame hibrido em escala superior ao preset NISQ.

Fonte: `results/final_submission_runs_v2/scaled_preset/aggregated/summary_mean_std.csv`

| dataset | regime | pipeline | display_name | group | accuracy_mean | accuracy_std | n_runs | precision_mean | precision_std | precision_count | recall_mean | recall_std | recall_count | f1_mean | f1_std | f1_count | roc_auc_mean | roc_auc_std | roc_auc_count | pr_auc_mean | pr_auc_std | pr_auc_count | balanced_accuracy_mean | balanced_accuracy_std | balanced_accuracy_count | train_time_seconds_mean | train_time_seconds_std | train_time_seconds_count | inference_time_seconds_mean | inference_time_seconds_std | inference_time_seconds_count | num_parameters_mean | num_parameters_std | num_parameters_count | f1_ci95_low | f1_ci95_high | roc_auc_ci95_low | roc_auc_ci95_high | f1_mean_ci95 | roc_auc_mean_ci95 | accuracy_mean_std | precision_mean_std | recall_mean_std | f1_mean_std | roc_auc_mean_std | pr_auc_mean_std | balanced_accuracy_mean_std |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.9709 | 0.0030 | 10 | 0.9625 | 0.0844 | 10 | 0.2000 | 0.0767 | 10 | 0.3261 | 0.1084 | 10 | 0.5397 | 0.0530 | 10 | 0.4408 | 0.0766 | 10 | 0.5999 | 0.0384 | 10 | 0.0014 | 0.0005 | 10 | 0.0001 | 0.0000 | 10 | 9.0000 | 0.0000 | 10 | 0.2609 | 0.3890 | 0.5086 | 0.5707 | 0.3261 ± 0.1084 [0.2609, 0.3890] | 0.5397 ± 0.0530 [0.5086, 0.5707] | 0.9709 ± 0.0030 | 0.9625 ± 0.0844 | 0.2000 ± 0.0767 | 0.3261 ± 0.1084 | 0.5397 ± 0.0530 | 0.4408 ± 0.0766 | 0.5999 ± 0.0384 |
| cicids2017 | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.9931 | 0.0034 | 10 | 0.9506 | 0.0494 | 10 | 0.8541 | 0.0745 | 10 | 0.8980 | 0.0510 | 10 | 0.9841 | 0.0152 | 10 | 0.9198 | 0.0429 | 10 | 0.9262 | 0.0374 | 10 | 0.2264 | 0.0216 | 10 | 0.0309 | 0.0051 | 10 | 7286.8000 | 647.1532 | 10 | 0.8690 | 0.9287 | 0.9746 | 0.9921 | 0.8980 ± 0.0510 [0.8690, 0.9287] | 0.9841 ± 0.0152 [0.9746, 0.9921] | 0.9931 ± 0.0034 | 0.9506 ± 0.0494 | 0.8541 ± 0.0745 | 0.8980 ± 0.0510 | 0.9841 ± 0.0152 | 0.9198 ± 0.0429 | 0.9262 ± 0.0374 |
| cicids2017 | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 0.9787 | 0.0016 | 5 | 0.9875 | 0.0280 | 5 | 0.4162 | 0.0410 | 5 | 0.5847 | 0.0416 | 5 | 0.8848 | 0.0115 | 5 | 0.5124 | 0.0442 | 5 | 0.7080 | 0.0205 | 5 | 0.0048 | 0.0003 | 5 | 0.0010 | 0.0001 | 5 | 568.0000 | 62.3538 | 5 | 0.5524 | 0.6169 | 0.8767 | 0.8943 | 0.5847 ± 0.0416 [0.5524, 0.6169] | 0.8848 ± 0.0115 [0.8767, 0.8943] | 0.9787 ± 0.0016 | 0.9875 ± 0.0280 | 0.4162 ± 0.0410 | 0.5847 ± 0.0416 | 0.8848 ± 0.0115 | 0.5124 ± 0.0442 | 0.7080 ± 0.0205 |
| cicids2017 | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.9726 | 0.0021 | 10 | 0.9706 | 0.0479 | 10 | 0.2486 | 0.0567 | 10 | 0.3927 | 0.0750 | 10 | 0.8772 | 0.0218 | 10 | 0.4925 | 0.0699 | 10 | 0.6242 | 0.0283 | 10 | 0.0021 | 0.0003 | 10 | 0.0001 | 0.0000 | 10 | 9.0000 | 0.0000 | 10 | 0.3453 | 0.4333 | 0.8638 | 0.8895 | 0.3927 ± 0.0750 [0.3453, 0.4333] | 0.8772 ± 0.0218 [0.8638, 0.8895] | 0.9726 ± 0.0021 | 0.9706 ± 0.0479 | 0.2486 ± 0.0567 | 0.3927 ± 0.0750 | 0.8772 ± 0.0218 | 0.4925 ± 0.0699 | 0.6242 ± 0.0283 |
| cicids2017 | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.9923 | 0.0042 | 10 | 0.9187 | 0.0653 | 10 | 0.8649 | 0.0709 | 10 | 0.8898 | 0.0594 | 10 | 0.9825 | 0.0143 | 10 | 0.9107 | 0.0483 | 10 | 0.9310 | 0.0360 | 10 | 0.2306 | 0.0349 | 10 | 0.0331 | 0.0035 | 10 | 7061.8000 | 594.0299 | 10 | 0.8540 | 0.9226 | 0.9739 | 0.9902 | 0.8898 ± 0.0594 [0.8540, 0.9226] | 0.9825 ± 0.0143 [0.9739, 0.9902] | 0.9923 ± 0.0042 | 0.9187 ± 0.0653 | 0.8649 ± 0.0709 | 0.8898 ± 0.0594 | 0.9825 ± 0.0143 | 0.9107 ± 0.0483 | 0.9310 ± 0.0360 |
| cicids2017 | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.9768 | 0.0030 | 5 | 0.9027 | 0.0784 | 5 | 0.4000 | 0.0616 | 5 | 0.5528 | 0.0696 | 5 | 0.8718 | 0.0363 | 5 | 0.4886 | 0.0642 | 5 | 0.6992 | 0.0311 | 5 | 0.0065 | 0.0014 | 5 | 0.0012 | 0.0002 | 5 | 537.4000 | 39.0231 | 5 | 0.4973 | 0.6082 | 0.8385 | 0.8931 | 0.5528 ± 0.0696 [0.4973, 0.6082] | 0.8718 ± 0.0363 [0.8385, 0.8931] | 0.9768 ± 0.0030 | 0.9027 ± 0.0784 | 0.4000 ± 0.0616 | 0.5528 ± 0.0696 | 0.8718 ± 0.0363 | 0.4886 ± 0.0642 | 0.6992 ± 0.0311 |
| cicids2017 | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.9334 | 0.0152 | 5 | 0.2544 | 0.0546 | 5 | 0.4054 | 0.0855 | 5 | 0.3073 | 0.0539 | 5 | 0.8288 | 0.0583 | 5 | 0.2814 | 0.1051 | 5 | 0.6793 | 0.0387 | 5 | 256.9936 | 9.2974 | 5 | 2.0854 | 0.0267 | 5 | 24.0000 | 0.0000 | 5 | 0.2709 | 0.3536 | 0.7832 | 0.8730 | 0.3073 ± 0.0539 [0.2709, 0.3536] | 0.8288 ± 0.0583 [0.7832, 0.8730] | 0.9334 ± 0.0152 | 0.2544 ± 0.0546 | 0.4054 ± 0.0855 | 0.3073 ± 0.0539 | 0.8288 ± 0.0583 | 0.2814 ± 0.1051 | 0.6793 ± 0.0387 |
| cicids2017 | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.9701 | 0.0032 | 5 | 0.9167 | 0.1179 | 5 | 0.1838 | 0.0750 | 5 | 0.3031 | 0.1119 | 5 | 0.5417 | 0.0437 | 5 | 0.4314 | 0.0662 | 5 | 0.5917 | 0.0378 | 5 | 0.0019 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.2054 | 0.3835 | 0.5039 | 0.5745 | 0.3031 ± 0.1119 [0.2054, 0.3835] | 0.5417 ± 0.0437 [0.5039, 0.5745] | 0.9701 ± 0.0032 | 0.9167 ± 0.1179 | 0.1838 ± 0.0750 | 0.3031 ± 0.1119 | 0.5417 ± 0.0437 | 0.4314 ± 0.0662 | 0.5917 ± 0.0378 |
| cicids2017 | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.9787 | 0.0016 | 5 | 0.9875 | 0.0280 | 5 | 0.4162 | 0.0410 | 5 | 0.5847 | 0.0416 | 5 | 0.8918 | 0.0101 | 5 | 0.5136 | 0.0454 | 5 | 0.7080 | 0.0205 | 5 | 0.0046 | 0.0002 | 5 | 0.0009 | 0.0001 | 5 | 541.0000 | 37.6497 | 5 | 0.5524 | 0.6169 | 0.8843 | 0.9000 | 0.5847 ± 0.0416 [0.5524, 0.6169] | 0.8918 ± 0.0101 [0.8843, 0.9000] | 0.9787 ± 0.0016 | 0.9875 ± 0.0280 | 0.4162 ± 0.0410 | 0.5847 ± 0.0416 | 0.8918 ± 0.0101 | 0.5136 ± 0.0454 | 0.7080 ± 0.0205 |
| nsl_kdd | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.6582 | 0.0232 | 5 | 0.9256 | 0.0252 | 5 | 0.5216 | 0.0503 | 5 | 0.6655 | 0.0356 | 5 | 0.8375 | 0.0082 | 5 | 0.9101 | 0.0040 | 5 | 0.7197 | 0.0128 | 5 | 0.0011 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6389 | 0.6969 | 0.8300 | 0.8418 | 0.6655 ± 0.0356 [0.6389, 0.6969] | 0.8375 ± 0.0082 [0.8300, 0.8418] | 0.6582 ± 0.0232 | 0.9256 ± 0.0252 | 0.5216 ± 0.0503 | 0.6655 ± 0.0356 | 0.8375 ± 0.0082 | 0.9101 ± 0.0040 | 0.7197 ± 0.0128 |
| nsl_kdd | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.6855 | 0.0224 | 5 | 0.9163 | 0.0315 | 5 | 0.5741 | 0.0489 | 5 | 0.7043 | 0.0313 | 5 | 0.8491 | 0.0159 | 5 | 0.9103 | 0.0127 | 5 | 0.7358 | 0.0166 | 5 | 0.2212 | 0.0093 | 5 | 0.0329 | 0.0058 | 5 | 28178.4000 | 2476.1023 | 5 | 0.6819 | 0.7307 | 0.8381 | 0.8624 | 0.7043 ± 0.0313 [0.6819, 0.7307] | 0.8491 ± 0.0159 [0.8381, 0.8624] | 0.6855 ± 0.0224 | 0.9163 ± 0.0315 | 0.5741 ± 0.0489 | 0.7043 ± 0.0313 | 0.8491 ± 0.0159 | 0.9103 ± 0.0127 | 0.7358 ± 0.0166 |
| nsl_kdd | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 0.6740 | 0.0192 | 10 | 0.9336 | 0.0246 | 10 | 0.5414 | 0.0278 | 10 | 0.6849 | 0.0228 | 10 | 0.7453 | 0.0552 | 10 | 0.8842 | 0.0224 | 10 | 0.7337 | 0.0181 | 10 | 0.0092 | 0.0013 | 10 | 0.0026 | 0.0004 | 10 | 1565.2000 | 83.1168 | 10 | 0.6717 | 0.6986 | 0.7159 | 0.7809 | 0.6849 ± 0.0228 [0.6717, 0.6986] | 0.7453 ± 0.0552 [0.7159, 0.7809] | 0.6740 ± 0.0192 | 0.9336 ± 0.0246 | 0.5414 ± 0.0278 | 0.6849 ± 0.0228 | 0.7453 ± 0.0552 | 0.8842 ± 0.0224 | 0.7337 ± 0.0181 |
| nsl_kdd | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.6500 | 0.0945 | 5 | 0.9382 | 0.0331 | 5 | 0.5010 | 0.1604 | 5 | 0.6401 | 0.1334 | 5 | 0.8722 | 0.0152 | 5 | 0.9242 | 0.0125 | 5 | 0.7171 | 0.0660 | 5 | 0.0021 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.5379 | 0.7424 | 0.8600 | 0.8837 | 0.6401 ± 0.1334 [0.5379, 0.7424] | 0.8722 ± 0.0152 [0.8600, 0.8837] | 0.6500 ± 0.0945 | 0.9382 ± 0.0331 | 0.5010 ± 0.1604 | 0.6401 ± 0.1334 | 0.8722 ± 0.0152 | 0.9242 ± 0.0125 | 0.7171 ± 0.0660 |
| nsl_kdd | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.6674 | 0.0436 | 5 | 0.8826 | 0.0224 | 5 | 0.5684 | 0.0746 | 5 | 0.6892 | 0.0527 | 5 | 0.8340 | 0.0185 | 5 | 0.8986 | 0.0094 | 5 | 0.7120 | 0.0316 | 5 | 0.2338 | 0.0448 | 5 | 0.0497 | 0.0356 | 5 | 33690.4000 | 2155.1378 | 5 | 0.6568 | 0.7365 | 0.8199 | 0.8481 | 0.6892 ± 0.0527 [0.6568, 0.7365] | 0.8340 ± 0.0185 [0.8199, 0.8481] | 0.6674 ± 0.0436 | 0.8826 ± 0.0224 | 0.5684 ± 0.0746 | 0.6892 ± 0.0527 | 0.8340 ± 0.0185 | 0.8986 ± 0.0094 | 0.7120 ± 0.0316 |
| nsl_kdd | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.6877 | 0.0883 | 10 | 0.9161 | 0.0292 | 10 | 0.5817 | 0.1633 | 10 | 0.6958 | 0.1289 | 10 | 0.8063 | 0.0415 | 10 | 0.8993 | 0.0174 | 10 | 0.7355 | 0.0549 | 10 | 0.0112 | 0.0016 | 10 | 0.0032 | 0.0005 | 10 | 1955.8000 | 137.3332 | 10 | 0.6167 | 0.7653 | 0.7851 | 0.8338 | 0.6958 ± 0.1289 [0.6167, 0.7653] | 0.8063 ± 0.0415 [0.7851, 0.8338] | 0.6877 ± 0.0883 | 0.9161 ± 0.0292 | 0.5817 ± 0.1633 | 0.6958 ± 0.1289 | 0.8063 ± 0.0415 | 0.8993 ± 0.0174 | 0.7355 ± 0.0549 |
| nsl_kdd | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.7109 | 0.1144 | 5 | 0.9003 | 0.0593 | 5 | 0.6453 | 0.2341 | 5 | 0.7230 | 0.1661 | 5 | 0.8539 | 0.0200 | 5 | 0.9004 | 0.0279 | 5 | 0.7405 | 0.0621 | 5 | 269.4891 | 4.7704 | 5 | 2.2689 | 0.0319 | 5 | 32.0000 | 0.0000 | 5 | 0.5809 | 0.8373 | 0.8382 | 0.8692 | 0.7230 ± 0.1661 [0.5809, 0.8373] | 0.8539 ± 0.0200 [0.8382, 0.8692] | 0.7109 ± 0.1144 | 0.9003 ± 0.0593 | 0.6453 ± 0.2341 | 0.7230 ± 0.1661 | 0.8539 ± 0.0200 | 0.9004 ± 0.0279 | 0.7405 ± 0.0621 |
| nsl_kdd | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.6824 | 0.0187 | 5 | 0.9426 | 0.0210 | 5 | 0.5496 | 0.0401 | 5 | 0.6933 | 0.0277 | 5 | 0.8590 | 0.0066 | 5 | 0.9195 | 0.0055 | 5 | 0.7422 | 0.0117 | 5 | 0.0022 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6689 | 0.7149 | 0.8539 | 0.8640 | 0.6933 ± 0.0277 [0.6689, 0.7149] | 0.8590 ± 0.0066 [0.8539, 0.8640] | 0.6824 ± 0.0187 | 0.9426 ± 0.0210 | 0.5496 ± 0.0401 | 0.6933 ± 0.0277 | 0.8590 ± 0.0066 | 0.9195 ± 0.0055 | 0.7422 ± 0.0117 |
| nsl_kdd | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.6531 | 0.0227 | 5 | 0.9500 | 0.0313 | 5 | 0.4990 | 0.0566 | 5 | 0.6518 | 0.0393 | 5 | 0.7572 | 0.0211 | 5 | 0.8837 | 0.0092 | 5 | 0.7226 | 0.0088 | 5 | 0.0094 | 0.0012 | 5 | 0.0024 | 0.0001 | 5 | 1520.2000 | 86.6528 | 5 | 0.6215 | 0.6840 | 0.7407 | 0.7727 | 0.6518 ± 0.0393 [0.6215, 0.6840] | 0.7572 ± 0.0211 [0.7407, 0.7727] | 0.6531 ± 0.0227 | 0.9500 ± 0.0313 | 0.4990 ± 0.0566 | 0.6518 ± 0.0393 | 0.7572 ± 0.0211 | 0.8837 ± 0.0092 | 0.7226 ± 0.0088 |

## V2 - Tabela Principal de Performance

Descricao:
Tabela principal com todos os pipelines mantidos na rodada final v2, pronta para montagem das tabelas do artigo.

Fonte: `results/final_submission_runs_v2/final_tables/main_performance_table.csv`

| dataset | regime | pipeline | display_name | group | accuracy_mean | accuracy_std | n_runs | precision_mean | precision_std | precision_count | recall_mean | recall_std | recall_count | f1_mean | f1_std | f1_count | roc_auc_mean | roc_auc_std | roc_auc_count | pr_auc_mean | pr_auc_std | pr_auc_count | balanced_accuracy_mean | balanced_accuracy_std | balanced_accuracy_count | train_time_seconds_mean | train_time_seconds_std | train_time_seconds_count | inference_time_seconds_mean | inference_time_seconds_std | inference_time_seconds_count | num_parameters_mean | num_parameters_std | num_parameters_count | f1_ci95_low | f1_ci95_high | roc_auc_ci95_low | roc_auc_ci95_high | f1_mean_ci95 | roc_auc_mean_ci95 | accuracy_mean_std | precision_mean_std | recall_mean_std | f1_mean_std | roc_auc_mean_std | pr_auc_mean_std | balanced_accuracy_mean_std |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.9910 | 0.0063 | 5 | 0.9067 | 0.1088 | 5 | 0.8444 | 0.1438 | 5 | 0.8654 | 0.0970 | 5 | 0.9524 | 0.0658 | 5 | 0.8584 | 0.1308 | 5 | 0.9204 | 0.0717 | 5 | 0.1895 | 0.0069 | 5 | 0.0342 | 0.0005 | 5 | 5338.0000 | 192.6032 | 5 | 0.7922 | 0.9459 | 0.8956 | 0.9920 | 0.8654 ± 0.0970 [0.7922, 0.9459] | 0.9524 ± 0.0658 [0.8956, 0.9920] | 0.9910 ± 0.0063 | 0.9067 ± 0.1088 | 0.8444 ± 0.1438 | 0.8654 ± 0.0970 | 0.9524 ± 0.0658 | 0.8584 ± 0.1308 | 0.9204 ± 0.0717 |
| cicids2017 | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.9875 | 0.0080 | 5 | 0.8756 | 0.1461 | 5 | 0.7778 | 0.1712 | 5 | 0.8092 | 0.1281 | 5 | 0.9551 | 0.0587 | 5 | 0.8292 | 0.1299 | 5 | 0.8865 | 0.0855 | 5 | 0.1816 | 0.0094 | 5 | 0.0321 | 0.0045 | 5 | 5493.2000 | 263.7787 | 5 | 0.7128 | 0.9131 | 0.9047 | 0.9915 | 0.8092 ± 0.1281 [0.7128, 0.9131] | 0.9551 ± 0.0587 [0.9047, 0.9915] | 0.9875 ± 0.0080 | 0.8756 ± 0.1461 | 0.7778 ± 0.1712 | 0.8092 ± 0.1281 | 0.9551 ± 0.0587 | 0.8292 ± 0.1299 | 0.8865 ± 0.0855 |
| cicids2017 | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.9785 | 0.0037 | 5 | 0.9040 | 0.1171 | 5 | 0.4556 | 0.1326 | 5 | 0.5891 | 0.1081 | 5 | 0.8903 | 0.0194 | 5 | 0.5639 | 0.0766 | 5 | 0.7266 | 0.0653 | 5 | 0.0017 | 0.0001 | 5 | 0.0004 | 0.0000 | 5 | 330.4000 | 30.2539 | 5 | 0.4979 | 0.6770 | 0.8757 | 0.9054 | 0.5891 ± 0.1081 [0.4979, 0.6770] | 0.8903 ± 0.0194 [0.8757, 0.9054] | 0.9785 ± 0.0037 | 0.9040 ± 0.1171 | 0.4556 ± 0.1326 | 0.5891 ± 0.1081 | 0.8903 ± 0.0194 | 0.5639 ± 0.0766 | 0.7266 ± 0.0653 |
| cicids2017 | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.9789 | 0.0035 | 5 | 0.9778 | 0.0497 | 5 | 0.4111 | 0.1009 | 5 | 0.5723 | 0.0997 | 5 | 0.8840 | 0.0151 | 5 | 0.5401 | 0.0670 | 5 | 0.7054 | 0.0504 | 5 | 0.0022 | 0.0002 | 5 | 0.0004 | 0.0000 | 5 | 328.6000 | 24.3167 | 5 | 0.4914 | 0.6526 | 0.8732 | 0.8967 | 0.5723 ± 0.0997 [0.4914, 0.6526] | 0.8840 ± 0.0151 [0.8732, 0.8967] | 0.9789 ± 0.0035 | 0.9778 ± 0.0497 | 0.4111 ± 0.1009 | 0.5723 ± 0.0997 | 0.8840 ± 0.0151 | 0.5401 ± 0.0670 | 0.7054 ± 0.0504 |
| cicids2017 | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 0.9781 | 0.0029 | 5 | 0.9316 | 0.1027 | 5 | 0.4222 | 0.1152 | 5 | 0.5678 | 0.0983 | 5 | 0.8873 | 0.0211 | 5 | 0.5610 | 0.0812 | 5 | 0.7103 | 0.0567 | 5 | 0.0017 | 0.0001 | 5 | 0.0004 | 0.0000 | 5 | 350.2000 | 39.9462 | 5 | 0.4899 | 0.6432 | 0.8699 | 0.9034 | 0.5678 ± 0.0983 [0.4899, 0.6432] | 0.8873 ± 0.0211 [0.8699, 0.9034] | 0.9781 ± 0.0029 | 0.9316 ± 0.1027 | 0.4222 ± 0.1152 | 0.5678 ± 0.0983 | 0.8873 ± 0.0211 | 0.5610 ± 0.0812 | 0.7103 ± 0.0567 |
| cicids2017 | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.9145 | 0.0864 | 5 | 0.3341 | 0.1832 | 5 | 0.5000 | 0.2222 | 5 | 0.3490 | 0.1101 | 5 | 0.8792 | 0.0207 | 5 | 0.3519 | 0.1553 | 5 | 0.7148 | 0.0646 | 5 | 128.7318 | 1.9838 | 5 | 1.0439 | 0.0092 | 5 | 24.0000 | 0.0000 | 5 | 0.2636 | 0.4433 | 0.8632 | 0.8952 | 0.3490 ± 0.1101 [0.2636, 0.4433] | 0.8792 ± 0.0207 [0.8632, 0.8952] | 0.9145 ± 0.0864 | 0.3341 ± 0.1832 | 0.5000 ± 0.2222 | 0.3490 ± 0.1101 | 0.8792 ± 0.0207 | 0.3519 ± 0.1553 | 0.7148 ± 0.0646 |
| cicids2017 | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.9703 | 0.0029 | 5 | 1.0000 | 0.0000 | 5 | 0.1556 | 0.0824 | 5 | 0.2623 | 0.1218 | 5 | 0.5982 | 0.0727 | 5 | 0.5132 | 0.0740 | 5 | 0.5778 | 0.0412 | 5 | 0.0019 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.1712 | 0.3580 | 0.5442 | 0.6554 | 0.2623 ± 0.1218 [0.1712, 0.3580] | 0.5982 ± 0.0727 [0.5442, 0.6554] | 0.9703 ± 0.0029 | 1.0000 ± 0.0000 | 0.1556 ± 0.0824 | 0.2623 ± 0.1218 | 0.5982 ± 0.0727 | 0.5132 ± 0.0740 | 0.5778 ± 0.0412 |
| cicids2017 | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.9703 | 0.0029 | 5 | 1.0000 | 0.0000 | 5 | 0.1556 | 0.0824 | 5 | 0.2623 | 0.1218 | 5 | 0.5982 | 0.0731 | 5 | 0.5136 | 0.0743 | 5 | 0.5778 | 0.0412 | 5 | 0.0017 | 0.0003 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.1712 | 0.3580 | 0.5439 | 0.6557 | 0.2623 ± 0.1218 [0.1712, 0.3580] | 0.5982 ± 0.0731 [0.5439, 0.6557] | 0.9703 ± 0.0029 | 1.0000 ± 0.0000 | 0.1556 ± 0.0824 | 0.2623 ± 0.1218 | 0.5982 ± 0.0731 | 0.5136 ± 0.0743 | 0.5778 ± 0.0412 |
| cicids2017 | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.9703 | 0.0061 | 5 | 0.8000 | 0.4472 | 5 | 0.1556 | 0.1730 | 5 | 0.2413 | 0.2347 | 5 | 0.8824 | 0.0293 | 5 | 0.5526 | 0.0807 | 5 | 0.5778 | 0.0865 | 5 | 0.0325 | 0.0062 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.0821 | 0.4474 | 0.8608 | 0.9067 | 0.2413 ± 0.2347 [0.0821, 0.4474] | 0.8824 ± 0.0293 [0.8608, 0.9067] | 0.9703 ± 0.0061 | 0.8000 ± 0.4472 | 0.1556 ± 0.1730 | 0.2413 ± 0.2347 | 0.8824 ± 0.0293 | 0.5526 ± 0.0807 | 0.5778 ± 0.0865 |
| cicids2017 | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.9931 | 0.0034 | 10 | 0.9506 | 0.0494 | 10 | 0.8541 | 0.0745 | 10 | 0.8980 | 0.0510 | 10 | 0.9841 | 0.0152 | 10 | 0.9198 | 0.0429 | 10 | 0.9262 | 0.0374 | 10 | 0.2264 | 0.0216 | 10 | 0.0309 | 0.0051 | 10 | 7286.8000 | 647.1532 | 10 | 0.8690 | 0.9287 | 0.9746 | 0.9921 | 0.8980 ± 0.0510 [0.8690, 0.9287] | 0.9841 ± 0.0152 [0.9746, 0.9921] | 0.9931 ± 0.0034 | 0.9506 ± 0.0494 | 0.8541 ± 0.0745 | 0.8980 ± 0.0510 | 0.9841 ± 0.0152 | 0.9198 ± 0.0429 | 0.9262 ± 0.0374 |
| cicids2017 | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.9923 | 0.0042 | 10 | 0.9187 | 0.0653 | 10 | 0.8649 | 0.0709 | 10 | 0.8898 | 0.0594 | 10 | 0.9825 | 0.0143 | 10 | 0.9107 | 0.0483 | 10 | 0.9310 | 0.0360 | 10 | 0.2306 | 0.0349 | 10 | 0.0331 | 0.0035 | 10 | 7061.8000 | 594.0299 | 10 | 0.8540 | 0.9226 | 0.9739 | 0.9902 | 0.8898 ± 0.0594 [0.8540, 0.9226] | 0.9825 ± 0.0143 [0.9739, 0.9902] | 0.9923 ± 0.0042 | 0.9187 ± 0.0653 | 0.8649 ± 0.0709 | 0.8898 ± 0.0594 | 0.9825 ± 0.0143 | 0.9107 ± 0.0483 | 0.9310 ± 0.0360 |
| cicids2017 | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.9787 | 0.0016 | 5 | 0.9875 | 0.0280 | 5 | 0.4162 | 0.0410 | 5 | 0.5847 | 0.0416 | 5 | 0.8918 | 0.0101 | 5 | 0.5136 | 0.0454 | 5 | 0.7080 | 0.0205 | 5 | 0.0046 | 0.0002 | 5 | 0.0009 | 0.0001 | 5 | 541.0000 | 37.6497 | 5 | 0.5524 | 0.6169 | 0.8843 | 0.9000 | 0.5847 ± 0.0416 [0.5524, 0.6169] | 0.8918 ± 0.0101 [0.8843, 0.9000] | 0.9787 ± 0.0016 | 0.9875 ± 0.0280 | 0.4162 ± 0.0410 | 0.5847 ± 0.0416 | 0.8918 ± 0.0101 | 0.5136 ± 0.0454 | 0.7080 ± 0.0205 |
| cicids2017 | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 0.9787 | 0.0016 | 5 | 0.9875 | 0.0280 | 5 | 0.4162 | 0.0410 | 5 | 0.5847 | 0.0416 | 5 | 0.8848 | 0.0115 | 5 | 0.5124 | 0.0442 | 5 | 0.7080 | 0.0205 | 5 | 0.0048 | 0.0003 | 5 | 0.0010 | 0.0001 | 5 | 568.0000 | 62.3538 | 5 | 0.5524 | 0.6169 | 0.8767 | 0.8943 | 0.5847 ± 0.0416 [0.5524, 0.6169] | 0.8848 ± 0.0115 [0.8767, 0.8943] | 0.9787 ± 0.0016 | 0.9875 ± 0.0280 | 0.4162 ± 0.0410 | 0.5847 ± 0.0416 | 0.8848 ± 0.0115 | 0.5124 ± 0.0442 | 0.7080 ± 0.0205 |
| cicids2017 | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.9768 | 0.0030 | 5 | 0.9027 | 0.0784 | 5 | 0.4000 | 0.0616 | 5 | 0.5528 | 0.0696 | 5 | 0.8718 | 0.0363 | 5 | 0.4886 | 0.0642 | 5 | 0.6992 | 0.0311 | 5 | 0.0065 | 0.0014 | 5 | 0.0012 | 0.0002 | 5 | 537.4000 | 39.0231 | 5 | 0.4973 | 0.6082 | 0.8385 | 0.8931 | 0.5528 ± 0.0696 [0.4973, 0.6082] | 0.8718 ± 0.0363 [0.8385, 0.8931] | 0.9768 ± 0.0030 | 0.9027 ± 0.0784 | 0.4000 ± 0.0616 | 0.5528 ± 0.0696 | 0.8718 ± 0.0363 | 0.4886 ± 0.0642 | 0.6992 ± 0.0311 |
| cicids2017 | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.9726 | 0.0021 | 10 | 0.9706 | 0.0479 | 10 | 0.2486 | 0.0567 | 10 | 0.3927 | 0.0750 | 10 | 0.8772 | 0.0218 | 10 | 0.4925 | 0.0699 | 10 | 0.6242 | 0.0283 | 10 | 0.0021 | 0.0003 | 10 | 0.0001 | 0.0000 | 10 | 9.0000 | 0.0000 | 10 | 0.3453 | 0.4333 | 0.8638 | 0.8895 | 0.3927 ± 0.0750 [0.3453, 0.4333] | 0.8772 ± 0.0218 [0.8638, 0.8895] | 0.9726 ± 0.0021 | 0.9706 ± 0.0479 | 0.2486 ± 0.0567 | 0.3927 ± 0.0750 | 0.8772 ± 0.0218 | 0.4925 ± 0.0699 | 0.6242 ± 0.0283 |
| cicids2017 | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.9709 | 0.0030 | 10 | 0.9625 | 0.0844 | 10 | 0.2000 | 0.0767 | 10 | 0.3261 | 0.1084 | 10 | 0.5397 | 0.0530 | 10 | 0.4408 | 0.0766 | 10 | 0.5999 | 0.0384 | 10 | 0.0014 | 0.0005 | 10 | 0.0001 | 0.0000 | 10 | 9.0000 | 0.0000 | 10 | 0.2609 | 0.3890 | 0.5086 | 0.5707 | 0.3261 ± 0.1084 [0.2609, 0.3890] | 0.5397 ± 0.0530 [0.5086, 0.5707] | 0.9709 ± 0.0030 | 0.9625 ± 0.0844 | 0.2000 ± 0.0767 | 0.3261 ± 0.1084 | 0.5397 ± 0.0530 | 0.4408 ± 0.0766 | 0.5999 ± 0.0384 |
| cicids2017 | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.9334 | 0.0152 | 5 | 0.2544 | 0.0546 | 5 | 0.4054 | 0.0855 | 5 | 0.3073 | 0.0539 | 5 | 0.8288 | 0.0583 | 5 | 0.2814 | 0.1051 | 5 | 0.6793 | 0.0387 | 5 | 256.9936 | 9.2974 | 5 | 2.0854 | 0.0267 | 5 | 24.0000 | 0.0000 | 5 | 0.2709 | 0.3536 | 0.7832 | 0.8730 | 0.3073 ± 0.0539 [0.2709, 0.3536] | 0.8288 ± 0.0583 [0.7832, 0.8730] | 0.9334 ± 0.0152 | 0.2544 ± 0.0546 | 0.4054 ± 0.0855 | 0.3073 ± 0.0539 | 0.8288 ± 0.0583 | 0.2814 ± 0.1051 | 0.6793 ± 0.0387 |
| cicids2017 | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.9701 | 0.0032 | 5 | 0.9167 | 0.1179 | 5 | 0.1838 | 0.0750 | 5 | 0.3031 | 0.1119 | 5 | 0.5417 | 0.0437 | 5 | 0.4314 | 0.0662 | 5 | 0.5917 | 0.0378 | 5 | 0.0019 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.2054 | 0.3835 | 0.5039 | 0.5745 | 0.3031 ± 0.1119 [0.2054, 0.3835] | 0.5417 ± 0.0437 [0.5039, 0.5745] | 0.9701 ± 0.0032 | 0.9167 ± 0.1179 | 0.1838 ± 0.0750 | 0.3031 ± 0.1119 | 0.5417 ± 0.0437 | 0.4314 ± 0.0662 | 0.5917 ± 0.0378 |
| nsl_kdd | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.7047 | 0.1573 | 5 | 0.8729 | 0.0850 | 5 | 0.6549 | 0.2944 | 5 | 0.7115 | 0.2058 | 5 | 0.8102 | 0.0620 | 5 | 0.8596 | 0.0579 | 5 | 0.7269 | 0.1022 | 5 | 136.4920 | 3.9258 | 5 | 1.1342 | 0.0120 | 5 | 32.0000 | 0.0000 | 5 | 0.5579 | 0.8649 | 0.7618 | 0.8580 | 0.7115 ± 0.2058 [0.5579, 0.8649] | 0.8102 ± 0.0620 [0.7618, 0.8580] | 0.7047 ± 0.1573 | 0.8729 ± 0.0850 | 0.6549 ± 0.2944 | 0.7115 ± 0.2058 | 0.8102 ± 0.0620 | 0.8596 ± 0.0579 | 0.7269 ± 0.1022 |
| nsl_kdd | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.6754 | 0.0122 | 5 | 0.8944 | 0.0178 | 5 | 0.5719 | 0.0283 | 5 | 0.6972 | 0.0176 | 5 | 0.8592 | 0.0106 | 5 | 0.9166 | 0.0061 | 5 | 0.7216 | 0.0096 | 5 | 0.1875 | 0.0048 | 5 | 0.0300 | 0.0059 | 5 | 15386.0000 | 1340.2448 | 5 | 0.6837 | 0.7106 | 0.8503 | 0.8666 | 0.6972 ± 0.0176 [0.6837, 0.7106] | 0.8592 ± 0.0106 [0.8503, 0.8666] | 0.6754 ± 0.0122 | 0.8944 ± 0.0178 | 0.5719 ± 0.0283 | 0.6972 ± 0.0176 | 0.8592 ± 0.0106 | 0.9166 ± 0.0061 | 0.7216 ± 0.0096 |
| nsl_kdd | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.6820 | 0.0204 | 5 | 0.9289 | 0.0198 | 5 | 0.5576 | 0.0442 | 5 | 0.6956 | 0.0308 | 5 | 0.8653 | 0.0176 | 5 | 0.9232 | 0.0071 | 5 | 0.7376 | 0.0116 | 5 | 0.0019 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6697 | 0.7177 | 0.8515 | 0.8791 | 0.6956 ± 0.0308 [0.6697, 0.7177] | 0.8653 ± 0.0176 [0.8515, 0.8791] | 0.6820 ± 0.0204 | 0.9289 ± 0.0198 | 0.5576 ± 0.0442 | 0.6956 ± 0.0308 | 0.8653 ± 0.0176 | 0.9232 ± 0.0071 | 0.7376 ± 0.0116 |
| nsl_kdd | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.6754 | 0.0629 | 5 | 0.8923 | 0.0364 | 5 | 0.5737 | 0.1004 | 5 | 0.6942 | 0.0784 | 5 | 0.8471 | 0.0266 | 5 | 0.9046 | 0.0162 | 5 | 0.7208 | 0.0496 | 5 | 0.1905 | 0.0071 | 5 | 0.0340 | 0.0004 | 5 | 18064.0000 | 2090.3406 | 5 | 0.6271 | 0.7550 | 0.8237 | 0.8624 | 0.6942 ± 0.0784 [0.6271, 0.7550] | 0.8471 ± 0.0266 [0.8237, 0.8624] | 0.6754 ± 0.0629 | 0.8923 ± 0.0364 | 0.5737 ± 0.1004 | 0.6942 ± 0.0784 | 0.8471 ± 0.0266 | 0.9046 ± 0.0162 | 0.7208 ± 0.0496 |
| nsl_kdd | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 0.6680 | 0.0237 | 10 | 0.9432 | 0.0265 | 10 | 0.5251 | 0.0427 | 10 | 0.6733 | 0.0325 | 10 | 0.7387 | 0.0247 | 10 | 0.8810 | 0.0111 | 10 | 0.7317 | 0.0183 | 10 | 0.0030 | 0.0002 | 10 | 0.0008 | 0.0001 | 10 | 916.3000 | 73.6132 | 10 | 0.6551 | 0.6932 | 0.7238 | 0.7528 | 0.6733 ± 0.0325 [0.6551, 0.6932] | 0.7387 ± 0.0247 [0.7238, 0.7528] | 0.6680 ± 0.0237 | 0.9432 ± 0.0265 | 0.5251 ± 0.0427 | 0.6733 ± 0.0325 | 0.7387 ± 0.0247 | 0.8810 ± 0.0111 | 0.7317 ± 0.0183 |
| nsl_kdd | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.6703 | 0.0252 | 5 | 0.9553 | 0.0154 | 5 | 0.5212 | 0.0482 | 5 | 0.6730 | 0.0374 | 5 | 0.7770 | 0.0563 | 5 | 0.8929 | 0.0196 | 5 | 0.7369 | 0.0155 | 5 | 0.0028 | 0.0001 | 5 | 0.0007 | 0.0001 | 5 | 861.4000 | 105.6494 | 5 | 0.6424 | 0.7002 | 0.7297 | 0.8211 | 0.6730 ± 0.0374 [0.6424, 0.7002] | 0.7770 ± 0.0563 [0.7297, 0.8211] | 0.6703 ± 0.0252 | 0.9553 ± 0.0154 | 0.5212 ± 0.0482 | 0.6730 ± 0.0374 | 0.7770 ± 0.0563 | 0.8929 ± 0.0196 | 0.7369 ± 0.0155 |
| nsl_kdd | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.6609 | 0.0150 | 5 | 0.9382 | 0.0366 | 5 | 0.5170 | 0.0258 | 5 | 0.6659 | 0.0183 | 5 | 0.8504 | 0.0163 | 5 | 0.9173 | 0.0077 | 5 | 0.7252 | 0.0187 | 5 | 0.0020 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6504 | 0.6798 | 0.8372 | 0.8623 | 0.6659 ± 0.0183 [0.6504, 0.6798] | 0.8504 ± 0.0163 [0.8372, 0.8623] | 0.6609 ± 0.0150 | 0.9382 ± 0.0366 | 0.5170 ± 0.0258 | 0.6659 ± 0.0183 | 0.8504 ± 0.0163 | 0.9173 ± 0.0077 | 0.7252 ± 0.0187 |
| nsl_kdd | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.6684 | 0.1181 | 5 | 0.9241 | 0.0197 | 5 | 0.5355 | 0.1890 | 5 | 0.6616 | 0.1712 | 5 | 0.8790 | 0.0196 | 5 | 0.9256 | 0.0116 | 5 | 0.7276 | 0.0868 | 5 | 0.0297 | 0.0058 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.5091 | 0.7804 | 0.8623 | 0.8946 | 0.6616 ± 0.1712 [0.5091, 0.7804] | 0.8790 ± 0.0196 [0.8623, 0.8946] | 0.6684 ± 0.1181 | 0.9241 ± 0.0197 | 0.5355 ± 0.1890 | 0.6616 ± 0.1712 | 0.8790 ± 0.0196 | 0.9256 ± 0.0116 | 0.7276 ± 0.0868 |
| nsl_kdd | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.6461 | 0.1091 | 10 | 0.9283 | 0.0388 | 10 | 0.5048 | 0.1984 | 10 | 0.6292 | 0.1653 | 10 | 0.7913 | 0.0443 | 10 | 0.8835 | 0.0243 | 10 | 0.7092 | 0.0701 | 10 | 0.0039 | 0.0005 | 10 | 0.0010 | 0.0001 | 10 | 1079.2000 | 102.7735 | 10 | 0.5289 | 0.7246 | 0.7623 | 0.8145 | 0.6292 ± 0.1653 [0.5289, 0.7246] | 0.7913 ± 0.0443 [0.7623, 0.8145] | 0.6461 ± 0.1091 | 0.9283 ± 0.0388 | 0.5048 ± 0.1984 | 0.6292 ± 0.1653 | 0.7913 ± 0.0443 | 0.8835 ± 0.0243 | 0.7092 ± 0.0701 |
| nsl_kdd | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.7109 | 0.1144 | 5 | 0.9003 | 0.0593 | 5 | 0.6453 | 0.2341 | 5 | 0.7230 | 0.1661 | 5 | 0.8539 | 0.0200 | 5 | 0.9004 | 0.0279 | 5 | 0.7405 | 0.0621 | 5 | 269.4891 | 4.7704 | 5 | 2.2689 | 0.0319 | 5 | 32.0000 | 0.0000 | 5 | 0.5809 | 0.8373 | 0.8382 | 0.8692 | 0.7230 ± 0.1661 [0.5809, 0.8373] | 0.8539 ± 0.0200 [0.8382, 0.8692] | 0.7109 ± 0.1144 | 0.9003 ± 0.0593 | 0.6453 ± 0.2341 | 0.7230 ± 0.1661 | 0.8539 ± 0.0200 | 0.9004 ± 0.0279 | 0.7405 ± 0.0621 |
| nsl_kdd | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.6855 | 0.0224 | 5 | 0.9163 | 0.0315 | 5 | 0.5741 | 0.0489 | 5 | 0.7043 | 0.0313 | 5 | 0.8491 | 0.0159 | 5 | 0.9103 | 0.0127 | 5 | 0.7358 | 0.0166 | 5 | 0.2212 | 0.0093 | 5 | 0.0329 | 0.0058 | 5 | 28178.4000 | 2476.1023 | 5 | 0.6819 | 0.7307 | 0.8381 | 0.8624 | 0.7043 ± 0.0313 [0.6819, 0.7307] | 0.8491 ± 0.0159 [0.8381, 0.8624] | 0.6855 ± 0.0224 | 0.9163 ± 0.0315 | 0.5741 ± 0.0489 | 0.7043 ± 0.0313 | 0.8491 ± 0.0159 | 0.9103 ± 0.0127 | 0.7358 ± 0.0166 |
| nsl_kdd | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.6877 | 0.0883 | 10 | 0.9161 | 0.0292 | 10 | 0.5817 | 0.1633 | 10 | 0.6958 | 0.1289 | 10 | 0.8063 | 0.0415 | 10 | 0.8993 | 0.0174 | 10 | 0.7355 | 0.0549 | 10 | 0.0112 | 0.0016 | 10 | 0.0032 | 0.0005 | 10 | 1955.8000 | 137.3332 | 10 | 0.6167 | 0.7653 | 0.7851 | 0.8338 | 0.6958 ± 0.1289 [0.6167, 0.7653] | 0.8063 ± 0.0415 [0.7851, 0.8338] | 0.6877 ± 0.0883 | 0.9161 ± 0.0292 | 0.5817 ± 0.1633 | 0.6958 ± 0.1289 | 0.8063 ± 0.0415 | 0.8993 ± 0.0174 | 0.7355 ± 0.0549 |
| nsl_kdd | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 0.6824 | 0.0187 | 5 | 0.9426 | 0.0210 | 5 | 0.5496 | 0.0401 | 5 | 0.6933 | 0.0277 | 5 | 0.8590 | 0.0066 | 5 | 0.9195 | 0.0055 | 5 | 0.7422 | 0.0117 | 5 | 0.0022 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6689 | 0.7149 | 0.8539 | 0.8640 | 0.6933 ± 0.0277 [0.6689, 0.7149] | 0.8590 ± 0.0066 [0.8539, 0.8640] | 0.6824 ± 0.0187 | 0.9426 ± 0.0210 | 0.5496 ± 0.0401 | 0.6933 ± 0.0277 | 0.8590 ± 0.0066 | 0.9195 ± 0.0055 | 0.7422 ± 0.0117 |
| nsl_kdd | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.6674 | 0.0436 | 5 | 0.8826 | 0.0224 | 5 | 0.5684 | 0.0746 | 5 | 0.6892 | 0.0527 | 5 | 0.8340 | 0.0185 | 5 | 0.8986 | 0.0094 | 5 | 0.7120 | 0.0316 | 5 | 0.2338 | 0.0448 | 5 | 0.0497 | 0.0356 | 5 | 33690.4000 | 2155.1378 | 5 | 0.6568 | 0.7365 | 0.8199 | 0.8481 | 0.6892 ± 0.0527 [0.6568, 0.7365] | 0.8340 ± 0.0185 [0.8199, 0.8481] | 0.6674 ± 0.0436 | 0.8826 ± 0.0224 | 0.5684 ± 0.0746 | 0.6892 ± 0.0527 | 0.8340 ± 0.0185 | 0.8986 ± 0.0094 | 0.7120 ± 0.0316 |
| nsl_kdd | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 0.6740 | 0.0192 | 10 | 0.9336 | 0.0246 | 10 | 0.5414 | 0.0278 | 10 | 0.6849 | 0.0228 | 10 | 0.7453 | 0.0552 | 10 | 0.8842 | 0.0224 | 10 | 0.7337 | 0.0181 | 10 | 0.0092 | 0.0013 | 10 | 0.0026 | 0.0004 | 10 | 1565.2000 | 83.1168 | 10 | 0.6717 | 0.6986 | 0.7159 | 0.7809 | 0.6849 ± 0.0228 [0.6717, 0.6986] | 0.7453 ± 0.0552 [0.7159, 0.7809] | 0.6740 ± 0.0192 | 0.9336 ± 0.0246 | 0.5414 ± 0.0278 | 0.6849 ± 0.0228 | 0.7453 ± 0.0552 | 0.8842 ± 0.0224 | 0.7337 ± 0.0181 |
| nsl_kdd | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.6582 | 0.0232 | 5 | 0.9256 | 0.0252 | 5 | 0.5216 | 0.0503 | 5 | 0.6655 | 0.0356 | 5 | 0.8375 | 0.0082 | 5 | 0.9101 | 0.0040 | 5 | 0.7197 | 0.0128 | 5 | 0.0011 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6389 | 0.6969 | 0.8300 | 0.8418 | 0.6655 ± 0.0356 [0.6389, 0.6969] | 0.8375 ± 0.0082 [0.8300, 0.8418] | 0.6582 ± 0.0232 | 0.9256 ± 0.0252 | 0.5216 ± 0.0503 | 0.6655 ± 0.0356 | 0.8375 ± 0.0082 | 0.9101 ± 0.0040 | 0.7197 ± 0.0128 |
| nsl_kdd | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 0.6531 | 0.0227 | 5 | 0.9500 | 0.0313 | 5 | 0.4990 | 0.0566 | 5 | 0.6518 | 0.0393 | 5 | 0.7572 | 0.0211 | 5 | 0.8837 | 0.0092 | 5 | 0.7226 | 0.0088 | 5 | 0.0094 | 0.0012 | 5 | 0.0024 | 0.0001 | 5 | 1520.2000 | 86.6528 | 5 | 0.6215 | 0.6840 | 0.7407 | 0.7727 | 0.6518 ± 0.0393 [0.6215, 0.6840] | 0.7572 ± 0.0211 [0.7407, 0.7727] | 0.6531 ± 0.0227 | 0.9500 ± 0.0313 | 0.4990 ± 0.0566 | 0.6518 ± 0.0393 | 0.7572 ± 0.0211 | 0.8837 ± 0.0092 | 0.7226 ± 0.0088 |
| nsl_kdd | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.6500 | 0.0945 | 5 | 0.9382 | 0.0331 | 5 | 0.5010 | 0.1604 | 5 | 0.6401 | 0.1334 | 5 | 0.8722 | 0.0152 | 5 | 0.9242 | 0.0125 | 5 | 0.7171 | 0.0660 | 5 | 0.0021 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.5379 | 0.7424 | 0.8600 | 0.8837 | 0.6401 ± 0.1334 [0.5379, 0.7424] | 0.8722 ± 0.0152 [0.8600, 0.8837] | 0.6500 ± 0.0945 | 0.9382 ± 0.0331 | 0.5010 ± 0.1604 | 0.6401 ± 0.1334 | 0.8722 ± 0.0152 | 0.9242 ± 0.0125 | 0.7171 ± 0.0660 |

## V2 - Tabela do Corpo Principal

Descricao:
Subconjunto curado para o corpo principal do paper, priorizando baselines classicos, pipelines hibridos centrais e o braco comparativo `QPCA -> VQC`.

Fonte: `results/final_submission_runs_v2/final_tables/core_body_table.csv`

| dataset | regime | pipeline | display_name | group | accuracy_mean | accuracy_std | n_runs | precision_mean | precision_std | precision_count | recall_mean | recall_std | recall_count | f1_mean | f1_std | f1_count | roc_auc_mean | roc_auc_std | roc_auc_count | pr_auc_mean | pr_auc_std | pr_auc_count | balanced_accuracy_mean | balanced_accuracy_std | balanced_accuracy_count | train_time_seconds_mean | train_time_seconds_std | train_time_seconds_count | inference_time_seconds_mean | inference_time_seconds_std | inference_time_seconds_count | num_parameters_mean | num_parameters_std | num_parameters_count | f1_ci95_low | f1_ci95_high | roc_auc_ci95_low | roc_auc_ci95_high | f1_mean_ci95 | roc_auc_mean_ci95 | accuracy_mean_std | precision_mean_std | recall_mean_std | f1_mean_std | roc_auc_mean_std | pr_auc_mean_std | balanced_accuracy_mean_std |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.9910 | 0.0063 | 5 | 0.9067 | 0.1088 | 5 | 0.8444 | 0.1438 | 5 | 0.8654 | 0.0970 | 5 | 0.9524 | 0.0658 | 5 | 0.8584 | 0.1308 | 5 | 0.9204 | 0.0717 | 5 | 0.1895 | 0.0069 | 5 | 0.0342 | 0.0005 | 5 | 5338.0000 | 192.6032 | 5 | 0.7922 | 0.9459 | 0.8956 | 0.9920 | 0.8654 ± 0.0970 [0.7922, 0.9459] | 0.9524 ± 0.0658 [0.8956, 0.9920] | 0.9910 ± 0.0063 | 0.9067 ± 0.1088 | 0.8444 ± 0.1438 | 0.8654 ± 0.0970 | 0.9524 ± 0.0658 | 0.8584 ± 0.1308 | 0.9204 ± 0.0717 |
| cicids2017 | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.9875 | 0.0080 | 5 | 0.8756 | 0.1461 | 5 | 0.7778 | 0.1712 | 5 | 0.8092 | 0.1281 | 5 | 0.9551 | 0.0587 | 5 | 0.8292 | 0.1299 | 5 | 0.8865 | 0.0855 | 5 | 0.1816 | 0.0094 | 5 | 0.0321 | 0.0045 | 5 | 5493.2000 | 263.7787 | 5 | 0.7128 | 0.9131 | 0.9047 | 0.9915 | 0.8092 ± 0.1281 [0.7128, 0.9131] | 0.9551 ± 0.0587 [0.9047, 0.9915] | 0.9875 ± 0.0080 | 0.8756 ± 0.1461 | 0.7778 ± 0.1712 | 0.8092 ± 0.1281 | 0.9551 ± 0.0587 | 0.8292 ± 0.1299 | 0.8865 ± 0.0855 |
| cicids2017 | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.9789 | 0.0035 | 5 | 0.9778 | 0.0497 | 5 | 0.4111 | 0.1009 | 5 | 0.5723 | 0.0997 | 5 | 0.8840 | 0.0151 | 5 | 0.5401 | 0.0670 | 5 | 0.7054 | 0.0504 | 5 | 0.0022 | 0.0002 | 5 | 0.0004 | 0.0000 | 5 | 328.6000 | 24.3167 | 5 | 0.4914 | 0.6526 | 0.8732 | 0.8967 | 0.5723 ± 0.0997 [0.4914, 0.6526] | 0.8840 ± 0.0151 [0.8732, 0.8967] | 0.9789 ± 0.0035 | 0.9778 ± 0.0497 | 0.4111 ± 0.1009 | 0.5723 ± 0.0997 | 0.8840 ± 0.0151 | 0.5401 ± 0.0670 | 0.7054 ± 0.0504 |
| cicids2017 | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 0.9781 | 0.0029 | 5 | 0.9316 | 0.1027 | 5 | 0.4222 | 0.1152 | 5 | 0.5678 | 0.0983 | 5 | 0.8873 | 0.0211 | 5 | 0.5610 | 0.0812 | 5 | 0.7103 | 0.0567 | 5 | 0.0017 | 0.0001 | 5 | 0.0004 | 0.0000 | 5 | 350.2000 | 39.9462 | 5 | 0.4899 | 0.6432 | 0.8699 | 0.9034 | 0.5678 ± 0.0983 [0.4899, 0.6432] | 0.8873 ± 0.0211 [0.8699, 0.9034] | 0.9781 ± 0.0029 | 0.9316 ± 0.1027 | 0.4222 ± 0.1152 | 0.5678 ± 0.0983 | 0.8873 ± 0.0211 | 0.5610 ± 0.0812 | 0.7103 ± 0.0567 |
| cicids2017 | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.9145 | 0.0864 | 5 | 0.3341 | 0.1832 | 5 | 0.5000 | 0.2222 | 5 | 0.3490 | 0.1101 | 5 | 0.8792 | 0.0207 | 5 | 0.3519 | 0.1553 | 5 | 0.7148 | 0.0646 | 5 | 128.7318 | 1.9838 | 5 | 1.0439 | 0.0092 | 5 | 24.0000 | 0.0000 | 5 | 0.2636 | 0.4433 | 0.8632 | 0.8952 | 0.3490 ± 0.1101 [0.2636, 0.4433] | 0.8792 ± 0.0207 [0.8632, 0.8952] | 0.9145 ± 0.0864 | 0.3341 ± 0.1832 | 0.5000 ± 0.2222 | 0.3490 ± 0.1101 | 0.8792 ± 0.0207 | 0.3519 ± 0.1553 | 0.7148 ± 0.0646 |
| cicids2017 | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.9703 | 0.0029 | 5 | 1.0000 | 0.0000 | 5 | 0.1556 | 0.0824 | 5 | 0.2623 | 0.1218 | 5 | 0.5982 | 0.0731 | 5 | 0.5136 | 0.0743 | 5 | 0.5778 | 0.0412 | 5 | 0.0017 | 0.0003 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.1712 | 0.3580 | 0.5439 | 0.6557 | 0.2623 ± 0.1218 [0.1712, 0.3580] | 0.5982 ± 0.0731 [0.5439, 0.6557] | 0.9703 ± 0.0029 | 1.0000 ± 0.0000 | 0.1556 ± 0.0824 | 0.2623 ± 0.1218 | 0.5982 ± 0.0731 | 0.5136 ± 0.0743 | 0.5778 ± 0.0412 |
| cicids2017 | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.9703 | 0.0061 | 5 | 0.8000 | 0.4472 | 5 | 0.1556 | 0.1730 | 5 | 0.2413 | 0.2347 | 5 | 0.8824 | 0.0293 | 5 | 0.5526 | 0.0807 | 5 | 0.5778 | 0.0865 | 5 | 0.0325 | 0.0062 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.0821 | 0.4474 | 0.8608 | 0.9067 | 0.2413 ± 0.2347 [0.0821, 0.4474] | 0.8824 ± 0.0293 [0.8608, 0.9067] | 0.9703 ± 0.0061 | 0.8000 ± 0.4472 | 0.1556 ± 0.1730 | 0.2413 ± 0.2347 | 0.8824 ± 0.0293 | 0.5526 ± 0.0807 | 0.5778 ± 0.0865 |
| cicids2017 | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.9931 | 0.0034 | 10 | 0.9506 | 0.0494 | 10 | 0.8541 | 0.0745 | 10 | 0.8980 | 0.0510 | 10 | 0.9841 | 0.0152 | 10 | 0.9198 | 0.0429 | 10 | 0.9262 | 0.0374 | 10 | 0.2264 | 0.0216 | 10 | 0.0309 | 0.0051 | 10 | 7286.8000 | 647.1532 | 10 | 0.8690 | 0.9287 | 0.9746 | 0.9921 | 0.8980 ± 0.0510 [0.8690, 0.9287] | 0.9841 ± 0.0152 [0.9746, 0.9921] | 0.9931 ± 0.0034 | 0.9506 ± 0.0494 | 0.8541 ± 0.0745 | 0.8980 ± 0.0510 | 0.9841 ± 0.0152 | 0.9198 ± 0.0429 | 0.9262 ± 0.0374 |
| cicids2017 | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.9923 | 0.0042 | 10 | 0.9187 | 0.0653 | 10 | 0.8649 | 0.0709 | 10 | 0.8898 | 0.0594 | 10 | 0.9825 | 0.0143 | 10 | 0.9107 | 0.0483 | 10 | 0.9310 | 0.0360 | 10 | 0.2306 | 0.0349 | 10 | 0.0331 | 0.0035 | 10 | 7061.8000 | 594.0299 | 10 | 0.8540 | 0.9226 | 0.9739 | 0.9902 | 0.8898 ± 0.0594 [0.8540, 0.9226] | 0.9825 ± 0.0143 [0.9739, 0.9902] | 0.9923 ± 0.0042 | 0.9187 ± 0.0653 | 0.8649 ± 0.0709 | 0.8898 ± 0.0594 | 0.9825 ± 0.0143 | 0.9107 ± 0.0483 | 0.9310 ± 0.0360 |
| cicids2017 | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 0.9787 | 0.0016 | 5 | 0.9875 | 0.0280 | 5 | 0.4162 | 0.0410 | 5 | 0.5847 | 0.0416 | 5 | 0.8848 | 0.0115 | 5 | 0.5124 | 0.0442 | 5 | 0.7080 | 0.0205 | 5 | 0.0048 | 0.0003 | 5 | 0.0010 | 0.0001 | 5 | 568.0000 | 62.3538 | 5 | 0.5524 | 0.6169 | 0.8767 | 0.8943 | 0.5847 ± 0.0416 [0.5524, 0.6169] | 0.8848 ± 0.0115 [0.8767, 0.8943] | 0.9787 ± 0.0016 | 0.9875 ± 0.0280 | 0.4162 ± 0.0410 | 0.5847 ± 0.0416 | 0.8848 ± 0.0115 | 0.5124 ± 0.0442 | 0.7080 ± 0.0205 |
| cicids2017 | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.9768 | 0.0030 | 5 | 0.9027 | 0.0784 | 5 | 0.4000 | 0.0616 | 5 | 0.5528 | 0.0696 | 5 | 0.8718 | 0.0363 | 5 | 0.4886 | 0.0642 | 5 | 0.6992 | 0.0311 | 5 | 0.0065 | 0.0014 | 5 | 0.0012 | 0.0002 | 5 | 537.4000 | 39.0231 | 5 | 0.4973 | 0.6082 | 0.8385 | 0.8931 | 0.5528 ± 0.0696 [0.4973, 0.6082] | 0.8718 ± 0.0363 [0.8385, 0.8931] | 0.9768 ± 0.0030 | 0.9027 ± 0.0784 | 0.4000 ± 0.0616 | 0.5528 ± 0.0696 | 0.8718 ± 0.0363 | 0.4886 ± 0.0642 | 0.6992 ± 0.0311 |
| cicids2017 | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.9726 | 0.0021 | 10 | 0.9706 | 0.0479 | 10 | 0.2486 | 0.0567 | 10 | 0.3927 | 0.0750 | 10 | 0.8772 | 0.0218 | 10 | 0.4925 | 0.0699 | 10 | 0.6242 | 0.0283 | 10 | 0.0021 | 0.0003 | 10 | 0.0001 | 0.0000 | 10 | 9.0000 | 0.0000 | 10 | 0.3453 | 0.4333 | 0.8638 | 0.8895 | 0.3927 ± 0.0750 [0.3453, 0.4333] | 0.8772 ± 0.0218 [0.8638, 0.8895] | 0.9726 ± 0.0021 | 0.9706 ± 0.0479 | 0.2486 ± 0.0567 | 0.3927 ± 0.0750 | 0.8772 ± 0.0218 | 0.4925 ± 0.0699 | 0.6242 ± 0.0283 |
| cicids2017 | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.9709 | 0.0030 | 10 | 0.9625 | 0.0844 | 10 | 0.2000 | 0.0767 | 10 | 0.3261 | 0.1084 | 10 | 0.5397 | 0.0530 | 10 | 0.4408 | 0.0766 | 10 | 0.5999 | 0.0384 | 10 | 0.0014 | 0.0005 | 10 | 0.0001 | 0.0000 | 10 | 9.0000 | 0.0000 | 10 | 0.2609 | 0.3890 | 0.5086 | 0.5707 | 0.3261 ± 0.1084 [0.2609, 0.3890] | 0.5397 ± 0.0530 [0.5086, 0.5707] | 0.9709 ± 0.0030 | 0.9625 ± 0.0844 | 0.2000 ± 0.0767 | 0.3261 ± 0.1084 | 0.5397 ± 0.0530 | 0.4408 ± 0.0766 | 0.5999 ± 0.0384 |
| cicids2017 | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.9334 | 0.0152 | 5 | 0.2544 | 0.0546 | 5 | 0.4054 | 0.0855 | 5 | 0.3073 | 0.0539 | 5 | 0.8288 | 0.0583 | 5 | 0.2814 | 0.1051 | 5 | 0.6793 | 0.0387 | 5 | 256.9936 | 9.2974 | 5 | 2.0854 | 0.0267 | 5 | 24.0000 | 0.0000 | 5 | 0.2709 | 0.3536 | 0.7832 | 0.8730 | 0.3073 ± 0.0539 [0.2709, 0.3536] | 0.8288 ± 0.0583 [0.7832, 0.8730] | 0.9334 ± 0.0152 | 0.2544 ± 0.0546 | 0.4054 ± 0.0855 | 0.3073 ± 0.0539 | 0.8288 ± 0.0583 | 0.2814 ± 0.1051 | 0.6793 ± 0.0387 |
| nsl_kdd | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.7047 | 0.1573 | 5 | 0.8729 | 0.0850 | 5 | 0.6549 | 0.2944 | 5 | 0.7115 | 0.2058 | 5 | 0.8102 | 0.0620 | 5 | 0.8596 | 0.0579 | 5 | 0.7269 | 0.1022 | 5 | 136.4920 | 3.9258 | 5 | 1.1342 | 0.0120 | 5 | 32.0000 | 0.0000 | 5 | 0.5579 | 0.8649 | 0.7618 | 0.8580 | 0.7115 ± 0.2058 [0.5579, 0.8649] | 0.8102 ± 0.0620 [0.7618, 0.8580] | 0.7047 ± 0.1573 | 0.8729 ± 0.0850 | 0.6549 ± 0.2944 | 0.7115 ± 0.2058 | 0.8102 ± 0.0620 | 0.8596 ± 0.0579 | 0.7269 ± 0.1022 |
| nsl_kdd | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.6754 | 0.0122 | 5 | 0.8944 | 0.0178 | 5 | 0.5719 | 0.0283 | 5 | 0.6972 | 0.0176 | 5 | 0.8592 | 0.0106 | 5 | 0.9166 | 0.0061 | 5 | 0.7216 | 0.0096 | 5 | 0.1875 | 0.0048 | 5 | 0.0300 | 0.0059 | 5 | 15386.0000 | 1340.2448 | 5 | 0.6837 | 0.7106 | 0.8503 | 0.8666 | 0.6972 ± 0.0176 [0.6837, 0.7106] | 0.8592 ± 0.0106 [0.8503, 0.8666] | 0.6754 ± 0.0122 | 0.8944 ± 0.0178 | 0.5719 ± 0.0283 | 0.6972 ± 0.0176 | 0.8592 ± 0.0106 | 0.9166 ± 0.0061 | 0.7216 ± 0.0096 |
| nsl_kdd | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.6754 | 0.0629 | 5 | 0.8923 | 0.0364 | 5 | 0.5737 | 0.1004 | 5 | 0.6942 | 0.0784 | 5 | 0.8471 | 0.0266 | 5 | 0.9046 | 0.0162 | 5 | 0.7208 | 0.0496 | 5 | 0.1905 | 0.0071 | 5 | 0.0340 | 0.0004 | 5 | 18064.0000 | 2090.3406 | 5 | 0.6271 | 0.7550 | 0.8237 | 0.8624 | 0.6942 ± 0.0784 [0.6271, 0.7550] | 0.8471 ± 0.0266 [0.8237, 0.8624] | 0.6754 ± 0.0629 | 0.8923 ± 0.0364 | 0.5737 ± 0.1004 | 0.6942 ± 0.0784 | 0.8471 ± 0.0266 | 0.9046 ± 0.0162 | 0.7208 ± 0.0496 |
| nsl_kdd | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 0.6680 | 0.0237 | 10 | 0.9432 | 0.0265 | 10 | 0.5251 | 0.0427 | 10 | 0.6733 | 0.0325 | 10 | 0.7387 | 0.0247 | 10 | 0.8810 | 0.0111 | 10 | 0.7317 | 0.0183 | 10 | 0.0030 | 0.0002 | 10 | 0.0008 | 0.0001 | 10 | 916.3000 | 73.6132 | 10 | 0.6551 | 0.6932 | 0.7238 | 0.7528 | 0.6733 ± 0.0325 [0.6551, 0.6932] | 0.7387 ± 0.0247 [0.7238, 0.7528] | 0.6680 ± 0.0237 | 0.9432 ± 0.0265 | 0.5251 ± 0.0427 | 0.6733 ± 0.0325 | 0.7387 ± 0.0247 | 0.8810 ± 0.0111 | 0.7317 ± 0.0183 |
| nsl_kdd | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.6609 | 0.0150 | 5 | 0.9382 | 0.0366 | 5 | 0.5170 | 0.0258 | 5 | 0.6659 | 0.0183 | 5 | 0.8504 | 0.0163 | 5 | 0.9173 | 0.0077 | 5 | 0.7252 | 0.0187 | 5 | 0.0020 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6504 | 0.6798 | 0.8372 | 0.8623 | 0.6659 ± 0.0183 [0.6504, 0.6798] | 0.8504 ± 0.0163 [0.8372, 0.8623] | 0.6609 ± 0.0150 | 0.9382 ± 0.0366 | 0.5170 ± 0.0258 | 0.6659 ± 0.0183 | 0.8504 ± 0.0163 | 0.9173 ± 0.0077 | 0.7252 ± 0.0187 |
| nsl_kdd | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.6684 | 0.1181 | 5 | 0.9241 | 0.0197 | 5 | 0.5355 | 0.1890 | 5 | 0.6616 | 0.1712 | 5 | 0.8790 | 0.0196 | 5 | 0.9256 | 0.0116 | 5 | 0.7276 | 0.0868 | 5 | 0.0297 | 0.0058 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.5091 | 0.7804 | 0.8623 | 0.8946 | 0.6616 ± 0.1712 [0.5091, 0.7804] | 0.8790 ± 0.0196 [0.8623, 0.8946] | 0.6684 ± 0.1181 | 0.9241 ± 0.0197 | 0.5355 ± 0.1890 | 0.6616 ± 0.1712 | 0.8790 ± 0.0196 | 0.9256 ± 0.0116 | 0.7276 ± 0.0868 |
| nsl_kdd | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.6461 | 0.1091 | 10 | 0.9283 | 0.0388 | 10 | 0.5048 | 0.1984 | 10 | 0.6292 | 0.1653 | 10 | 0.7913 | 0.0443 | 10 | 0.8835 | 0.0243 | 10 | 0.7092 | 0.0701 | 10 | 0.0039 | 0.0005 | 10 | 0.0010 | 0.0001 | 10 | 1079.2000 | 102.7735 | 10 | 0.5289 | 0.7246 | 0.7623 | 0.8145 | 0.6292 ± 0.1653 [0.5289, 0.7246] | 0.7913 ± 0.0443 [0.7623, 0.8145] | 0.6461 ± 0.1091 | 0.9283 ± 0.0388 | 0.5048 ± 0.1984 | 0.6292 ± 0.1653 | 0.7913 ± 0.0443 | 0.8835 ± 0.0243 | 0.7092 ± 0.0701 |
| nsl_kdd | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 0.7109 | 0.1144 | 5 | 0.9003 | 0.0593 | 5 | 0.6453 | 0.2341 | 5 | 0.7230 | 0.1661 | 5 | 0.8539 | 0.0200 | 5 | 0.9004 | 0.0279 | 5 | 0.7405 | 0.0621 | 5 | 269.4891 | 4.7704 | 5 | 2.2689 | 0.0319 | 5 | 32.0000 | 0.0000 | 5 | 0.5809 | 0.8373 | 0.8382 | 0.8692 | 0.7230 ± 0.1661 [0.5809, 0.8373] | 0.8539 ± 0.0200 [0.8382, 0.8692] | 0.7109 ± 0.1144 | 0.9003 ± 0.0593 | 0.6453 ± 0.2341 | 0.7230 ± 0.1661 | 0.8539 ± 0.0200 | 0.9004 ± 0.0279 | 0.7405 ± 0.0621 |
| nsl_kdd | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 0.6855 | 0.0224 | 5 | 0.9163 | 0.0315 | 5 | 0.5741 | 0.0489 | 5 | 0.7043 | 0.0313 | 5 | 0.8491 | 0.0159 | 5 | 0.9103 | 0.0127 | 5 | 0.7358 | 0.0166 | 5 | 0.2212 | 0.0093 | 5 | 0.0329 | 0.0058 | 5 | 28178.4000 | 2476.1023 | 5 | 0.6819 | 0.7307 | 0.8381 | 0.8624 | 0.7043 ± 0.0313 [0.6819, 0.7307] | 0.8491 ± 0.0159 [0.8381, 0.8624] | 0.6855 ± 0.0224 | 0.9163 ± 0.0315 | 0.5741 ± 0.0489 | 0.7043 ± 0.0313 | 0.8491 ± 0.0159 | 0.9103 ± 0.0127 | 0.7358 ± 0.0166 |
| nsl_kdd | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 0.6877 | 0.0883 | 10 | 0.9161 | 0.0292 | 10 | 0.5817 | 0.1633 | 10 | 0.6958 | 0.1289 | 10 | 0.8063 | 0.0415 | 10 | 0.8993 | 0.0174 | 10 | 0.7355 | 0.0549 | 10 | 0.0112 | 0.0016 | 10 | 0.0032 | 0.0005 | 10 | 1955.8000 | 137.3332 | 10 | 0.6167 | 0.7653 | 0.7851 | 0.8338 | 0.6958 ± 0.1289 [0.6167, 0.7653] | 0.8063 ± 0.0415 [0.7851, 0.8338] | 0.6877 ± 0.0883 | 0.9161 ± 0.0292 | 0.5817 ± 0.1633 | 0.6958 ± 0.1289 | 0.8063 ± 0.0415 | 0.8993 ± 0.0174 | 0.7355 ± 0.0549 |
| nsl_kdd | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 0.6674 | 0.0436 | 5 | 0.8826 | 0.0224 | 5 | 0.5684 | 0.0746 | 5 | 0.6892 | 0.0527 | 5 | 0.8340 | 0.0185 | 5 | 0.8986 | 0.0094 | 5 | 0.7120 | 0.0316 | 5 | 0.2338 | 0.0448 | 5 | 0.0497 | 0.0356 | 5 | 33690.4000 | 2155.1378 | 5 | 0.6568 | 0.7365 | 0.8199 | 0.8481 | 0.6892 ± 0.0527 [0.6568, 0.7365] | 0.8340 ± 0.0185 [0.8199, 0.8481] | 0.6674 ± 0.0436 | 0.8826 ± 0.0224 | 0.5684 ± 0.0746 | 0.6892 ± 0.0527 | 0.8340 ± 0.0185 | 0.8986 ± 0.0094 | 0.7120 ± 0.0316 |
| nsl_kdd | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 0.6740 | 0.0192 | 10 | 0.9336 | 0.0246 | 10 | 0.5414 | 0.0278 | 10 | 0.6849 | 0.0228 | 10 | 0.7453 | 0.0552 | 10 | 0.8842 | 0.0224 | 10 | 0.7337 | 0.0181 | 10 | 0.0092 | 0.0013 | 10 | 0.0026 | 0.0004 | 10 | 1565.2000 | 83.1168 | 10 | 0.6717 | 0.6986 | 0.7159 | 0.7809 | 0.6849 ± 0.0228 [0.6717, 0.6986] | 0.7453 ± 0.0552 [0.7159, 0.7809] | 0.6740 ± 0.0192 | 0.9336 ± 0.0246 | 0.5414 ± 0.0278 | 0.6849 ± 0.0228 | 0.7453 ± 0.0552 | 0.8842 ± 0.0224 | 0.7337 ± 0.0181 |
| nsl_kdd | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 0.6582 | 0.0232 | 5 | 0.9256 | 0.0252 | 5 | 0.5216 | 0.0503 | 5 | 0.6655 | 0.0356 | 5 | 0.8375 | 0.0082 | 5 | 0.9101 | 0.0040 | 5 | 0.7197 | 0.0128 | 5 | 0.0011 | 0.0002 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.6389 | 0.6969 | 0.8300 | 0.8418 | 0.6655 ± 0.0356 [0.6389, 0.6969] | 0.8375 ± 0.0082 [0.8300, 0.8418] | 0.6582 ± 0.0232 | 0.9256 ± 0.0252 | 0.5216 ± 0.0503 | 0.6655 ± 0.0356 | 0.8375 ± 0.0082 | 0.9101 ± 0.0040 | 0.7197 ± 0.0128 |
| nsl_kdd | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 0.6500 | 0.0945 | 5 | 0.9382 | 0.0331 | 5 | 0.5010 | 0.1604 | 5 | 0.6401 | 0.1334 | 5 | 0.8722 | 0.0152 | 5 | 0.9242 | 0.0125 | 5 | 0.7171 | 0.0660 | 5 | 0.0021 | 0.0001 | 5 | 0.0001 | 0.0000 | 5 | 9.0000 | 0.0000 | 5 | 0.5379 | 0.7424 | 0.8600 | 0.8837 | 0.6401 ± 0.1334 [0.5379, 0.7424] | 0.8722 ± 0.0152 [0.8600, 0.8837] | 0.6500 ± 0.0945 | 0.9382 ± 0.0331 | 0.5010 ± 0.1604 | 0.6401 ± 0.1334 | 0.8722 ± 0.0152 | 0.9242 ± 0.0125 | 0.7171 ± 0.0660 |

## V2 - Comparacoes Centrais com IC95

Descricao:
Resumo dos quatro pares centrais estendidos na v2, com `F1` e `ROC-AUC` medios e seus intervalos de confianca bootstrap.

Fonte: `results/final_submission_runs_v2/final_tables/central_comparison_table.csv`

| dataset | regime | left_pipeline | right_pipeline | left_f1_mean | left_f1_ci95_low | left_f1_ci95_high | right_f1_mean | right_f1_ci95_low | right_f1_ci95_high | left_roc_auc_mean | left_roc_auc_ci95_low | left_roc_auc_ci95_high | right_roc_auc_mean | right_roc_auc_ci95_low | right_roc_auc_ci95_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | scaled_preset | qpca_random_forest | pca_random_forest | 0.8898 | 0.8540 | 0.9226 | 0.8980 | 0.8690 | 0.9287 | 0.9825 | 0.9739 | 0.9902 | 0.9841 | 0.9746 | 0.9921 |
| nsl_kdd | nisq_preset | qpca_svm | pca_svm | 0.6292 | 0.5289 | 0.7246 | 0.6733 | 0.6551 | 0.6932 | 0.7913 | 0.7623 | 0.8145 | 0.7387 | 0.7238 | 0.7528 |
| nsl_kdd | scaled_preset | qpca_svm | pca_svm | 0.6958 | 0.6167 | 0.7653 | 0.6849 | 0.6717 | 0.6986 | 0.8063 | 0.7851 | 0.8338 | 0.7453 | 0.7159 | 0.7809 |
| cicids2017 | scaled_preset | qpca_logistic_regression | pca_logistic_regression | 0.3927 | 0.3453 | 0.4333 | 0.3261 | 0.2609 | 0.3890 | 0.8772 | 0.8638 | 0.8895 | 0.5397 | 0.5086 | 0.5707 |

## V2 - Testes Estatisticos

Descricao:
Resultados completos dos testes pareados `Wilcoxon signed-rank`, incluindo `p-value`, correcao de Holm e indicacao de significancia.

Fonte: `results/final_submission_runs_v2/statistics/statistical_tests.csv`

| dataset | regime | metric | left_pipeline | right_pipeline | test_name | n_pairs | statistic | p_value | p_value_holm | significant_0_05 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | scaled_preset | f1 | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 10 | 9.0000 | 0.2500 | 1.0000 | False |
| cicids2017 | scaled_preset | roc_auc | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 10 | 23.0000 | 0.6953 | 1.0000 | False |
| nsl_kdd | nisq_preset | f1 | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 19.0000 | 0.4316 | 1.0000 | False |
| nsl_kdd | nisq_preset | roc_auc | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 3.0000 | 0.0098 | 0.0586 | False |
| nsl_kdd | scaled_preset | f1 | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 27.0000 | 1.0000 | 1.0000 | False |
| nsl_kdd | scaled_preset | roc_auc | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 1.0000 | 0.0039 | 0.0273 | True |
| cicids2017 | scaled_preset | f1 | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 10 | 2.0000 | 0.0234 | 0.1172 | False |
| cicids2017 | scaled_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 10 | 0.0000 | 0.0020 | 0.0156 | True |

## V2 - Tamanhos de Efeito

Descricao:
Diferencas medias e medianas, `Cohen's d` pareado e `CI95` bootstrap para as comparacoes centrais.

Fonte: `results/final_submission_runs_v2/statistics/effect_sizes.csv`

| dataset | regime | metric | left_pipeline | right_pipeline | mean_difference | median_difference | cohens_d_paired | mean_difference_ci95_low | mean_difference_ci95_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | scaled_preset | f1 | qpca_random_forest | pca_random_forest | -0.0082 | -0.0125 | -0.2150 | -0.0282 | 0.0155 |
| cicids2017 | scaled_preset | roc_auc | qpca_random_forest | pca_random_forest | -0.0016 | 0.0003 | -0.3879 | -0.0042 | 0.0005 |
| nsl_kdd | nisq_preset | f1 | qpca_svm | pca_svm | -0.0441 | -0.0300 | -0.2620 | -0.1457 | 0.0518 |
| nsl_kdd | nisq_preset | roc_auc | qpca_svm | pca_svm | 0.0526 | 0.0651 | 1.1699 | 0.0242 | 0.0764 |
| nsl_kdd | scaled_preset | f1 | qpca_svm | pca_svm | 0.0109 | 0.0734 | 0.0814 | -0.0703 | 0.0830 |
| nsl_kdd | scaled_preset | roc_auc | qpca_svm | pca_svm | 0.0610 | 0.0548 | 1.6093 | 0.0376 | 0.0822 |
| cicids2017 | scaled_preset | f1 | qpca_logistic_regression | pca_logistic_regression | 0.0666 | 0.0818 | 0.8993 | 0.0213 | 0.1087 |
| cicids2017 | scaled_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | 0.3375 | 0.3440 | 8.5819 | 0.3146 | 0.3601 |

## V2 - Estatistica Consolidada das Comparacoes Centrais

Descricao:
Tabela unificada combinando estatistica de teste e tamanho de efeito apenas para os pares centrais estendidos.

Fonte: `results/final_submission_runs_v2/statistics/central_comparison_statistics.csv`

| dataset | regime | metric | left_pipeline | right_pipeline | test_name | n_pairs | statistic | p_value | p_value_holm | significant_0_05 | mean_difference | median_difference | cohens_d_paired | mean_difference_ci95_low | mean_difference_ci95_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | scaled_preset | f1 | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 10 | 2.0000 | 0.0234 | 0.1172 | False | 0.0666 | 0.0818 | 0.8993 | 0.0213 | 0.1087 |
| cicids2017 | scaled_preset | f1 | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 10 | 9.0000 | 0.2500 | 1.0000 | False | -0.0082 | -0.0125 | -0.2150 | -0.0282 | 0.0155 |
| cicids2017 | scaled_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 10 | 0.0000 | 0.0020 | 0.0156 | True | 0.3375 | 0.3440 | 8.5819 | 0.3146 | 0.3601 |
| cicids2017 | scaled_preset | roc_auc | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 10 | 23.0000 | 0.6953 | 1.0000 | False | -0.0016 | 0.0003 | -0.3879 | -0.0042 | 0.0005 |
| nsl_kdd | nisq_preset | f1 | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 19.0000 | 0.4316 | 1.0000 | False | -0.0441 | -0.0300 | -0.2620 | -0.1457 | 0.0518 |
| nsl_kdd | nisq_preset | roc_auc | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 3.0000 | 0.0098 | 0.0586 | False | 0.0526 | 0.0651 | 1.1699 | 0.0242 | 0.0764 |
| nsl_kdd | scaled_preset | f1 | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 27.0000 | 1.0000 | 1.0000 | False | 0.0109 | 0.0734 | 0.0814 | -0.0703 | 0.0830 |
| nsl_kdd | scaled_preset | roc_auc | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 1.0000 | 0.0039 | 0.0273 | True | 0.0610 | 0.0548 | 1.6093 | 0.0376 | 0.0822 |

## V2 - Tabela Resumida de Estatistica

Descricao:
Formato tabelado pronto para o paper, com os mesmos resultados estatisticos da v2 em layout editorial.

Fonte: `results/final_submission_runs_v2/final_tables/statistics_table.csv`

| dataset | regime | metric | left_pipeline | right_pipeline | test_name | n_pairs | statistic | p_value | p_value_holm | significant_0_05 | mean_difference | median_difference | cohens_d_paired | mean_difference_ci95_low | mean_difference_ci95_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | scaled_preset | f1 | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 10 | 2.0000 | 0.0234 | 0.1172 | False | 0.0666 | 0.0818 | 0.8993 | 0.0213 | 0.1087 |
| cicids2017 | scaled_preset | f1 | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 10 | 9.0000 | 0.2500 | 1.0000 | False | -0.0082 | -0.0125 | -0.2150 | -0.0282 | 0.0155 |
| cicids2017 | scaled_preset | roc_auc | qpca_logistic_regression | pca_logistic_regression | wilcoxon_signed_rank | 10 | 0.0000 | 0.0020 | 0.0156 | True | 0.3375 | 0.3440 | 8.5819 | 0.3146 | 0.3601 |
| cicids2017 | scaled_preset | roc_auc | qpca_random_forest | pca_random_forest | wilcoxon_signed_rank | 10 | 23.0000 | 0.6953 | 1.0000 | False | -0.0016 | 0.0003 | -0.3879 | -0.0042 | 0.0005 |
| nsl_kdd | nisq_preset | f1 | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 19.0000 | 0.4316 | 1.0000 | False | -0.0441 | -0.0300 | -0.2620 | -0.1457 | 0.0518 |
| nsl_kdd | nisq_preset | roc_auc | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 3.0000 | 0.0098 | 0.0586 | False | 0.0526 | 0.0651 | 1.1699 | 0.0242 | 0.0764 |
| nsl_kdd | scaled_preset | f1 | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 27.0000 | 1.0000 | 1.0000 | False | 0.0109 | 0.0734 | 0.0814 | -0.0703 | 0.0830 |
| nsl_kdd | scaled_preset | roc_auc | qpca_svm | pca_svm | wilcoxon_signed_rank | 10 | 1.0000 | 0.0039 | 0.0273 | True | 0.0610 | 0.0548 | 1.6093 | 0.0376 | 0.0822 |

## V2 - Tabela de Custo

Descricao:
Custo medio de treino, inferencia e numero de parametros por pipeline, usado para a leitura custo x desempenho da submissao.

Fonte: `results/final_submission_runs_v2/final_tables/cost_table.csv`

| dataset | regime | pipeline | display_name | group | n_runs | train_time_seconds_mean | train_time_seconds_std | inference_time_seconds_mean | inference_time_seconds_std | num_parameters_mean | num_parameters_std |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cicids2017 | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 5 | 0.1895 | 0.0069 | 0.0342 | 0.0005 | 5338.0000 | 192.6032 |
| cicids2017 | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 5 | 0.1816 | 0.0094 | 0.0321 | 0.0045 | 5493.2000 | 263.7787 |
| cicids2017 | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 5 | 0.0017 | 0.0001 | 0.0004 | 0.0000 | 330.4000 | 30.2539 |
| cicids2017 | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 5 | 0.0022 | 0.0002 | 0.0004 | 0.0000 | 328.6000 | 24.3167 |
| cicids2017 | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 5 | 0.0017 | 0.0001 | 0.0004 | 0.0000 | 350.2000 | 39.9462 |
| cicids2017 | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 5 | 128.7318 | 1.9838 | 1.0439 | 0.0092 | 24.0000 | 0.0000 |
| cicids2017 | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 5 | 0.0019 | 0.0002 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| cicids2017 | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 5 | 0.0017 | 0.0003 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| cicids2017 | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 5 | 0.0325 | 0.0062 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| cicids2017 | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 10 | 0.2264 | 0.0216 | 0.0309 | 0.0051 | 7286.8000 | 647.1532 |
| cicids2017 | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 10 | 0.2306 | 0.0349 | 0.0331 | 0.0035 | 7061.8000 | 594.0299 |
| cicids2017 | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 5 | 0.0046 | 0.0002 | 0.0009 | 0.0001 | 541.0000 | 37.6497 |
| cicids2017 | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 5 | 0.0048 | 0.0003 | 0.0010 | 0.0001 | 568.0000 | 62.3538 |
| cicids2017 | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 5 | 0.0065 | 0.0014 | 0.0012 | 0.0002 | 537.4000 | 39.0231 |
| cicids2017 | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 10 | 0.0021 | 0.0003 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| cicids2017 | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 10 | 0.0014 | 0.0005 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| cicids2017 | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 5 | 256.9936 | 9.2974 | 2.0854 | 0.0267 | 24.0000 | 0.0000 |
| cicids2017 | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 5 | 0.0019 | 0.0002 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | nisq_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 5 | 136.4920 | 3.9258 | 1.1342 | 0.0120 | 32.0000 | 0.0000 |
| nsl_kdd | nisq_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 5 | 0.1875 | 0.0048 | 0.0300 | 0.0059 | 15386.0000 | 1340.2448 |
| nsl_kdd | nisq_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 5 | 0.0019 | 0.0001 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | nisq_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 5 | 0.1905 | 0.0071 | 0.0340 | 0.0004 | 18064.0000 | 2090.3406 |
| nsl_kdd | nisq_preset | pca_svm | PCA -> SVM | classical_baseline | 10 | 0.0030 | 0.0002 | 0.0008 | 0.0001 | 916.3000 | 73.6132 |
| nsl_kdd | nisq_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 5 | 0.0028 | 0.0001 | 0.0007 | 0.0001 | 861.4000 | 105.6494 |
| nsl_kdd | nisq_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 5 | 0.0020 | 0.0001 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | nisq_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 5 | 0.0297 | 0.0058 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | nisq_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 10 | 0.0039 | 0.0005 | 0.0010 | 0.0001 | 1079.2000 | 102.7735 |
| nsl_kdd | scaled_preset | qpca_vqc | QPCA -> VQC | quantum_comparative_arm | 5 | 269.4891 | 4.7704 | 2.2689 | 0.0319 | 32.0000 | 0.0000 |
| nsl_kdd | scaled_preset | pca_random_forest | PCA -> Random Forest | classical_baseline | 5 | 0.2212 | 0.0093 | 0.0329 | 0.0058 | 28178.4000 | 2476.1023 |
| nsl_kdd | scaled_preset | qpca_svm | QPCA -> SVM | hybrid_quantum_classical | 10 | 0.0112 | 0.0016 | 0.0032 | 0.0005 | 1955.8000 | 137.3332 |
| nsl_kdd | scaled_preset | swap_selection_logistic_regression | Swap Selection -> Logistic Regression | auxiliary_ablation | 5 | 0.0022 | 0.0002 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | scaled_preset | qpca_random_forest | QPCA -> Random Forest | hybrid_quantum_classical | 5 | 0.2338 | 0.0448 | 0.0497 | 0.0356 | 33690.4000 | 2155.1378 |
| nsl_kdd | scaled_preset | pca_svm | PCA -> SVM | classical_baseline | 10 | 0.0092 | 0.0013 | 0.0026 | 0.0004 | 1565.2000 | 83.1168 |
| nsl_kdd | scaled_preset | pca_logistic_regression | PCA -> Logistic Regression | classical_baseline | 5 | 0.0011 | 0.0002 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |
| nsl_kdd | scaled_preset | swap_selection_svm | Swap Selection -> SVM | auxiliary_ablation | 5 | 0.0094 | 0.0012 | 0.0024 | 0.0001 | 1520.2000 | 86.6528 |
| nsl_kdd | scaled_preset | qpca_logistic_regression | QPCA -> Logistic Regression | hybrid_quantum_classical | 5 | 0.0021 | 0.0001 | 0.0001 | 0.0000 | 9.0000 | 0.0000 |

## V2 - Resumo Estatistico Narrativo

Descricao:
Resumo textual das comparacoes centrais apos a extensao para `n=10` seeds nos pares prioritarios.

Fonte: `results/final_submission_runs_v2/statistics/summary.md`

# Statistical Test Summary V2

Comparacoes centrais com seeds estendidos e Wilcoxon signed-rank.

- cicids2017 / scaled_preset / f1: qpca_logistic_regression vs pca_logistic_regression -> n=10, p=0.0234, p_holm=0.1172, d=0.8993, mean_diff=0.0666, CI95=[0.0213, 0.1087]
- cicids2017 / scaled_preset / f1: qpca_random_forest vs pca_random_forest -> n=10, p=0.2500, p_holm=1.0000, d=-0.2150, mean_diff=-0.0082, CI95=[-0.0282, 0.0155]
- cicids2017 / scaled_preset / roc_auc: qpca_logistic_regression vs pca_logistic_regression -> n=10, p=0.0020, p_holm=0.0156, d=8.5819, mean_diff=0.3375, CI95=[0.3146, 0.3601]
- cicids2017 / scaled_preset / roc_auc: qpca_random_forest vs pca_random_forest -> n=10, p=0.6953, p_holm=1.0000, d=-0.3879, mean_diff=-0.0016, CI95=[-0.0042, 0.0005]
- nsl_kdd / nisq_preset / f1: qpca_svm vs pca_svm -> n=10, p=0.4316, p_holm=1.0000, d=-0.2620, mean_diff=-0.0441, CI95=[-0.1457, 0.0518]
- nsl_kdd / nisq_preset / roc_auc: qpca_svm vs pca_svm -> n=10, p=0.0098, p_holm=0.0586, d=1.1699, mean_diff=0.0526, CI95=[0.0242, 0.0764]
- nsl_kdd / scaled_preset / f1: qpca_svm vs pca_svm -> n=10, p=1.0000, p_holm=1.0000, d=0.0814, mean_diff=0.0109, CI95=[-0.0703, 0.0830]
- nsl_kdd / scaled_preset / roc_auc: qpca_svm vs pca_svm -> n=10, p=0.0039, p_holm=0.0273, d=1.6093, mean_diff=0.0610, CI95=[0.0376, 0.0822]

## V2 - Memo Final de Submissao

Descricao:
Leitura consolidada da versao v2, com a interpretacao disciplinada dos claims e a divisao entre corpo principal e apendice.

Fonte: `results/final_submission_runs_v2/submission_memo.md`

# Submission Memo V2

## Final Direction

O frame principal permanece `hybrid quantum-classical IDS`.
A versao v2 fortalece esse frame com seeds adicionais apenas nas comparacoes centrais,
bootstrap CI e uma leitura mais disciplinada dos claims.

## Main Reading

- `CICIDS2017 / scaled_preset`: `QPCA -> Random Forest` ficou com F1 medio 0.8898 contra 0.8980 do `PCA -> Random Forest`, enquanto o ROC-AUC medio foi 0.9825 contra 0.9841. A leitura correta e de competitividade com desempenho global comparavel, sem alegar superioridade do `QPCA` nesse par.
- `NSL-KDD / nisq_preset`: `QPCA -> SVM` ficou em F1 medio 0.6292 contra 0.6733 de `PCA -> SVM`, mas com ROC-AUC medio 0.7913 contra 0.7387. Nesse regime, o sinal de representacao aparece mais como melhoria de ranking do que de F1 final.
- `NSL-KDD / scaled_preset`: `QPCA -> VQC` obteve a maior media bruta de F1 (0.7230), mas `QPCA -> SVM` manteve F1 0.6958 contra 0.6849 de `PCA -> SVM`, com custo e variancia mais defensaveis para o corpo principal.
- `CICIDS2017 / scaled_preset / LR`: `QPCA -> Logistic Regression` elevou o ROC-AUC medio para 0.8772, acima de 0.5397 com `PCA -> Logistic Regression`. Esse braco conta bem a historia de representacao: um classificador linear simples passa a ver melhor a estrutura quando recebe features quanticamente transformadas.

## Statistical Note

- cicids2017 / scaled_preset / f1: qpca_random_forest vs pca_random_forest -> n=10, p=0.2500, p_holm=1.0000, mean_diff=-0.0082, CI95=[-0.0282, 0.0155], d=-0.2150.
- cicids2017 / scaled_preset / f1: qpca_logistic_regression vs pca_logistic_regression -> n=10, p=0.0234, p_holm=0.1172, mean_diff=0.0666, CI95=[0.0213, 0.1087], d=0.8993.
- cicids2017 / scaled_preset / roc_auc: qpca_random_forest vs pca_random_forest -> n=10, p=0.6953, p_holm=1.0000, mean_diff=-0.0016, CI95=[-0.0042, 0.0005], d=-0.3879.
- cicids2017 / scaled_preset / roc_auc: qpca_logistic_regression vs pca_logistic_regression -> n=10, p=0.0020, p_holm=0.0156, mean_diff=0.3375, CI95=[0.3146, 0.3601], d=8.5819.
- nsl_kdd / nisq_preset / f1: qpca_svm vs pca_svm -> n=10, p=0.4316, p_holm=1.0000, mean_diff=-0.0441, CI95=[-0.1457, 0.0518], d=-0.2620.
- nsl_kdd / nisq_preset / roc_auc: qpca_svm vs pca_svm -> n=10, p=0.0098, p_holm=0.0586, mean_diff=0.0526, CI95=[0.0242, 0.0764], d=1.1699.
- nsl_kdd / scaled_preset / f1: qpca_svm vs pca_svm -> n=10, p=1.0000, p_holm=1.0000, mean_diff=0.0109, CI95=[-0.0703, 0.0830], d=0.0814.
- nsl_kdd / scaled_preset / roc_auc: qpca_svm vs pca_svm -> n=10, p=0.0039, p_holm=0.0273, mean_diff=0.0610, CI95=[0.0376, 0.0822], d=1.6093.

## Recommended Body/Main Appendix Split

- corpo principal: apenas rodada final multi-seed, comparacoes `PCA` vs `QPCA` com `SVM/LR/RF`, `QPCA -> VQC`, tabela de custo, tabela estatistica resumida e 2-3 figuras fortes;
- apendice: smoke tests, full runs iniciais, path tests completos, swap detalhado e tabelas per-seed completas.

## Reviewer-Safe Claim

No regime escalado de `CICIDS2017`, `QPCA -> Random Forest` foi competitivo com o baseline classico mais forte,
sem uma diferenca estatisticamente sustentada que justifique claim de superioridade.

Although `QPCA -> VQC` achieved the highest raw mean F1 in one `NSL-KDD` regime,
the hybrid `QPCA -> SVM` configuration remained the more stable and cost-efficient choice.

# 6. Documentos Metodologicos e de Escrita

## Documentos da Rodada Final Original

- Protocolo experimental: `writing/experiment_protocol.md`
- Justificativa NISQ: `writing/nisq_feasibility_note.md`
- Custo quantico e limitacoes: `writing/quantum_cost_and_nisq_limitations.md`
- Guardrails de framing: `writing/framing_guardrails.md`

## Documentos da v2

- Protocolo experimental v2: `writing/v2/experiment_protocol.md`
- Justificativa NISQ v2: `writing/v2/nisq_feasibility_note.md`
- Custo quantico e limitacoes v2: `writing/v2/quantum_cost_and_nisq_limitations.md`
- Guardrails de framing v2: `writing/v2/framing_guardrails.md`

Esses documentos complementam as tabelas e registram o enquadramento metodologico final do trabalho,
incluindo a formalizacao do protocolo congelado, a justificativa NISQ e os limites editoriais de claim.

## V2 - Protocolo Experimental

Descricao:
Documento que congela o protocolo v2, registra os seeds extras e define o escopo editorial da rodada endurecida.

Fonte: `writing/v2/experiment_protocol.md`

# Experimental Protocol V2

## Scope

Esta versao v2 preserva o benchmark final original e adiciona somente extensoes de baixo custo
nas comparacoes centrais do paper.

## Additional Seeds

- seeds originais: `[7, 21, 42, 84, 168]`;
- seeds extras v2 apenas para comparacoes centrais: `[101, 202, 303, 404, 505]`.

## Extended Comparisons

- `cicids2017 / scaled_preset`: `qpca_random_forest` vs `pca_random_forest`.
- `nsl_kdd / nisq_preset`: `qpca_svm` vs `pca_svm`.
- `nsl_kdd / scaled_preset`: `qpca_svm` vs `pca_svm`.
- `cicids2017 / scaled_preset`: `qpca_logistic_regression` vs `pca_logistic_regression`.

## Bootstrap Confidence Intervals

- CI95 para `F1_mean` e `ROC-AUC_mean` por pipeline;
- CI95 para `mean difference` nas comparacoes pareadas centrais;
- `Wilcoxon signed-rank` preservado como teste principal.

## Reporting Policy

- corpo principal: apenas rodada final multi-seed, comparacoes `PCA` vs `QPCA`, `QPCA -> VQC`, tabela de custo e estatistica resumida;
- apendice: smoke tests, full runs iniciais, path tests completos, swap detalhado e tabelas per-seed completas.

## V2 - Nota de Viabilidade NISQ

Descricao:
Justificativa metodologica para a manutencao do preset reduzido e sua relacao com custo de simulacao e treino variacional.

Fonte: `writing/v2/nisq_feasibility_note.md`

# NISQ Feasibility Note V2

A extensao v2 nao muda o enquadramento NISQ do estudo.
Ela apenas fortalece as comparacoes centrais com mais seeds e bootstrap CI.

O preset `512/512 + 8 features quanticas` continua sendo o regime controlado
usado para manter custo de simulacao, numero de qubits e treino variacional
em uma faixa reprodutivel e honesta para estudos NISQ.

No conjunto agregado v2, o custo medio do braco `QPCA -> VQC` foi `197.93s`,
enquanto o restante dos pipelines ficou em `0.0563s` em media.
Esse gap continua justificando o uso de um preset reduzido como parte central da metodologia.

## V2 - Custo Quantico e Limitacoes NISQ

Descricao:
Discussao explicita de custo, escalabilidade restrita e posicao honesta do trabalho frente as limitacoes NISQ.

Fonte: `writing/v2/quantum_cost_and_nisq_limitations.md`

# Quantum Cost And NISQ Limitations V2

- `QPCA -> VQC` continua sendo o bloco mais caro e mais variavel do benchmark;
- o melhor comportamento cross-dataset nao aparece como vantagem quantica geral, e sim como compromisso pratico entre representacao quantica e decisao classica;
- o aumento de seeds fortalece a leitura de robustez, mas nao altera o fato de que a escalabilidade do bloco variacional segue restrita.

Interpretacao correta:
o trabalho mostra sinal util de representacao quantica em IDS sob restricoes NISQ,
nao uma superioridade geral do pipeline quantico puro.

## V2 - Guardrails de Framing

Descricao:
Regras editoriais para evitar overclaim e manter o framing final alinhado com `hybrid quantum-classical IDS`.

Fonte: `writing/v2/framing_guardrails.md`

# Framing Guardrails V2

## Claim Discipline

- para `CICIDS2017 / scaled_preset`, descrever `QPCA -> Random Forest` como competitivo com o baseline classico mais forte, sem alegar superioridade estatistica;
- para `NSL-KDD / scaled_preset`, explicitar que `QPCA -> VQC` obteve a maior media bruta de F1, mas `QPCA -> SVM` permaneceu a escolha mais estavel e custo-eficiente;
- usar `QPCA -> Logistic Regression` como evidencia de melhoria de representacao, nao como pipeline final de melhor desempenho;
- evitar qualquer frase que soe como `QPCA superou PCA` sem qualificador estatistico e contextual.
