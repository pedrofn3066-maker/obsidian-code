#!/usr/bin/env python3
"""
analise-distratores.py — Psicometria, distribuição de gabaritos, engenharia de distratores (FCC)
e matriz de confusão pessoal (Marquei × Gabarito) sobre os dados reais do cofre (nexus).

Uso:
    python3 PY/analise-distratores.py              # relatório completo no terminal
    python3 PY/analise-distratores.py --todas      # inclui provas não-FCC em Questoes/Provas/

Só lê o cofre (Questoes/Provas/, Erradas/, Questoes/Aula/). Nunca escreve em MATERIAS/.
"""
import argparse
import math
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PROVAS_DIR = RAIZ / "Questoes" / "Provas"
ERRADAS_DIR = RAIZ / "Erradas"
AULA_DIR = RAIZ / "Questoes" / "Aula"
LETRAS = ("A", "B", "C", "D", "E")

STOPWORDS = {
    "de", "da", "do", "das", "dos", "e", "ou", "a", "o", "as", "os", "em", "no", "na", "nos", "nas",
    "por", "para", "com", "sem", "sob", "sobre", "ao", "aos", "à", "às", "um", "uma", "uns", "umas",
    "que", "se", "não", "mais", "menos", "como", "quando", "onde", "qual", "quais", "cujo", "cuja",
    "ser", "são", "foi", "for", "será", "serão", "ter", "tem", "têm", "pelo", "pela", "pelos", "pelas",
    "este", "esta", "esse", "essa", "aquele", "aquela", "isto", "isso", "aquilo", "seu", "sua", "seus", "suas",
}

RESTRITORES = [
    ("apenas (fora de itens I/II)", r"\bapenas\b"),
    ("somente", r"\bsomente\b"),
    ("exclusivamente", r"\bexclusivamente\b"),
    ("unicamente", r"\bunicamente\b"),
    ("em qualquer hipótese", r"em qualquer hip[óo]tese"),
    ("em nenhuma hipótese / jamais / nunca", r"em nenhuma hip[óo]tese|\bjamais\b|\bnunca\b"),
    ("independe / independentemente", r"\bindepende(?:ntemente)?\b"),
    ("vedado / proibido", r"\bvedad[oa]s?\b|\bproibid[oa]s?\b"),
    ("obrigatoriamente / sempre", r"\bobrigatoriamente\b|\bsempre\b"),
]

RESSALVAS = [
    ("salvo / exceto / ressalvado", r"\bsalvo\b|\bexceto\b|\bressalvad[oa]s?\b"),
    ("sem prejuízo", r"sem preju[íi]zo"),
    ("desde que / contanto que", r"\bdesde que\b|\bcontanto que\b"),
    ("ainda que / mesmo que", r"\bainda que\b|\bmesmo que\b"),
    ("observado / nos termos / na forma", r"\bobservad[oa]s?\b|\bnos termos\b|\bna forma\b"),
    ("poderá / poderão (faculdade)", r"\bpoder[áa]o?\b"),
]


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.replace("\xa0", " "))
    return re.sub(r"\s+", " ", "".join(c for c in s if not unicodedata.combining(c))).strip().lower()


def limpar_formatacao(s: str) -> str:
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\*\*|__|==", "", s)
    return re.sub(r"\s+", " ", s).strip()


def tokens_conteudo(s: str) -> set:
    s = norm(limpar_formatacao(s))
    palavras = re.findall(r"[a-z0-9]{3,}", s)
    return {p for p in palavras if p not in STOPWORDS}


def eh_opcao_romana(alts: dict) -> bool:
    """Detecta se as alternativas são combinações curtas de itens romanos (ex.: 'I e II, apenas')."""
    padrao = re.compile(r"^[ivx,\s]+(?:e\s+[ivx]+)?(?:\s*,?\s*apenas)?\.?$", re.I)
    curtas = sum(1 for txt in alts.values() if len(txt.split()) <= 6 and padrao.match(limpar_formatacao(txt)))
    return curtas >= 3


def eh_numerica(enun: str, alts: dict, disc: str) -> bool:
    """Detecta se a questão envolve cálculo ou valores numéricos predominantes nas alternativas."""
    d_n = norm(disc)
    if any(x in d_n for x in ("matematica", "estatistica", "contabilidade", "custos")):
        digs = sum(1 for txt in alts.values() if re.search(r"\d", txt))
        if digs >= 3:
            return True
    so_num = sum(1 for txt in alts.values() if re.search(r"R\$|\d+[,.]\d+|\d+\s*%", txt))
    return so_num >= 4


