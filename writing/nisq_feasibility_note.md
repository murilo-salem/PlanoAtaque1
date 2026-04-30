# NISQ Feasibility Note

O preset `512/512 + 8 features quanticas` nao foi escolhido de forma arbitraria.
Ele foi congelado como regime NISQ-feasible para manter o numero de qubits e o custo
de treino variacional em uma faixa controlada e reproduzivel.

A escolha de `8` features quanticas implica `8` qubits efetivos no encoding angular.
Mesmo nesse regime, o custo do treino variacional cresce rapidamente com:

- numero de qubits codificados;
- profundidade do ansatz;
- numero de iteracoes do otimizador;
- numero de amostras avaliadas a cada chamada da funcao objetivo.

Por isso, o preset reduzido serve como analise controlada do comportamento do pipeline.
A rodada `scaled_preset` atua como reforco de robustez, nao como abandono do enquadramento NISQ.

No benchmark final, o custo medio de treino do braco `QPCA -> VQC` foi de `197.93s`, contra `0.0562s` para o conjunto nao-VQC agregado. Esse gap empirico reforca a necessidade de um protocolo reduzido para simulacao e depuracao.

A leitura correta e pragmatica: o preset reduzido maximiza controle experimental,
comparabilidade entre seeds e coerencia com restricoes NISQ, enquanto o preset ampliado
confirma que a narrativa principal nao depende de um unico tamanho de amostra.