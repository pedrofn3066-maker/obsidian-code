---
tipo: painel
gerado-por: PY/agenda-releitura.py
---

# Agenda de releitura

Diz **quando** reler cada nota e **em que ordem**. Gerada por `PY/agenda-releitura.py` em 19/12/2026 16:17; **não edite à mão** (rode o script de novo).

- **Intervalo:** pelo acerto da nota nos últimos 30 dias (suavizado para a média do bloco, o mesmo número do [[Fechamento da semana]]), na escada única de `PY/espacamento.py`, a mesma do [[Plano do dia]] e da fila da `/aula`.
- **Contagem:** a partir de `revisado:` no frontmatter (a última releitura de verdade). Nota sem `revisado` conta do **último treino** (/aula ou caderno), e a coluna Desde mostra isso.
- **Ordem:** vencidas primeiro; entre elas, o maior ganho potencial do bloco.

| Nota | Bloco | Acerto (30d) | Reler a cada | Desde | Situação | Ganho do bloco |
| --- | --- | --- | --- | --- | --- | --- |
| [[P1 - Penal]] | Const./Adm./Civil/Penal | 70% (80q da nota) | 7d | 05/12 (treino) | vencida há 7d | 1,6 |
| [[P2 - Comércio Internacional]] | Comércio Internacional | 61% (88q da nota) | 4d | 18/12 (treino) | em dia | 4,4 |
| [[P1 - Estatística]] | Mat. Fin./Estat./RLM | 73% (78q da nota) | 7d | 16/12 (treino) | em dia | 0,5 |
| [[P1 - Língua Inglesa]] | Língua Inglesa | 73% (39q da nota) | 7d | 16/12 (treino) | em dia | 0,6 |
| [[P2 - Estatística Aplicada]] | Mat. Fin./Estat./RLM | 73% (78q da nota) | 7d | 16/12 (treino) | em dia | 0,5 |
| [[P1 - Direito Administrativo]] | Const./Adm./Civil/Penal | 71% (86q da nota) | 7d | 18/12 (treino) | em dia | 1,6 |
| [[P1 - Macro Economia]] | Economia | 69% (70q da nota) | 7d | 18/12 (treino) | em dia | 0,0 |
| [[P2 - Direito Previdenciário]] | Direito Previdenciário | 75% (86q da nota) | 7d | 18/12 (treino) | em dia | 1,8 |
| [[P2 - Legislação Aduaneira]] | Legislação Aduaneira | 67% (169q da nota) | 7d | 18/12 (treino) | em dia | 3,7 |
| [[P2 - Legislação Tributária Federal]] | Legislação Tributária Federal | 70% (243q da nota) | 7d | 18/12 (treino) | em dia | 3,2 |
| [[P2 - Tecnologia da Informação]] | Fluência de Dados | 77% (117q da nota) | 15d | 10/12 (treino) | em dia | 0,3 |
| [[P1 - Língua Portuguesa]] | Língua Portuguesa | 81% (61q da nota) | 15d | 13/12 (treino) | em dia | 0,5 |
| [[P1 - Direito Constitucional]] | Const./Adm./Civil/Penal | 81% (109q da nota) | 15d | 16/12 (treino) | em dia | 1,6 |
| [[P1 - Raciocínio Lógico]] | Mat. Fin./Estat./RLM | 80% (26q da nota) | 15d | 17/12 (treino) | em dia | 0,5 |
| [[P1 - Administração e Governança Pública]] | Adm. e Governança | 79% (média do bloco) | 15d | 18/12 (treino) | em dia | 0,3 |
| [[P1 - Administração Geral]] | Adm. e Governança | 79% (34q da nota) | 15d | 18/12 (treino) | em dia | 0,3 |
| [[P1 - Contabilidade Geral]] | Cont. Geral e Pública | 78% (82q da nota) | 15d | 18/12 (treino) | em dia | 1,2 |
| [[P1 - Micro e Finanças Públicas]] | Finanças Públicas | 84% (37q da nota) | 15d | 18/12 (treino) | em dia | 0,2 |
| [[P2 - Contabilidade Avançada e de Custos]] | Cont. Avançada e de Custos | 77% (444q da nota) | 15d | 18/12 (treino) | em dia | 0,9 |
| [[P2 - Finanças Públicas]] | Finanças Públicas | 82% (49q da nota) | 15d | 18/12 (treino) | em dia | 0,2 |
| [[P2 - Fluência de Dados BD]] | Fluência de Dados | 86% (178q da nota) | 30d | 16/12 (treino) | em dia | 0,3 |
| [[P2 - Fluência de Dados CD]] | Fluência de Dados | 86% (178q da nota) | 30d | 16/12 (treino) | em dia | 0,3 |
| [[P2 - Fluência de Dados SGE-C]] | Fluência de Dados | 86% (178q da nota) | 30d | 16/12 (treino) | em dia | 0,3 |
| [[P2 - Fluência de Dados SGE]] | Fluência de Dados | 86% (178q da nota) | 30d | 16/12 (treino) | em dia | 0,3 |
| [[P1 - Auditoria]] | Auditoria | 86% (172q da nota) | 30d | 17/12 (treino) | em dia | 0,1 |
| [[P2 - Direito Tributário]] | Direito Tributário | 86% (317q da nota) | 30d | 18/12 (treino) | em dia | 0,0 |
| [[P2 - Reforma Tributária]] | Direito Tributário | 86% (272q da nota) | 30d | 18/12 (treino) | em dia | 0,0 |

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
