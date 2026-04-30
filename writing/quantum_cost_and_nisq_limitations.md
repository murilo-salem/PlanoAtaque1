# Quantum Cost And NISQ Limitations

## Quantum Cost

- numero de qubits efetivo: `8` por amostra apos a reducao de features;
- treino do `VQC` depende de avaliacoes repetidas da funcao objetivo em simulacao statevector;
- cada aumento de profundidade ou de iteracoes amplia o custo total de forma material;
- o custo do bloco quantico permanece varias ordens de grandeza acima dos classificadores classicos usados no paper.

## NISQ Limitations

- profundidade limitada para evitar circuitos excessivamente caros e instaveis;
- sensibilidade do treino variacional a inicializacao e otimizacao;
- risco de barren plateaus em arquiteturas mais profundas;
- escalabilidade restrita com o aumento do numero de qubits/features;
- overhead relevante de encoding e da simulacao classica do circuito quantico.

## Correct Interpretation

Este trabalho nao reivindica vantagem quantica geral nem superioridade ampla do VQC.
A evidência experimental indica um papel promissor e controlado das representacoes quanticas,
enquanto a camada de decisao classica fornece a robustez cross-dataset mais defensavel.

Essa e exatamente a razao para o frame final ser `hybrid quantum-classical IDS`.