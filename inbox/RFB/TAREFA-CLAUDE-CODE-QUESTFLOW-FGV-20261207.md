# Tarefa para o Claude Code: fechar o item QuestFlow FGV (07/12/2026)

Siga `inbox/RFB/INSTRUCOES-CLAUDE-CODE.md` e `inbox/RFB/INDICACOES-CLAUDE-CODE-FGV.md`. Modo proposta: nada é gravado sem a aprovação do Pedro; backup e diff antes de cada edição, com os caminhos informados na resposta. Plano de Fechamento (aqui, `RFB/Plano de ação RFB.md`), painéis e Registro de Decisões acompanham a mudança.

## Contexto (já feito em 07/12/2026)
- `Painel/Lacunas.md` ganhou a seção "Dados do QuestFlow — banca FGV": 20 disciplinas, 5.869 questões, nenhum bloco feito, com link estável por disciplina (`qf_discipline=ID`). Backup e diff em `.vault-meta/Lacunas.md.bak-fgv-20261207` e `.vault-meta/Lacunas.md.diff-fgv-20261207`.
- O QuestFlow não tem filtro por banca na URL; a FGV é uma sanfona dentro de cada disciplina. Links de bloco usam nonce e vencem.
- Registro de Decisões já tem a entrada de 2026-12-07 (backup e diff em `.vault-meta/`).

## Pendência confirmada no QuestFlow: Bloco VII da Legislação Tributária Estadual (193)
- O QuestFlow lista o Bloco VII (set_id 2586, 15 questões) **sem tema e sem prioridade**. O caderno no TEC se chama "LEGISLAÇÃO TRIBUTÁRIA ESTADUAL - Bloco VII - FGV (Fiscal 4.0) VINTEUM" e o índice mostra só 6 questões (Direito Econômico: 1; Legislação Tributária Federal: 5), o que não confirma tema.
- **Não inventar tema nem prioridade.** Manter `["VII", "(sem tema)", "", 15]` no segundo JSON de `Painel/Lacunas.md` e acrescentar a pendência em "Pendências do levantamento": "Bloco VII da 193 (FGV): QuestFlow sem tema e sem prioridade; conferir quando o QuestFlow atualizar".

## Propostas de edição (uma por arquivo, via cofre_propor_edicao)
1. `RFB/Plano de ação RFB.md`, Fase 2: trocar a linha
   `- [ ] QuestFlow: blocos FGV em \`Painel/Lacunas.md\` (falta o link do QuestFlow filtrado por FGV)`
   por
   `- [x] QuestFlow: blocos FGV em \`Painel/Lacunas.md\` (20 disciplinas, 5.869 questões; link por disciplina, pois o QuestFlow não filtra por banca na URL; Bloco VII da 193 sem tema no QuestFlow) ✅ 2026-12-07`
2. `RFB/Plano de ação RFB.md`, parágrafo "Fora da absorção": remover "QuestFlow filtrado por FGV," (já resolvido).
3. `Painel/Lacunas.md`, "Pendências do levantamento": a linha do Bloco VII da 193 descrita acima.
4. `RFB/Registro de Decisões.md`: acrescentar à entrada de 2026-12-07 o item 5, "Bloco VII da 193 confirmado sem tema e sem prioridade no QuestFlow; mantido '(sem tema)'; item do Plano de ação RFB marcado como concluído".

## Conferência
Rodar `PY/auditar-cofre.py` antes e depois, e reportar os caminhos de backup e diff.
