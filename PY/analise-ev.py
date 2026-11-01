#!/usr/bin/env python3
"""
analise-ev.py — Previsão Bayesiana de Temas (Dirichlet-Multinomial), Domínio Combinado (Beta-Binomial
fundindo as provas FCC de outros estados resolvidas no cofre com o Diario/Aula) e Ranking por Pontos em Jogo.

Uso:
    python3 PY/analise-ev.py                # relatório completo no terminal
    python3 PY/analise-ev.py --top 25       # mostra os top N subtópicos por pontos em jogo

Só lê o cofre. Nunca escreve em MATERIAS/.

Correções de 31/10/2026 (revisão estatística):
  - "EV/hora" saiu. Ele multiplicava o ganho de UMA sessão (12-25 min) por 60/t, como se cada sessão
    fechasse a lacuna inteira de novo, e chegava a mais pontos por hora do que o tópico tem em jogo (ex.: PTA RS
    com 2,8 pontos em jogo aparecia com 14 pts/h). Agora o ranking é por PONTOS EM JOGO (pts do tópico ×
    lacuna até a meta), que nunca passa do que o tópico vale; o tempo da ação aparece ao lado, sem dividir.
  - Legislação Tributária saiu do prior das provas: as provas de SP, CE e MT cobram a lei estadual delas, que
    não é a do RS. Finanças Públicas perdeu a "metade forte estimada" de SP (número estimado não é dado).
  - Tudo aqui é ranking relativo, não previsão de nota: no PY/analise-backtest.py o theta bayesiano subestimou
    o acerto no treino em quase todos os blocos; sem a LTE de outros estados, empata (5,1 p.p.) com a média de
    30 dias que o plano já usa, então não há ganho em trocar.
"""
import argparse
import importlib.util
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# Carrega módulos existentes do cofre
def _mod(nome, arq):
    spec = importlib.util.spec_from_file_location(nome, RAIZ / "PY" / arq)
    m = importlib.util.module_from_spec(spec)
    sys.modules[nome] = m
    spec.loader.exec_module(m)
    return m

pd = _mod("plano_dia", "plano-dia.py")
fs = _mod("fechamento_semana", "fechamento-semana.py")
pr = _mod("provas_rec", "provas-recorrencia.py")
norm = pr.norm

# Provas FCC de outros estados resolvidas no cofre (não prestadas), conforme Detalhes/Painel/Leitura de provas anteriores.md
# Formato: bloco -> (acertos_provas_reais, total_provas_reais)
PROVAS_REAIS_BLOCO = {
    # Legislação Tributária fora do prior: CE 12/20, MT 6/15, SP 22/40 cobram a lei de cada estado, não a do RS.
    "Legislação Tributária":     (0,               0),
    "Cont. Avançada e de Custos":(11 + 10,         20 + 20),             # CE 11/20, SP 10/20 = 21/40 (52.5%)
    "Direito Tributário":        (14 + 11 + 10 + 15, 20 + 15 + 15 + 25), # CE 14/20, MT 11/15, SP 10/15 + 15/25 = 50/75 (66.7%)
    "Fluência de Dados":         (8 + 38 + 4,      10 + 45 + 10),        # CE 8/10, MT 38/45, SP 4/10 = 50/65 (76.9%)
    "Finanças Públicas":         (9,               10),                  # CE 9/10 (a parte de SP era estimativa, saiu)
    "Economia":                  (6 + 0 + 3,       10 + 5 + 7),          # CE 6/10, MT 0/5, SP 3/7 = 9/22 (40.9%)
    "Const./Adm./Civil/Penal":   (10 + 6 + 11,     12 + 8 + 25),         # CE 10/12, MT 6/8, SP 11/25 = 27/45 (60.0%)
    "Mat. Fin./Estat./RLM":      (10 + 8 + 10,     12 + 12 + 15),        # CE 10/12, MT 8/12, SP 10/15 = 28/39 (71.8%)
    "Cont. Geral e Pública":     (7 + 8 + 15,      10 + 10 + 15),        # CE 7/10, MT 8/10, SP 15/15 = 30/35 (85.7%)
    "Língua Portuguesa":         (6 + 10 + 24,     10 + 10 + 30),        # CE 6/10, MT 10/10, SP 24/30 = 40/50 (80.0%)
    "Adm. e Governança":         (9 + 12,          10 + 15),             # CE 9/10, SP 12/15 = 21/25 (84.0%)
    "Direito Financeiro":        (6,               8),                   # CE 6/8 (75.0%)
    "Auditoria":                 (8 + 9 + 9,       8 + 10 + 10),         # CE 8/8, MT 9/10, SP 9/10 = 26/28 (92.9%)
}

