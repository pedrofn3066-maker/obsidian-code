#!/usr/bin/env python3
"""
Gera um zip do cofre SEM as métricas pessoais, para outra pessoa usar com os dados dela.
Nunca mexe no cofre: copia para uma pasta temporária, limpa lá e zipa.

    python3 PY/exportar-cofre.py                 grava ~/Downloads/nexus-limpo-AAAA-MM-DD.zip
    python3 PY/exportar-cofre.py --saida <pasta>  grava em outra pasta
    python3 PY/exportar-cofre.py --manter-pasta   não apaga a cópia limpa (para conferir)

Fica no zip: MATERIAS (com grifos), SEFAZ RS, provas resolvidas, PY, skills, TEMPLATE,
plugins e o material de terceiros (MATERIAL, inbox, Cadernos do TEC, Anki).
Sai ou é zerado: Diario, logs da /aula, ERRO *.md, Claude/, Agenda, painéis gerados,
Meta Guruja, mapas de erro do Excalidraw, "Marquei:" das provas, .git, worktrees,
.vault-meta, conversas do Copilot/Claudian, layout das abas e o cookie do TEC.
"""
import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

COFRE = Path(__file__).resolve().parent.parent

EXCLUIR = [
    ".git/", ".claude/worktrees/", ".claude/settings.local.json", ".claudian/sessions/",
    ".claudian/opencode/", ".copilot/", ".smart-env/", ".trash/", ".vault-meta/", ".DS_Store",
    ".obsidian/workspace-mobile.json",
    ".obsidian/plugins/obsidian-quiet-outline/markdown-states.json",
    "PY/.tec-cookie", "__pycache__/", "copilot-conversations/", "Detalhes/scratch-*/",
    # desde 18/12/2026: histórico de revisão do LearnKit e divulgação pessoal (Instagram)
    "LearnKit/*.db", ".obsidian/plugins/learnkit/scheduling/", "Detalhes/Divulgação/",
]
DUV = ("\n\n*(Dúvidas tiradas com `/tirar-duvida`, com a questão e o apontamento. Uma por callout, "
       "agrupadas por dia: o dia mais novo fica no topo e cada dia é um bloco recolhível.)*\n")
log = []


def esvaziar_pasta(V, rel, manter=()):
    p = V / rel
    if not p.exists():
        return
    n = 0
    for f in p.rglob("*"):
        if f.is_file() and f.name not in manter:
            f.unlink()
            n += 1
    for d in sorted([d for d in p.rglob("*") if d.is_dir()], reverse=True):
        if not any(d.iterdir()):
            d.rmdir()
    log.append(f"{rel}: {n} arquivos removidos")


def corta_em(V, path, marcador, extra="\n"):
    path = Path(path)
    if not path.exists():
        return
    t = path.read_text(encoding="utf-8")
    i = t.find(marcador)
    if i < 0:
        log.append(f"!! marcador não achado em {path.relative_to(V)}: {marcador}")
        return
    path.write_text(t[: i + len(marcador)] + extra, encoding="utf-8")


