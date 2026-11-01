#!/usr/bin/env python3
"""
analise-calibracao.py — Calibração Metacognitiva, Brier Score, Decomposição de Murphy (REL/RES/UNC),
Taxa de Ilusão de Saber (TIS) por matéria e análise de chutes (?) sobre os logs de Questoes/Aula/*.md.

Uso:
    python3 PY/analise-calibracao.py                # foco SEFAZ-RS (oculta LTM ISS SANTOS)
    python3 PY/analise-calibracao.py --concurso todos

Só lê o cofre (Questoes/Aula/*.md). Nunca escreve em MATERIAS/.

Correções de 31/10/2026 (revisão estatística):
  - o Pedro marca `!`/`?`, não uma probabilidade: o Brier e o REL dependem das probabilidades que ESTE script
    atribui às marcas (PROB_CONF) e mudam se elas mudarem. A RES (separação entre `!` e `?`) não depende disso;
  - taxas por matéria e por ângulo levam intervalo de Wilson 95% e aviso de amostra pequena (n < 20);
  - a concentração das ilusões de saber num ângulo leva teste exato de Fisher contra os demais ângulos.
"""
import argparse
import math
from collections import Counter, defaultdict
from pathlib import Path
import importlib.util
import sys

RAIZ = Path(__file__).resolve().parent.parent
AULA_DIR = RAIZ / "Questoes" / "Aula"

# Reaproveita normalização e filtro de notas de Santos de PY/aula-fila.py
_spec = importlib.util.spec_from_file_location("af", RAIZ / "PY" / "aula-fila.py")
af = importlib.util.module_from_spec(_spec)
sys.modules["af"] = af
_spec.loader.exec_module(af)
norm = af.norm
NOTAS_SANTOS = af.NOTAS_SANTOS

# Probabilidades subjetivas de referência associadas a cada marca declarada
PROB_CONF = {
    "!": 0.90,   # Certeza declarada
    "":  0.75,   # Sem marca (confiança padrão)
    "?": 0.35,   # Chute / dúvida entre alternativas (média entre chute aberto 20% e par gêmeo 50%)
}


N_MIN = 20


