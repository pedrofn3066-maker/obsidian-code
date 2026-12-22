---
tipo: painel
gerado-por: PY/agenda-releitura.py
---

# Agenda de releitura

Diz **quando** reler cada nota e **em que ordem**. Gerada por `PY/agenda-releitura.py` em 22/12/2026 12:07; **não edite à mão** (rode o script de novo).

- **Intervalo:** pelo acerto da nota nos últimos 30 dias (suavizado para a média do bloco, o mesmo número do [[Fechamento da semana]]), na escada única de `PY/espacamento.py`, a mesma do [[Plano do dia]] e da fila da `/aula`.
- **Contagem:** a partir de `revisado:` no frontmatter (a última releitura de verdade). Nota sem `revisado` conta do **último treino** (/aula ou caderno), e a coluna Desde mostra isso.
- **Ordem:** vencidas primeiro; entre elas, o maior ganho potencial do bloco.

| Nota | Bloco | Acerto (30d) | Reler a cada | Desde | Situação | Ganho do bloco |
| --- | --- | --- | --- | --- | --- | --- |
| [[P1 - Penal]] | Const./Adm./Civil/Penal | 69% (80q da nota) | 7d | 05/12 (treino) | vencida há 10d | 1,7 |
| [[P1 - Macro Economia]] | Economia | 69% (68q da nota) | 7d | 18/12 (treino) | em dia | 0,0 |
| [[P2 - Tecnologia da Informação]] | Fluência de Dados | 77% (103q da nota) | 15d | 10/12 (treino) | em dia | 0,4 |
| [[P2 - Comércio Internacional]] | Comércio Internacional | 64% (145q da nota) | 4d | 22/12 (treino) | em dia | 4,2 |
| [[P1 - Língua Inglesa]] | Língua Inglesa | 74% (40q da nota) | 7d | 20/12 (treino) | em dia | 0,6 |
| [[P1 - Administração Geral]] | Adm. e Governança | 75% (32q da nota) | 7d | 22/12 (treino) | em dia | 0,4 |
| [[P1 - Direito Administrativo]] | Const./Adm./Civil/Penal | 71% (92q da nota) | 7d | 22/12 (treino) | em dia | 1,7 |
| [[P2 - Direito Previdenciário]] | Direito Previdenciário | 70% (146q da nota) | 7d | 22/12 (treino) | em dia | 2,6 |
| [[P2 - Legislação Aduaneira]] | Legislação Aduaneira | 69% (243q da nota) | 7d | 22/12 (treino) | em dia | 3,5 |
| [[P2 - Legislação Tributária Federal]] | Legislação Tributária Federal | 70% (301q da nota) | 7d | 22/12 (treino) | em dia | 3,4 |
| [[P2 - Finanças Públicas]] | Finanças Públicas | 81% (49q da nota) | 15d | 19/12 (treino) | em dia | 0,2 |
| [[P1 - Administração e Governança Pública]] | Adm. e Governança | 78% (média do bloco) | 15d | 20/12 (treino) | em dia | 0,4 |
| [[P1 - Contabilidade Geral]] | Cont. Geral e Pública | 79% (84q da nota) | 15d | 20/12 (treino) | em dia | 1,1 |
| [[P1 - Língua Portuguesa]] | Língua Portuguesa | 77% (53q da nota) | 15d | 20/12 (treino) | em dia | 0,8 |
| [[P1 - Micro e Finanças Públicas]] | Finanças Públicas | 84% (37q da nota) | 15d | 20/12 (treino) | em dia | 0,2 |
| [[P1 - Raciocínio Lógico]] | Mat. Fin./Estat./RLM | 82% (29q da nota) | 15d | 20/12 (treino) | em dia | 0,4 |
| [[P2 - Fluência de Dados BD]] | Fluência de Dados | 85% (165q da nota) | 15d | 21/12 (treino) | em dia | 0,4 |
| [[P2 - Fluência de Dados CD]] | Fluência de Dados | 85% (165q da nota) | 15d | 21/12 (treino) | em dia | 0,4 |
| [[P2 - Fluência de Dados SGE-C]] | Fluência de Dados | 85% (165q da nota) | 15d | 21/12 (treino) | em dia | 0,4 |
| [[P2 - Fluência de Dados SGE]] | Fluência de Dados | 85% (165q da nota) | 15d | 21/12 (treino) | em dia | 0,4 |
| [[P1 - Auditoria]] | Auditoria | 83% (165q da nota) | 15d | 22/12 (treino) | em dia | 0,6 |
| [[P1 - Direito Constitucional]] | Const./Adm./Civil/Penal | 79% (127q da nota) | 15d | 22/12 (treino) | em dia | 1,7 |
| [[P1 - Estatística]] | Mat. Fin./Estat./RLM | 77% (58q da nota) | 15d | 22/12 (treino) | em dia | 0,4 |
| [[P2 - Contabilidade Avançada e de Custos]] | Cont. Avançada e de Custos | 80% (367q da nota) | 15d | 22/12 (treino) | em dia | 0,6 |
| [[P2 - Estatística Aplicada]] | Mat. Fin./Estat./RLM | 77% (59q da nota) | 15d | 22/12 (treino) | em dia | 0,4 |
| [[P2 - Reforma Tributária]] | Direito Tributário | 85% (267q da nota) | 15d | 22/12 (treino) | em dia | 0,0 |
| [[P2 - Direito Tributário]] | Direito Tributário | 87% (339q da nota) | 30d | 21/12 (treino) | em dia | 0,0 |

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
