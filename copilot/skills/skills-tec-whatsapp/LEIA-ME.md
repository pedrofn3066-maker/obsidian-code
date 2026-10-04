# Pacote: fluxo TEC + Obsidian (cofre do Pedro)

Tudo o que dá para levar do jeito que o cofre funciona: o botão que baixa os errados do TEC, as skills que viram o JSON/planilha/PDF/prova em notas, os scripts, os modelos, os painéis e o estilo.

## Fluxo do dia

1. **Botão "📥 TEC Erros"** (`PY/tec-bookmarklet.html`) baixa o `tec-erradas-*.json` do caderno respondido. Esse JSON é o que se manda por WhatsApp.
2. **`/tec-erros`** lê o JSON e registra cada erro em `Erradas/ERRO <matéria>.md`.
3. **`/importar-tec`** lê o export .xlsx de Desempenho do TEC e cria as notas de caderno em `Questoes/Diario/`.
4. **`/tirar-duvida`** responde dúvidas com o cofre primeiro e a internet depois; **`/triar-inbox`** (e `/triar-inbox-plus`, para lei seca extensa) distribui as capturas para as notas certas.
5. **`/absorver-provas`** e **`/absorver-pdf`** trazem prova antiga e PDF de aula/lei para `Questoes/Provas/` e `MATERIAS/`.
6. **`/treino`** gera questões (Artifact) e flashcards (Anki) a partir dos erros.

## Skills do cofre

| Skill | Onde | Para quê |
| --- | --- | --- |
| `/tec-erros` | `.claude/commands/tec-erros.md` | JSON de errados do TEC → entradas no caderno de erros |
| `/importar-tec` | `.claude/commands/importar-tec.md` | planilha do TEC → notas de caderno do dia |
| `/absorver-provas` | `.claude/commands/absorver-provas.md` | prova antiga → resolvida, com link para os headings e cruzamento |
| `/absorver-pdf` | `.claude/commands/absorver-pdf.md` | PDF → Markdown de trabalho → distribuição em `MATERIAS/` |
| `/triar-inbox` | `.claude/commands/triar-inbox.md` | `Questoes/Capturas.md` → notas certas, sem duplicar |
| `/triar-inbox-plus` | `.claude/commands/triar-inbox-plus.md` | o mesmo para textos grandes, com grifos semânticos |
| `/tirar-duvida` | `.claude/skills/tirar-duvida/` | dúvida de estudo → resposta com fonte e callout no caderno de erros |
| `/treino` | `.claude/skills/treino/` | questões e flashcards a partir dos erros do TEC |

## Skills de apoio (já instaladas no Claude do Pedro)

| Skill | Para quê no cofre |
| --- | --- |
| `obsidian-markdown` | sintaxe do Obsidian: wikilinks, callouts, propriedades, embeds |
| `obsidian-bases` | arquivos `.base` (visões de tabela/cartão sobre as notas) |
| `obsidian-cli` | ler, criar e buscar notas pelo CLI do Obsidian |
| `json-canvas` | arquivos `.canvas` |
| `defuddle` | extrair o texto limpo de uma página web |
| `fechamento-logico` | dissecar enunciado/lei em proposições e ver o grau de fechamento (sempre, nunca, exceto) |
| `inteligencia-prova` | pesos e padrões de cobrança de edital/prova (FCC, CESPE, FGV) |
| `voz-autoral` | tirar a cara de texto gerado por IA de prosa que vai a avaliador |
| `writing-great-skills` | escrever e podar skills (foi usada para reescrever o `/treino`) |

## Scripts (`PY/`)

Chamados pelas skills. Os principais: `tec-caderno.py` (lê a planilha), `tec-erradas.py` (alternativa por terminal ao botão), `erros-recentes.py` (perfil de um caderno de erros), `plano-dia.py` (plano do dia e diagnóstico por matéria), `validar-cadernos.py` (valida o YAML do Diario), `achar-heading.py` e `indice-materia.py` (achar trecho nas notas), `grifos.py` (grifos semânticos), `agendar_revisoes.py`, `prova-questoes.py`, `provas-recorrencia.py`, `pdf-md.py`, `s1-ontem.sh`. Em `PY/hooks/` está o `pre-commit`.

## Modelos, painéis e estilo

- `TEMPLATE/`: modelos de matéria, caderno de erros, prova resolvida e caderno do TEC.
- `Questoes/`: `LEIA-ME.md` (como o sistema funciona), `_template-caderno.md`, `_exemplo-caderno.md`, `Slots (Grade Semanal).md`, `Ciclos de estudo (VINTEUM).md`, `TEC - Árvore de assuntos.md` e `Paineis/` (painéis em Dataview/Tasks).
- `.obsidian/snippets/`: `grifos.css` (as classes `g-prazo`, `g-cond`, `g-comp`, `g-num`), `vault-colors.css` e `painel.css`.
- `WIKI.md`, `README.md` e `.gitignore`.

## Plugins do Obsidian que o fluxo usa

Dataview, Tasks, Templater, Flashcards (`flashcards-obsidian`, com Anki e AnkiConnect), Obsidian Git, Omnisearch, Style Settings, Colored Text, Folder Notes, PDF++ e Advanced URI. A lista completa está em `.obsidian/plugins/` do cofre (o `community-plugins.json` não traz todos).

## Instalação

Copie para a raiz de um cofre (as pastas se fundem): `.claude/` com as skills, `PY/`, `TEMPLATE/`, `Questoes/` e os snippets. Habilite os snippets em Aparência. Crie as pastas de dados que as skills usam: `MATERIAS/`, `Erradas/`, `Questoes/Diario/`, `Questoes/Provas/`.

Atenção:
- As skills citam notas e pastas do cofre do Pedro (por exemplo `LTM ISS SANTOS/` e as matérias do edital do ISS Santos). Em outro cofre, ajuste esses caminhos.
- `PY/tec-erradas.py` precisa de um `PY/.tec-cookie` próprio (sessão do TEC); ele não vem no pacote e está no `.gitignore`.
- Os painéis e o `plano-dia.py` só mostram algo depois que existirem notas em `Questoes/Diario/` com o formato do `_template-caderno.md`.
