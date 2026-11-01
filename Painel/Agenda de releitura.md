---
tipo: painel
gerado-por: PY/agenda-releitura.py
---

# Agenda de releitura

Diz **quando** reler cada nota e **em que ordem**. Gerada por `PY/agenda-releitura.py` em 31/10/2026 08:43; **não edite à mão** (rode o script de novo).

- **Intervalo:** pelo acerto da nota nos últimos 30 dias (suavizado para a média do bloco, o mesmo número do [[Fechamento da semana]]), na escada única de `PY/espacamento.py`, a mesma do [[Plano do dia]] e da fila da `/aula`.
- **Contagem:** a partir de `revisado:` no frontmatter (a última releitura de verdade). Nota sem `revisado` conta do **último treino** (/aula ou caderno), e a coluna Desde mostra isso.
- **Ordem:** vencidas primeiro; entre elas, o maior ganho potencial do bloco.

| Nota | Bloco | Acerto (30d) | Reler a cada | Desde | Situação | Ganho do bloco |
| --- | --- | --- | --- | --- | --- | --- |
| [[P2 - Finanças Públicas]] | Finanças Públicas | sem dados | 7d | — | nunca testada nem relida | 2,0 |
| [[P1 - Micro e Finanças Públicas]] | Finanças Públicas | sem dados | 7d | 28/09 (treino) | vencida há 26d | 2,0 |
| [[P2 - Tecnologia da Informação]] | Fluência de Dados | 75% (20q da nota) | 15d | 14/10 (treino) | vencida há 2d | 1,3 |
| [[P2 - CASP]] | Cont. Geral e Pública | 66% (80q da nota) | 7d | 24/09 (releitura) | vencida há 30d | 1,0 |
| [[P1 - Administração e Governança Pública]] | Adm. e Governança | sem dados | 7d | — | nunca testada nem relida | 1,0 |
| [[P1 - Administração Geral]] | Adm. e Governança | sem dados | 7d | 09/09 (treino) | vencida há 45d | 1,0 |
| [[P2 - Estatística Aplicada]] | Mat. Fin./Estat./RLM | 78% (média do bloco) | 15d | — | nunca testada nem relida | 0,8 |
| [[P1 - Raciocínio Lógico]] | Mat. Fin./Estat./RLM | 79% (10q da nota) | 15d | 01/10 (treino) | vencida há 15d | 0,8 |
| [[P1 - Estatística]] | Mat. Fin./Estat./RLM | 78% (média do bloco) | 15d | 13/10 (treino) | vencida há 3d | 0,8 |
| [[P1 - Língua Portuguesa]] | Língua Portuguesa | 78% (média do bloco) | 15d | — | nunca testada nem relida | 0,7 |
| [[P1 - Direito Civil]] | Const./Adm./Civil/Penal | 70% (9q da nota) | 7d | 26/10 (treino) | vence em breve | 1,7 |
| [[P1 - Direito Financeiro]] | Direito Financeiro | 58% (55q da nota) | 4d | 30/10 (treino) | em dia | 1,6 |
| [[P1 - Penal]] | Const./Adm./Civil/Penal | 72% (22q da nota) | 7d | 27/10 (treino) | em dia | 1,7 |
| [[P1 - Direito Empresarial]] | Const./Adm./Civil/Penal | 71% (média do bloco) | 7d | 29/10 (treino) | em dia | 1,7 |
| [[P1 - Direito Administrativo]] | Const./Adm./Civil/Penal | 67% (123q da nota) | 7d | 30/10 (treino) | em dia | 1,7 |
| [[P1 - Direito Constitucional]] | Const./Adm./Civil/Penal | 74% (178q da nota) | 7d | 30/10 (treino) | em dia | 1,7 |
| [[P1 - Macro Economia]] | Economia | 70% (38q da nota) | 7d | 30/10 (treino) | em dia | 1,2 |
| [[P2 - Contabilidade Avançada e de Custos]] | Cont. Avançada e de Custos | 65% (36q da nota) | 7d | 31/10 (treino) | em dia | 6,1 |
| [[P2 - Reforma Tributária]] | Direito Tributário | 74% (203q da nota) | 7d | 31/10 (treino) | em dia | 2,9 |
| [[P2 - Legislação Tributária Estadual (RS)]] | Legislação Tributária | 74% (138q da nota) | 7d | 31/10 (treino) | em dia | 4,2 |
| [[P2 - Fluência de Dados BD]] | Fluência de Dados | 82% (89q da nota) | 15d | 24/10 (treino) | em dia | 1,3 |
| [[P2 - Fluência de Dados CD]] | Fluência de Dados | 82% (89q da nota) | 15d | 24/10 (treino) | em dia | 1,3 |
| [[P2 - Fluência de Dados SGE-C]] | Fluência de Dados | 82% (89q da nota) | 15d | 24/10 (treino) | em dia | 1,3 |
| [[P2 - Fluência de Dados SGE]] | Fluência de Dados | 82% (89q da nota) | 15d | 24/10 (treino) | em dia | 1,3 |
| [[P1 - Contabilidade Geral]] | Cont. Geral e Pública | 79% (197q da nota) | 15d | 29/10 (treino) | em dia | 1,0 |
| [[P2 - Matemática Financeira]] | Mat. Fin./Estat./RLM | 82% (6q da nota) | 15d | 29/10 (treino) | em dia | 0,8 |
| [[P1 - Auditoria]] | Auditoria | 81% (123q da nota) | 15d | 30/10 (treino) | em dia | 0,5 |
| [[P2 - Direito Tributário]] | Direito Tributário | 80% (330q da nota) | 15d | 30/10 (treino) | em dia | 2,9 |

## A escada de intervalos

| Acerto da nota | Reler em |
| --- | --- |
| abaixo de 50% | 2 dias |
| 50% a 64% | 4 dias |
| 65% a 74% | 7 dias |
| 75% a 84% | 15 dias |
| 85% ou mais | 30 dias |
| sem dados | 7 dias |

Escada única (1d · 2d · 4d · 7d · 15d · 30d · 60d): os números são convenção, não schedule validado. O princípio (intervalos que crescem com o domínio) é o do efeito de espaçamento.

## Dicas de revisão que mudam o rendimento

**Releitura é o gesto mais fraco.** Primeiro tente recuperar de memória o que a nota diz; só depois abra. Abrir direto é reconhecimento, não recuperação.

**Nota sem dados é prioridade escondida.** Material estudado e nunca testado recebe intervalo curto de propósito: não saber se domina é pior que saber que não domina.

**Não atualize `revisado` por edição cosmética.** O campo mede esquecimento. Se virar carimbo de "mexi no arquivo", a agenda passa a mentir.
