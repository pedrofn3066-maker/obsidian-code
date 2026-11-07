#!/usr/bin/env python3
"""
analise-painel.py — Roda os 4 módulos de Análise Quantitativa e Psicometria (Distratores, Calibração,
EV Bayesiano e Correlação no Grafo), atualiza a seção viva de Detalhes/Análise/Análise.md e imprime resumo curto
para notificação do plugin Shell commands no Obsidian.

Uso:
    python3 PY/analise-painel.py            # atualiza Detalhes/Análise/Análise.md e imprime resumo
    python3 PY/analise-painel.py --seco     # só imprime o resumo no terminal, sem gravar
"""
import argparse
import importlib.util
import re
import sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NOTA_PAINEL = RAIZ / "Detalhes" / "Análise" / "Análise.md"
MARCA_VIVA = "## 4. Painel Vivo (Atualizado Automaticamente)"


def _mod(nome, arq):
    spec = importlib.util.spec_from_file_location(nome, RAIZ / "PY" / arq)
    m = importlib.util.module_from_spec(spec)
    sys.modules[nome] = m
    spec.loader.exec_module(m)
    return m


ad = _mod("analise_distratores", "analise-distratores.py")
ac = _mod("analise_calibracao", "analise-calibracao.py")
ae = _mod("analise_ev", "analise-ev.py")
ag = _mod("analise_correlacao", "analise-correlacao.py")


