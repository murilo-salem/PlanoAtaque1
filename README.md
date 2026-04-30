# Quantum Variational Classifier + Quantum Feature Selection para IDS

Pipeline híbrido quântico-clássico para detecção de intrusão com:

- `QPCA (aproximado via quantum kernel) -> VQC`
- `Swap-test feature selection -> VQC`
- `PCA -> SVM` como baseline clássico

Os datasets suportados são:

- `NSL-KDD`
- `CICIDS2017`

## Estrutura

```text
data/
preprocessing/
  preprocess.py
quantum/
  encoding.py
  qpca.py
  swap_test.py
  vqc.py
classical/
  baseline.py
experiments/
  metrics.py
  run_experiment.py
results/
```

## Ambiente

Crie o ambiente e instale as dependências:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

## Execução

Rodar os três pipelines no `NSL-KDD`:

```bash
.venv/bin/python experiments/run_experiment.py \
  --dataset nsl_kdd \
  --initial-feature-cap 8 \
  --quantum-features 4 \
  --max-train-samples 256 \
  --max-test-samples 256 \
  --vqc-reps 2 \
  --vqc-maxiter 40
```

Rodar no `CICIDS2017`:

```bash
.venv/bin/python experiments/run_experiment.py \
  --dataset cicids2017 \
  --initial-feature-cap 8 \
  --quantum-features 4 \
  --max-preprocess-train-rows 5000 \
  --max-preprocess-test-rows 2000 \
  --cicids-rows-per-file 25000 \
  --max-train-samples 256 \
  --max-test-samples 256 \
  --vqc-reps 2 \
  --vqc-maxiter 40
```

## Artefatos gerados

Cada execução cria uma pasta em `results/` com:

- `summary.csv`
- `results.json`
- `results.yaml`
- `dataset_metadata.json`
- `plots/metric_summary.png`
- `plots/training_time.png`
- `plots/roc_curves.png`
- `plots/confusion_matrices.png`
- `plots/vqc_loss.png` quando aplicável

## Notas de implementação

- O `QPCA` foi implementado na forma prática sugerida no ticket: `quantum kernel PCA`, evitando a decomposição explícita de uma matriz densidade exponencial.
- O `swap-test` foi implementado com circuito explícito e com estimativa analítica de fidelidade para viabilizar benchmark em escala.
- O `VQC` usa `Angle Encoding` com rotações `RY(pi * x_i)` e ansatz `RealAmplitudes`.
- O `Aer` instalado no ambiente atual expõe apenas `CPU`; o código detecta isso automaticamente e faz fallback para `StatevectorSampler`.
- Para datasets grandes, especialmente `CICIDS2017`, use `--max-preprocess-train-rows` e `--max-preprocess-test-rows` para reduzir o custo antes do preprocessamento preservando a estratificação.

## Fontes dos dados

- `NSL-KDD`: página oficial da UNB hoje informa que o dataset não está mais disponível diretamente; o projeto usa espelho público versionado no Hugging Face.
- `CICIDS2017`: a página oficial da UNB segue ativa, mas o download atual passa por formulário; o projeto usa os CSVs públicos espelhados no Hugging Face para automação reprodutível.
