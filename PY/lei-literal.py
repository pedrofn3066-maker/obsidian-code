#!/usr/bin/env python3
"""
Transcreve o texto literal de uma lei (PDF) para uma nota do cofre, um bloco
recolhido por artigo, no fim de um heading. Foi o que absorveu o CTM de Santos
(ctm_2026.pdf) e a LC 734 em "LTM ISS SANTOS/P2 - Legislação Tributária Municipal
de Santos.md".

    # simula e mostra o que entraria (padrão: não grava)
    python3 PY/lei-literal.py "<pdf>" --paginas 62-66 --arts 182-215 \\
        --nota "<nota>.md" --heading "### Processo Administrativo Fiscal" \\
        --fonte "CTM Santos 2026"

    # grava de verdade (faz backup em $TMPDIR antes)
    python3 PY/lei-literal.py ... --aplicar

O que faz:
  1. Extrai o PDF com pymupdf, linha a linha. Tabelas bem formadas viram tabela
     markdown (as mal formadas ficam como texto). Rodapé com número de página sai.
  2. Quebra em artigos ("Artigo 5º -", "Art. 5º", "Art. 41-A") e em parágrafos
     (§, incisos, alíneas, "Parágrafo único").
  3. Compara com a nota: artigo cujos parágrafos já aparecem em >= --cobertura
     (80%) do texto da nota é pulado. Por isso rodar duas vezes NÃO duplica.
  4. Põe os que faltam no fim do heading (antes do próximo heading de nível
     igual ou menor), como
        > [!quote]- Texto literal: Art. N (<fonte>, p. X)
     com grifos semânticos conservadores (g-prazo, g-cond, g-comp, g-num).
  5. Confere que a nota original continua sendo subsequência da nova (nada
     alterado nem perdido) e valida grifos e markdown.

Opções úteis:
  --arts LO-HI         só artigos com número-base nesse intervalo (letras -A, -B vêm junto)
  --pular 181,181-A    artigos a ignorar
  --aviso "40=texto"   acrescenta um callout [!warning]- depois do artigo (fórmula em
                       imagem, tabela truncada...). Pode repetir.
  --tam-min 35         PDF de cursinho com camada editorial: só spans com fonte >= 35
  --cor-excluir N      (repetível) descarta spans dessa cor (inteiro do pymupdf)
  --pilula-branca      mantém spans brancos que começam com "Art" (rótulo em pílula)
  --sem-grifos         não aplica grifos
  --out ARQ            escreve a nota nova em ARQ em vez de sobrescrever

Limites conhecidos (conferir à mão):
  * fórmula/imagem no PDF não é extraída: use --aviso;
  * anexo no fim do último artigo é cortado ("ANEXO ..." para o artigo);
  * PDF de duas colunas não é tratado aqui (ver Armadilhas no CLAUDE.md);
  * o PDF de cursinho tem texto editorial: ajuste --tam-min / --cor-excluir e
    olhe a prévia antes de --aplicar.
"""
import argparse
import collections
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

try:
    import pymupdf
except ImportError:  # versões antigas
    import fitz as pymupdf

# sufixo de letra: "41-A" (sem espaço) ou "41 - A -" (com espaço, mas só se outro traço vier depois);
# assim "Artigo 182 - O imposto..." não vira 182-O
ART = re.compile(r"^(?:Artigo|Art\.?)\s*(\d+)\s*[º°o]?\s*(?:-([A-Z])\b|\s[-–]\s?([A-Z])\s*(?=[-–]))?(?:\s+e\s+(\d+))?")
ART_INICIO = re.compile(r"^(?:Artigo|Art\.?)\s*\d+")
MARCA = re.compile(r"^([IVXLC]+[\.\-–]|[a-z]\)|\d+\s*[-–]|\d+\))$")
INICIO = re.compile(r"^(§\s*\d+|Parágrafo\s+único|[IVXLC]+\s*[\.\-–]\s|[a-z]\)\s|\d+\s*[-–]\s|Nota-\d|[IVXLC]+\.$|[a-z]\)$)", re.I)
CABECA = re.compile(r"^(SEÇÃO|CAPÍTULO|T\s?Í\s?T\s?U\s?L\s?O|L\s?I\s?V\s?R\s?O|ANEXO|LEI N|DECRETO N|TABELA)\b")

