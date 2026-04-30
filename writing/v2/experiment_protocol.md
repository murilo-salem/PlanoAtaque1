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