def wilson(k, n, z=1.96):
    """Intervalo de Wilson 95% para k/n, em %."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (100 * max(0.0, c - m), 100 * min(1.0, c + m))


def fisher_maior(a, n1, b, n2):
    """p unilateral (teste exato de Fisher): o grupo 1 tem proporção maior que o grupo 2?"""
    tot, k = n1 + n2, a + b
    den = math.comb(tot, k)
    return sum(math.comb(n1, i) * math.comb(n2, k - i) for i in range(a, min(n1, k) + 1)) / den if den else 1.0


def ic(k, n):
    lo, hi = wilson(k, n)
    aviso = " ⚠n<20" if n < N_MIN else ""
    return f"IC95 {lo:.0f}–{hi:.0f}%{aviso}"


def carregar_itens(concurso="rs"):
    itens = af.rv.indexar_aula()
    if concurso == "rs":
        itens = [r for r in itens if r["nota"] not in NOTAS_SANTOS]
    return itens


def murphy_brier(itens, usar_apenas_marcados=False):
    """Calcula Brier Score, REL (Descalibração), RES (Resolução), UNC (Incerteza) e ECE."""
    dados = [r for r in itens if (r.get("conf") in ("!", "?") if usar_apenas_marcados else r.get("conf") in ("!", "?", ""))]
    n = len(dados)
    if n == 0:
        return None
    y_bar = sum(1.0 if r["res"] == "certa" else 0.0 for r in dados) / n
    unc = y_bar * (1.0 - y_bar)

    grupos = defaultdict(list)
    soma_bs = 0.0
    for r in dados:
        c = r.get("conf", "")
        p = PROB_CONF.get(c, 0.75)
        y = 1.0 if r["res"] == "certa" else 0.0
        soma_bs += (p - y) ** 2
        grupos[c].append(y)

    bs = soma_bs / n
    rel = 0.0
    res = 0.0
    ece = 0.0
    for c, ys in grupos.items():
        nk = len(ys)
        yk_bar = sum(ys) / nk
        pk = PROB_CONF.get(c, 0.75)
        rel += (nk / n) * ((pk - yk_bar) ** 2)
        res += (nk / n) * ((yk_bar - y_bar) ** 2)
        ece += (nk / n) * abs(pk - yk_bar)

    return {
        "n": n,
        "y_bar": y_bar,
        "bs": bs,
        "rel": rel,
        "res": res,
        "unc": unc,
        "ece": ece,
    }


def main():
    ap = argparse.ArgumentParser(description="Análise de Calibração Metacognitiva e Brier Score")
    ap.add_argument("--concurso", choices=["rs", "todos"], default="rs")
    args = ap.parse_args()

    itens = carregar_itens(args.concurso)
    com_marca = [r for r in itens if r.get("conf") in ("!", "?")]

    print("======================================================================")
    print(f"1. PANORAMA METACOGNITIVO (/aula) — {len(itens)} itens totais ({len(com_marca)} com marca ! ou ?)")
    print("======================================================================")

    for sim, rot, p_ref in (("!", "Certeza (!)", 90.0), ("", "Sem marca (padrão)", 75.0), ("?", "Chute / Dúvida (?)", 35.0)):
        g = [r for r in itens if r.get("conf", "") == sim]
        if not g:
            continue
        ok = sum(1 for r in g if r["res"] == "certa")
        pct = 100.0 * ok / len(g)
        erro_pct = 100.0 - pct
        print(f"  * {rot:20s}: {ok:3d}/{len(g):3d} certas ({pct:5.1f}%) | Erro: {erro_pct:5.1f}% | Conf. esperada ref.: ~{p_ref:.0f}%")

    # Discriminação metacognitiva e Alfa do chute
    g_cert = [r for r in itens if r.get("conf") == "!"]
    g_chut = [r for r in itens if r.get("conf") == "?"]
    y_cert = sum(1 for r in g_cert if r["res"] == "certa") / len(g_cert) if g_cert else 0.0
    y_chut = sum(1 for r in g_chut if r["res"] == "certa") / len(g_chut) if g_chut else 0.0
    tis_global = 1.0 - y_cert if g_cert else 0.0
    delta_meta = y_cert - y_chut

    print(f"\n  -- Indicadores-Chave Globais --")
    print(f"  * Taxa de Ilusão de Saber Global P(Erro | !):     {100*tis_global:5.1f}% ({len(g_cert) - int(round(y_cert*len(g_cert)))}/{len(g_cert)}) [Meta: < 8,0%]")
    print(f"  * Taxa de Acerto no Chute/Dúvida P(Acerto | ?):   {100*y_chut:5.1f}% ({int(round(y_chut*len(g_chut)))}/{len(g_chut)})")
    print(f"    -> Ganho sobre o chute cego (20,0%):            +{100*(y_chut - 0.20):4.1f} p.p.")
    print(f"    -> Diferença para o piso de Par Gêmeo (50,0%):  {100*(y_chut - 0.50):+5.1f} p.p.")
    print(f"  * Discriminação Metacognitiva (P(Certa|!) - P(Certa|?)): +{100*delta_meta:4.1f} p.p.")

    # Murphy Brier Decomposition
    m_all = murphy_brier(itens, usar_apenas_marcados=False)
    m_mk = murphy_brier(itens, usar_apenas_marcados=True)
    if m_mk:
        print(f"\n  -- Brier Score e Decomposição de Murphy (Itens com marca ! e ?, n={m_mk['n']}) --")
        print(f"  * Brier Score (BS = REL - RES + UNC): {m_mk['bs']:.4f}  (quanto menor, melhor)")
        print(f"    -> REL (Descalibração / Overconfidence): {m_mk['rel']:.4f}  (meta -> 0)")
        print(f"    -> RES (Resolução Metacognitiva):        {m_mk['res']:.4f}  (quanto maior, mais separa o que sabe do que não sabe)")
        print(f"    -> UNC (Incerteza Base da Amostra):      {m_mk['unc']:.4f}")
        print(f"  * Expected Calibration Error (ECE):        {100*m_mk['ece']:.2f}%")
        print("  ⚠ BS, REL e ECE usam as probabilidades que o script supõe para as marcas "
              f"(! = {PROB_CONF['!']:.0%}, ? = {PROB_CONF['?']:.0%}); a RES não depende disso.")

    # 2. Calibração por Matéria
    print("\n======================================================================")
    print("2. CALIBRAÇÃO E ILUSÃO DE SABER POR MATÉRIA")
    print("======================================================================")
    por_mat = defaultdict(list)
    for r in itens:
        por_mat[r["nota_txt"]].append(r)

    linhas_mat = []
    for mat, lista in por_mat.items():
        tot = len(lista)
        ok = sum(1 for r in lista if r["res"] == "certa")
        c_bang = [r for r in lista if r.get("conf") == "!"]
        c_ques = [r for r in lista if r.get("conf") == "?"]
        ilusoes = sum(1 for r in c_bang if r["res"] != "certa")
        ac_ques = sum(1 for r in c_ques if r["res"] == "certa")
        tis = (ilusoes / len(c_bang)) if c_bang else 0.0
        linhas_mat.append((ilusoes, tis, tot, mat, ok, len(c_bang), len(c_ques), ac_ques))

    linhas_mat.sort(key=lambda x: (-x[0], -x[1], -x[2]))
    print(f"  {'Matéria':42s} | {'Geral':11s} | {'Certeza (!)':14s} | {'Ilusão (TIS)':12s} | {'Chute (?)':12s}")
    print("  " + "-" * 100)
    for ilusoes, tis, tot, mat, ok, n_bang, n_ques, ac_ques in linhas_mat:
        g_str = f"{ok}/{tot} ({100*ok/tot:.0f}%)"
        b_str = f"{n_bang - ilusoes}/{n_bang}" + (" ⚠n<20" if n_bang and n_bang < N_MIN else "") if n_bang else "—"
        t_str = f"{ilusoes} ({100*tis:.0f}%)" if n_bang else "—"
        q_str = f"{ac_ques}/{n_ques} ({100*ac_ques/n_ques:.0f}%)" if n_ques else "—"
        print(f"  {mat[:42]:42s} | {g_str:11s} | {b_str:14s} | {t_str:12s} | {q_str:12s}")

    # 3. Calibração por Ângulo de Cobrança da FCC
    print("\n======================================================================")
    print("3. DESEMPENHO E ILUSÃO DE SABER POR ÂNGULO DE COBRANÇA (FCC)")
    print("======================================================================")
    por_ang = defaultdict(list)
    for r in itens:
        ang = r.get("angulo") or "(sem ângulo)"
        por_ang[ang].append(r)

    print(f"  {'Ângulo':18s} | {'Acerto Geral':14s} | {'Com Certeza (!)':16s} | {'Ilusões (! + ❌)':16s} | {'Acerto no Chute (?)'}")
    print("  " + "-" * 90)
    for ang, lista in sorted(por_ang.items(), key=lambda x: -len(x[1])):
        tot = len(lista)
        ok = sum(1 for r in lista if r["res"] == "certa")
        cb = [r for r in lista if r.get("conf") == "!"]
        cq = [r for r in lista if r.get("conf") == "?"]
        il = sum(1 for r in cb if r["res"] != "certa")
        aq = sum(1 for r in cq if r["res"] == "certa")
        g_s = f"{ok}/{tot} ({100*ok/tot:.1f}%)"
        cb_s = f"{len(cb)-il}/{len(cb)} ({100*(len(cb)-il)/len(cb):.0f}%)" if cb else "—"
        il_s = f"{il}/{len(cb)} ({100*il/len(cb):.1f}%; {ic(il, len(cb))})" if cb else "—"
        cq_s = f"{aq}/{len(cq)} ({100*aq/len(cq):.1f}%)" if cq else "—"
        print(f"  {ang:18s} | {g_s:14s} | {cb_s:16s} | {il_s:30s} | {cq_s}")

    # Concentração das ilusões: cada ângulo contra a soma dos demais (Fisher exato, unilateral)
    bang = [r for r in itens if r.get("conf") == "!"]
    tot_il = sum(1 for r in bang if r["res"] != "certa")
    if tot_il:
        print(f"\n  -- As {tot_il} ilusões de saber se concentram em algum ângulo? (Fisher exato, unilateral) --")
        for ang, lista in sorted(por_ang.items(), key=lambda x: -len(x[1])):
            cb = [r for r in lista if r.get("conf") == "!"]
            il = sum(1 for r in cb if r["res"] != "certa")
            if not il:
                continue
            p = fisher_maior(il, len(cb), tot_il - il, len(bang) - len(cb))
            print(f"  * {ang}: {il}/{len(cb)} contra {tot_il - il}/{len(bang) - len(cb)} nos demais → p = {p:.4f}"
                  + (" (poucos eventos: trate como hipótese a confirmar)" if tot_il < 10 else ""))


if __name__ == "__main__":
    main()
