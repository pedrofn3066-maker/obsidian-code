#!/usr/bin/env python3
"""
tec-receita.py — "receita de caderno" do dia: para cada item de "Fazer questões"
do Plano do dia, o nó do TEC (com link), a meta de questões e se o nó serve ou é
largo demais para o heading.

    python3 PY/tec-receita.py                  # hoje
    python3 PY/tec-receita.py --data 2026-10-08

Lê o mesmo plano que PY/plano-dia.py (importa a função plano()), então os itens,
a ordem e o casamento com a árvore do TEC são os do Plano do dia. Só imprime:
não grava nada no cofre e não toca na conta do TEC.

Confiança no nó (compara só palavras: o script NÃO entende o conteúdo do nó):
  provável    o nome do nó cobre ≥ 75% das palavras do heading e não parece de outra esfera.
  aproximado  cobre menos, ou o nó parece de outra esfera (ex.: "(RS)" num heading federal).
              Confira o nó no TEC antes de montar: pode trazer questões de outro tema.
              Alternativa: caderno grande (ex.: Guruja) filtrado por heading
              (PY/tec-caderno-html.py).
  sem nó      nada casou: filtre por palavra-chave ou use caderno grande.
"""
import argparse
import importlib.util
import re
from datetime import date
from pathlib import Path

_spec = importlib.util.spec_from_file_location("plano_dia", Path(__file__).with_name("plano-dia.py"))
pd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pd)

LIMIAR_PROVAVEL = 0.75  # fração das palavras do heading que o nome do nó precisa cobrir
RE_UF = re.compile(r"\((AC|AL|AP|AM|BA|CE|DF|ES|GO|MA|MT|MS|MG|PA|PB|PR|PE|PI|RJ|RN|RS|RO|RR|SC|SP|SE|TO)\)")
BANCAS_SANTOS = "IBAM primeiro; complete com FCC, CEBRASPE e FGV"
BANCAS_BA = "FCC, CEBRASPE, VUNESP e FGV"


def cobertura(alvo, no_nome):
    """Fração das palavras do heading (sem números) presentes no nome do nó."""
    a = {w for w in pd.tokens(alvo, False) if not w.isdigit()}
    c = {w for w in pd.tokens(no_nome, False) if not w.isdigit()}
    return len(a & c) / len(a) if a else 0.0


def classificar_no(u, no):
    if not no:
        return "sem nó", 0.0, ""
    alvos = [t for t in (u.heading_txt(), u.topico) if t]
    cob = max((cobertura(t, no["nome"]) for t in alvos), default=0.0)
    outra_esfera = bool(RE_UF.search(no["nome"])) and not any(RE_UF.search(t) for t in alvos)
    if outra_esfera:
        return "aproximado", cob, "nó de outra esfera (UF no nome)"
    return ("provável" if cob >= LIMIAR_PROVAVEL else "aproximado"), cob, ""


def main():
    ap = argparse.ArgumentParser(description="Receita de caderno do dia.")
    ap.add_argument("--data", help="AAAA-MM-DD (padrão: hoje)")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.data) if a.data else date.today()
    p = pd.plano(hoje)

    print(f"RECEITA DE CADERNOS — {p['dia']}, {hoje:%d/%m/%Y}")
    faixa = [int(x) for x in re.findall(r"\d+", str(pd.QUESTOES_POR_ITEM))] or [10]
    lo, hi = faixa[0], faixa[-1]
    n_itens = 0
    vistos = set()
    for s in p["slots"]:
        itens = [(u, extra) for acao, its in s["secoes"] if acao == "questoes"
                 for u, _razoes, extra in its]
        if not itens:
            continue
        santos = bool(s.get("edital"))
        print(f"\n{s['slot']} · {s['min']} min · {s['rotulo']}")
        print(f"  bancas (sugestão): {BANCAS_SANTOS if santos else BANCAS_BA}")
        for k, (u, extra) in enumerate(itens, 1):
            no = extra.get("tec")
            veredito, cob, aviso = classificar_no(u, no)
            repetido = u.topico in vistos
            vistos.add(u.topico)
            n_itens += 0 if repetido else 1
            print(f"  {k}. {u.topico}  [{u.nota_exibida().stem}]" + ("  (repete slot anterior)" if repetido else ""))
            if no:
                q = f" · {no['n']:,} questões".replace(",", ".") if no["n"] is not None else ""
                print(f"     nó do TEC ({veredito}, cobre {cob:.0%} das palavras do heading"
                      + (f"; {aviso}" if aviso else "") + "): "
                      f"{no['hier'] + ' ' if no['hier'] else ''}{no['nome']}{q}")
                print(f"     link: {no['url']}")
            else:
                print("     nó do TEC: nenhum casou — filtre por palavra-chave ou use caderno grande")
            if u.tec_link:
                print(f"     link do assunto já anotado no heading: {u.tec_link}")
            print(f"     meta: ~{pd.QUESTOES_POR_ITEM} questões · "
                  + ("monte por esse nó" if veredito == "provável"
                     else "confira o nó antes; ou caderno grande + HTML por heading"))
    print(f"\nTotal sugerido: {n_itens * lo}–{n_itens * hi} questões em {n_itens} item(ns) distinto(s).")


if __name__ == "__main__":
    main()
