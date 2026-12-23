Referência dos slots (`S1`–`S5`) usados no campo `slot` de `Questoes/Diario` e a grade semanal da RFB lida pelo `PY/plano-dia.py`.

## O que cada slot significa

| Slot | Duração | Função |
| --- | --- | --- |
| S1 | 30 min | Revisão ativa — recuperação de memória sem consultar a nota. Nunca aparece no `Diario` porque não é caderno de questões. |
| S2 | 90 min | Leitura nova / matéria pesada do dia. |
| S3 | 90 min | Aprofundamento + questões. |
| S4 | 60 min | Bloco fixo de 60 min, matéria secundária do dia. |
| S5 | 90 min | Rodízio — matérias que revezam. |
| S6 | 60 min | (desde 18/12/2026, só RFB) Questões de uma específica de peso 2. |

Grade padrão: 6h/dia, 42h/semana. Na RFB, desde 18/12/2026, 7h/dia de segunda a sábado (S1 a S6).

## Grade semanal (matéria por dia × slot) — RFB (FGV)

> [!info] Grade ativa desde 05/12/2026
> Grade do foco atual, **Auditor-Fiscal da Receita Federal (FGV)**. O `PY/plano-dia.py` e o bloco "Hoje" do [[00 INÍCIO]] leem esta tabela. Mantenha o formato (cabeçalho `Dia`, colunas `S2`…`S5`) e o "RFB" no título da seção.
> Desde 18/12/2026 a grade segue os **pesos do edital de 2026** (objetiva de 220 pontos: as 7 específicas têm peso 2 e somam 160; discursiva de 60 pontos, uma questão de Direito Tributário e uma de Legislação Aduaneira). Direito Tributário e Legislação Aduaneira (54 pontos cada, com a discursiva) têm 3 slots de 90 min; Auditoria (20) subiu para 150 min; Fluência (10) e as básicas de 6 questões desceram. Desde 23/12/2026 Legislação Tributária Federal ganhou o S4 de terça e Direito Previdenciário passou para o S4 de quinta, no lugar de Economia e Finanças Públicas (6 pontos, só 2 itens sem questão), que fica sem slot fixo, para fechar o peso 2 até 21/02/2027 (ver [[Plano de ação RFB]]). Desde 21/12/2026 o S6 de sexta é de Legislação Tributária Federal (era de Contabilidade): a LTF tinha 180 min para 24 pontos, com 70% de acerto e o edital mais atrasado; Contabilidade, com 80%, ficou com 180. O **S6 (60 min, questões)** reforça as específicas de peso 2 (na quinta, desde 18/12/2026, é a **discursiva curta**, com a matéria oposta à do sábado; o nível sobe por fase: iniciante até 25/12, intermediário até 31/01, avançado até 12/02 e cronometrado até a prova): com ele a semana tem 39 h e cada específica fica entre 7 e 10 min por ponto. A prova é em **21/03/2027**. Pontos por nota em [[RFB#2. Matriz de cobertura]].

| Dia     | S2 · 90min                    | S3 · 90min                      | S4 · 60min                       | S5 · 90min                       | S6 · 60min                    |
| ------- | ----------------------------- | ------------------------------- | -------------------------------- | -------------------------------- | ----------------------------- |
| Segunda | Legislação Tributária Federal | Direito Tributário              | Constitucional e Administrativo  | Auditoria                        | Comércio Internacional        |
| Terça   | Legislação Aduaneira          | Contabilidade Geral e Avançada  | Legislação Tributária Federal    | Português e Inglês               | Auditoria                     |
| Quarta  | Direito Tributário            | Comércio Internacional          | Auditoria                        | Fluência de Dados e TI           | Legislação Aduaneira          |
| Quinta  | Legislação Aduaneira          | Legislação Tributária Federal   | Direito Previdenciário           | Constitucional e Administrativo  | Discursiva curta (DT e LA)    |
| Sexta   | Direito Tributário            | Comércio Internacional          | Estatística e RLM                | Direito Previdenciário           | Legislação Tributária Federal |
| Sábado  | Legislação Aduaneira          | Contabilidade Geral e Avançada  | Administração Geral e Pública    | Discursiva (DT e LA alternadas)  | Direito Previdenciário        |
| Domingo | Simulado FGV                  | Simulado FGV                 | Correção com caderno de erros — 2h | Fechamento da semana — 1h      |

Domingo: simulado com a prova da FGV de 2023 (manhã ou tarde, alternando) e, depois, com outras provas fiscais da FGV quando entrarem em `Questoes/Provas/`. A partir de fevereiro, um deles é a **manhã completa** do edital: 60 questões básicas e 2 discursivas em 4 horas (8h às 12h).

## Datas do protocolo

- **Início do ciclo da RFB**: 05/12/2026 (`RFB_DESDE` e `INICIO_CICLO_RFB` em `PY/plano-dia.py`).
- **Fases**: as de `FASES_RFB` em `PY/plano-dia.py`.
- **Fim**: prova em 21/03/2027 (`PROVA_RFB`).

## Protocolo de revisão espaçada (por tópico)

| Intervalo | Critério |
| --- | --- |
| Mesmo dia | 20 questões sobre o que foi lido. Abaixo de 60%, releia antes de agendar. |
| 24 horas | Recuperação ativa: reconstrua o esquema sem consultar a nota. |
| 7 dias | 15 questões inéditas. 70% libera para 30 dias. |
| 30 dias | 10 questões e caderno de erros. 80% libera para 60 dias. |
| 60 dias | Bateria mista intercalada. Abaixo de 75%, retorna para a fila de 7 dias. |

Os intervalos do plano (pelo acerto recente do tópico, no máximo um terço dos dias que faltam para a prova) vêm da escada única de `PY/espacamento.py`, a mesma da fila da `/aula` e da [[Agenda de releitura]].