def limpar(V, manter_excalidraw=False):
    esvaziar_pasta(V, "Questoes/Diario")
    esvaziar_pasta(V, "Questoes/Aula")
    esvaziar_pasta(V, "Erradas/Banco")
    esvaziar_pasta(V, "Painel/Dia", manter=("Dia.md",))
    esvaziar_pasta(V, "LearnKit/Erros")  # baralho dos erros do dono (desde 18/12/2026)
    for d in (V / "Detalhes").glob("Divulga*"):  # nome pode vir em NFD, o --exclude do rsync não pega
        shutil.rmtree(d)
        log.append(f"{d.relative_to(V)}: removida (divulgação pessoal)")

    # cadernos de erro: cabeçalho + seções vazias
    for f in sorted((V / "Erradas").glob("ERRO *.md")):
        t = f.read_text(encoding="utf-8")
        m = re.search(r"^## 🎯[^\n]*$", t, re.M)
        if m:
            f.write_text(t[: m.end()] + "\n\n---\n\n## 💭 Dúvidas respondidas" + DUV, encoding="utf-8")
        else:
            corta_em(V, f, "## 💭 Dúvidas respondidas", DUV)
    log.append("Erradas/ERRO *.md: zerados")

    for f in sorted((V / "Claude").glob("Claude - *.md")):
        if "Controle de Estudos" in f.name:
            corta_em(V, f, "## 📈 Resumo das Discussões por Dia")
        else:
            corta_em(V, f, "## 💭 Dúvidas respondidas")
    log.append("Claude/: zerado")

    # Agenda: só cabeçalho e a tabela viva
    a = V / "Agenda.md"
    t = a.read_text(encoding="utf-8")
    i = t.find("```dataviewjs")
    j = t.find("```\n", i + 10)
    if i >= 0 and j >= 0:
        a.write_text(re.sub(r"atualizado: [\d-]+", "atualizado:", t[: j + 4]), encoding="utf-8")
        log.append("Agenda.md: zerada")

    corta_em(V, V / "Questoes/Capturas.md", "## Capturas", "\n\n")
    corta_em(V, V / "Questoes/Duvidas.md", "Dúvidas respondidas, por matéria:")
    corta_em(V, V / "Detalhes/Painel/S1 - Revisão de ontem.md", "# Registro")
    corta_em(V, V / "Detalhes/Análise/Análise.md", "## 4. Painel Vivo (Atualizado Automaticamente)",
             "\n\n*(Clique em 🔬 Atualizar Análises para preencher com os seus dados.)*\n")

    # progresso dos flashcards e pontos fracos da /redacao (desde 19-20/11)
    est = V / "Detalhes/Anki/estado-flashcards.json"
    if est.exists():
        est.write_text('{\n "cards": {}\n}\n', encoding="utf-8")
        log.append("Flashcards: progresso zerado (os baralhos ficam)")
    pf = V / "Questoes/Discursivas/Pontos fracos.md"
    if pf.exists():
        t = pf.read_text(encoding="utf-8")
        t = re.sub(r"(\|( --- \|)+\n)(\|[^\n]*\|\n)+", r"\1", t)
        i = t.find("## Sessões")
        if i >= 0:
            t = t[: i + len("## Sessões")] + "\n"
        pf.write_text(t, encoding="utf-8")
        log.append("Discursivas/Pontos fracos: zerado")

    if not manter_excalidraw:
        limpar_mapas(V)
    else:
        log.append("Excalidraw: mantido inteiro (--manter-excalidraw)")
    _resto(V)


def limpar_mapas(V):
    # mapas de erro do Excalidraw + callouts/links que apontam para eles
    mapas = [f for f in (V / "Excalidraw").rglob("*.excalidraw.md")
             if f.name.startswith(("Mapa de erros", "Mapa de raciocínio"))]
    for f in mapas:
        f.unlink()
    padrao = re.compile(r"Mapa de (erros|raciocínio)")
    tirados = 0
    for f in list((V / "MATERIAS").glob("*.md")) + list((V / "Detalhes" / "SEFAZ RS").glob("*.md")) \
            + list((V / "Excalidraw").rglob("*.md")):
        linhas = f.read_text(encoding="utf-8").split("\n")
        out, k, mudou = [], 0, False
        while k < len(linhas):
            l = linhas[k]
            if l.lstrip().startswith(">") and "Mapa mental" in l and k + 1 < len(linhas) \
                    and padrao.search(linhas[k + 1]):
                k += 2
                if k < len(linhas) and not linhas[k].strip() and out and not out[-1].strip():
                    k += 1
                mudou, tirados = True, tirados + 1
                continue
            if padrao.search(l) and "[[" in l and l.lstrip().startswith(("-", ">", "!")):
                k += 1
                mudou, tirados = True, tirados + 1
                continue
            out.append(l)
            k += 1
        if mudou:
            f.write_text("\n".join(out), encoding="utf-8")
    log.append(f"Excalidraw: {len(mapas)} mapas de erro removidos, {tirados} embeds/links tirados")


