#!/usr/bin/env python3
"""
Confere se as pontes (wikilinks) de uma nota apontam para algo que existe: a nota ou o anexo de destino e, quando há
`#Heading`, o heading dentro dela, inclusive nos links internos (`[[#Heading]]`). Confere também o colchete sobrando em
callout recolhível (`[!tipo]-]`).

Existe porque o tutor liga cada explicação ao cofre, e ponte inventada ou heading escrito de cabeça (o vault tem NBSP
escondido) vira link quebrado. A comparação de heading segue a do Obsidian: ignora pontuação de link (`#`, `|`, `^`,
`:`, `%%`, `[[`, `]]`), espaço repetido e a forma do Unicode.

    python3 PY/checar-pontes.py "MATERIAS/P2 - Direito Tributário.md"          # só linhas novas vs HEAD
    python3 PY/checar-pontes.py "MATERIAS/P2 - Direito Tributário.md" --tudo   # arquivo inteiro
    python3 PY/checar-pontes.py MATERIAS --tudo                                # todas as notas da pasta

Sai com código 1 se achar problema. Ignora links com `<...>` (placeholder de template), links de bloco (`#^id`) e o
conteúdo de blocos de código.
"""
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
PULAR = {".git", ".obsidian", ".raw", ".vault-meta", "node_modules", "copilot", ".trash"}
RE_LINK = re.compile(r"\[\[([^\]\[|]+?)\\?(?:\|[^\]]*)?\]\]")
RE_HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*$")
RE_COLCHETE = re.compile(r"\[![^\]]*\]-\]")


def norm(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s).replace("\xa0", " ")).strip().lower()


def norm_heading(s):
    """Heading ou alvo de link sem o que o Obsidian descarta ao montar o link."""
    return norm(re.sub(r"([:#|^\\\r\n]|%%|\[\[|\]\])", " ", s))


def indice():
    notas, anexos = {}, set()
    for p in VAULT.rglob("*"):
        if PULAR & set(p.relative_to(VAULT).parts) or not p.is_file():
            continue
        if p.suffix == ".md":
            notas.setdefault(norm(p.stem), []).append(p)
        anexos.add(norm(p.name))
    return notas, anexos


def headings(p, cache={}):
    if p not in cache:
        hs, em_codigo = set(), False
        for linha in p.read_text(encoding="utf-8").split("\n"):
            if linha.lstrip().startswith("```"):
                em_codigo = not em_codigo
            m = None if em_codigo else RE_HEADING.match(linha)
            if m:
                hs.add(norm_heading(m.group(1)))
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


def problemas_da_nota(caminho, tudo, notas, anexos):
    so_novas = None if tudo else linhas_novas(caminho)
    problemas, em_codigo = [], False
    for n, linha in enumerate(caminho.read_text(encoding="utf-8").split("\n"), 1):
        if linha.lstrip().startswith("```"):
            em_codigo = not em_codigo
            continue
        if em_codigo or (so_novas is not None and n not in so_novas):
            continue
        if RE_COLCHETE.search(linha):
            problemas.append(f"{n}: colchete sobrando em callout recolhível: {RE_COLCHETE.search(linha).group(0)}")
        for alvo in RE_LINK.findall(re.sub(r"`[^`]*`", "", linha)):
            if "<" in alvo or "#^" in alvo:
                continue
            nome, _, heading = alvo.partition("#")
            nome = nome.strip().rsplit("/", 1)[-1]
            destinos = notas.get(norm(nome)) or notas.get(norm(re.sub(r"\.md$", "", nome))) if nome else [caminho]
            if not destinos:
                if norm(nome) not in anexos:
                    problemas.append(f"{n}: nota ou anexo não existe: [[{alvo}]]")
                continue
            # `Nota#Pai#Filho` aponta para o último
            if heading and norm_heading(heading) not in {h for p in destinos for h in headings(p)} and \
                    norm_heading(heading.rsplit("#", 1)[-1]) not in {h for p in destinos for h in headings(p)}:
                problemas.append(f"{n}: heading não existe em '{nome or caminho.stem}': #{heading}")
    return problemas


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    caminho = Path(args[0]).resolve()
    alvos = sorted(caminho.glob("*.md")) if caminho.is_dir() else [caminho]
    notas, anexos = indice()
    total = 0
    for a in alvos:
        ps = problemas_da_nota(a, "--tudo" in sys.argv, notas, anexos)
        total += len(ps)
        if ps and len(alvos) > 1:
            print(f"== {a.name}")
        for p in ps:
            print(p)
    print(f"{total} problema(s)" if total else "pontes ok")
    sys.exit(1 if total else 0)


main()
