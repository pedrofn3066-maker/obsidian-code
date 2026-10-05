#!/usr/bin/env python3
"""
Confere se as pontes (wikilinks) de uma nota apontam para algo que existe:
a nota de destino e, quando há `#Heading`, o heading exato dentro dela.
Confere também o colchete sobrando em callout recolhível (`[!tipo]-]`).

Existe porque o tutor liga cada explicação ao cofre, e ponte inventada ou
heading escrito de cabeça (o vault tem NBSP escondido) vira link quebrado.

    python3 PY/checar-pontes.py "Claude/Claude - P1 - Direito Financeiro.md"          # só linhas novas vs HEAD
    python3 PY/checar-pontes.py "Claude/Claude - P1 - Direito Financeiro.md" --tudo   # arquivo inteiro

Sai com código 1 se achar problema. Ignora links com `<...>` (placeholder de template),
links só de bloco (`#^id`) e o conteúdo de blocos de código.
"""
import re
import subprocess
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
PULAR = {".git", ".obsidian", ".raw", ".vault-meta", "node_modules", "copilot"}
RE_LINK = re.compile(r"\[\[([^\]\|]+?)(?:\|[^\]]*)?\]\]")
RE_HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*$")
RE_COLCHETE = re.compile(r"\[![^\]]*\]-\]")


def norm(s):
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip().lower()


def indice_notas():
    notas = {}
    for p in VAULT.rglob("*.md"):
        if PULAR & set(p.relative_to(VAULT).parts):
            continue
        notas.setdefault(norm(p.stem), []).append(p)
    return notas


def headings(p, cache={}):
    if p not in cache:
        hs, em_codigo = set(), False
        for linha in p.read_text(encoding="utf-8").split("\n"):
            if linha.lstrip().startswith("```"):
                em_codigo = not em_codigo
            m = None if em_codigo else RE_HEADING.match(linha)
            if m:
                hs.add(norm(m.group(1)))
        cache[p] = hs
    return cache[p]


def linhas_novas(caminho):
    r = subprocess.run(["git", "diff", "-U0", "HEAD", "--", str(caminho)], capture_output=True, text=True, cwd=VAULT)
    if not r.stdout:  # sem diff: arquivo novo/sem commit ou igual ao HEAD
        return None
    novas = set()
    for m in re.finditer(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", r.stdout, re.M):
        ini, n = int(m.group(1)), int(m.group(2) or 1)
        novas.update(range(ini, ini + n))
    return novas


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    caminho = Path(args[0]).resolve()
    so_novas = None if "--tudo" in sys.argv else linhas_novas(caminho)
    notas = indice_notas()
    problemas, em_codigo = [], False
    for n, linha in enumerate(caminho.read_text(encoding="utf-8").split("\n"), 1):
        if linha.lstrip().startswith("```"):
            em_codigo = not em_codigo
            continue
        if em_codigo or (so_novas is not None and n not in so_novas):
            continue
        if RE_COLCHETE.search(linha):
            problemas.append(f"{n}: colchete sobrando em callout recolhível: {RE_COLCHETE.search(linha).group(0)}")
        for alvo in RE_LINK.findall(linha):
            if "<" in alvo or alvo.startswith("#^") or "#^" in alvo:
                continue
            nome, _, heading = alvo.partition("#")
            nome = nome.rsplit("/", 1)[-1]
            if nome and norm(nome) not in notas:
                problemas.append(f"{n}: nota não existe: [[{alvo}]]")
            elif nome and heading and norm(heading) not in {h for p in notas[norm(nome)] for h in headings(p)}:
                problemas.append(f"{n}: heading não existe em '{nome}': #{heading}")
    for p in problemas:
        print(p)
    print(f"{len(problemas)} problema(s)" if problemas else "pontes ok")
    sys.exit(1 if problemas else 0)


main()