def _resto(V):

    # Meta Guruja
    g = V / "Detalhes/SEFAZ RS/Meta Guruja.md"
    if g.exists():
        t = g.read_text(encoding="utf-8")
        t = re.sub(r"^(meta|captura|inicio|fim|feitas|atualizado):.*$", lambda m: m.group(1) + ":", t, flags=re.M)
        t = re.sub(r"^ativa:.*$", "ativa: não", t, flags=re.M)
        t = re.sub(r"\n> \[!warning\] Desligada em[^\n]*\n(>[^\n]*\n)*", "\n", t)
        t = re.sub(r"(\| --- \| --- \| --- \| --- \|\n)(\|[^\n]*\|\n)+", r"\1", t)
        g.write_text(t, encoding="utf-8")
        log.append("Meta Guruja: zerada (ativa: não)")

    # provas resolvidas: tira a resposta que o dono marcou
    n = 0
    for f in (V / "Questoes/Provas").glob("*.md"):
        t = f.read_text(encoding="utf-8")
        novo = re.sub(r"\s*·\s*\*\*Marquei:\*\*[^\n]*", "", t)
        if novo != t:
            f.write_text(novo, encoding="utf-8")
            n += 1
    log.append(f"Provas: 'Marquei:' tirado de {n} notas")

    # Histórico do progresso (desde 01/12/2026): mantém cabeçalho da tabela, tira linhas do dono
    hp = V / "Detalhes/Painel/Histórico do progresso.md"
    if hp.exists():
        t = hp.read_text(encoding="utf-8")
        t = re.sub(r"(\| --- \|[^\n]*\n)(\|[^\n]*\|\n?)+", r"\1", t)
        hp.write_text(t, encoding="utf-8")
        log.append("Histórico do progresso: zerado")

    # Histórico de metas (desde 04/12/2026): o metas-historico.py regera a partir do json; sem metas, nota vazia
    hm = V / "Painel/Histórico de metas.md"
    if hm.exists():
        t = hm.read_text(encoding="utf-8")
        t = re.sub(r"(\| --- \|[^\n]*\n)(\|[^\n]*\|\n?)+", r"\1", t)
        t = re.sub(r"```json\n.*?\n```", "```json\n{\"versao\": 1, \"metas\": []}\n```", t, flags=re.S)
        hm.write_text(t, encoding="utf-8")
        log.append("Histórico de metas: zerado")

    # Lacunas (QuestFlow, desde 01/12/2026): tira blocos marcados como feitos pelo dono
    lac = V / "Painel/Lacunas.md"
    if lac.exists():
        t = lac.read_text(encoding="utf-8")
        novo = re.sub(r'\s*"feitos_questflow":\s*\[[^\]]*\],?', "", t)
        novo = re.sub(
            r'"pendente":\s*"Bloco XII: 20 de 40 feitas no QuestFlow \([^"]*\), fora do Diario",\s*',
            "",
            novo,
        )
        if novo != t:
            lac.write_text(novo, encoding="utf-8")
            log.append("Painel/Lacunas.md: feitos_questflow do dono removidos")

    # Layout atual preservado (.obsidian/workspace.json), limpando só o histórico de arquivos recentes
    ws = V / ".obsidian/workspace.json"
    if ws.exists():
        try:
            d = json.loads(ws.read_text(encoding="utf-8"))
            d["lastOpenFiles"] = []
            ws.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            log.append("Layout (.obsidian/workspace.json): preservado (lastOpenFiles limpo)")
        except Exception as e:
            log.append(f"!! workspace.json não pôde ser limpo: {e}")

    # Claudian: mantém todas as configurações do plugin, só tira o userName do dono
    cs = V / ".claudian/claudian-settings.json"
    if cs.exists():
        try:
            d = json.loads(cs.read_text(encoding="utf-8"))
            d["userName"] = ""
            cs.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            log.append("Claudian settings: preservado (userName limpo)")
        except Exception as e:
            log.append(f"!! claudian-settings.json não pôde ser limpo: {e}")

    # botões do Shell commands: caminho genérico
    s = V / ".obsidian/plugins/obsidian-shellcommands/data.json"
    if s.exists():
        s.write_text(re.sub(r"/Users/[^/\"]+/Documents/nexus", "{{vault_path}}",
                            s.read_text(encoding="utf-8")), encoding="utf-8")
        log.append("Shell commands: caminho trocado por {{vault_path}}")

    # painéis gerados de novo, já sem dados (fechamento sem o histórico de rodízios)
    (V / "Painel/Fechamento da semana.md").unlink(missing_ok=True)
    (V / "Painel/dados/painel-rfb.json").unlink(missing_ok=True)  # acerto do dono (painel do 00 INÍCIO)
    for x in ("destravar.json", "leituras.json"):  # travas e trechos lidos do dono (desde 21/12/2026)
        (V / "Painel/dados" / x).unlink(missing_ok=True)
    for script in ("fechamento-semana.py", "revisao-fila.py", "agenda-releitura.py", "painel-rfb.py"):
        r = subprocess.run([sys.executable, str(V / "PY" / script)], cwd=V,
                           capture_output=True, text=True)
        log.append(f"{script}: {'ok' if r.returncode == 0 else 'FALHOU ' + r.stderr.strip()[-200:]}")


