#!/usr/bin/env python3
"""
Banco de pontos cobrados: transforma cada linha das tabelas de
Questoes/Pontos/*.md (gravadas pela /absorver-caderno) numa nota com
propriedades em Questoes/Pontos/Banco/, que o Questoes/Pontos/Banco.base
junta numa tabela filtrável (heading, banca, vezes, fora do cofre).

    python3 PY/pontos-banco.py            # regera o banco
    python3 PY/pontos-banco.py --dry      # só mostra o que faria
    python3 PY/pontos-banco.py --src <pasta-de-pontos> --out <pasta>   # teste

As notas do Banco são derivadas: não edite à mão (regerar sobrescreve).
A fonte é a nota de pontos. O gabarito do TEC de cada questão (quando o
caderno o trouxe) vem de Questoes/Cadernos/ e vai em `gab_tec`.
Nunca apaga nada: nota do Banco cuja linha sumiu da fonte só é listada.
"""
import argparse
import re
import unicodedata
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent



def vezes(cel):
    """Primeiro número da célula Vezes ("6x (Q19, Q20, …)" → 6, "1 (+2 distrator)" → 1).
    Antes juntava todos os dígitos e "6x (Q19, Q20)" virava 61920."""
    m = re.search(r"\d+", cel or "")
    return int(m.group()) if m else 0

def frontmatter(texto):
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    fm = {}
    if m:
        for linha in m.group(1).splitlines():
            if ":" in linha:
                k, v = linha.split(":", 1)
                fm[k.strip()] = v.strip().strip('"')
    return fm


def tabela(texto):
    """Primeira tabela Markdown cujo cabeçalho tem 'Ponto'."""
    linhas = texto.splitlines()
    for i, l in enumerate(linhas):
        if l.startswith("|") and "Ponto" in l and i + 1 < len(linhas) and set(linhas[i + 1].replace("|", "").strip()) <= set("-: "):
            cab = [c.strip() for c in l.strip().strip("|").split("|")]
            rows = []
            for r in linhas[i + 2:]:
                if not r.startswith("|"):
                    break
                cel = [c.strip() for c in r.strip().strip("|").split("|")]
                if len(cel) == len(cab):
                    rows.append(dict(zip(cab, cel)))
            return cab, rows
    return [], []


def col(row, *nomes):
    for k, v in row.items():
        for n in nomes:
            if k.lower().startswith(n.lower()):
                return v
    return ""


def gabaritos_tec():
    gab = {}
    for f in (RAIZ / "Questoes/Cadernos").rglob("*.md"):
        atual = None
        for l in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^### Q\d+ · #(\d+)", l)
            if m:
                atual = m.group(1)
                continue
            m = re.match(r"^Gabarito: \*\*([A-E]|Certo|Errado|C|E)\*\*", l)
            if m and atual:
                gab[atual] = m.group(1)
                atual = None
    return gab


def limpa(t):
    return re.sub(r"\*\*|==", "", t).strip()


def yq(t):
    return '"' + str(t).replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(RAIZ / "Questoes/Pontos"))
    ap.add_argument("--out", default=str(RAIZ / "Questoes/Pontos/Banco"))
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    src, out = Path(a.src), Path(a.out)
    gab = gabaritos_tec()
    ativas = {unicodedata.normalize("NFC", x.stem) for x in (RAIZ / "MATERIAS").glob("*.md")}
    escritos, total_src = set(), 0
    for f in sorted(src.glob("*.md")):
        texto = f.read_text(encoding="utf-8")
        fm = frontmatter(texto)
        if fm.get("tipo") != "pontos-tec":
            continue
        total_src += 1
        _, rows = tabela(texto)
        idc = fm.get("idCaderno", "")
        m = re.search(r"\b(FGV|FCC|CEBRASPE|VUNESP)\b", fm.get("caderno", ""))
        banca = fm.get("banca") or (m.group(1) if m else "?")
        for n, r in enumerate(rows, 1):
            head = col(r, "Heading")
            m = re.search(r"\[\[([^#\]|]+)#?([^\]|]*)", head)
            nota, secao = (m.group(1).strip(), m.group(2).strip()) if m else ("", "")
            if nota and ativas and unicodedata.normalize("NFC", nota.split("/")[-1]) not in ativas:
                continue  # nota fora do cofre (desde 18/12/2026: CASP, Dir. Financeiro, Civil, Empresarial, Mat. Fin., LTE RS)
            ids = re.findall(r"#(\d{5,})", col(r, "Ref"))
            lastro = col(r, "Lastro")
            ponto = limpa(col(r, "Ponto"))
            titulo = re.match(r"([^:]{3,80}):", ponto)
            nome = f"{fm.get('data', '')} {idc} P{n:02d}"
            corpo = [
                "---",
                "tipo: ponto-banco",
                f"data: {fm.get('data', '')}",
                f"banca: {banca}",
                f"materia: {fm.get('materia', '')}",
                f"caderno: {yq('[[' + f.stem + ']]')}",
                f"nota_caderno: {yq(fm.get('nota_caderno', ''))}",
                f"heading: {yq(head)}",
                f"nota: {yq(nota)}",
                f"secao: {yq(secao)}",
                f"tema: {yq(titulo.group(1) if titulo else ponto[:60])}",
                f"ponto: {yq(ponto)}",
                f"detalhe: {yq(limpa(col(r, 'Detalhe')))}",
                f"vezes: {vezes(col(r, 'Vezes'))}",
                f"pedro: {yq(col(r, 'Pedro'))}",
                f"gab: {yq(col(r, 'Gab'))}",
                "gab_tec: [" + ", ".join(yq(f'#{i} {gab[i]}') for i in ids if i in gab) + "]",
                "ids: [" + ", ".join(yq(i) for i in ids) + "]",
                f"lastro: {yq(lastro)}",
                f"no_cofre: {'false' if 'não está no cofre' in (lastro + head) else 'true'}",
                "---",
                f"# {titulo.group(1) if titulo else nome}",
                "",
                f"{ponto}",
                "",
                f"**Detalhe que a banca troca:** {limpa(col(r, 'Detalhe'))}",
                "",
                f"Na matéria: {head} · fonte: [[{f.stem}]]",
                "",
            ]
            escritos.add(nome + ".md")
            if not a.dry:
                out.mkdir(parents=True, exist_ok=True)
                (out / f"{nome}.md").write_text("\n".join(corpo), encoding="utf-8")
    sobras = sorted(p.name for p in out.glob("*.md") if p.name not in escritos) if out.exists() else []
    acao = "faria" if a.dry else "gravou"
    print(f"{acao} {len(escritos)} pontos de {total_src} notas de pontos em {out}")
    if sobras:
        print(f"{len(sobras)} nota(s) no Banco sem linha na fonte (não apaguei):")
        for s in sobras:
            print("  ", s)


if __name__ == "__main__":
    sys.exit(main())