def chi2_uniforme(contagem: Counter) -> tuple:
    total = sum(contagem[k] for k in LETRAS)
    if total == 0:
        return 0.0, 1.0
    esp = total / 5.0
    chi2 = sum(((contagem[k] - esp) ** 2) / esp for k in LETRAS)
    # Aproximação de Wilson-Hilferty para p-valor de qui-quadrado com gl=4 (exata para gl=4: E = (1 + chi2/2)*exp(-chi2/2))
    p_val = (1.0 + chi2 / 2.0) * math.exp(-chi2 / 2.0)
    return chi2, min(1.0, max(0.0, p_val))


def carregar_provas(apenas_fcc=True):
    questoes = []
    for arq in sorted(PROVAS_DIR.glob("*.md")):
        if arq.name == "Provas.md":
            continue
        if apenas_fcc and not arq.name.upper().startswith("FCC"):
            continue
        txt = arq.read_text(encoding="utf-8")
        for m in re.finditer(r"(?m)^### Q(\d+)$\n(.*?)(?=^### Q\d+$|\Z)", txt, re.S):
            q_num = int(m.group(1))
            corpo = m.group(2)
            t = re.search(r"^> \[!question\]-? Q\d+ · ([^·]+) · ([^—\n]+?)(?: — (.*))?$", corpo, re.M)
            g = re.search(r"\*\*Gabarito:\*\* (?:🟩 ([A-E])|⬛ (ANULADA))", corpo)
            if not g:
                continue
            gab = g.group(1) or "ANULADA"
            disc = t.group(1).strip() if t else "Desconhecida"
            prova_rot = t.group(2).strip() if t else arq.stem
            tema = (t.group(3) or "").strip() if t else ""

            # Extrair enunciado e alternativas (A)..(E)
            alts = {}
            enun_linhas = []
            em_alts = False
            letra_atual = None
            for l in corpo.split("\n"):
                if not l.startswith(">"):
                    continue
                sem = re.sub(r"^>\s?", "", l)
                if sem.startswith("[!question]"):
                    continue
                if sem.startswith("**Gabarito:**") or sem.startswith("> [!"):
                    break
                ma = re.match(r"^\(([A-E])\)\s+(.*)$", sem)
                if ma:
                    em_alts = True
                    letra_atual = ma.group(1)
                    alts[letra_atual] = limpar_formatacao(ma.group(2))
                elif em_alts and letra_atual and sem.strip():
                    alts[letra_atual] += " " + limpar_formatacao(sem)
                elif not em_alts and sem.strip():
                    enun_linhas.append(limpar_formatacao(sem))

            questoes.append({
                "arquivo": arq.stem,
                "q": q_num,
                "disc": disc,
                "prova": prova_rot,
                "tema": tema,
                "gab": gab,
                "enunciado": " ".join(enun_linhas),
                "alts": alts,
            })
    return questoes


def extrair_letra(s: str):
    if not s:
        return None
    m = re.match(r"^\s*\(?([A-E])\)?(?:\b|\s|$)", s.strip().upper())
    return m.group(1) if m else None