META = 0.85
ETA_DIARIO = 0.75   # desconto da taxa de treino no Diario em relação ao estresse de prova real
K_PRIOR = 15.0      # força do prior estrutural no bloco
M0_DIRICHLET = 25.0 # força do prior VINTEUM (em questões equivalentes) na distribuição de tópicos

# Tempo estimado por ação (minutos), conforme MIN_ACAO do plano-dia.py
TEMPO_ACAO = {"ler": 20.0, "questoes": 25.0, "revisar": 12.0, None: 20.0}


def calcular_blocos_combinados(hoje):
    cads, blocos_diario, por_bloco_d, notas_d, _, _, media_d = fs.calcular(hoje)
    # Soma global das provas reais
    tot_p = sum(t for _, t in PROVAS_REAIS_BLOCO.values())
    ac_p = sum(a for a, _ in PROVAS_REAIS_BLOCO.values())
    media_provas = ac_p / tot_p if tot_p else 0.70

    comparativo = []
    for b, pts in fs.PONTOS.items():
        bd = por_bloco_d[b]
        qd, ad = bd["questoes"], (bd["acerto_bruto"] * bd["questoes"] if bd["acerto_bruto"] is not None else 0.0)
        ap, tp = PROVAS_REAIS_BLOCO.get(b, (0, 0))
        pct_prova = (ap / tp) if tp > 0 else None

        # Modelo Beta-Binomial integrando Provas Reais (peso 1.0) + Diario 30d (peso ETA_DIARIO) + Prior Geral
        num = K_PRIOR * media_provas + ap + ETA_DIARIO * ad
        den = K_PRIOR + tp + ETA_DIARIO * qd
        theta_post = num / den
        ev_combinado = pts * max(0.0, META - theta_post)
        delta_ev = ev_combinado - bd["ganho"]

        comparativo.append({
            "bloco": b,
            "pontos": pts,
            "provas_a": ap,
            "provas_t": tp,
            "pct_prova": pct_prova,
            "diario_t": qd,
            "pct_diario_bruto": bd["acerto_bruto"],
            "theta_diario_suav": bd["acerto"],
            "theta_bayes": theta_post,
            "ganho_diario": bd["ganho"],
            "ganho_bayes": ev_combinado,
            "delta_ganho": delta_ev,
        })
    comparativo.sort(key=lambda x: -x["ganho_bayes"])
    return comparativo, por_bloco_d


def contar_provas_fcc_por_heading():
    """Retorna {(nota_norm, head_norm): {'fcc': n_fcc, 'outras': n_outras, 'score_rec': float}}."""
    rows = list(pr.linhas_registro(pr.PASTA))
    out = defaultdict(lambda: {"fcc": 0, "outras": 0, "score_rec": 0.0, "provas_fcc": set()})
    for r in rows:
        if not pr.valida(r):
            continue
        k = (norm(r["nota"]), norm(r["heading"]))
        eh_fcc = r["prova"].upper().startswith("FCC")
        if eh_fcc:
            out[k]["fcc"] += 1
            out[k]["provas_fcc"].add(r["prova"])
            out[k]["score_rec"] += 1.0
        else:
            out[k]["outras"] += 1
            out[k]["score_rec"] += 0.25
    return out


