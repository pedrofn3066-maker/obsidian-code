---
tipo: arquivo
criado: 2026-10-26
---

# Detalhes

Tudo o que **não é do estudo diário**. Em 18/12/2026 saiu daqui (e do cofre) o que não é da RFB: `copilot/`, `skills-desativadas/`, `SEFAZ RS/`, o histórico de slots da Bahia e os painéis do RS, todos na tag `arquivo-pre-rfb` do git. Para devolver algo, mova de volta (`git mv`) e me avise se um script apontar para o caminho antigo.

Quem estuda não precisa abrir isto. Abra só para **procurar uma coisa específica**.

| Aqui | Veio de | Motivo |
| --- | --- | --- |
| `Anki/` | raiz | Flashcards desativados desde 07/10. Sem a pasta na raiz, o Plano do dia não mostra os chips 🃏 (`CARDS_DIR` em `PY/plano-dia.py`) |
| `Antigravity/` | raiz | Documentação do outro agente; o `CLAUDE.md` aponta para cá |
| `TAGs/` | raiz | Lista de tags antiga; nenhum script depende dela |
| `WIKI.md` | raiz | Esquema da wiki gerada (`wiki/`) |
| `Ciclos de estudo (VINTEUM).md` | `Questoes/` | Última edição em 09/09; só a grade linkava |
| `README.md` | raiz | 2 linhas |
| `Questoes/_template-caderno.md`, `_exemplo-caderno.md` | `Questoes/` | O modelo vivo é `TEMPLATE/Questões - Caderno.md` |
| `Questoes/Treino/` | `Questoes/Treino/` | Nota vazia, HTML antigo e uma aula solta; `PY/tec-caderno-html.py` recria a pasta se precisar |
| `Questoes/Paineis/` (4 painéis) | `Questoes/Paineis/` | Evolucao, Mes por bloco, Semana por materia, Topicos pendentes: nenhuma nota ou script os usava |
| `Painel/` (1 painel) | `Questoes/Paineis/` | Por slot (Cobertura VINTEUM e Leitura de provas anteriores saíram em 18/12/2026): consulta, não uso diário. Os painéis diários foram para `Painel/` na raiz |
| `TEC - Árvore de assuntos.md` | `Questoes/` | 2.933 linhas geradas por `PY/tec-arvore.py`; só o Plano do dia a lê |
| `Painel/` (mais 4, em 03/11) | `Painel/` | `Dia`, `Diagnóstico de erro`, `Fila de reforço` e `Fila de revisão` (a Dataview antiga; a viva é `Painel/Fila de revisão por tópico`): fora dos arquivos abertos recentemente. O Fechamento de domingo do `plano-dia.py` aponta para cá |
| `Análise/` | raiz | Em 06/11: painel de Análise Quantitativa (TRI, Bayes, Brier, grafo) e as 5 notas de método. Consulta, não uso diário; `PY/analise-painel.py` já grava em `Detalhes/Análise/Análise.md` |
| `Painel/Histórico do progresso.md` | (nova) | Em 01/12: uma linha por dia do painel Progresso do Nexus (tópicos em dia, a revisar, sem teste, não vistos), gravada pelo `PY/progresso-vault.py --json`. Não edite à mão |
| `Scripts aposentados/` | `PY/` e `/treino` | Em 22/12/2026: sincronização com o cofre do ISS Santos, captura do Guruja, pacote do Gem e as instruções de Anki do `/treino`. Nada os chama |

## Pastas técnicas que ficam na raiz

`PY`, `TEMPLATE`, `MATERIAL`, `wiki` e `Z IMG` continuam no lugar, porque scripts, skills e plugins usam esses caminhos. Hoje elas aparecem normalmente na barra lateral: o snippet que as escondia (`foco-estudo`) estava vazio e saiu em 22/12/2026.
