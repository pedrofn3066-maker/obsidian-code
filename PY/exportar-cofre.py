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
    ".obsidian/workspace.json", ".obsidian/workspace-mobile.json",
    ".obsidian/plugins/obsidian-quiet-outline/markdown-states.json",
    "PY/.tec-cookie", "__pycache__/", "copilot-conversations/", "Detalhes/scratch-*/",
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
    esvaziar_pasta(V, "Painel/Dia", manter=("Dia.md",))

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
    for f in list((V / "MATERIAS").glob("*.md")) + list((V / "SEFAZ RS").glob("*.md")) \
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
    g = V / "SEFAZ RS/Meta Guruja.md"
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

    # botões do Shell commands: caminho genérico
    s = V / ".obsidian/plugins/obsidian-shellcommands/data.json"
    if s.exists():
        s.write_text(re.sub(r"/Users/[^/\"]+/Documents/nexus", "{{vault_path}}",
                            s.read_text(encoding="utf-8")), encoding="utf-8")
        log.append("Shell commands: caminho trocado por {{vault_path}}")

    # painéis gerados de novo, já sem dados (fechamento sem o histórico de rodízios)
    (V / "Painel/Fechamento da semana.md").unlink(missing_ok=True)
    for script in ("fechamento-semana.py", "revisao-fila.py", "agenda-releitura.py"):
        r = subprocess.run([sys.executable, str(V / "PY" / script)], cwd=V,
                           capture_output=True, text=True)
        log.append(f"{script}: {'ok' if r.returncode == 0 else 'FALHOU ' + r.stderr.strip()[-200:]}")


LEIA_ME = """# Como usar este cofre (nexus limpo)

Cópia do cofre de estudo sem as métricas do dono: sem Diario, logs da /aula, cadernos de erro,
Claude/, Agenda, progresso dos flashcards nem cookie do TEC. Conteúdo, scripts, skills, plugins e
mapas do Excalidraw vêm junto.

## 1. Abrir no Obsidian

- Descompacte e **mantenha o nome da pasta `nexus`**: os botões dos painéis usam `vault=nexus`.
- Obsidian → *Abrir pasta como cofre* → `nexus`. Aceite ativar os plugins da comunidade.
- Dataview: deixe ligado *Enable JavaScript Queries* (os painéis e o `Flashcards.md` dependem disso).
- Os botões chamam o plugin *Shell commands*, que roda `python3` na pasta do cofre (macOS/Linux).

## 2. Python

Precisa de Python 3.10+. Os scripts de `PY/` usam quase só a biblioteca padrão; para o resto:

    python3 -m pip install -r PY/requirements.txt

(openpyxl para o `/importar-tec`, pymupdf para PDFs, Pillow para imagens, requests para o TEC.)

## 3. Git (para o S1 e o Plano do dia)

O S1 e o Plano do dia leem datas do git. Dentro da pasta do cofre:

    git init && git add -A && git commit -m "início"

## 4. Skills (Claude Code)

As skills estão em `.agents/skills/` (e `.claude/skills` aponta para lá). Abra o Claude Code na
pasta do cofre e digite `/aula`, `/slot`, `/revisao`, `/caderno` etc. Leia o `CLAUDE.md` antes:
ele e as skills falam do dono original e do concurso SEFAZ-RS (banca FCC). Adapte nome,
concurso e datas para você.

## 5. O que esperar no começo

- Painéis e filas aparecem vazios até haver registros seus (cadernos do TEC ou /aula).
- 🔬 Atualizar Análises dá erro até existir algum log da /aula.
- Os grifos vermelhos em `MATERIAS/` e os baralhos de `Detalhes/Anki/` vieram dos erros do dono:
  são conteúdo, pode apagar se quiser começar do zero.
"""

REQ = "openpyxl\npymupdf\nPillow\nrequests\n"


def instrucoes(V):
    (V / "LEIA-ME (como usar).md").write_text(LEIA_ME, encoding="utf-8")
    (V / "PY/requirements.txt").write_text(REQ, encoding="utf-8")
    log.append("LEIA-ME (como usar).md e PY/requirements.txt criados")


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
