#!/usr/bin/env python3
"""
Põe cor nos callouts de texto literal (lei, decreto, IN) de uma nota.

    python3 PY/grifar-literal.py extrair "MATERIAS/<nota>.md" <pasta> [--lotes 5]
    python3 PY/grifar-literal.py aplicar "MATERIAS/<nota>.md" <pasta> [--gravar]

extrair  separa os callouts ainda sem grifo em lote-N.txt (linhas numeradas),
         para um agente ler e apontar os trechos em grifos-N.tsv.
aplicar  lê os grifos-*.tsv, confere cada trecho com a nota e insere só as tags.
         Sem --gravar é prévia. O texto da lei nunca é reescrito.

Linha do TSV:  <nº da linha> TAB <categoria> TAB <trecho exato> [TAB <ocorrência>]
Categorias: prazo, cond, comp, num (<span class="g-…">, ver grifos.css)
            e nucleo (<mark>, o ponto da regra; pode conter os outros).
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

TAGS = {c: (f'<span class="g-{c}">', "</span>") for c in ("prazo", "cond", "comp", "num")}
TAGS["nucleo"] = ("<mark>", "</mark>")
CALLOUT = re.compile(r"^\s*>\s*\[!(\w+)\][-+]?\s*(.*)")
HEADING = re.compile(r"^#+ ")
NOTA_REDACAO = re.compile(
    r"\s*\((?:Reda[çc][ãa]o dada|Inclu[íi]d|Revogad|Vide|Renumerad|Vig[êe]ncia|Produ[çc][ãa]o de efeito)[^()]*\)", re.I)
TAG_HTML = re.compile(r"<[^>]+>")


def callouts(linhas):
    """-> [(titulo, heading, contexto, [índices das linhas do corpo])]"""
    saida, heading, contexto, i = [], "", [], 0
    while i < len(linhas):
        if HEADING.match(linhas[i]):
            heading, contexto = linhas[i], []
        m = CALLOUT.match(linhas[i])
        if m:
            j = i + 1
            while j < len(linhas) and linhas[j].lstrip().startswith(">") and not CALLOUT.match(linhas[j]):
                j += 1
            if "literal" in m[2].lower():
                saida.append((m[2], heading, contexto, list(range(i + 1, j))))
            i = j
            continue
        if "⚠️" in linhas[i] or "<mark" in linhas[i]:
            contexto.append(TAG_HTML.sub("", linhas[i]).strip())
        i += 1
    return saida


def extrair(nota, pasta, n):
    linhas = nota.read_text(encoding="utf-8").split("\n")
    blocos, mapa = [], {}
    for titulo, heading, contexto, corpo in callouts(linhas):
        if any('class="g-' in linhas[k] for k in corpo):
            continue  # já grifado
        texto = [f"\n=== {titulo}", f"[heading] {heading.lstrip('# ')}",
                 f"[o que a nota destaca] {' / '.join(contexto)[:1200]}"]
        for k in corpo:
            t = re.sub(r"^[\s>]+", "", linhas[k])
            if t:
                mapa[k + 1] = linhas[k]
                texto.append(f"{k + 1}| {NOTA_REDACAO.sub('', TAG_HTML.sub('', t))}")
        blocos.append("\n".join(texto))
    pasta.mkdir(parents=True, exist_ok=True)
    alvo, lote, tam = sum(map(len, blocos)) / n, [[]], 0
    for b in blocos:
        if tam >= alvo and len(lote) < n:
            lote.append([])
            tam = 0
        lote[-1].append(b)
        tam += len(b)
    for k, bs in enumerate(lote, 1):
        (pasta / f"lote-{k}.txt").write_text("\n".join(bs), encoding="utf-8")
        print(f"lote-{k}.txt: {len(bs)} callouts, {sum(map(len, bs))} caracteres")
    (pasta / "mapa.json").write_text(json.dumps(mapa, ensure_ascii=False), encoding="utf-8")


def posicao(linha, trecho, ocorrencia):
    base, trecho = linha.replace("\xa0", " "), trecho.replace("\xa0", " ").strip()
    achados = [m.start() for m in re.finditer(r"(?<!\w)" + re.escape(trecho) + r"(?!\w)", base)] if trecho else []
    if len(achados) < ocorrencia:
        return None
    a = achados[ocorrencia - 1]
    return a, a + len(trecho)


def conflito(linha, a, b, cat, postos):
    if "<" in linha[a:b] or ">" in linha[a:b] or linha[a:b].count("**") % 2:
        return "atravessa marcação"
    for p in (r"<[^>]+>", r"\[\[.*?\]\]", r"\]\([^)]*\)"):
        if any(a < m.end() and b > m.start() for m in re.finditer(p, linha)):
            return "dentro de tag ou link"
    abertos = linha[:a].count("<mark") - linha[:a].count("</mark")
    if cat == "nucleo" and abertos:
        return "já marcado"
    for x, y, c in postos:
        if a >= y or b <= x:
            continue
        dentro = (cat != "nucleo" and c == "nucleo" and x <= a and b <= y) or \
                 (cat == "nucleo" and c != "nucleo" and a <= x and y <= b)
        if not dentro:
            return "sobrepõe outro grifo"
    return None


def aplicar(nota, pasta, gravar):
    original = nota.read_text(encoding="utf-8")
    linhas = original.split("\n")
    mapa = {int(k): v for k, v in json.loads((pasta / "mapa.json").read_text(encoding="utf-8")).items()}
    onde = {}
    for k, l in enumerate(linhas):
        onde.setdefault(l, []).append(k)
    grifos, recusas, conta = {}, [], Counter()
    for arq in sorted(pasta.glob("grifos-*.tsv")):
        for bruto in arq.read_text(encoding="utf-8").split("\n"):
            if not bruto.strip():
                continue
            c = bruto.split("\t")
            if len(c) < 3 or not c[0].strip().isdigit() or c[1].strip() not in TAGS:
                recusas.append((arq.name, "formato", bruto[:90]))
                continue
            n, cat, trecho = int(c[0]), c[1].strip(), c[2]
            oc = int(c[3]) if len(c) > 3 and c[3].strip().isdigit() else 1
            texto = mapa.get(n)
            if texto is None:
                recusas.append((n, "linha fora do lote", trecho[:60]))
                continue
            # a nota pode ter andado enquanto os agentes liam
            if n <= len(linhas) and linhas[n - 1] == texto:
                k = n - 1
            elif len(onde.get(texto, [])) == 1:
                k = onde[texto][0]
            else:
                recusas.append((n, "linha mudou na nota", trecho[:60]))
                continue
            pos = posicao(texto, trecho, oc)
            motivo = conflito(texto, *pos, cat, grifos.get(k, [])) if pos else "trecho não encontrado"
            if motivo:
                recusas.append((n, motivo, trecho[:60]))
                continue
            grifos.setdefault(k, []).append((*pos, cat))
            conta[cat] += 1
    for k, gs in grifos.items():
        # (posição, 0 fecha / 1 abre, desempate): nucleo abre antes e fecha depois
        ins = []
        for a, b, c in gs:
            fora = c == "nucleo"
            ins.append((a, 1, 0 if fora else 1, TAGS[c][0]))
            ins.append((b, 0, 1 if fora else 0, TAGS[c][1]))
        l = linhas[k]
        for p, _, _, tag in sorted(ins, reverse=True):
            l = l[:p] + tag + l[p:]
        linhas[k] = l
    novo = "\n".join(linhas)
    if TAG_HTML.sub("", novo) != TAG_HTML.sub("", original):
        sys.exit("ERRO: o texto sem as tags mudou. Nada foi gravado.")
    print("grifos:", "  ".join(f"{c} {conta[c]}" for c in TAGS), f"| linhas {len(grifos)}")
    print(f"recusados: {len(recusas)}", dict(Counter(r[1] for r in recusas)))
    for r in recusas[:40]:
        print("  !", *r, sep=" | ")
    vazios, cheios = [], []
    for titulo, _, _, corpo in callouts(linhas):
        tot = sum(len(TAG_HTML.sub("", linhas[k])) for k in corpo) or 1
        cor = sum(b - a for k in corpo for a, b, _ in grifos.get(k, []))
        if not any("<mark" in linhas[k] or 'class="g-' in linhas[k] for k in corpo):
            vazios.append(titulo)
        elif cor / tot > 0.30:
            cheios.append(f"{titulo} ({cor / tot:.0%})")
    print(f"callouts sem cor: {len(vazios)}", *vazios, sep="\n  - ")
    print(f"callouts com mais de 30% de cor: {len(cheios)}", *cheios, sep="\n  - ")
    if gravar:
        nota.write_text(novo, encoding="utf-8")
        print("gravado:", nota)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 3 or a[0] not in ("extrair", "aplicar"):
        sys.exit(__doc__.strip())
    if a[0] == "extrair":
        extrair(Path(a[1]), Path(a[2]), int(a[a.index("--lotes") + 1]) if "--lotes" in a else 5)
    else:
        aplicar(Path(a[1]), Path(a[2]), "--gravar" in a)
