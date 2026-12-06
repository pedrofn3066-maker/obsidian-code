Referência dos slots (`S1`–`S5`) usados no campo `slot` de `Questoes/Diario` e a grade semanal da RFB lida pelo `PY/plano-dia.py`.

## O que cada slot significa

| Slot | Duração | Função |
| --- | --- | --- |
| S1 | 30 min | Revisão ativa — recuperação de memória sem consultar a nota. Nunca aparece no `Diario` porque não é caderno de questões. |
| S2 | 90 min | Leitura nova / matéria pesada do dia. |
| S3 | 90 min | Aprofundamento + questões. |
| S4 | 60 min | Bloco fixo de 60 min, matéria secundária do dia. |
| S5 | 90 min | Rodízio — matérias que revezam. |

Grade padrão: 6h/dia, 42h/semana.

## Grade semanal (matéria por dia × slot) — RFB (FGV)

> [!info] Grade ativa desde 05/12/2026
> Grade do foco atual, **Auditor-Fiscal da Receita Federal (FGV)**. O `PY/plano-dia.py` e o bloco "Hoje" do [[00 INÍCIO]] leem esta tabela; a do SEFAZ-RS, para datas anteriores a `RFB_DESDE`, ficou em [[Grade semanal SEFAZ-RS]]. Mantenha o formato (cabeçalho `Dia`, colunas `S2`…`S5`) e o "RFB" no título da seção.
> As matérias em esqueleto (Legislação Tributária Federal, Legislação Aduaneira, Comércio Internacional, Direito Previdenciário e Inglês) somam 42 de 140 questões da prova de 2023 e ficam com o S2, que é o slot de leitura nova. Quantidades por matéria em [[RFB#2. Matriz de cobertura]].

| Dia     | S2 · 90min                    | S3 · 90min                   | S4 · 60min                       | S5 · 90min                       |
| ------- | ----------------------------- | ---------------------------- | -------------------------------- | -------------------------------- |
| Segunda | Legislação Tributária Federal | Direito Tributário           | Constitucional e Administrativo  | Fluência de Dados e TI           |
| Terça   | Legislação Aduaneira          | Contabilidade Geral e Pública | Direito Previdenciário          | Português e Inglês               |
| Quarta  | Legislação Tributária Federal | Comércio Internacional       | Auditoria                        | Estatística e RLM                |
| Quinta  | Legislação Aduaneira          | Direito Tributário           | Economia e Finanças Públicas     | Administração Geral e Pública    |
| Sexta   | Direito Previdenciário        | Comércio Internacional       | Constitucional e Administrativo  | Fluência de Dados e TI           |
| Sábado  | Legislação Tributária Federal | Contabilidade Geral e Pública | Inglês                          | Discursiva jurídica              |
| Domingo | Simulado FGV                  | Simulado FGV                 | Correção com caderno de erros — 2h | Fechamento da semana — 1h      |

Domingo: simulado com a prova da FGV de 2023 (manhã ou tarde, alternando) e, depois, com outras provas fiscais da FGV quando entrarem em `Questoes/Provas/`.

## Datas do protocolo

- **Início do ciclo da RFB**: 05/12/2026 (`RFB_DESDE` e `INICIO_CICLO_RFB` em `PY/plano-dia.py`).
- **Fases**: as de `FASES_RFB` em `PY/plano-dia.py`.
- **Fim**: em aberto até o edital sair. Quando houver data de prova, ajustar as fases.
- A grade e as datas do SEFAZ-RS foram arquivadas em [[Grade semanal SEFAZ-RS]] (05/12/2026).

## Protocolo de revisão espaçada (por tópico)

| Intervalo | Critério |
| --- | --- |
| Mesmo dia | 20 questões sobre o que foi lido. Abaixo de 60%, releia antes de agendar. |
| 24 horas | Recuperação ativa: reconstrua o esquema sem consultar a nota. |
| 7 dias | 15 questões inéditas. 70% libera para 30 dias. |
| 30 dias | 10 questões e caderno de erros. 80% libera para 60 dias. |
| 60 dias | Bateria mista intercalada. Abaixo de 75%, retorna para a fila de 7 dias. |

Os intervalos do plano (7, 15, 30 e 60 dias, por nível de `dom`) vêm da escada única de `PY/espacamento.py`, a mesma da fila da `/aula` e da [[Agenda de releitura]].