def ranking_subtopicos_ev(hoje, comp_por_bloco):
    """Calcula os pontos em jogo de cada subtópico de MATERIAS/ e SEFAZ RS/ combinando Dirichlet-Multinomial + Beta-Binomial."""
    cadernos = pd.ler_cadernos()
    rec_map = contar_provas_fcc_por_heading()

    fluencia = [s for s, _ in pd.FLUENCIA]
    stems = [s for s in pd.stems_materias() if s not in fluencia]
    nota_rs = "P2 - Legislação Tributária Estadual (RS)"
    if pd.existe_nota(nota_rs) and nota_rs not in stems:
        stems.append(nota_rs)
    grupos = [(s, [(s, None)], s) for s in stems]
    grupos.append(("P2 - Fluência de Dados BD", list(pd.FLUENCIA), fluencia[0]))

    subtopicos = []
    for nome_mat, pares, ref in grupos:
        try:
            unidades = pd.analisar(pares, cadernos, hoje)
        except Exception:
            continue
        if not unidades:
            continue

        bloco_nome = fs.NOTA_BLOCO.get(nome_mat, "Direito Tributário")
        b_info = comp_por_bloco.get(bloco_nome)
        pts_bloco = b_info["pontos"] if b_info else 10
        theta_bloco = b_info["theta_bayes"] if b_info else 0.70

        # Renormaliza pesos VINTEUM dentro da matéria e aplica Dirichlet-Multinomial com recorrência FCC
        soma_w = sum(max(u.peso or 1.0, 0.5) for u in unidades) or 1.0
        alphas_post = []
        recs_u = []
        for u in unidades:
            w_norm = max(u.peso or 1.0, 0.5) / soma_w
            alpha_0 = M0_DIRICHLET * w_norm
            rec_info = {"fcc": 0, "outras": 0, "score_rec": 0.0}
            if u.heading:
                n_obj, idx_h, nv_h, txt_h = u.heading
                chave_h = (norm(n_obj.stem), norm(txt_h))
                rec_info = rec_map.get(chave_h, rec_info)
            alpha_post = alpha_0 + rec_info["score_rec"]
            alphas_post.append(alpha_post)
            recs_u.append(rec_info)

        soma_alpha_post = sum(alphas_post) or 1.0

        for u, alpha_p, rec_info in zip(unidades, alphas_post, recs_u):
            pi_post = alpha_p / soma_alpha_post
            pts_topico = pts_bloco * pi_post
            dom_u = u.dom or 0

            # Domínio Beta-Binomial do subtópico
            # Ancora no theta_bloco + domínio VINTEUM (dom_u/5) + ocorrências de cadernos do tópico
            prior_u = (theta_bloco * 0.6 + (dom_u / 5.0) * 0.4) if dom_u > 0 else (theta_bloco * 0.85)
            ac_u, tot_u = 0.0, 0.0
            for _d, erro, pct, _c in u.ocorrencias:
                if pct is not None:
                    tot_u += 1.0
                    ac_u += pct
                elif erro is False:
                    tot_u += 1.0
                    ac_u += 1.0
                elif erro is True:
                    tot_u += 1.0
                    ac_u += 0.4
            theta_u = (3.0 * prior_u + ac_u) / (3.0 + tot_u)

            r = pd.classificar(u, hoje)
            acao, _, razoes = r if r else (None, 0.0, [])
            t_min = TEMPO_ACAO.get(acao, 20.0)
            # Se já está em dia, revisão rápida de manutenção tem retorno menor
            fator_acao = 1.0 if acao in ("ler", "questoes", "revisar") else 0.35
            lacuna = max(0.0, META - theta_u)
            ev_abs = pts_topico * lacuna * fator_acao   # pontos em jogo: teto do que o tópico ainda pode render

            subtopicos.append({
                "materia": fs.nome_curto(nome_mat),
                "bloco": bloco_nome,
                "topico": u.topico,
                "heading": u.heading[3] if u.heading else "(sem heading)",
                "acao": acao or "manutencao",
                "tempo_min": t_min,
                "peso_vinteum_pct": (max(u.peso or 1.0, 0.5) / soma_w) * 100.0,
                "pi_post_pct": pi_post * 100.0,
                "q_fcc": rec_info["fcc"],
                "theta_u": theta_u,
                "pts_topico": pts_topico,
                "ev_abs": ev_abs,
                "motivo": razoes[0] if razoes else "manutenção",
            })

    subtopicos.sort(key=lambda x: -x["ev_abs"])
    return subtopicos


