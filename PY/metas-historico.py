#!/usr/bin/env python3
"""
Histórico de metas: uma linha por semana com a meta que o fechamento gravou e o que foi feito,
em Painel/Histórico de metas.md. É a série "meta × feito" para ajustar a carga semana a semana.

    python3 PY/metas-historico.py            # regera a nota
    python3 PY/metas-historico.py --dry      # só imprime
    python3 PY/metas-historico.py --hoje 2026-12-06

O PY/fechamento-semana.py roda este script depois de gravar o fechamento. A nota é derivada:
não edite à mão (regerar sobrescreve).

De onde vem cada coluna (nada é estimado):
  Meta de questões, Meta de headings novos
        `meta_semana` do bloco json do Painel/Fechamento da semana.md. As metas de semanas
        passadas ficam guardadas no bloco json desta própria nota; na primeira vez, e se faltar
        alguma, vêm das versões antigas do fechamento no git (desde 14/11/2026 há meta).
  Feitas, Acerto
        soma de `total` e `acertos` das notas de Questoes/Diario/ (tipo: caderno) com `data` na
        semana (segunda a domingo), como o card "Questões na semana" do 00 INÍCIO.
  Headings de 1º treino
        headings que aparecem pela primeira vez no log da /aula (Questoes/Aula/) naquela semana.
        É uma aproximação da meta de headings novos, que conta só headings com texto das notas da grade.
  Dias com estudo
        dias da semana com pelo menos uma nota no Diario.
"""
import argparse
import importlib.util
import json
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FECHAMENTO = RAIZ / "Painel" / "Fechamento da semana.md"
SAIDA = RAIZ / "Painel" / "Histórico de metas.md"
DIARIO = RAIZ / "Questoes" / "Diario"
DESDE = date(2026, 11, 14)  # primeira meta do cofre (antes era a do Guruja)

_spec = importlib.util.spec_from_file_location("rv", RAIZ / "PY" / "revisao-vespera.py")
rv = importlib.util.module_from_spec(_spec)
sys.modules["rv"] = rv
_spec.loader.exec_module(rv)


def json_da_nota(texto):
    m = re.search(r"```json\n(.*?)\n```", texto, re.S)
    try:
        return json.loads(m.group(1)) if m else None
    except json.JSONDecodeError:
        return None


def meta_de(dados):
    """{'semana': iso, 'questoes': n, 'novos': n, 'blocos': {bloco: questoes}} ou None."""
    if not dados or not dados.get("meta_semana") or not dados.get("semana_inicio"):
        return None
    ms = dados["meta_semana"]
    return {"semana": dados["semana_inicio"], "gerado_em": dados.get("gerado_em", ""),
            "questoes": ms.get("total", 0), "novos": ms.get("novos", 0),
            "blocos": {b: v.get("questoes", 0) for b, v in ms.get("blocos", {}).items()}}


