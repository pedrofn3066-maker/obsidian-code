---
tipo: arquivo
criado: 2026-10-26
---

# Detalhes

Tudo o que **não é do estudo diário**. Nada foi apagado: só saiu do caminho para não gerar ruído. Para devolver algo, mova de volta (`git mv`) e me avise se um script apontar para o caminho antigo.

Quem estuda não precisa abrir isto. Abra só para **procurar uma coisa específica**.

| Aqui | Veio de | Motivo |
| --- | --- | --- |
| `Anki/` | raiz | Flashcards desativados desde 07/10. Sem a pasta na raiz, o Plano do dia não mostra os chips 🃏 (`CARDS_DIR` em `PY/plano-dia.py`) |
| `Antigravity/` | raiz | Documentação do outro agente; o `CLAUDE.md` aponta para cá |
| `TAGs/` | raiz | Lista de tags antiga; nenhum script depende dela |
| `WIKI.md` | raiz | Esquema da wiki gerada (`wiki/`) |
| `Ciclos de estudo (VINTEUM).md` | `Questoes/` | Última edição em 09/09; só a grade linkava |
| `copilot/` | raiz | Plugin Copilot desativado desde 11/10 |
| `README.md` | raiz | 2 linhas |
| `Questoes/_template-caderno.md`, `_exemplo-caderno.md` | `Questoes/` | O modelo vivo é `TEMPLATE/Questões - Caderno.md` |
| `Questoes/Treino/` | `Questoes/Treino/` | Nota vazia, HTML antigo e uma aula solta; `PY/tec-caderno-html.py` recria a pasta se precisar |
| `Questoes/Paineis/` (4 painéis) | `Questoes/Paineis/` | Evolucao, Mes por bloco, Semana por materia, Topicos pendentes: nenhuma nota ou script os usava |
| `Painel/` (3 painéis) | `Questoes/Paineis/` | Cobertura VINTEUM, Leitura de provas anteriores e Por slot: consulta, não uso diário. Os painéis diários foram para `Painel/` na raiz |
| `TEC - Árvore de assuntos.md` | `Questoes/` | 2.933 linhas geradas por `PY/tec-arvore.py`; só o Plano do dia a lê |
| `SEFAZ RS/` | `SEFAZ RS/` | Protocolo Neurocientífico, Mapa Visual, `Referências/` (régua FCC de SP, leis do RS de 2018) e `TaskNotes/` vazia |
| `Painel/` (mais 4, em 03/11) | `Painel/` | `Dia`, `Diagnóstico de erro`, `Fila de reforço` e `Fila de revisão` (a Dataview antiga; a viva é `Painel/Fila de revisão por tópico`): fora dos arquivos abertos recentemente. O Fechamento de domingo do `plano-dia.py` aponta para cá |
| `skills-desativadas/` | `.agents/skills/` | Em 03/11: as 5 `copilot-*` (plugin desativado desde 11/10) e as cópias locais de `obsidian-markdown`, `obsidian-bases`, `obsidian-cli` e `json-canvas` (vêm iguais pelo plugin `anthropic-skills`). Fora de `.agents/skills/` não são carregadas; para reativar, `git mv` de volta |
| `Slots - histórico (Bahia).md` | `Painel/Slots (Grade Semanal).md` | As análises de setembro da Bahia; o Slots ficou só com o SEFAZ-RS |
| `Análise/` | raiz | Em 06/11: painel de Análise Quantitativa (TRI, Bayes, Brier, grafo) e as 5 notas de método. Consulta, não uso diário; `PY/analise-painel.py` já grava em `Detalhes/Análise/Análise.md` |
| `skills-desativadas/copilot-raiz-2026-11-05/` | `copilot/` na raiz | Em 06/11: o plugin Copilot recriou `copilot/skills` na raiz (fora do git). O plugin saiu da lista de ativos em 06/11 |
| `scratch-2026-11-10/` | `scratch/` na raiz | Em 10/11: rascunho de outro agente (11h33–11h39), com backup e teste da P1 de Direito Administrativo (`P1_Direito_Administrativo_backup.md`, `P1_test.md`, cerca de 2 MB) e os scripts `apply_to_p1.py`, `backup_p1.py`, `blocks_data.py` e `test_apply.py`. Nenhuma nota ou script usa |
| `Painel/Histórico do progresso.md` | (nova) | Em 01/12: uma linha por dia do painel Progresso do Nexus (tópicos em dia, a revisar, sem teste, não vistos), gravada pelo `PY/progresso-vault.py --json`. Não edite à mão |

## Pastas técnicas escondidas da barra lateral

`PY`, `TEMPLATE`, `MATERIAL`, `wiki` e `Z IMG` continuam no lugar, porque scripts, skills e plugins usam esses caminhos. Elas só ficam escondidas pelo snippet `foco-estudo` (Configurações → Aparência → Snippets de CSS). Para vê-las de novo, desligue esse snippet. Busca, links e scripts não são afetados.