def main():
    ap = argparse.ArgumentParser(description="Previsão Bayesiana de Temas e Pontos em Jogo")
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--data", help="AAAA-MM-DD")
    args = ap.parse_args()
    hoje = date.fromisoformat(args.data) if args.data else date.today()

    comp, _ = calcular_blocos_combinados(hoje)
    comp_por_bloco = {c["bloco"]: c for c in comp}

    print("=========================================================================================================")
    tp = sum(t for _, t in PROVAS_REAIS_BLOCO.values())
    print(f"1. GANHO POTENCIAL: SÓ DIARIO (30d) vs. MODELO BAYESIANO ({tp}q de provas FCC de outros estados + Diario 30d)")
    print("   Ranking relativo, não previsão: no PY/analise-backtest.py o theta bayesiano empata com a média de 30 dias")
    print("   do plano (não ganha). Legislação Tributária usa só o Diario (as provas são de outros estados).")
    print("=========================================================================================================")
    print(f"  {'#':2s} | {'Bloco':26s} | {'Pts':3s} | {'Provas FCC':13s} | {'Diario (30d)':13s} | {'Theta Bayes':11s} | {'EV Diario':9s} | {'EV Bayes':8s} | {'Delta'}")
    print("  " + "-" * 105)
    for i, c in enumerate(comp, 1):
        p_str = f"{c['provas_a']}/{c['provas_t']} ({100*c['pct_prova']:.0f}%)" if c["pct_prova"] is not None else "—"
        d_str = f"{c['diario_t']}q ({100*c['pct_diario_bruto']:.0f}%)" if c["pct_diario_bruto"] is not None else "0q (—)"
        tb_str = f"{100*c['theta_bayes']:5.1f}%"
        delta_s = f"{c['delta_ganho']:+5.2f}"
        print(f"  {i:2d} | {c['bloco']:26s} | {c['pontos']:3d} | {p_str:13s} | {d_str:13s} | {tb_str:11s} | {c['ganho_diario']:9.2f} | {c['ganho_bayes']:8.2f} | {delta_s}")

    subs = ranking_subtopicos_ev(hoje, comp_por_bloco)
    print("\n=========================================================================================================")
    print(f"2. TOP {args.top} SUBTÓPICOS POR PONTOS EM JOGO (pts do tópico × lacuna até 85% — Dirichlet + Beta-Binomial)")
    print("   Teto do que o tópico ainda pode render, não ganho por hora. Q.FCC = 0 quer dizer que a recorrência")
    print("   FCC não achou o heading: a posição veio só do peso VINTEUM.")
    print("=========================================================================================================")
    print(f"  {'#':2s} | {'Matéria':24s} | {'Subtópico (VINTEUM / Heading)':36s} | {'Ação':8s} | {'min':3s} | {'Q.FCC':5s} | {'Pi%':5s} | {'Dom%':5s} | {'Em jogo'}")
    print("  " + "-" * 112)
    for i, s in enumerate(subs[:args.top], 1):
        top_curto = s["topico"][:36]
        print(f"  {i:2d} | {s['materia'][:24]:24s} | {top_curto:36s} | {s['acao']:8s} | {s['tempo_min']:3.0f} | {s['q_fcc']:5d} | {s['pi_post_pct']:4.1f}% | {100*s['theta_u']:4.0f}% | {s['ev_abs']:5.2f} pts")


if __name__ == "__main__":
    main()