def carregar_erros_pessoais():
    """Extrai pares (Marquei, Gabarito) em questões A-E de Erradas/ERRO *.md e Questoes/Aula/*.md."""
    pares_erradas = []
    for f in sorted(ERRADAS_DIR.glob("ERRO *.md")):
        for l in f.read_text(encoding="utf-8").split("\n"):
            if "**Marquei:**" not in l or "**Gabarito:**" not in l:
                continue
            sem = re.sub(r"^(?:>\s*)+", "", l)
            mm = re.search(r"\*\*Marquei:\*\*\s*(.+?)\s*·\s*\*\*Gabarito:\*\*\s*(.+)$", sem)
            if not mm:
                continue
            m_raw = re.sub(r"[🟥🟩⚠️]\s*", "", mm.group(1)).strip()
            g_raw = re.sub(r"[🟥🟩⚠️]\s*", "", mm.group(2)).strip()
            ml, gl = extrair_letra(m_raw), extrair_letra(g_raw)
            if ml in LETRAS and gl in LETRAS and ml != gl:
                pares_erradas.append({"origem": "caderno", "arq": f.stem, "marquei": ml, "gab": gl})

    pares_aula = []
    for f in sorted(AULA_DIR.glob("*.md")):
        if f.name == "Aula.md":
            continue
        col = {}
        for l in f.read_text(encoding="utf-8").split("\n"):
            if not l.lstrip().startswith("|"):
                continue
            cel = [c.strip() for c in l.strip().strip("|").split("|")]
            nomes = [norm(c) for c in cel]
            if "resultado" in nomes and "heading" in nomes:
                col = {n: i for i, n in enumerate(nomes)}
                continue
            if not col or len(cel) <= max(col.get("resultado", 7), col.get("marcou", 5), col.get("gab", 6)):
                continue
            res = cel[col["resultado"]].lower()
            if res not in ("errada", "certa", "certa-motivo-errado"):
                continue
            ml = extrair_letra(cel[col.get("marcou", -1)])
            gl = extrair_letra(cel[col.get("gab", -1)])
            if ml in LETRAS and gl in LETRAS:
                pares_aula.append({
                    "origem": "aula",
                    "arq": f.stem,
                    "res": res,
                    "marquei": ml,
                    "gab": gl,
                    "conf": cel[col["conf"]].strip() if "conf" in col and col["conf"] < len(cel) else "",
                })
    return pares_erradas, pares_aula


