# NISQ Feasibility Note V2

A extensao v2 nao muda o enquadramento NISQ do estudo.
Ela apenas fortalece as comparacoes centrais com mais seeds e bootstrap CI.

O preset `512/512 + 8 features quanticas` continua sendo o regime controlado
usado para manter custo de simulacao, numero de qubits e treino variacional
em uma faixa reprodutivel e honesta para estudos NISQ.

No conjunto agregado v2, o custo medio do braco `QPCA -> VQC` foi `197.93s`,
enquanto o restante dos pipelines ficou em `0.0563s` em media.
Esse gap continua justificando o uso de um preset reduzido como parte central da metodologia.