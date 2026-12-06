Grade do SEFAZ-RS (FCC), arquivada em 05/12/2026, quando o foco passou para a RFB. Saiu de `Painel/Slots (Grade Semanal).md`. O `PY/plano-dia.py` ainda lê esta tabela, mas só para datas anteriores a `RFB_DESDE` (05/12/2026), para o histórico continuar batendo.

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

## Datas do protocolo do RS

- **Início do ciclo do SEFAZ-RS**: 19/10/2026 (segunda-feira).
- **Slot "LTE nacional"** (terça, S2): o plano lê o `# LTE nacional` da nota `Detalhes/SEFAZ RS/P2 - Legislação Tributária Estadual (RS)` (LC 87, LC 24, LC 160, LC 123 e institutos do ICMS). Antes de 27/10/2026 lia a nota da Bahia.
- **Fases** (as de `FASES_RS` em `PY/plano-dia.py`): semanas 1–3 núcleo, 4–6 amplitude, 7 em diante contínuo.
- **Fim**: em aberto até o edital sair. Quando houver data de prova, ajustar as fases.
- Reforma Tributária não tem slot próprio: está dentro de Direito Tributário e atravessa a Legislação Estadual.

