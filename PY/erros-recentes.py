#!/usr/bin/env python3
"""Perfil do erro de um caderno de erros, para a skill /treino.

Uso:
  python3 PY/erros-recentes.py "<caderno de erros>.md" [--dias N]

Imprime os "Pontos Cegos" do caderno e uma linha por entrada de
"💭 Dúvidas respondidas": data, tema, o que foi marcado × gabarito e a
natureza do item quando é Certo/Errado — LITERAL (gabarito Certo: o item era
cópia da lei) ou TROCADO (gabarito Errado: um detalhe foi trocado).
Fecha com a contagem LITERAL × TROCADO, que mostra em que direção o erro
acontece.
"""
import re
import sys
from datetime import date, timedelta

ANO = 2026


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    caminho = args[0]
    dias = None
    if "--dias" in args:
        dias = int(args[args.index("--dias") + 1])
    corte = date.today() - timedelta(days=dias) if dias else None

    linhas = open(caminho, encoding="utf-8").read().split("\n")

    print("== PONTOS CEGOS ==")
    dentro = False
    for l in linhas:
        if l.startswith("## 🎯"):
            dentro = True
            continue
        if dentro and (l.startswith("## ") or l.strip() == "---"):
            break
        if dentro and l.startswith("- ") and len(l.strip()) > 2:
            print(l[:260])

    print("\n== ENTRADAS ==")
    entradas = []
    atual = None
    for l in linhas:
        m = re.match(r"^>(?: >)* \[!question\]- (\d{2})/(\d{2})\b(.*)", l)
        if m:
            atual = {"dia": int(m.group(1)), "mes": int(m.group(2)),
                     "titulo": m.group(3), "marquei": "", "gab": "", "nat": ""}
            entradas.append(atual)
            continue
        if atual is None:
            continue
        mm = re.search(r"\*\*Marquei:\*\*\s*(.+?)\s*·\s*\*\*Gabarito:\*\*\s*(.+)$", l)
        if mm and not atual["marquei"]:
            atual["marquei"] = re.sub(r"[🟥🟩]\s*", "", mm.group(1)).strip()
            atual["gab"] = re.sub(r"[🟥🟩]\s*", "", mm.group(2)).strip()
            g = atual["gab"].lower()
            if g.startswith("certo"):
                atual["nat"] = "LITERAL"
            elif g.startswith("errado"):
                atual["nat"] = "TROCADO"

    lit = tro = 0
    for e in entradas:
        try:
            d = date(ANO, e["mes"], e["dia"])
        except ValueError:
            continue
        if corte and d < corte:
            continue
        tema = e["titulo"].split("—")[-1].strip()[:90]
        nat = e["nat"] or "múltipla/outro"
        lit += e["nat"] == "LITERAL"
        tro += e["nat"] == "TROCADO"
        print(f"{e['dia']:02d}/{e['mes']:02d} | {nat:14s} | marquei {e['marquei'] or '?':16s} gab {e['gab'] or '?':16s} | {tema}")

    print(f"\n== C/E: {lit} LITERAL (gab. Certo) · {tro} TROCADO (gab. Errado) ==")
    print("   LITERAL alto = desconfia de item que é cópia da lei; TROCADO alto = não compara o detalhe.")


if __name__ == "__main__":
    main()