def gerar_bloco_vivo(hoje):
    agora = datetime.now().strftime("%d/%m/%Y %H:%M")

    # 1. Distratores e Matriz de Confusão
    qs_fcc = [q for q in ad.carregar_provas(apenas_fcc=True) if q["gab"] in ad.LETRAS and len(q["alts"]) == 5]
    pares_erradas, pares_aula = ad.carregar_erros_pessoais()
    erros_aula = [p for p in pares_aula if p["res"] != "certa" and p["marquei"] != p["gab"]]
    todos_erros = pares_erradas + erros_aula
    precoce = sum(1 for e in todos_erros if ad.LETRAS.index(e["marquei"]) < ad.LETRAS.index(e["gab"]))
    pct_precoce = 100.0 * precoce / len(todos_erros) if todos_erros else 0.0
    cont_marquei = Counter(e["marquei"] for e in todos_erros)
    letra_ima, n_ima = cont_marquei.most_common(1)[0] if cont_marquei else ("A", 0)

    # 2. Calibração Metacognitiva (/aula)
    itens_aula = ac.carregar_itens("rs")
    m_brier = ac.murphy_brier(itens_aula, usar_apenas_marcados=True)
    g_bang = [r for r in itens_aula if r.get("conf") == "!"]
    g_ques = [r for r in itens_aula if r.get("conf") == "?"]
    ok_bang = sum(1 for r in g_bang if r["res"] == "certa")
    ok_ques = sum(1 for r in g_ques if r["res"] == "certa")
    tis_pct = 100.0 * (len(g_bang) - ok_bang) / len(g_bang) if g_bang else 0.0
    chute_pct = 100.0 * ok_ques / len(g_ques) if g_ques else 0.0

    # 3. EV Bayesiano (Blocos + Subtópicos)
    comp_blocos, _ = ae.calcular_blocos_combinados(hoje)
    comp_map = {c["bloco"]: c for c in comp_blocos}
    subs_ev = ae.ranking_subtopicos_ev(hoje, comp_map)

    # 4. Grafo de Pontes (Pontos Cegos por Vizinhança)
    adj, rot_grafo = ag.construir_grafo_pontes()
    r0, det, rot_r0 = ag.calcular_risco_proprio()
    rotulos = {**rot_grafo, **rot_r0}
    contaminados = []
    for u, vizinhos in adj.items():
        if not vizinhos or r0.get(u, 0.0) > 1.5:
            continue
        deg_u = len(vizinhos)
        soma_viz = 0.0
        fontes = []
        for v in vizinhos:
            if r0.get(v, 0.0) > 0:
                deg_v = max(1, len(adj.get(v, ())))
                soma_viz += 0.25 * r0[v] / ((deg_u * deg_v) ** 0.5)
                fontes.append((r0[v], v))
        if soma_viz > 0:
            fontes.sort(reverse=True)
            contaminados.append((soma_viz, u, fontes[0][1]))
    contaminados.sort(key=lambda x: -x[0])

    L = [
        MARCA_VIVA,
        "",
        f"*Gerado por `PY/analise-painel.py` em **{agora}**.*",
        "",
        "### Termômetro Instantâneo do Cofre",
        "",
        f"- **Acervo FCC Analisado:** `{len(qs_fcc)}` questões de prova · `{len(todos_erros)}` erros A–E mapeados "
        f"(parada precoce: **{pct_precoce:.1f}%**, letra-ímã de erro: **`{letra_ima}`** com `{n_ima}` marcações).",
        f"- **Calibração na `/aula` (`{len(itens_aula)}` itens):** *Brier Score* = **`{m_brier['bs']:.4f}`** "
        f"($\\text{{REL}} = {m_brier['rel']:.4f}$, $\\text{{RES}} = {m_brier['res']:.4f}$) · "
        f"Ilusão de saber (`!` + ❌): **`{tis_pct:.1f}%`** (`{len(g_bang)-ok_bang}/{len(g_bang)}`) · "
        f"Acerto no chute (`?`): **`{chute_pct:.1f}%`** (`{ok_ques}/{len(g_ques)}`).",
        f"- **Top 3 Blocos por Ganho Esperado Bayesiano (provas FCC de outros estados + `Diario`; ranking relativo, não previsão):** "
        + " · ".join(f"**{i}. {c['bloco']}** (`{c['ganho_bayes']:.2f} pts`, $\\hat{{\\theta}}={100*c['theta_bayes']:.1f}\\%$)"
                     for i, c in enumerate(comp_blocos[:3], 1)) + ".",
        "",
        "### Top 8 Subtópicos por Pontos em Jogo (teto do que o tópico ainda pode render, não ganho por hora)",
        "",
        "| # | Matéria | Subtópico | Ação | $\\hat{\\pi}$ (Queda) | $\\hat{\\theta}$ (Domínio) | min | **Em jogo** |",
        "| :-: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for i, s in enumerate(subs_ev[:8], 1):
        L.append(f"| {i} | `{s['materia']}` | {s['topico']} | `{s['acao']}` | "
                 f"{s['pi_post_pct']:.1f}% | {100*s['theta_u']:.0f}% | {s['tempo_min']:.0f} | **{s['ev_abs']:.2f} pts** |")

    L += [
        "",
        "### Top 5 Pontos Cegos por Vizinhança no Grafo (`[[Nota#Heading]]`)",
        "",
        "| # | Heading Vizinho (Pouco Testado) | Risco Herdado | Contaminado por (Ponte com Erro) |",
        "| :-: | :--- | :---: | :--- |",
    ]
    for i, (r_viz, u, vf) in enumerate(contaminados[:5], 1):
        nu, hu = rotulos.get(u, u)
        nv, hv = rotulos.get(vf, vf)
        L.append(f"| {i} | `[[{nu}#{hu}]]` | **+{r_viz:.2f}** | `[[{nv}#{hv}]]` |")

    resumo_notif = (
        f"Análise atualizada ({agora}): BS={m_brier['bs']:.3f} | TIS={tis_pct:.1f}% | Chute={chute_pct:.1f}%\n"
        f"Top EV: 1. {comp_blocos[0]['bloco']} ({comp_blocos[0]['ganho_bayes']:.1f}p) · "
        f"2. {comp_blocos[1]['bloco']} ({comp_blocos[1]['ganho_bayes']:.1f}p) · "
        f"3. {comp_blocos[2]['bloco']} ({comp_blocos[2]['ganho_bayes']:.1f}p)"
    )
    return "\n".join(L) + "\n", resumo_notif


def atualizar_nota(bloco_md):
    if not NOTA_PAINEL.exists():
        return
    txt = NOTA_PAINEL.read_text(encoding="utf-8")
    if MARCA_VIVA in txt:
        txt = txt[:txt.index(MARCA_VIVA)].rstrip() + "\n\n" + bloco_md
    else:
        txt = txt.rstrip() + "\n\n" + bloco_md
    NOTA_PAINEL.write_text(txt, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Atualiza o painel vivo de Análise Quantitativa e Psicometria")
    ap.add_argument("--seco", action="store_true", help="Não grava na nota, só imprime")
    ap.add_argument("--data", help="AAAA-MM-DD")
    args = ap.parse_args()
    hoje = date.fromisoformat(args.data) if args.data else date.today()

    bloco_md, notif = gerar_bloco_vivo(hoje)
    if not args.seco:
        atualizar_nota(bloco_md)
    print(notif)


if __name__ == "__main__":
    main()
