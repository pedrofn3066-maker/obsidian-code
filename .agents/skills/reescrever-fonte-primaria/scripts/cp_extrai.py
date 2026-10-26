#!/usr/bin/env python3
"""Extrai artigos do Código Penal salvo na inbox e imprime o callout de texto literal.

Por que existe: o texto literal das notas tem de vir do arquivo oficial, sem retranscrição.
O script tira as anotações de redação do Planalto ("(Redação dada pela Lei...)", "(Vide ...)"),
normaliza "§ 1o" para "§ 1º" e devolve só dispositivo, incisos, alíneas e penas.

Uso (a partir da raiz do cofre):
    python3 .agents/skills/reescrever-fonte-primaria/scripts/cp_extrai.py 316 317
    python3 .../cp_extrai.py 311-A --titulo "Art. 311-A do CP"
    python3 .../cp_extrai.py 326 --nota "texto vigente sem anotação de revogação"
    python3 .../cp_extrai.py --ocorrencias "reclusão ou detenção"
    python3 .../cp_extrai.py 25 --arquivo "inbox/outra lei.txt"

Importável:  from cp_extrai import art, lit, carrega
    linha, linhas = art(C, 316)     # (nº da linha 1-based, [dispositivos limpos])
    print("\\n".join(lit("Art. 316 do CP (...)", linhas)))
"""
import argparse
import re
import sys
from pathlib import Path

ARQ_PADRAO = "inbox/CP - Decreto-Lei 2.848-1940 (Planalto, compilado).txt"

ANOT = re.compile(r"\s*\((?:Redação dada|Incluíd[oa]|Vide|Revogad)[^)]*\)\.?")
INICIO = re.compile(r"^\s*(Art\.|§|Parágrafo|Pena|[IVXL]+ [-–]|[a-z]\))")


def carrega(caminho=ARQ_PADRAO):
    return Path(caminho).read_text(encoding="utf-8").split("\n")


def limpa(x):
    t = re.sub(r"\s{2,}", " ", ANOT.sub("", x).strip())
    t = re.sub(r"§ (\d)o\b", r"§ \1º", t)           # "§ 1o" -> "§ 1º"
    t = re.sub(r"\.\s+Vigência$", ".", t)            # sobra de anotação "Vigência"
    return re.sub(r"\)+$", "", t) if t.count(")") > t.count("(") else t


def art(C, num, so_caput=False):
    """Devolve (linha_1based, [linhas]) do artigo `num` (int ou str como '313-A')."""
    pat = re.compile(rf"^\s*Art\. {re.escape(str(num))} ?[-.º]")
    ini = next(i for i, x in enumerate(C) if i > 100 and pat.match(x))
    out = []
    for j in range(ini, min(ini + 60, len(C))):
        x = C[j]
        if not x.strip():
            continue
        if j > ini and re.match(r"^\s*Art\. ", x):   # próximo artigo (ou repetição do mesmo)
            break
        if not INICIO.match(x):                       # epígrafes e títulos de capítulo
            continue
        out.append(limpa(x))
        if so_caput:
            break
    return ini + 1, out


def lit(titulo, linhas):
    """Callout recolhido com o texto literal. Uma linha em branco com '>' entre dispositivos."""
    ls = [f"> [!quote]- Texto literal: {titulo}"]
    for k, t in enumerate(linhas):
        if k:
            ls.append(">")
        ls.append("> " + t)
    ls.append("")
    return ls


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("artigos", nargs="*", help="números dos artigos (ex.: 316 317 313-A)")
    ap.add_argument("--arquivo", default=ARQ_PADRAO)
    ap.add_argument("--titulo", help="título do callout (padrão: gerado)")
    ap.add_argument("--nota", help="complemento do título (ex.: 'texto vigente sem anotação de revogação')")
    ap.add_argument("--caput", action="store_true", help="só o caput de cada artigo")
    ap.add_argument("--ocorrencias", help="lista as linhas do arquivo que contêm a expressão")
    a = ap.parse_args()
    C = carrega(a.arquivo)
    if a.ocorrencias:
        achados = [i + 1 for i, x in enumerate(C) if a.ocorrencias in x]
        print(f"'{a.ocorrencias}': {len(achados)} ocorrência(s), linhas {achados}")
        for i in achados:
            print(f"  L{i}: {C[i - 1].strip()[:140]}")
        return
    if not a.artigos:
        ap.error("informe artigos ou --ocorrencias")
    linhas, locs = [], []
    for n in a.artigos:
        ln, ls = art(C, n, so_caput=a.caput)
        linhas += ls
        locs.append(f"L{ln}")
    rotulo = ("Art. " if len(a.artigos) == 1 else "Arts. ") + " e ".join(a.artigos) + " do CP"
    titulo = a.titulo or f"{rotulo} (Planalto, compilado, inbox {', '.join(locs)})"
    if a.nota:
        titulo += f", {a.nota}"
    print("\n".join(lit(titulo, linhas)))


if __name__ == "__main__":
    sys.exit(main())
