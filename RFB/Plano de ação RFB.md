---
tipo: plano
concurso: RFB
banca: FGV
atualizado: 2026-12-05
---

# Plano de ação RFB

Ordem de trabalho da migração SEFAZ-RS (FCC) → RFB (FGV). Painel em [[RFB]].

## Fase 1: estrutura (05/12/2026)

- [x] Material do Estratégia e provas FGV de 2023 em `inbox/RFB/`, texto extraído em `.vault-meta/pdf-md/RFB/` ✅ 2026-12-05
- [x] Tag `arquivo-sefaz-rs` criada no commit `4c7757e` (local, ainda não enviada ao GitHub) ✅ 2026-12-05
- [x] Notas em esqueleto: Legislação Tributária Federal, Direito Previdenciário, Legislação Aduaneira, Comércio Internacional, Língua Inglesa ✅ 2026-12-05
- [x] `pontos`, `peso` e `prioridade` das notas pela prova de 2023 ✅ 2026-12-05
- [ ] Decidir onde fica a parte nacional da LTE (hoje dentro da nota do RS) antes de tirar `SEFAZ RS/` do cofre
- [ ] Tirar `SEFAZ RS/` do cofre (o `plano-dia.py` já lê a grade da RFB; falta tirar a `Meta Guruja` e os mapeamentos da LTE do script)

## Absorção do conteúdo (pelo `/absorver-pdf`, uma tabela aprovada por vez)

- [ ] Legislação Tributária Federal (8 questões; cobertura zero)
- [ ] Legislação Aduaneira (10 questões; cobertura zero)
- [ ] Comércio Internacional (8; o capítulo 5 do curso não veio no pacote)
- [ ] Direito Previdenciário (8)
- [ ] Língua Inglesa (8; só o Passo Estratégico foi baixado)
- [ ] Passo Estratégico de Constitucional, Administrativo e Tributário: comparar heading por heading com as notas atuais

## Fase 2: banca FGV

- [x] Conferir e gravar [[Inteligência FGV]] a partir do rascunho em `inbox/RFB/` (quantidades e anuladas conferidas no PDF) ✅ 2026-12-05
- [x] Absorver as provas de 2023 em `Questoes/Provas/` pelo `/absorver-provas` (sem o PDF de resultado, que tem dados pessoais dos candidatos): `FGV 2023 - RFB - Auditor-Fiscal (Gerais)` e `(Específicos)`, 140 questões, marcas nas matérias e cruzamento com as Erradas ✅ 2026-12-05
- [x] `PY/plano-dia.py`: `BANCA_ALVO = "FGV"`, grade "RFB" por data e incidência por banca; `00 INÍCIO` lendo a grade RFB ✅ 2026-12-05
- [ ] QuestFlow: blocos FGV em `Painel/Lacunas.md` (falta o link do QuestFlow filtrado por FGV)
- [x] Skills na régua FGV (`_shared/banca-alvo.md`, 14 skills) e scripts com `PY/banca_alvo.py` (plano-dia, aula-registrar, banco-questoes, simulado-banco) ✅ 2026-12-05
- [ ] `/simulado`: repartição de matérias pelo formato RFB (hoje CE 2026), quando o edital sair
- [ ] Provas FGV fiscais anteriores (SEFAZ-MG 2023, SEFAZ-AM 2022, SEFAZ-ES 2021 e outras) para o banco