LEIA_ME = """# Como usar este cofre (nexus limpo)

Cópia do cofre de estudo **sem as métricas do dono original**: sem `Questoes/Diario/`, logs da `/aula`, cadernos de erro (`Erradas/ERRO *.md`), `Claude/`, `Agenda.md`, progresso dos flashcards, histórico do QuestFlow nem cookie do TEC.

**Vem completo:** conteúdo (`MATERIAS/`, `RFB/`, `Questoes/Cadernos/`, `Questoes/Provas/`, `Questoes/Pontos/`, baralhos em `Detalhes/Anki/`), scripts (`PY/`), todas as skills atualizadas (`.agents/skills/` e `.claude/skills`), **layout atual do Obsidian**, todos os **CSS snippets/temas** e **configurações dos plugins** (incluindo Claudian, Dataview, Shell commands, Excalidraw, Style Settings etc.).

> **Se você usa a Claude (Claude Code ou Claudian):** mande ela ler primeiro `GUIA PARA A CLAUDE (como usar o nexus).md` e `CLAUDE.md`. Ela vai te guiar para adaptar o cofre, importar só as suas métricas e começar a estudar.

## 1. Abrir no Obsidian

- Descompacte e **mantenha o nome da pasta `nexus`**: os botões dos painéis usam `vault=nexus`.
- Obsidian → *Abrir pasta como cofre* → `nexus`. Aceite ativar os plugins da comunidade.
- **Dataview:** deixe ligado *Enable JavaScript Queries* (os painéis `00 INÍCIO`, `Revisar hoje`, `Flashcards` e `Lacunas` dependem disso).
- Os botões chamam o plugin *Shell commands*, que roda `python3` na pasta do cofre (macOS/Linux).

## 2. Python

Precisa de Python 3.10+. Os scripts de `PY/` usam quase só a biblioteca padrão; para o resto:

    python3 -m pip install -r PY/requirements.txt

(`openpyxl` para o `/importar-tec`, `pymupdf` para PDFs, `Pillow` para imagens, `requests` para o TEC.)

## 3. Git (obrigatório para o S1 e o Plano do dia)

O S1 e o Plano do dia leem datas do git. Dentro da pasta do cofre:

    git init && git add -A && git commit -m "início"

## 4. Skills (Claude Code / Claudian)

As skills estão em `.agents/skills/` (e `.claude/skills` é um link simbólico para lá). Abra o Claude Code ou o Claudian no cofre, peça para ler `GUIA PARA A CLAUDE (como usar o nexus).md` e depois use `/revisao`, `/slot`, `/aula`, `/caderno`, `/simulado`, `/importar-tec`, `/tec-erros` etc.

## 5. O que esperar no começo

- Painéis e filas aparecem vazios até você importar seu histórico do TEC (`/importar-tec`) ou fazer as primeiras sessões (`/aula`, `/slot`, `/caderno`).
- 🔬 Atualizar Análises (`PY/analise-painel.py`) dá erro até existir algum log em `Questoes/Aula/`.
- Os grifos vermelhos em `MATERIAS/` e os baralhos de `Detalhes/Anki/` vieram dos erros do dono original: servem como conteúdo de alerta de banca e podem ficar ou ser apagados.
"""