def metas_do_git():
    """Metas das versões antigas do fechamento (a mais nova de cada semana vence)."""
    rel = str(FECHAMENTO.relative_to(RAIZ))
    try:
        hs = subprocess.run(["git", "log", "--format=%H", "--", rel], cwd=RAIZ, capture_output=True,
                            text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return {}
    out = {}
    for h in reversed(hs):  # do mais velho ao mais novo
        r = subprocess.run(["git", "show", f"{h}:{rel}"], cwd=RAIZ, capture_output=True, text=True)
        m = meta_de(json_da_nota(r.stdout)) if r.returncode == 0 else None
        if m:
            out[m["semana"]] = m
    return out


def frontmatter(f):
    t = f.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---", t, re.S)
    fm = {}
    for l in (m.group(1).splitlines() if m else []):
        if ":" in l and not l.startswith(" "):
            k, v = l.split(":", 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm


def ler_diario():
    out = []
    for f in DIARIO.glob("*.md"):
        fm = frontmatter(f)
        if fm.get("tipo") != "caderno":
            continue
        try:
            d = date.fromisoformat(fm.get("data", "")[:10])
        except ValueError:
            continue
        num = lambda k: int(float(fm.get(k) or 0)) if re.match(r"^\d+(\.\d+)?$", fm.get(k) or "") else 0
        out.append((d, num("total"), num("acertos")))
    return out


def primeiros_treinos():
    """{(nota, heading): data do primeiro item no log da /aula}."""
    prim = {}
    for r in rv.indexar_aula():
        try:
            d = date.fromisoformat(r["arq"][:10])
        except ValueError:
            continue
        k = (r["nota"], r["head"])
        if k not in prim or d < prim[k]:
            prim[k] = d
    return prim


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hoje", default=None)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.hoje) if a.hoje else date.today()

    metas = {}
    if SAIDA.exists():
        for m in (json_da_nota(SAIDA.read_text(encoding="utf-8")) or {}).get("metas", []):
            metas[m["semana"]] = m
    for s, m in metas_do_git().items():
        metas.setdefault(s, m)
    atual = meta_de(json_da_nota(FECHAMENTO.read_text(encoding="utf-8"))) if FECHAMENTO.exists() else None
    if atual:
        metas[atual["semana"]] = atual  # o fechamento vigente sempre vence

    diario = ler_diario()
    prim = primeiros_treinos()
    linhas = []
    for s in sorted(metas, reverse=True):
        m = metas[s]
        seg = date.fromisoformat(s)
        dom = seg + timedelta(days=6)
        if seg > hoje:
            continue  # meta de semana que ainda não começou: entra quando começar
        sem = [x for x in diario if seg <= x[0] <= dom]
        feitas, acertos = sum(x[1] for x in sem), sum(x[2] for x in sem)
        novos = sum(1 for d in prim.values() if seg <= d <= dom)
        dias = len({x[0] for x in sem})
        estado = "em andamento" if dom >= hoje else "fechada"
        pct = f"{feitas / m['questoes']:.0%}" if m["questoes"] else "—"
        ac = f"{acertos / feitas:.0%}" if feitas else "—"
        linhas.append(f"| {seg:%d/%m} a {dom:%d/%m} | {estado} | {m['questoes']} | {feitas} | {pct} | {ac} | "
                      f"{m['novos']} | {novos} | {dias} |")

    dados = {"versao": 1, "gerado_em": hoje.isoformat(),
             "metas": [metas[s] for s in sorted(metas)]}
    L = ["---", "tipo: historico-metas", f"gerado_em: {hoje.isoformat()}", "---",
         "# Histórico de metas", "",
         "Uma linha por semana: a meta que o [[Fechamento da semana]] gravou e o que foi feito. "
         "Gerado por `PY/metas-historico.py` (o fechamento roda o script sozinho); não edite à mão.", "",
         "| Semana | Situação | Meta de questões | Feitas | % da meta | Acerto | Meta de headings novos | "
         "Headings de 1º treino | Dias com estudo |",
         "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"] + (linhas or ["| — | sem meta gravada | | | | | | | |"]) + [
         "",
         "> [!info]- De onde vêm os números",
         "> - **Meta**: `meta_semana` do fechamento daquela semana (existe desde 14/11/2026).",
         "> - **Feitas** e **Acerto**: soma de `total` e `acertos` do Questoes/Diario na semana, de segunda a "
         "domingo (cadernos do TEC e itens da /aula), como o card do 00 INÍCIO.",
         "> - **Headings de 1º treino**: headings que entraram no log da /aula pela primeira vez na semana. "
         "É uma aproximação: a meta conta só headings com texto das notas da grade.",
         "> - Semana **em andamento** ainda muda; o número fica fixo depois do domingo.",
         "",
         "## Dados", "", "Metas guardadas (lidas na próxima regeração; o fechamento só guarda a semana vigente).", "",
         "```json", json.dumps(dados, ensure_ascii=False, indent=1), "```", ""]
    texto = "\n".join(L)
    if a.dry:
        print(texto)
        return
    SAIDA.write_text(texto, encoding="utf-8")
    print(f"Gravado: {SAIDA.relative_to(RAIZ)} · {len(linhas)} semana(s)")


if __name__ == "__main__":
    main()
