#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
varredura.py — diagnóstico de assinaturas de escrita gerada por IA em PT-BR.

Uso:
    python3 varredura.py <arquivo.txt|.md|.docx> [--contexto N]

Diagnostica; não reescreve. Só stdlib.
"""

import argparse
import os
import re
import statistics
import sys
import unicodedata
import zipfile

# --------------------------------------------------------------------------
# Léxico (espelha references/lexico-ptbr.md). Comparação sem acento, minúscula.
# --------------------------------------------------------------------------

LEXICO = {
    "Marcadores de importância": [
        "e fundamental", "e crucial", "e essencial", "e imprescindivel",
        "e importante notar", "e importante destacar", "e importante ressaltar",
        "e relevante notar", "cabe destacar", "cabe ressaltar", "cabe salientar",
        "vale ressaltar", "vale destacar", "vale mencionar", "vale a pena notar",
        "merece destaque", "convem observar", "nao se pode ignorar",
        "nao menos importante", "digno de nota",
    ],
    "Conectivos formulaicos": [
        "alem disso", "ademais", "outrossim", "nesse sentido", "neste sentido",
        "nesse contexto", "dessa forma", "desse modo", "assim sendo",
        "por conseguinte", "em suma", "em sintese", "em resumo", "por fim",
        "a luz do exposto", "diante do exposto", "ante o exposto", "isto posto",
        "dito isso", "com efeito",
    ],
    "Léxico inflacionado": [
        "robusto", "robusta", "abrangente", "multifacetad", "holistic",
        "nuances", "interseccao", "paradigma", "aprofundar", "significativ",
        "substancial", "notavel", "transformador", "disruptiv", "crucial",
        "espinha dorsal", "alicerce", "panorama", "cenario atual", "era digital",
        "desafios e oportunidades", "em constante evolucao",
    ],
    "Abertura panorâmica": [
        "em um mundo cada vez mais", "na era da", "nas ultimas decadas",
        "com o avanco acelerado", "desde os primordios",
        "nao e exagero afirmar", "poucos", "em um contexto marcado por",
    ],
    "Fecho vazio": [
        "em ultima analise", "fica evidente, portanto", "conclui-se, assim",
        "o caminho a percorrer", "somente o tempo dira", "sem duvida",
        "nao se esgota",
    ],
    "Paralelismo negativo": [
        "nao e apenas", "nao se trata apenas de", "mais do que", "nao basta",
        "e sim como", "longe de ser", "nao apenas", "mas tambem",
    ],
    "Metacomentário": [
        "nesta secao", "como veremos adiante", "conforme discutido anteriormente",
        "vale lembrar o que foi dito", "para esta dissertacao",
        "o presente trabalho busca", "a pergunta que abriu",
        "antes de prosseguir", "cumpre esclarecer", "resta, portanto",
        "neste capitulo, sera",
    ],
    "Dramatização": [
        "peso simbolico", "nao e trivial", "nenhuma delas trivial",
        "desconfortavel", "urgente e inadiavel", "encruzilhada",
        "ponto de inflexao", "momento decisivo", "o preco da inacao",
        "o risco e real", "nao vai durar",
    ],
    "Neutralidade sem tese": [
        "por um lado", "por outro lado", "ambos apresentam meritos",
        "esta no equilibrio", "vantagens e desvantagens",
        "trata-se de um tema complexo",
    ],
}

ORDINAIS = [
    "o primeiro", "a primeira", "o segundo", "a segunda", "o terceiro",
    "a terceira", "o quarto", "a quarta", "o quinto", "a quinta",
    "em primeiro lugar", "em segundo lugar", "em terceiro lugar",
]

ABREV = {
    "art", "arts", "n", "no", "nº", "sr", "sra", "dr", "dra", "prof", "profa",
    "etc", "p", "pp", "cf", "sec", "séc", "fig", "tab", "ed", "org", "vol",
    "ex", "cap", "inc", "par", "ss", "al", "eua", "i.e", "e.g",
}


def desacentuar(txt: str) -> str:
    nfkd = unicodedata.normalize("NFKD", txt)
    return "".join(c for c in nfkd if not unicodedata.combining(c))


def norm(txt: str) -> str:
    return desacentuar(txt).lower()


# --------------------------------------------------------------------------
# Leitura
# --------------------------------------------------------------------------

def ler_docx(caminho: str) -> str:
    with zipfile.ZipFile(caminho) as z:
        xml = z.read("word/document.xml").decode("utf-8", errors="replace")
    xml = re.sub(r"</w:p>", "\n\n", xml)
    xml = re.sub(r"<w:tab[^>]*/>", "\t", xml)
    xml = re.sub(r"<w:br[^>]*/>", "\n", xml)
    partes = re.findall(r"<w:t[^>]*>(.*?)</w:t>|(\n\n)", xml, flags=re.S)
    saida = []
    for t, quebra in partes:
        saida.append(quebra if quebra else t)
    txt = "".join(saida)
    for a, b in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"),
                 ("&quot;", '"'), ("&apos;", "'")):
        txt = txt.replace(a, b)
    return txt


def ler(caminho: str) -> str:
    ext = os.path.splitext(caminho)[1].lower()
    if ext == ".docx":
        return ler_docx(caminho)
    if ext in (".txt", ".md", ".markdown", ".text", ""):
        with open(caminho, encoding="utf-8", errors="replace") as f:
            return f.read()
    raise SystemExit(
        f"Extensão não suportada: {ext}. Converta para .txt/.md antes "
        f"(para PDF, use a skill pdf-reading)."
    )


# --------------------------------------------------------------------------
# Segmentação
# --------------------------------------------------------------------------

def paragrafos(txt: str):
    brutos = re.split(r"\n\s*\n+", txt)
    return [re.sub(r"\s+", " ", p).strip() for p in brutos
            if len(re.sub(r"\s+", " ", p).strip()) > 40]


def frases(par: str):
    pecas = re.split(r"(?<=[.!?])\s+(?=[A-ZÁÀÂÃÉÊÍÓÔÕÚÇ\"“(])", par)
    saida, buffer = [], ""
    for p in pecas:
        cand = (buffer + " " + p).strip() if buffer else p
        ultima = re.findall(r"([\wÀ-ÿ.]+)\.$", cand.strip())
        if ultima and norm(ultima[0].rstrip(".")) in ABREV:
            buffer = cand
            continue
        buffer = ""
        if cand.strip():
            saida.append(cand.strip())
    if buffer:
        saida.append(buffer.strip())
    return saida


def n_palavras(s: str) -> int:
    return len(re.findall(r"[\wÀ-ÿ'-]+", s))


# --------------------------------------------------------------------------
# Análises
# --------------------------------------------------------------------------

def ocorrencias_lexicais(pars, contexto=70):
    achados = {}
    for classe, termos in LEXICO.items():
        lista = []
        for i, par in enumerate(pars, 1):
            alvo = norm(par)
            for termo in termos:
                for m in re.finditer(r"\b" + re.escape(termo), alvo):
                    ini = max(0, m.start() - contexto // 2)
                    fim = min(len(par), m.end() + contexto)
                    lista.append((i, termo, "…" + par[ini:fim].strip() + "…"))
        if lista:
            achados[classe] = lista
    return achados


def enumeracao_mecanica(pars):
    aberturas = []
    for i, p in enumerate(pars, 1):
        a = norm(p)[:30]
        hit = next((o for o in ORDINAIS if a.startswith(o)), None)
        aberturas.append((i, hit))
    sequencias, atual = [], []
    for i, hit in aberturas:
        if hit:
            atual.append((i, hit))
        else:
            if len(atual) >= 3:
                sequencias.append(atual)
            atual = []
    if len(atual) >= 3:
        sequencias.append(atual)
    return sequencias


def ritmo(todas_frases):
    comp = [n_palavras(f) for f in todas_frases if n_palavras(f) >= 3]
    if not comp:
        return None
    faixa = [1 if 17 <= c <= 24 else 0 for c in comp]
    maior_corrida, corrida = 0, 0
    for f in faixa:
        corrida = corrida + 1 if f else 0
        maior_corrida = max(maior_corrida, corrida)
    iniciais = {}
    for f in todas_frases:
        w = re.findall(r"[\wÀ-ÿ]+", f)
        if w:
            k = norm(w[0])
            iniciais[k] = iniciais.get(k, 0) + 1
    top = sorted(iniciais.items(), key=lambda x: -x[1])[:6]
    monotonas = {"a", "o", "os", "as", "esse", "essa", "este", "esta",
                 "isso", "em", "com", "no", "na", "para", "por"}
    pct_mono = 100 * sum(v for k, v in iniciais.items() if k in monotonas) / len(todas_frases)
    return {
        "n_frases": len(comp),
        "media": statistics.mean(comp),
        "dp": statistics.pstdev(comp) if len(comp) > 1 else 0.0,
        "pct_faixa": 100 * sum(faixa) / len(faixa),
        "maior_corrida": maior_corrida,
        "top_iniciais": top,
        "pct_monotonas": pct_mono,
    }


def uniformidade_paragrafos(pars):
    comp = [n_palavras(p) for p in pars]
    if len(comp) < 3:
        return None
    media = statistics.mean(comp)
    dp = statistics.pstdev(comp)
    return {"n": len(comp), "media": media, "dp": dp,
            "cv": (dp / media) if media else 0.0}


def tipografia(txt: str, pars):
    trav = len(re.findall(r"—", txt))
    trav_esp = len(re.findall(r"\s—\s", txt))
    negrito = len(re.findall(r"\*\*[^*]+\*\*", txt))
    bullets = len(re.findall(r"(?m)^\s*[-•*]\s+", txt))
    oxford = len(re.findall(r",\s+e\s+[a-zà-ÿ]", txt))
    return {"travessoes": trav, "travessoes_espacados": trav_esp,
            "por_paragrafo": (trav / len(pars)) if pars else 0,
            "negrito_md": negrito, "bullets": bullets, "virgula_antes_e": oxford}


# --------------------------------------------------------------------------
# Relatório
# --------------------------------------------------------------------------

def linha(c="-", n=72):
    return c * n


def main():
    ap = argparse.ArgumentParser(description="Varredura de assinaturas de IA (PT-BR).")
    ap.add_argument("arquivo")
    ap.add_argument("--contexto", type=int, default=70)
    args = ap.parse_args()

    if not os.path.exists(args.arquivo):
        raise SystemExit(f"Arquivo não encontrado: {args.arquivo}")

    txt = ler(args.arquivo)
    pars = paragrafos(txt)
    if not pars:
        raise SystemExit("Nenhum parágrafo com conteúdo suficiente foi encontrado.")
    todas = [f for p in pars for f in frases(p)]

    print(linha("="))
    print(f"VARREDURA — {os.path.basename(args.arquivo)}")
    print(f"{len(pars)} parágrafos · {len(todas)} frases · "
          f"{sum(n_palavras(p) for p in pars)} palavras")
    print(linha("="))

    # 1. Ritmo
    r = ritmo(todas)
    print("\n[1] RITMO")
    if r:
        print(f"  Comprimento de frase: média {r['media']:.1f} palavras, "
              f"desvio-padrão {r['dp']:.1f}")
        print(f"  Frases na faixa metronômica 17–24 palavras: {r['pct_faixa']:.1f}%")
        print(f"  Maior sequência consecutiva nessa faixa: {r['maior_corrida']}")
        print(f"  Frases iniciadas por artigo/demonstrativo/preposição: "
              f"{r['pct_monotonas']:.1f}%")
        print("  Palavras iniciais mais frequentes: " +
              ", ".join(f"{k} ({v})" for k, v in r["top_iniciais"]))
        alertas = []
        if r["dp"] < 6:
            alertas.append("desvio-padrão baixo — frases todas do mesmo tamanho")
        if r["maior_corrida"] >= 3:
            alertas.append(f"{r['maior_corrida']} frases seguidas na faixa 17–24")
        if r["pct_monotonas"] > 50:
            alertas.append("maioria das frases abre com a mesma classe de palavra")
        for a in alertas:
            print(f"  >> ALERTA: {a}")

    # 2. Uniformidade de parágrafo
    u = uniformidade_paragrafos(pars)
    print("\n[2] UNIFORMIDADE DE PARÁGRAFO")
    if u:
        print(f"  Média {u['media']:.0f} palavras · desvio-padrão {u['dp']:.0f} "
              f"· coef. de variação {u['cv']:.2f}")
        if u["cv"] < 0.35:
            print("  >> ALERTA: parágrafos excessivamente homogêneos "
                  "(coef. de variação < 0.35)")

    # 3. Enumeração mecânica
    print("\n[3] ENUMERAÇÃO MECÂNICA")
    seqs = enumeracao_mecanica(pars)
    if seqs:
        for s in seqs:
            ids = ", ".join(str(i) for i, _ in s)
            print(f"  >> ALERTA: parágrafos {ids} abrem com ordinal em sequência")
            for i, h in s:
                print(f"       §{i}: {pars[i-1][:80]}…")
    else:
        print("  Nenhuma sequência de três ou mais aberturas ordinais.")

    # 4. Tipografia
    t = tipografia(txt, pars)
    print("\n[4] TIPOGRAFIA")
    print(f"  Travessões (—): {t['travessoes']} "
          f"({t['por_paragrafo']:.2f} por parágrafo; "
          f"{t['travessoes_espacados']} cercados de espaço)")
    print(f"  Negrito markdown: {t['negrito_md']} · Bullets: {t['bullets']} "
          f"· Vírgula antes de 'e' final: {t['virgula_antes_e']}")
    if t["por_paragrafo"] > 0.33:
        print("  >> ALERTA: travessão acima de 1 a cada 3 parágrafos")

    # 5. Léxico
    print("\n[5] LÉXICO MARCADO")
    achados = ocorrencias_lexicais(pars, args.contexto)
    total = sum(len(v) for v in achados.values())
    if not achados:
        print("  Nenhuma ocorrência.")
    for classe, lista in sorted(achados.items(), key=lambda x: -len(x[1])):
        print(f"\n  {classe} — {len(lista)} ocorrência(s)")
        for i, termo, ctx in lista[:12]:
            print(f"    §{i} [{termo}] {ctx}")
        if len(lista) > 12:
            print(f"    … e mais {len(lista) - 12}.")
    print(f"\n  Total de ocorrências lexicais: {total} "
          f"({total / max(len(pars),1):.2f} por parágrafo)")

    print("\n" + linha("="))
    print("Toda ocorrência acima precisa ser JULGADA, não removida por reflexo.")
    print("Frequência e regularidade de posição denunciam; uso isolado, não.")
    print(linha("="))


if __name__ == "__main__":
    main()