def main():
    ap = argparse.ArgumentParser(description="Análise psicométrica e de distratores FCC")
    ap.add_argument("--todas", action="store_true", help="Inclui provas fora da FCC")
    args = ap.parse_args()

    qs = carregar_provas(apenas_fcc=not args.todas)
    validas = [q for q in qs if q["gab"] in LETRAS and len(q["alts"]) == 5]
    anuladas = [q for q in qs if q["gab"] == "ANULADA"]

    print(f"======================================================================")
    print(f"1. DISTRIBUIÇÃO DE GABARITOS FCC — {len(validas)} questões válidas (+{len(anuladas)} anuladas)")
    print(f"======================================================================")
    cont_global = Counter(q["gab"] for q in validas)
    chi2, p_val = chi2_uniforme(cont_global)
    for k in LETRAS:
        n = cont_global[k]
        pct = 100.0 * n / len(validas) if validas else 0
        print(f"  ({k}) {n:3d} ({pct:5.1f}%)  {'█' * int(round(pct / 2))}")
    print(f"  Teste Qui-Quadrado (H0: 20% por letra): chi2 = {chi2:.2f}, p = {p_val:.3f}")

    # Por tipo de questão
    romanas = [q for q in validas if eh_opcao_romana(q["alts"])]
    numericas = [q for q in validas if not eh_opcao_romana(q["alts"]) and eh_numerica(q["enunciado"], q["alts"], q["disc"])]
    textuais = [q for q in validas if not eh_opcao_romana(q["alts"]) and not eh_numerica(q["enunciado"], q["alts"], q["disc"])]

    print("\n  -- Recorte por Formato de Questão --")
    for rot, sub in (("Textual / Caso / Lei Seca direta", textuais),
                     ("Itens Romanos (I, II, III...)", romanas),
                     ("Numérica / Cálculo / Contábil", numericas)):
        if not sub:
            continue
        c = Counter(q["gab"] for q in sub)
        ch, pv = chi2_uniforme(c)
        dist_str = " · ".join(f"{k}:{c[k]} ({100*c[k]/len(sub):.0f}%)" for k in LETRAS)
        print(f"  * {rot:34s} (n={len(sub):3d}): {dist_str} | chi2={ch:.2f} (p={pv:.2f})")

    # Transição de Markov (repetição de letra consecutiva na mesma prova)
    trans = defaultdict(Counter)
    rep, tot_trans = 0, 0
    por_arq = defaultdict(list)
    for q in validas:
        por_arq[q["arquivo"]].append(q)
    for arq, lista in por_arq.items():
        lista.sort(key=lambda x: x["q"])
        for i in range(1, len(lista)):
            if lista[i]["q"] == lista[i - 1]["q"] + 1:
                g_ant, g_atu = lista[i - 1]["gab"], lista[i]["gab"]
                trans[g_ant][g_atu] += 1
                tot_trans += 1
                if g_ant == g_atu:
                    rep += 1
    if tot_trans:
        print(f"\n  -- Dependência Sequencial (Cadeia de Markov 1ª Ordem, n={tot_trans} pares Q_t -> Q_{{t+1}}) --")
        print(f"  * Probabilidade de repetir a mesma letra seguida P(G_t = G_{{t-1}}): {rep}/{tot_trans} = {100*rep/tot_trans:.1f}% (acaso uniforme: 20,0%)")

    print(f"\n======================================================================")
    print(f"2. ENGENHARIA DE DISTRATORES FCC (Textuais + Numéricas sem itens I/II, n={len(textuais)+len(numericas)})")
    print(f"======================================================================")
    nao_romanas = textuais + numericas
    mais_longa_acerta = 0
    mais_curta_acerta = 0
    soma_ratio_gab = 0.0
    centroide_acerta = 0
    n_centroide = 0
    par_gemeo_total = 0
    par_gemeo_contem_gab = 0
    par_gemeo_mais_longa_vence = 0

    for q in nao_romanas:
        alts = q["alts"]
        gab = q["gab"]
        comp = {k: len(alts[k]) for k in LETRAS}
        media_c = sum(comp.values()) / 5.0
        if media_c > 0:
            soma_ratio_gab += comp[gab] / media_c
        max_c = max(comp.values())
        min_c = min(comp.values())
        # Desempate proporcional se houver empate no tamanho máximo
        k_max = [k for k, v in comp.items() if v == max_c]
        k_min = [k for k, v in comp.items() if v == min_c]
        if gab in k_max:
            mais_longa_acerta += 1.0 / len(k_max)
        if gab in k_min:
            mais_curta_acerta += 1.0 / len(k_min)

        # Similaridade de Jaccard entre alternativas (apenas questões textuais com >= 4 palavras médias)
        toks = {k: tokens_conteudo(alts[k]) for k in LETRAS}
        if sum(len(t) for t in toks.values()) >= 15:
            n_centroide += 1
            sim_media = {}
            melhor_par = None
            maior_j = -1.0
            for k1 in LETRAS:
                soma_j = 0.0
                for k2 in LETRAS:
                    if k1 == k2:
                        continue
                    u = len(toks[k1] | toks[k2])
                    j = len(toks[k1] & toks[k2]) / u if u else 0.0
                    soma_j += j
                    if k1 < k2 and j > maior_j:
                        maior_j = j
                        melhor_par = (k1, k2)
                sim_media[k1] = soma_j / 4.0
            max_sim = max(sim_media.values())
            cands_cent = [k for k, v in sim_media.items() if abs(v - max_sim) < 1e-9]
            if gab in cands_cent:
                centroide_acerta += 1.0 / len(cands_cent)

            if melhor_par and maior_j >= 0.45:
                par_gemeo_total += 1
                if gab in melhor_par:
                    par_gemeo_contem_gab += 1
                    outra = melhor_par[1] if gab == melhor_par[0] else melhor_par[0]
                    if len(alts[gab]) > len(alts[outra]):
                        par_gemeo_mais_longa_vence += 1
                    elif len(alts[gab]) == len(alts[outra]):
                        par_gemeo_mais_longa_vence += 0.5

    n_nr = len(nao_romanas)
    if n_nr:
        print(f"  * Razão média de comprimento (Alternativa Correta / Média da Questão): {soma_ratio_gab/n_nr:.3f}x")
        print(f"  * Alternativa MAIS LONGA é o gabarito:  {mais_longa_acerta:5.1f}/{n_nr} = {100*mais_longa_acerta/n_nr:5.1f}% (acaso: 20,0%)")
        print(f"  * Alternativa MAIS CURTA é o gabarito:  {mais_curta_acerta:5.1f}/{n_nr} = {100*mais_curta_acerta/n_nr:5.1f}% (acaso: 20,0%)")
    if n_centroide:
        print(f"  * Alternativa CENTROIDE (maior sobreposição vocabular com as outras 4) é o gabarito: "
              f"{centroide_acerta:5.1f}/{n_centroide} = {100*centroide_acerta/n_centroide:5.1f}% (acaso: 20,0%)")
    if par_gemeo_total:
        pct_pg = 100.0 * par_gemeo_contem_gab / par_gemeo_total
        pct_longa_pg = 100.0 * par_gemeo_mais_longa_vence / par_gemeo_contem_gab if par_gemeo_contem_gab else 0
        print(f"  * PAR GÊMEO (2 alternativas com Jaccard >= 45%, n={par_gemeo_total} questões):")
        print(f"    -> O gabarito está dentro do Par Gêmeo em {par_gemeo_contem_gab}/{par_gemeo_total} = {pct_pg:.1f}% (acaso p/ 2 opções: 40,0%)")
        print(f"    -> Dentro do Par Gêmeo, a opção mais longa/qualificada vence em {pct_longa_pg:.1f}% das vezes")

    print("\n  -- Taxa de Acerto de Alternativas com Gatilhos Lexicais (Questões Textuais, Acaso = 20,0%) --")
    print("  [A] Marcadores Restritivos / Absolutos:")
    for nome, pat in RESTRITORES:
        tot_ocor, tot_gab = 0, 0
        rx = re.compile(pat, re.I)
        for q in textuais:
            for k, txt in q["alts"].items():
                if rx.search(txt):
                    tot_ocor += 1
                    if k == q["gab"]:
                        tot_gab += 1
        if tot_ocor >= 3:
            pct = 100.0 * tot_gab / tot_ocor
            sinal = "⚠️ ARMADILHA (<20%)" if pct < 17.0 else ("✅ FORTE (>25%)" if pct > 25.0 else "neutro")
            print(f"    - {nome:38s}: {tot_gab:3d}/{tot_ocor:3d} corretas ({pct:5.1f}%) -> {sinal}")

    print("  [B] Marcadores de Ressalva / Modulação Legal:")
    for nome, pat in RESSALVAS:
        tot_ocor, tot_gab = 0, 0
        rx = re.compile(pat, re.I)
        for q in textuais:
            for k, txt in q["alts"].items():
                if rx.search(txt):
                    tot_ocor += 1
                    if k == q["gab"]:
                        tot_gab += 1
        if tot_ocor >= 3:
            pct = 100.0 * tot_gab / tot_ocor
            sinal = "⚠️ ARMADILHA (<20%)" if pct < 17.0 else ("✅ BLINDAGEM (>25%)" if pct > 25.0 else "neutro")
            print(f"    - {nome:38s}: {tot_gab:3d}/{tot_ocor:3d} corretas ({pct:5.1f}%) -> {sinal}")

    # 3. Matriz de Confusão Pessoal
    pares_erradas, pares_aula = carregar_erros_pessoais()
    erros_aula = [p for p in pares_aula if p["res"] != "certa" and p["marquei"] != p["gab"]]
    todos_erros = pares_erradas + erros_aula

    print(f"\n======================================================================")
    print(f"3. MATRIZ DE CONFUSÃO PESSOAL NOS ERROS ({len(todos_erros)} erros A-E: {len(pares_erradas)} nos Cadernos + {len(erros_aula)} na /aula)")
    print(f"======================================================================")
    mat = defaultdict(Counter)
    precoce, tardia = 0, 0
    for e in todos_erros:
        m, g = e["marquei"], e["gab"]
        mat[m][g] += 1
        if LETRAS.index(m) < LETRAS.index(g):
            precoce += 1
        elif LETRAS.index(m) > LETRAS.index(g):
            tardia += 1

    print("  Linha = Marquei (erro) | Coluna = Gabarito real")
    print("  Marquei \\ Gab |    A |    B |    C |    D |    E | Total Marquei")
    print("  --------------+------+------+------+------+------+--------------")
    tot_col = Counter()
    for m in LETRAS:
        soma_l = sum(mat[m][g] for g in LETRAS)
        for g in LETRAS:
            tot_col[g] += mat[m][g]
        celulas = " | ".join(f"{mat[m][g]:4d}" if m != g else "   —" for g in LETRAS)
        pct_l = 100.0 * soma_l / len(todos_erros) if todos_erros else 0
        print(f"        {m}       | {celulas} | {soma_l:4d} ({pct_l:4.1f}%)")
    print("  --------------+------+------+------+------+------+--------------")
    cel_col = " | ".join(f"{tot_col[g]:4d}" for g in LETRAS)
    print(f"  Total Gabarito| {cel_col} | {len(todos_erros):4d}")

    if todos_erros:
        pct_prec = 100.0 * precoce / len(todos_erros)
        print(f"\n  * Índice de Parada Precoce (Marquei letra ANTERIOR ao Gabarito, ex. A/B quando era D/E):")
        print(f"    -> {precoce}/{len(todos_erros)} erros ({pct_prec:.1f}%) foram em letra anterior vs. {tardia}/{len(todos_erros)} ({100-pct_prec:.1f}%) em letra posterior (acaso simétrico: 50,0%)")


if __name__ == "__main__":
    main()