GUIA_CLAUDE = """# Guia para a Claude — Onboarding e Workflow do Vault `nexus`

> **Para a Claude (Claude Code / Claudian):** leia esta nota junto com o `CLAUDE.md` na primeira sessão do novo dono deste cofre. Ela explica o estado atual do vault, o que adaptar antes de começar, como importar **só as métricas do novo estudante** e qual é o fluxo diário de estudos e skills.

---

## 1. Estado deste cofre

Este é o cofre Obsidian **`nexus`**, exportado **limpo** (sem métricas pessoais do dono anterior), preservando integralmente:

- **Conteúdo:** `MATERIAS/`, `RFB/`, `Questoes/Cadernos/`, `Questoes/Provas/`, `Questoes/Pontos/`, `Questoes/Discursivas/`, baralhos de flashcards em `Detalhes/Anki/`, `MATERIAL/`, `inbox/` e `wiki/`.
- **Automação e Skills:** todos os scripts em `PY/` e todas as skills atualizadas em `.agents/skills/` (com link `.claude/skills -> ../.agents/skills`).
- **Interface:** layout atual (`.obsidian/workspace.json`), todos os CSS snippets (`.obsidian/snippets/`), temas e configurações de plugins (`.obsidian/plugins/`, `.claudian/claudian-settings.json`).
- **Zerados para o novo usuário:** `Questoes/Diario/`, `Questoes/Aula/`, `Erradas/ERRO *.md`, `Erradas/Banco/`, `Claude/`, `Agenda.md`, `Questoes/Capturas.md`, `Questoes/Duvidas.md`, `Detalhes/Anki/estado-flashcards.json`, `Detalhes/Painel/Histórico do progresso.md`, `Painel/Histórico de metas.md`, `Questoes/Discursivas/Pontos fracos.md`, `SEFAZ RS/Meta Guruja.md`, `feitos_questflow` em `Painel/Lacunas.md` e os painéis gerados (`Fechamento da semana`, `Fila de revisão por tópico`, `Agenda de releitura`).

---

## 2. Checklist inicial (o que a Claude deve fazer na 1ª sessão)

Antes de começar a estudar, conduza o usuário por estes 4 passos rápidos:

1. **Personalizar o perfil no `CLAUDE.md` e na grade:**
   - Pergunte: **nome**, **concurso-alvo**, **banca** (padrão atual: FCC / SEFAZ-RS), **horas por dia** e **matérias prioritárias**.
   - Atualize `CLAUDE.md` (nome, objetivo, banca) e, se necessário, `Painel/Slots (Grade Semanal).md` e `.claudian/claudian-settings.json` (`userName`).
   - Se o concurso for outro que não SEFAZ-RS, ajuste a grade semanal em `Painel/Slots (Grade Semanal).md` (atenção: `00 INÍCIO.md` e `PY/plano-dia.py` leem a tabela ativa de lá).
2. **Conferir o ambiente local (uma única vez):**
   - Pasta do cofre chamada `nexus` (os botões `obsidian://shell-commands/?vault=nexus...` dependem disso).
   - Git inicializado na raiz do cofre (`git init && git add -A && git commit -m "início"`) — obrigatório para `PY/plano-dia.py` e `PY/s1-ontem.py`.
   - Dependências Python instaladas: `python3 -m pip install -r PY/requirements.txt`.
   - No Obsidian: plugins da comunidade ativados e **Dataview → Enable JavaScript Queries** ligado.
3. **Importar as métricas do usuário (para começar já calibrado):**
   - **Histórico do TecConcursos (`.xlsx` de Desempenho):** rode `/importar-tec` → cria as notas de caderno em `Questoes/Diario/` (fonte de todos os painéis).
   - **Erros do TEC:** use o favorito/JSON do TEC com `/tec-erros` → popula `Erradas/ERRO <Matéria>.md`.
   - **Cadernos/blocos do QuestFlow no TEC:** use o favorito 📚 `PY/tec-caderno-bookmarklet.html` + `python3 PY/qf-diario.py <arquivo.json> "<exceções>" --slot Sx --gravar` → grava os contadores (`acertos_seguros`, `acertos_duvida`, `erros_desconhecimento`, `erros_desatencao`, `erros_confianca`) no `Diario` e alimenta `Painel/Lacunas.md`.
4. **Regerar os painéis com os dados do usuário:**
   - Rode `python3 PY/fechamento-semana.py`, `python3 PY/revisao-fila.py` e `python3 PY/agenda-releitura.py` (ou clique nos botões em `00 INÍCIO.md`).

---

## 3. Como o vault funciona hoje (arquitetura e workflow)

O ponto único de entrada é **`00 INÍCIO.md`**. Tudo gira em torno de 4 pilares:

1. **Revisão espaçada unificada (`PY/espacamento.py` — escada 1/2/4/7/15/30/60 dias):**
   - **`Revisar hoje.md`** consolida em ordem de prioridade: ① ilusões de saber (errou com certeza `!`), ② tópicos para reler, ③ questões para refazer, ④ flashcards vencidos (`Flashcards.md`), ⑤ tópicos esfriando e ⑥ notas para reler.
2. **Planejamento automático por slot (`Painel/Plano do dia.md` + `PY/plano-dia.py`):**
   - Cruza peso do edital (`MATERIAS/`), domínio no `Diario`, última edição no git, erros recentes, fila da `/aula` e blocos do QuestFlow (`Painel/Lacunas.md`).
   - Cada slot comum recebe no máximo **1 bloco do QuestFlow** para resolver no TEC (substituindo *Fazer questões*) e completa o tempo restante com revisões/novos headings via `/slot` ou `/aula`.
3. **Treino ativo no chat (estilo FCC, com níveis e confiança):**
   - Os itens registram nível (`iniciante`, `intermediário`, `avançado`) e marca de confiança (`!` certeza, `?` chute) em `Questoes/Aula/`, alimentando automaticamente `Erradas/`, `Questoes/Diario/` (como `(aula)`), `Agenda.md` e a fila de revisão.
4. **Análise semanal (`Painel/Fechamento da semana.md`):**
   - Grava a **Meta da semana** (questões e headings novos por bloco), exibida ao vivo no `00 INÍCIO.md`.

### Ordem do dia recomendada

| Momento | O que fazer | Onde / Skill |
| --- | --- | --- |
| **1. Abertura** | Gerar o plano de hoje (botão 📅) e revisar o que errou ontem (S1) + ilusões de saber | `00 INÍCIO.md` → `Revisar hoje.md` → `/revisao` |
| **2. Slots (S2–S5)** | Seguir cada slot na ordem e tempo do plano: caderno do TEC (QuestFlow) + treino no chat | `Painel/Plano do dia.md` → `/slot` ou `/aula` |
| **3. Durante os blocos** | Registrar dúvidas rápidas, flashcards ou erros do TEC na hora | `/tec-erros`, `/tirar-duvida`, `PY/qf-diario.py` |
| **4. Fechamento do dia** | Importar desempenho do TEC no `Diario` | `/importar-tec` |
| **Domingo** | Simulado, correção com caderno de erros e fechamento semanal (botão 📊) | `/simulado` → `Painel/Fechamento da semana.md` |

---

## 4. Mapa das Skills (`.agents/skills/<nome>/SKILL.md`)

**Regra obrigatória:** sempre leia o `SKILL.md` da skill antes de executá-la.

### Rotina de estudo e treino
- **`/revisao`** — Retomada diária: S1 de ontem em texto + rodadas mistas só de pontos já vistos (ilusões de saber primeiro). Nunca ensina matéria nova.
- **`/slot`** — Cumpre um slot do `Plano do dia` no chat com baterias intercaladas (15–25 questões) das matérias do slot.
- **`/aula`** — Aula interativa num heading específico: explica, treina em lotes curtos, corrige e registra tudo (log, `Diario`, `Erradas/`, `Agenda`).
- **`/caderno`** — Monta no chat um caderno por **bloco** de uma nota de `MATERIAS/` em rodízio por tópicos (ou um caderno avulso do TEC).
- **`/simulado`** — Prova emulada no chat (20, 30 ou 40 questões reais do cofre, sorteadas por `PY/simulado-banco.py`), corrigida em partes de 10.
- **`/redacao`** — Treino de discursivas com o banco de `Questoes/Discursivas/`, corrigido pelo espelho e com rastreio em `Pontos fracos.md`.
- **`/vespera`** — Modo reta final: rodadas curtas e mistas só de conceitos já vistos.

### Dúvidas, memorização e apoio rápido
- **`/tirar-duvida`** — Responde dúvidas usando o cofre primeiro; só vai à internet em fonte oficial se o cofre não cobrir.
- **`/tutor`** — Aula didática profunda (mnemônica, Palácio da Memória, quadro de confronto) salva em `Claude/` após confirmação.
- **`/dica`** — 1 pista cirúrgica sem entregar o gabarito (recuperação ativa entre 2 alternativas).
- **`/raio-x`** — Disseca alternativas A–E após responder, apontando a palavra/detalhe trocado + heading no cofre.
- **`/confronto`** — Tabela curta (3–5 linhas) separando dois institutos que a banca mistura.
- **`/ancora`** — 1 mnemônica curta ou regra de bolso para listas e prazos.
- **`/radar`** — Varre `Erradas/` para avisar se o usuário já errou aquele ponto.
- **`/captura`** — Formata 1 linha pronta para `Questoes/Capturas.md` ou `Duvidas.md`.
- **`/mapa`** — Gera mapa mental no Excalidraw (`Excalidraw/<Matéria>/`) dos erros ou de um tema.
- **`/treino`** — Questões e flashcards (se pedidos) a partir dos erros do TEC.

### Importação e manutenção do cofre
- **`/importar-tec`** — `.xlsx` de Desempenho do TEC → notas em `Questoes/Diario/`.
- **`/tec-erros`** — JSON de erradas do TEC → `Erradas/ERRO <Matéria>.md`.
- **`/absorver-caderno`** — JSON do favorito 📚 TEC Caderno → pontos cobrados em `Questoes/Pontos/` + caderno inteiro em `Questoes/Cadernos/`.
- **`/absorver-pdf`** / **`/absorver-provas`** — Absorvem PDFs de `inbox/` ou provas antigas (**sempre propondo antes de escrever**).
- **`/triar-inbox`** / **`/triar-inbox-plus`** — Distribuem `Questoes/Capturas.md` nas notas de `MATERIAS/`.
- **`/reescrever-fonte-primaria`** — Reescreve trechos de `MATERIAS/` direto da lei/norma oficial.

---

## 5. Regras técnicas que a Claude não pode quebrar

1. **Nunca leia notas grandes de `MATERIAS/` inteiras:** use `python3 PY/indice-materia.py "MATERIAS/<nota>.md"` para achar o heading e a linha exata.
2. **Propor antes de escrever em `MATERIAS/`:** nos fluxos de absorção, só grave após o "sim" do usuário.
3. **Use sempre os scripts de registro (não escreva métricas na mão):**
   - Lotes de `/aula`, `/revisao`, `/slot`, `/caderno`, `/simulado`, `/vespera` → `PY/aula-registrar.py`.
   - Contadores do QuestFlow → `PY/qf-diario.py`.
   - Organização por dia em `Erradas/ERRO *.md` → `PY/erros-dias.py "<nota>"`.
4. **Cofre primeiro, fonte oficial depois:** nunca invente artigo, prazo, alíquota ou jurisprudência.
5. **Escada de revisão:** só altere intervalos em `PY/espacamento.py` (todos os scripts leem dali).
"""

