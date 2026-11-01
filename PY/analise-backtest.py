#!/usr/bin/env python3
"""
analise-backtest.py — testa, com o próprio Diario, quem prevê melhor o acerto das semanas seguintes.

Para cada data de corte (semanal), cada previsor só vê o que veio antes do corte e chuta o acerto de
cada bloco nos `--horizonte` dias seguintes. Compara com o que aconteceu no TEC e na /aula. Serve para
decidir se uma estimativa nova (ex.: a do PY/analise-ev.py) pode entrar no plano do dia: se ela não
ganha da que o plano já usa, não entra.

    python3 PY/analise-backtest.py                    # janela 30d, horizonte 14d, cortes desde 20/09
    python3 PY/analise-backtest.py --desde 2026-10-01 --horizonte 7

Previsores:
  A  média de 30 dias suavizada para a média geral (K=60): é o que o Ganho potencial e o plano usam
  B  bayesiano da pasta Análise: provas FCC de outros estados + Diario com desconto de 0,75 (sem a LTE de outros estados)
  C  média geral dos 30 dias, igual para todos os blocos
  D  só as provas FCC de outros estados
  E  média bruta do bloco em 30 dias

Limites: o alvo é o acerto em treino (TEC e /aula), não em prova; as janelas de teste se sobrepõem.
Só lê; não grava nada.
"""
import argparse
import importlib.util
import re
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIARIO = RAIZ / "Questoes" / "Diario"


def _mod(nome, arq):
    spec = importlib.util.spec_from_file_location(nome, RAIZ / "PY" / arq)
    m = importlib.util.module_from_spec(spec)
    sys.modules[nome] = m
    spec.loader.exec_module(m)
    return m


def ler_diario():
    """(data, bloco, total, acertos) de cada nota do Diario com frontmatter completo."""
    linhas = []
    for f in DIARIO.glob("*.md"):
        m = re.match(r"---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S)
        if not m:
            continue
        fm = {}
        for l in m.group(1).split("\n"):
            k, _, v = l.partition(":")
            fm[k.strip()] = v.strip().strip('"')
        try:
            linhas.append((date.fromisoformat(fm["data"]), fm["bloco"], int(fm["total"]), int(fm["acertos"])))
        except (KeyError, ValueError):
            continue
    return sorted(linhas)


def somar(linhas, ini, fim):
    agg = defaultdict(lambda: [0, 0])
    for d, b, t, a in linhas:
        if ini <= d < fim:
            agg[b][0] += t
            agg[b][1] += a
    return agg


def main():
    ap = argparse.ArgumentParser(description="Backtest das estimativas de acerto por bloco")
    ap.add_argument("--desde", default="2026-09-20", help="primeira data de corte (AAAA-MM-DD)")
    ap.add_argument("--janela", type=int, default=30, help="dias de histórico antes do corte")
    ap.add_argument("--horizonte", type=int, default=14, help="dias previstos depois do corte")
    ap.add_argument("--min", type=int, default=12, help="questões mínimas do bloco no horizonte")
    args = ap.parse_args()

    ev = _mod("analise_ev", "analise-ev.py")
    provas = ev.PROVAS_REAIS_BLOCO
    media_provas = sum(a for a, _ in provas.values()) / sum(t for _, t in provas.values())

    linhas = ler_diario()
    if not linhas:
        sys.exit("Diario vazio.")
    ultimo = linhas[-1][0]
    corte = date.fromisoformat(args.desde)

    nomes = {"A": "30d suavizada (plano hoje)", "B": "bayesiano da Análise", "C": "média geral 30d",
             "D": "só provas de outros estados", "E": "30d bruta do bloco"}
    erro = defaultdict(lambda: [0.0, 0.0])
    vies_b = defaultdict(lambda: [0.0, 0.0])
    pares = 0
    while corte + timedelta(days=args.horizonte) <= ultimo + timedelta(days=1):
        treino = somar(linhas, corte - timedelta(days=args.janela), corte)
        teste = somar(linhas, corte, corte + timedelta(days=args.horizonte))
        q = sum(v[0] for v in treino.values())
        geral = sum(v[1] for v in treino.values()) / q if q else 0.7
        for b, (tt, ta) in teste.items():
            if tt < args.min:
                continue
            n, a = treino.get(b, (0, 0))
            pa, pt = provas.get(b, (0, 0))
            prev = {
                "A": (60 * geral + a) / (60 + n),
                "B": (15 * media_provas + pa + 0.75 * a) / (15 + pt + 0.75 * n),
                "C": geral,
                "D": pa / pt if pt else media_provas,
                "E": a / n if n else geral,
            }
            real = ta / tt
            for k, p in prev.items():
                erro[k][0] += tt * abs(p - real)
                erro[k][1] += tt
            vies_b[b][0] += tt * (prev["B"] - real)
            vies_b[b][1] += tt
            pares += 1
        corte += timedelta(days=7)

    if not pares:
        sys.exit("Nenhum corte com dados suficientes.")
    print(f"BACKTEST · Diario {linhas[0][0]:%d/%m} a {ultimo:%d/%m} · janela {args.janela}d · "
          f"horizonte {args.horizonte}d · {pares} pares (corte × bloco)\n")
    print("Erro absoluto médio, ponderado pelas questões do horizonte (menor é melhor):")
    for k, (e, w) in sorted(erro.items(), key=lambda x: x[1][0] / x[1][1]):
        print(f"  {k}  {nomes[k]:30s} {100 * e / w:5.2f} p.p.   (n = {int(w)} questões)")
    print("\nViés do bayesiano (previsto − observado; negativo = subestima seu acerto):")
    for b, (e, w) in sorted(vies_b.items(), key=lambda x: x[1][0] / x[1][1]):
        print(f"  {b:28s} {100 * e / w:+6.1f} p.p.   (n = {int(w)})")
    venc = min(erro, key=lambda k: erro[k][0] / erro[k][1])
    print(f"\nVencedor: {venc} ({nomes[venc]}). Estimativa nova só entra no plano se ganhar de A.")


if __name__ == "__main__":
    main()
