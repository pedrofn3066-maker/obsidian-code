Referência dos slots (`S1`–`S5`) usados no campo `slot` de `Questoes/Diario` e a grade semanal do SEFAZ-RS lida pelo `PY/plano-dia.py`.

## O que cada slot significa

| Slot | Duração | Função |
| --- | --- | --- |
| S1 | 30 min | Revisão ativa — recuperação de memória sem consultar a nota. Nunca aparece no `Diario` porque não é caderno de questões. |
| S2 | 90 min | Leitura nova / matéria pesada do dia. |
| S3 | 90 min | Aprofundamento + questões. |
| S4 | 60 min | Bloco fixo de 60 min, matéria secundária do dia. |
| S5 | 90 min | Rodízio — matérias que revezam. |

Grade padrão: 6h/dia, 42h/semana.

## Grade semanal (matéria por dia × slot) — SEFAZ-RS (FCC)

> [!info] Foco único: SEFAZ-RS
> Todo o cofre é para o **SEFAZ-RS (FCC)**, edital ainda fora. A Bahia fica **em espera** (notas e cadernos de erros ficam, a grade não a serve) e o ISS Santos acabou em 18/10.
> Razões, matriz de cobertura e ordem de ataque: [[SEFAZ RS]] e [[Plano de ação SEFAZ RS]]. A LTE leva 6 dos 24 blocos porque é a maior perda ponderada nas três provas FCC já prestadas ([[Leitura de provas anteriores]]).
> Sem edital, o plano roda no modo normal (sem checklist de edital). Quando o edital sair, revisar esta grade e criar o checklist por bloco.
> O `PY/plano-dia.py` lê a tabela abaixo (cabeçalho `Dia`, colunas `S2`…`S5`) e o bloco "Hoje" do [[00 INÍCIO]] também: mantenha esse formato.

| Dia     | S2 · 90min             | S3 · 90min             | S4 · 60min                          | S5 · 90min                  |
| ------- | ---------------------- | ---------------------- | ----------------------------------- | --------------------------- |
| Segunda | LTE gaúcha (RS)        | Contabilidade Avançada | Constitucional e Administrativo     | Direito Tributário          |
| Terça   | LTE nacional           | Contabilidade Avançada e Custos | Rodízio: Empresarial, Civil, Penal | Fluência de Dados |
| Quarta  | LTE gaúcha (RS)        | Direito Tributário     | Economia e Finanças Públicas        | Reforma Tributária          |
| Quinta  | Contabilidade Avançada | LTE (RS): ITCD, IPVA, PAT | Mat. Financeira/Estatística/RLM  | Auditoria fiscal (EFD/NF-e) |
| Sexta   | LTE gaúcha (RS)        | Direito Tributário     | Português, Inglês e Administração   | Fluência de Dados e TI      |
| Sábado  | Contabilidade de Custos | LTE: questões FCC     | Direito Financeiro e CASP           | Discursiva                  |
| Domingo | Simulado FCC           | Simulado FCC           | Correção com caderno de erros — 2h  | Fechamento da semana — 1h   |

Domingo: S1+S2+S3 viram um simulado de 80 questões em prova FCC já absorvida (CE, GO; SP e MT quando entrarem), alternando bloco específico e geral.

## Grade semanal (matéria por dia × slot) — RFB (FGV)

> [!info] Grade ativa desde 05/12/2026
> Grade do foco atual, **Auditor-Fiscal da Receita Federal (FGV)**. O `PY/plano-dia.py` e o bloco "Hoje" do [[00 INÍCIO]] leem esta tabela pela data (`RFB_DESDE`); a do SEFAZ-RS acima vale só para datas anteriores. Mantenha o formato (cabeçalho `Dia`, colunas `S2`…`S5`) e o "RFB" no título da seção.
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

- **Início do ciclo do SEFAZ-RS**: 19/10/2026 (segunda-feira).
- **Slot "LTE nacional"** (terça, S2): o plano lê o `# LTE nacional` da nota `SEFAZ RS/P2 - Legislação Tributária Estadual (RS)` (LC 87, LC 24, LC 160, LC 123 e institutos do ICMS). Antes de 27/10/2026 lia a nota da Bahia.
- **Fases** (as de `FASES_RS` em `PY/plano-dia.py`): semanas 1–3 núcleo, 4–6 amplitude, 7 em diante contínuo.
- **Fim**: em aberto até o edital sair. Quando houver data de prova, ajustar as fases.
- Reforma Tributária não tem slot próprio: está dentro de Direito Tributário e atravessa a Legislação Estadual.

## Protocolo de revisão espaçada (por tópico)

| Intervalo | Critério |
| --- | --- |
| Mesmo dia | 20 questões sobre o que foi lido. Abaixo de 60%, releia antes de agendar. |
| 24 horas | Recuperação ativa: reconstrua o esquema sem consultar a nota. |
| 7 dias | 15 questões inéditas. 70% libera para 30 dias. |
| 30 dias | 10 questões e caderno de erros. 80% libera para 60 dias. |
| 60 dias | Bateria mista intercalada. Abaixo de 75%, retorna para a fila de 7 dias. |

Os intervalos do plano (7, 15, 30 e 60 dias, por nível de `dom`) vêm da escada única de `PY/espacamento.py`, a mesma da fila da `/aula` e da [[Agenda de releitura]].