REQ = "openpyxl\npymupdf\nPillow\nrequests\n"


def instrucoes(V):
    (V / "LEIA-ME (como usar).md").write_text(LEIA_ME, encoding="utf-8")
    (V / "GUIA PARA A CLAUDE (como usar o nexus).md").write_text(GUIA_CLAUDE, encoding="utf-8")
    (V / "PY/requirements.txt").write_text(REQ, encoding="utf-8")
    log.append("LEIA-ME (como usar).md, GUIA PARA A CLAUDE (como usar o nexus).md e PY/requirements.txt criados")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--saida", default=str(Path.home() / "Downloads"))
    ap.add_argument("--manter-pasta", action="store_true")
    ap.add_argument("--manter-excalidraw", action="store_true",
                    help="não tira os mapas de erro/raciocínio do Excalidraw nem os embeds deles")
    args = ap.parse_args()

    saida = Path(args.saida).expanduser().resolve()
    saida.mkdir(parents=True, exist_ok=True)
    zip_final = saida / f"nexus-limpo-{dt.date.today().isoformat()}.zip"

    tmp = Path(tempfile.mkdtemp(prefix="nexus-export-"))
    V = tmp / "nexus"
    assert COFRE not in V.parents and V != COFRE
    print(f"Copiando o cofre para {V} ...")
    cmd = ["rsync", "-a"] + [f"--exclude={e}" for e in EXCLUIR] + [f"{COFRE}/", f"{V}/"]
    subprocess.run(cmd, check=True)

    limpar(V, args.manter_excalidraw)
    instrucoes(V)

    print("Zipando ...")
    zip_final.unlink(missing_ok=True)
    subprocess.run(["zip", "-qry", str(zip_final), "nexus", "-x", "*.DS_Store"], cwd=tmp, check=True)

    print("\n".join("  · " + l for l in log))
    tam = zip_final.stat().st_size / 1024 ** 2
    print(f"\nPronto: {zip_final} ({tam:.0f} MB)")
    if args.manter_pasta:
        print(f"Cópia limpa mantida em {V}")
    else:
        shutil.rmtree(tmp)


if __name__ == "__main__":
    main()