# ---------------------------------------------------------------- grifos
PRAZO = re.compile(r"\b\d+\s*\((?:[^()]{2,40})\)\s*(?:dias(?:\s+úteis|\s+corridos)?|meses|mês|anos|ano|horas|exercícios)\b|\b\d+\s+(?:dias(?:\s+úteis)?|meses|anos|horas)\b|\b(?:um|dois|três|quatro|cinco|seis|dez|quinze|trinta|sessenta|noventa)\s+(?:dias|meses|anos)\b")
NUM = re.compile(r"\b\d{1,3}(?:\.\d{3})*(?:,\d+)?\s?%(?:\s*\([^()]*por cento\))?|R\$\s?\d{1,3}(?:\.\d{3})*(?:,\d{2})?(?:\s*\([^()]*centavos?\))?|R\$\s?\d+(?:,\d{2})?")
COND = re.compile(r"\b(?:[ÉéSs]e?\s+vedad[oa]s?|vedad[oa]s?|ressalvad[oa]s?|salvo|exceto|desde que|somente|exclusivamente|não se aplica(?:rá)?|não será(?:ão)?)\b")
COMP = re.compile(r"\b(?:Secretaria (?:Municipal )?de (?:Economia e )?Finanças|Junta de [A-Z]\w+(?: [A-Z]\w+)*|Conselho (?:Municipal )?de [A-Z]\w+|Procuradoria Fiscal do Município|Departamento de [A-Z]\w+(?: [A-Z]\w+)*|Poder Executivo|Câmara Municipal|Fazenda Municipal|Prefeit(?:o|a)(?: Municipal)?|Prefeitura(?: Municipal)?|Executivo)\b")


def grifa(texto):
    achados = []
    for cls, rx in (("g-prazo", PRAZO), ("g-num", NUM), ("g-comp", COMP), ("g-cond", COND)):
        achados += [(m.start(), m.end(), cls) for m in rx.finditer(texto)]
    achados.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    ficam, ultimo = [], -1
    for s, e, c in achados:
        if s >= ultimo:
            ficam.append((s, e, c))
            ultimo = e
    out, pos = [], 0
    for s, e, c in ficam:
        out += [texto[pos:s], f'<span class="{c}">{texto[s:e]}</span>']
        pos = e
    out.append(texto[pos:])
    return "".join(out)


# ---------------------------------------------------------------- extração
def linhas_pagina(doc, pn, a):
    p = doc[pn - 1]
    tabs = []
    for t in p.find_tables().tables:
        rows = t.extract()
        cels = [c for r in rows for c in r]
        nn = sum(1 for c in cels if c not in (None, ""))
        ncol = max((len(r) for r in rows), default=0)
        if rows and ncol <= 6 and nn / max(len(cels), 1) >= 0.5:
            tabs.append(t)
    caixas = [t.bbox for t in tabs]
    saida, emitidas = [], set()
    for b in p.get_text("dict")["blocks"]:
        if b.get("type") != 0:
            continue
        for l in b["lines"]:
            x0, y0, x1, y1 = l["bbox"]
            spans = []
            for s in l["spans"]:
                if a.tam_min and s["size"] < a.tam_min:
                    pilula = a.pilula_branca and s["color"] == 16777215 and s["size"] >= a.tam_min - 6 and s["text"].strip().startswith("Art")
                    if not pilula:
                        continue
                if s["color"] in a.cor_excluir and not (a.pilula_branca and s["text"].strip().startswith("Art")):
                    continue
                if a.pilula_branca and s["color"] == 16777215 and not s["text"].strip().startswith("Art"):
                    continue
                spans.append(s["text"])
            t = "".join(spans).replace("\xa0", " ").strip()
            dentro = [i for i, bb in enumerate(caixas) if x0 >= bb[0] - 5 and y0 >= bb[1] - 2 and y1 <= bb[3] + 2]
            if dentro:
                i = dentro[0]
                if i not in emitidas:
                    emitidas.add(i)
                    saida.append(("TABELA", tabs[i].extract()))
                continue
            if t:
                saida.append(("L", t))
    return saida


