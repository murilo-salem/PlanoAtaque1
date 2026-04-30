# Experimental Protocol

## Frozen Hypothesis

Representacoes quanticas podem melhorar o espaco de features para IDS em certos regimes,
mas a configuracao mais robusta cross-dataset e hibrida, combinando transformacao quantica
com camada de decisao classica.

## Datasets

- `NSL-KDD`: split oficial train/test, com subamostragem estratificada por seed.
- `CICIDS2017`: subconjunto controlado dos CSVs padronizados, limitado a 25.000 linhas por arquivo para manter custo de preprocessamento e simulacao reprodutiveis.

## Preprocessing

- imputacao e `MinMaxScaler` para colunas numericas;
- imputacao e `OneHotEncoder` para colunas categoricas;
- `SelectKBest(mutual_info_classif)` com `random_state` preso a seed do experimento;
- `initial_feature_cap = 16` antes da reducao/classificacao final.

## Regimes Experimentais

- `nisq_preset`: Preset NISQ reproduzivel com 512 amostras de treino, 512 de teste e 8 features quanticas. Validation split fixo de 20% a partir do conjunto de treino amostrado.
- `scaled_preset`: Preset ampliado com 1024 amostras de treino, 1024 de teste e 8 features quanticas. Validation split fixo de 20% a partir do conjunto de treino amostrado.

## Pipelines

- baselines classicos: `PCA -> SVM`, `PCA -> Logistic Regression`, `PCA -> Random Forest`;
- frame vencedor hibrido: `QPCA -> SVM`, `QPCA -> Logistic Regression`, `QPCA -> Random Forest`;
- braco quantico comparativo: `QPCA -> VQC`;
- ablacoes auxiliares: `swap_selection -> Logistic Regression`, `swap_selection -> SVM`.

## Quantum Configuration

- encoding: angle encoding via `RY(pi * x_i)`;
- `QPCA`: kernel PCA quantico aproximado;
- `swap-selection`: filtro de relevancia e redundancia via fidelidade/swap similarity;
- `VQC`: ansatz `RealAmplitudes`, `COBYLA`, `maxiter=120`, `8` qubits;
- profundidade do VQC congelada por dataset: `reps=3` em `NSL-KDD` e `reps=2` em `CICIDS2017`.

## Seeds

- seeds congeladas: [7, 21, 42, 84, 168].

## Threshold Policy

- tuning de threshold somente no validation split;
- grid fixo de `0.05` a `0.95` com passo `0.01`;
- o conjunto de teste permanece intocado ate a avaliacao final.

## Metrics

- accuracy, precision, recall, f1, roc_auc, pr_auc, balanced_accuracy;
- tempo de treino, tempo de inferencia e complexidade via numero de parametros.