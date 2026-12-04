#!/usr/bin/env python3
"""
Sessão de retreino a partir do banco de erros (Erradas/Banco/, gerado pelo PY/erros-banco.py):
os erros que ainda não foram retreinados ou que continuam errados, agrupados por heading, na ordem
em que vale atacar. É a fonte do ramo *retreino* da /revisao.

    python3 PY/erros-retreino.py                       # sessão padrão: 6 headings, todas as matérias
    python3 PY/erros-retreino.py --materia "DIREITO TRIBUTÁRIO" --n 4
    python3 PY/erros-retreino.py --resumo              # só a contagem por matéria (usado no fechamento)
    python3 PY/erros-retreino.py --dias 60             # janela (padrão: 90 dias)

Só lê. Quem entra:
  - `ainda errando` com `volta_em` até hoje (o conceito já voltou na fila e segue errado);
  - `sem retreino` (nenhum acerto no heading depois do erro).
Ordem dos headings: ilusão de saber primeiro, depois mais erros pendentes no heading, depois o erro
mais antigo (o que esfria primeiro). Dentro do heading, do mais antigo para o mais novo.
Ao retreinar, registre os itens no heading listado: o banco é regerado no fim de cada lote e o erro sai
da lista quando houver acerto no heading.
"""
import argparse
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BANCO = RAIZ / "Erradas" / "Banco"


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").lower()
    return "".join(c for c in s if not unicodedata.combining(c)).strip()


def ler_banco():
    out = []
    for f in BANCO.glob("*.md"):
        t = f.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---", t, re.S)
        if not m:
            continue
        fm = {}
        for l in m.group(1).splitlines():
            if ":" in l:
                k, v = l.split(":", 1)
                v = v.strip()
                if v.startswith('"') and v.endswith('"'):
                    v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
                fm[k.strip()] = v
        if fm.get("tipo") != "erro-banco":
            continue
        fm["_nome"] = f.stem
        try:
            fm["_data"] = date.fromisoformat(fm.get("data", ""))
        except ValueError:
            continue
        try:
            fm["_volta"] = date.fromisoformat(fm.get("volta_em", ""))
        except ValueError:
            fm["_volta"] = None
        out.append(fm)
    return out


def pendentes(erros, hoje, dias, materia=None):
    ini = hoje - timedelta(days=dias)
    sel = []
    for e in erros:
        if e["_data"] < ini or (materia and norm(materia) not in norm(e.get("materia", ""))):
            continue
        sit = e.get("situacao", "")
        if sit == "sem retreino" or (sit == "ainda errando" and (e["_volta"] is None or e["_volta"] <= hoje)):
            sel.append(e)
    return sel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--materia")
    ap.add_argument("--n", type=int, default=6, help="headings na sessão")
    ap.add_argument("--dias", type=int, default=90)
    ap.add_argument("--hoje")
    ap.add_argument("--resumo", action="store_true")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.hoje) if a.hoje else date.today()
    if not BANCO.exists():
        sys.exit("Sem Erradas/Banco/: rode python3 PY/erros-banco.py")
    sel = pendentes(ler_banco(), hoje, a.dias, a.materia)

    if a.resumo:
        por = defaultdict(lambda: [0, 0])
        for e in sel:
            por[e.get("materia", "?")][0] += 1
            por[e.get("materia", "?")][1] += e.get("causa") == "ilusão de saber"
        for mat, (n, il) in sorted(por.items(), key=lambda kv: (-kv[1][1], -kv[1][0])):
            print(f"{mat}\t{n}\t{il}")
        return

    grupos = defaultdict(list)
    for e in sel:
        grupos[(e.get("nota", ""), e.get("secao", "")) if e.get("nota") else ("", e["_nome"])].append(e)

    def chave(item):
        (_, _), es = item
        ilusao = sum(e.get("causa") == "ilusão de saber" for e in es)
        return (-ilusao, -len(es), min(e["_data"] for e in es))

    ordem = sorted(grupos.items(), key=chave)
    filtro = f" · {a.materia}" if a.materia else ""
    print(f"RETREINO — {hoje:%d/%m/%Y}{filtro} · {len(sel)} erro(s) pendente(s) em {len(grupos)} heading(s) "
          f"(últimos {a.dias} dias) · sessão com os {min(a.n, len(ordem))} primeiros")
    if not ordem:
        print("Nada pendente: todo erro da janela já foi retreinado.")
        return
    for i, ((nota, secao), es) in enumerate(ordem[:a.n], 1):
        es.sort(key=lambda e: e["_data"])
        ilusao = sum(e.get("causa") == "ilusão de saber" for e in es)
        alvo = f"[[{nota}#{secao}]]" if nota else "(sem heading na entrada)"
        print(f"\n{i}. {alvo} — {len(es)} erro(s)" + (f", {ilusao} ilusão(ões) de saber" if ilusao else ""))
        for e in es:
            mg = f" · marcou {e['marquei']}, gab {e['gab']}" if e.get("gab") else ""
            causa = f" · {e['causa']}" if e.get("causa") else ""
            print(f"   - {e['_data']:%d/%m} {e.get('situacao')}{causa}{mg} — {e.get('tema') or e.get('conceito')}")
    if len(ordem) > a.n:
        print(f"\n(+{len(ordem) - a.n} heading(s) com erro pendente fora desta sessão)")


if __name__ == "__main__":
    main()