def paragrafos(doc, paginas, a):
    paras, cur = [], None
    for pn in paginas:
        for k, t in linhas_pagina(doc, pn, a):
            if k == "TABELA":
                if cur:
                    paras.append(cur)
                    cur = None
                paras.append({"kind": "table", "rows": t, "page": pn})
                continue
            if t == str(pn):
                continue
            if CABECA.match(t) and len(t) < 80 and not ART_INICIO.match(t):
                if cur:
                    paras.append(cur)
                    cur = None
                paras.append({"kind": "head", "text": t, "page": pn})
                continue
            if MARCA.match(t):
                if cur:
                    paras.append(cur)
                cur = {"kind": "p", "text": t + " ", "page": pn}
                continue
            if ART_INICIO.match(t) or INICIO.match(t):
                if cur and not cur["text"].strip():
                    cur = None
                if cur:
                    paras.append(cur)
                cur = {"kind": "p", "text": t + " ", "page": pn}
                continue
            if cur is None:
                cur = {"kind": "p", "text": "", "page": pn}
            cur["text"] += t + " "
    if cur:
        paras.append(cur)
    for p in paras:
        if p["kind"] == "p":
            p["text"] = re.sub(r"\s+", " ", p["text"]).strip()
    return paras


def monta_artigos(paras, cab_regex):
    arts, ctx, cur, pend = [], {"cap": "", "sec": ""}, None, None
    cab = re.compile(cab_regex) if cab_regex else None
    pre = None
    for p in paras:
        if p["kind"] == "head":
            t = re.sub(r"\s+", " ", p["text"])
            if t.startswith("ANEXO"):
                cur, pend = None, None
                continue
            chave = "sec" if t.startswith("SEÇÃO") else "cap" if t.startswith("CAPÍTULO") else None
            if chave:
                ctx[chave] = t
                pend = chave
                if chave == "cap":
                    ctx["sec"] = ""
            else:
                pend = None
                if cur is not None and t.upper().startswith("TABELA"):
                    cur["paras"].append({"kind": "p", "page": p["page"], "text": p["text"]})
            continue
        if p["kind"] == "p" and pend and p["text"].upper() == p["text"] and len(p["text"]) < 160 and not ART_INICIO.match(p["text"]):
            ctx[pend] += " — " + p["text"]
            pend = None
            continue
        if p["kind"] == "p" and ART_INICIO.match(p["text"]):
            m = ART.match(p["text"])
            letra = m.group(2) or m.group(3)
            num = m.group(1) + ("-" + letra if letra else "") + (" e " + m.group(4) if m.group(4) else "")
            cur = {"num": num, "page": p["page"], "ctx": dict(ctx), "paras": [p]}
            if pre:
                cur["pre"] = pre
                pre = None
            arts.append(cur)
            pend = None
            continue
        if cur is not None and p["kind"] in ("p", "table"):
            if cab and p["kind"] == "p" and len(cur["paras"]) > 0 and cab.match(p["text"]):
                pre = p["text"]
                continue
            cur["paras"].append(p)
    return arts


