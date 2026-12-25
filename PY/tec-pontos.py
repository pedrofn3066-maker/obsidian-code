#!/usr/bin/env python3
"""
Resume um JSON de caderno do TEC (tec-caderno-*.json, do favorito 📚, ou
tec-erradas-*.json, do 📥) em texto curto, agrupado por assunto, para a skill
/absorver-caderno achar os "pontos cobrados" sem despejar o JSON no contexto.

    python3 PY/tec-pontos.py                       # o tec-caderno-*.json mais novo de ~/Downloads
    python3 PY/tec-pontos.py <json> [--status errou,sem_resposta] [--tudo] [--questoes 31-40] [--max 220]

Padrão: só errou e sem_resposta (acertou limpo e anulada ficam de fora; --tudo traz
todas). Marca [no ERRO] quando a questão já tem entrada própria em Erradas/ERRO *.md, para não
duplicar o que o /tec-erros gravou, e [só citada no ERRO] quando outra entrada só a menciona. Só lê: não escreve nada.
"""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from tec_gabarito import gabarito
from vigencia import faixa


def achar_json():
    arqs = sorted((Path.home() / "Downloads").glob("tec-caderno-*.json"),
                  key=lambda p: p.stat().st_mtime, reverse=True)
    if not arqs:
        sys.exit("nenhum tec-caderno-*.json em ~/Downloads; passe o caminho")
    return arqs[0]


def carregar(caminho):
    """Devolve (nome, data, parcial, questoes) nos dois formatos de JSON."""
    dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    if isinstance(dados, dict):
        return dados.get("caderno"), dados.get("data"), bool(dados.get("parcial")), dados.get("questoes", [])
    nome = " + ".join(str(c.get("caderno")) for c in dados)
    qs = []
    for c in dados:
        for q in c.get("questoesErradas", []):
            qs.append({**q, "status": "errou", "numero": len(qs) + 1})
    return nome, dados[0].get("data") if dados else None, False, qs


def ids_no_erro():
    """(com entrada própria, só citados). Entrada própria = o ID está no título `[!question]`; citação em outra
    entrada não conta como registro (até 25/12/2026 contava, e a #2778688 ficou sem entrada)."""
    proprios, citados = set(), set()
    for f in Path("Erradas").glob("ERRO *.md"):
        for l in f.read_text(encoding="utf-8").splitlines():
            (proprios if "[!question]" in l else citados).update(re.findall(r"#(\d{5,})", l))
    return proprios, citados - proprios


def corta(t, n):
    t = re.sub(r"\s+", " ", t or "").strip()
    return t if len(t) <= n else t[: n - 1] + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json", nargs="?")
    ap.add_argument("--status", default="errou,sem_resposta")
    ap.add_argument("--tudo", action="store_true")
    ap.add_argument("--questoes", help="turno: só estas questões (31-40 ou 16-20,25)")
    ap.add_argument("--max", type=int, default=220)
    a = ap.parse_args()

    caminho = a.json or achar_json()
    nome, data, parcial, questoes = carregar(caminho)
    ja, citados = ids_no_erro()
    turno = faixa(a.questoes)
    if turno:
        questoes = [q for q in questoes if int(q.get("numero") or 0) in turno]
    print(f"# {nome} ({data}) — {len(questoes)} questões" + (" — PARCIAL" if parcial else ""))
    print(f"arquivo: {caminho}")
    print("status:", ", ".join(f"{k} {v}" for k, v in Counter(q.get("status") for q in questoes).most_common()))
    print("bancas:", ", ".join(f"{k} {v}" for k, v in Counter(q.get("banca") for q in questoes).most_common()))

    quer = set(a.status.split(","))
    grupos = defaultdict(list)
    for q in questoes:
        if a.tudo or q.get("status") in quer:
            grupos[q.get("assunto") or "(sem assunto)"].append(q)

    for assunto, qs in sorted(grupos.items(), key=lambda kv: -len(kv[1])):
        print(f"\n## {assunto} ({len(qs)}) — {qs[0].get('materia')}")
        for q in qs:
            alts = q.get("alternativas", [])
            certa = next((x for x in alts if x.get("correta")), None)
            marc = next((x for x in alts if x.get("marcada")), None)
            conc = q.get("concurso") or {}
            cab = f"- n{q.get('numero')} #{q.get('idQuestao')} {q.get('status')} · {q.get('banca')} {conc.get('cargo') or ''} {conc.get('ano') or ''}"
            cab += f" · comentário {str((q.get('professor') or {}).get('data') or 'sem')[:7]}"
            if str(q.get("idQuestao")) in ja:
                cab += " [no ERRO]"
            elif str(q.get("idQuestao")) in citados:
                cab += " [só citada no ERRO: confira se tem entrada própria]"
            print(cab)
            print(f"  enun: {corta(q.get('enunciado'), a.max)}")
            if certa:
                print(f"  certa {certa['letra']}: {corta(certa['texto'], a.max)}")
            if marc and marc is not certa:
                print(f"  marcou {marc['letra']}: {corta(marc['texto'], a.max)}")
            if not certa:
                print(f"  gabarito do comentário: {gabarito(q)}")
            if q.get("comentario"):
                print(f"  coment: {corta(q['comentario'], a.max * 2)}")
            if q.get("anotacao"):
                print(f"  anotação: {corta(q['anotacao'], a.max)}")


if __name__ == "__main__":
    main()