# ---------------------------------------------------------------- nota
def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[*_>`\[\]|]", "", s)
    s = s.lower().replace("\xa0", " ").replace("“", '"').replace("”", '"').replace("’", "'").replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", s).strip()


def corpo(t):
    t = norm(t)
    t = re.sub(r"^(artigo|art\.?)\s*\d+[º°o]?\s*(?:-\s?[a-z]\s*)?[-.]?\s*", "", t)
    t = re.sub(r"^(§\s*\d+[º°o]?|paragrafo unico)\s*[-.]?\s*", "", t)
    return re.sub(r"^([ivxlc]+|[a-z]|\d+)\s*[\.\-\)]\s*", "", t)


def cobertura(art, nota_norm):
    el = [corpo(p["text"]) for p in art["paras"] if p["kind"] == "p" and len(corpo(p["text"])) >= 25]
    if not el:  # artigo curto ("Revogado."): confere o parágrafo inteiro
        return 1.0 if norm(art["paras"][0]["text"]) in nota_norm else 0.0
    return sum(1 for t in el if t[:40] in nota_norm) / len(el)


def acha_heading(linhas, prefixo):
    return [i for i, l in enumerate(linhas) if l.replace("\xa0", " ").startswith(prefixo)]


def fim_secao(linhas, i):
    nivel = len(re.match(r"#+", linhas[i]).group(0))
    j = i + 1
    while j < len(linhas):
        m = re.match(r"(#+) ", linhas[j])
        if m and len(m.group(1)) <= nivel:
            break
        j += 1
    return j


# ---------------------------------------------------------------- render
def ord_(n):
    m = re.match(r"^(\d)(.*)$", n)
    return m.group(1) + "º" + m.group(2) if m and not re.match(r"^\d\d", n) else n


def cel(c):
    return (c or "").replace("\n", " ").replace("|", "\\|").strip()


def tabela_md(rows):
    rows = [r for r in rows if any(x for x in r)]
    if not rows:
        return []
    w = max(len(r) for r in rows)
    pad = lambda r: list(r) + [None] * (w - len(r))
    L = ["| " + " | ".join(cel(x) for x in pad(rows[0])) + " |", "| " + " | ".join(["---"] * w) + " |"]
    L += ["| " + " | ".join(cel(x) for x in pad(r)) + " |" for r in rows[1:]]
    return L


def render(art, fonte, avisos, com_grifos):
    pg = art["page"]
    ult = max(p["page"] for p in art["paras"])
    pgs = f"p. {pg}" if ult == pg else f"p. {pg}–{ult}"
    L = [f"> [!quote]- Texto literal: Art. {ord_(art['num'])} ({fonte}, {pgs})"]
    primeiro = True
    for p in art["paras"]:
        if p["kind"] == "p":
            if not primeiro:
                L.append(">")
            primeiro = False
            L.append("> > " + (grifa(p["text"]) if com_grifos else p["text"]))
        else:
            tl = tabela_md(p["rows"])
            if tl:
                L.append(">")
                primeiro = False
                L += ["> > " + x for x in tl]
    if art["num"] in avisos:
        L += ["", "> [!warning]- Pendência de fonte", "> " + avisos[art["num"]]]
    return L


def bloco(todo, fonte, avisos, com_grifos):
    primeiro, ultimo = todo[0]["num"].split(" e ")[0], todo[-1]["num"].split(" e ")[-1]
    rng = f"art. {ord_(primeiro)}" if primeiro == ultimo else f"arts. {ord_(primeiro)} a {ord_(ultimo)}"
    out = ["", f"**Texto literal complementar — {rng}** ({fonte}): transcrição integral dos dispositivos que o resumo acima não traz por extenso.", ""]
    ultimo_ctx = None
    for a in todo:
        if a.get("pre"):
            out += ["", f"**{a['pre']}**", ""]
        lab = " · ".join(x for x in (a["ctx"].get("cap", ""), a["ctx"].get("sec", "")) if x)
        if lab and lab != ultimo_ctx:
            out += ["", f"*{lab}*", ""]
            ultimo_ctx = lab
        out += render(a, fonte, avisos, com_grifos) + [""]
    out = [x for k, x in enumerate(out) if not (x == "" and k > 0 and out[k - 1] == "")]
    while out and out[-1] == "":
        out.pop()
    return out


def base(n):
    return int(re.match(r"\d+", n).group(0))


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--paginas", required=True, help="LO-HI (1-indexado, inclusivo)")
    ap.add_argument("--arts", help="LO-HI do número-base do artigo")
    ap.add_argument("--pular", default="", help="lista separada por vírgula")
    ap.add_argument("--nota", required=True)
    ap.add_argument("--heading", required=True, help="prefixo do heading de destino, ex.: '### Taxas (Lei'")
    ap.add_argument("--fonte", required=True)
    ap.add_argument("--aviso", action="append", default=[], help="NUM=texto")
    ap.add_argument("--cabecalho-regex", default=r"^([IVX]+\s*[-–]\s*DA TAXA DE LICENÇA.*|DISPOSIÇÕES GERAIS)$")
    ap.add_argument("--cobertura", type=float, default=0.8)
    ap.add_argument("--tam-min", type=float, default=0)
    ap.add_argument("--cor-excluir", type=int, action="append", default=[])
    ap.add_argument("--pilula-branca", action="store_true")
    ap.add_argument("--sem-grifos", action="store_true")
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()

    lo, hi = (int(x) for x in a.paginas.split("-"))
    doc = pymupdf.open(a.pdf)
    arts = monta_artigos(paragrafos(doc, range(lo, hi + 1), a), a.cabecalho_regex)
    if a.arts:
        alo, ahi = (int(x) for x in a.arts.split("-"))
        arts = [x for x in arts if alo <= base(x["num"]) <= ahi]
    pular = {x.strip() for x in a.pular.split(",") if x.strip()}
    arts = [x for x in arts if x["num"] not in pular]
    avisos = dict(x.split("=", 1) for x in a.aviso)

    nota = Path(a.nota)
    bruto = nota.read_text(encoding="utf-8")
    linhas = bruto.split("\n")
    nn = norm(bruto)
    idx = acha_heading(linhas, a.heading)
    if len(idx) != 1:
        sys.exit(f"heading '{a.heading}' casou {len(idx)} vezes ({[i+1 for i in idx]}); use um prefixo único")
    todo = [x for x in arts if cobertura(x, nn) < a.cobertura]
    print(f"{len(arts)} artigos no PDF · {len(arts) - len(todo)} já na nota · {len(todo)} a inserir")
    if not todo:
        return
    print("a inserir:", " ".join(x["num"] for x in todo))
    fim = fim_secao(linhas, idx[0])
    while linhas[fim - 1].strip() == "":
        fim -= 1
    novas = list(linhas)
    novas[fim:fim] = bloco(todo, a.fonte, avisos, not a.sem_grifos)
    resultado = "\n".join(novas)

    it = iter(novas)
    assert all(l in it for l in linhas), "a nota original deixou de ser subsequência da nova"
    destino = Path(a.out) if a.out else nota
    if not (a.aplicar or a.out):
        print(f"(simulação) +{len(novas) - len(linhas)} linhas no heading da linha {idx[0] + 1}; use --aplicar para gravar")
        return
    if destino == nota:
        tmp = Path(os.environ.get("TMPDIR", "/tmp")) / (nota.stem + ".backup.md")
        shutil.copy(nota, tmp)
        print("backup:", tmp)
    destino.write_text(resultado, encoding="utf-8")
    here = Path(__file__).parent
    for script, extra in (("grifos.py", []), ("checar-markdown.py", ["--tudo"])):
        r = subprocess.run([sys.executable, str(here / script), str(destino)] + extra, capture_output=True, text=True)
        print(f"{script}: {'OK' if r.returncode == 0 else 'PROBLEMA'}\n{r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ''}")


if __name__ == "__main__":
    main()
