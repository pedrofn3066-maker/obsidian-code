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
  Simulado
        itens de lote `SM…` (o /simulado) no log da /aula na semana. A grade prevê o simulado FCC
        de domingo; semana fechada sem nenhum vira aviso na sugestão do fechamento.

A sugestão (função `sugestao`, chamada pelo fechamento) também traz a calibração da marca de
confiança dos últimos 7 dias de log (acerto com `!`, com `?` e quanto ficou sem marca).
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


def carregar_metas():
    metas = {}
    if SAIDA.exists():
        for m in (json_da_nota(SAIDA.read_text(encoding="utf-8")) or {}).get("metas", []):
            metas[m["semana"]] = m
    for s, m in metas_do_git().items():
        metas.setdefault(s, m)
    atual = meta_de(json_da_nota(FECHAMENTO.read_text(encoding="utf-8"))) if FECHAMENTO.exists() else None
    if atual:
        metas[atual["semana"]] = atual  # o fechamento vigente sempre vence
    return metas


def itens_aula():
    """[(data, lote, conf, res)] de todas as linhas do log da /aula."""
    out = []
    for r in rv.indexar_aula():
        try:
            out.append((date.fromisoformat(r["arq"][:10]), r["lote"], r.get("conf", ""), r["res"]))
        except ValueError:
            continue
    return out


def calibracao(hoje, dias=7, itens=None):
    """Linhas de markdown com o acerto por marca de confiança nos últimos `dias` de log."""
    ini = hoje - timedelta(days=dias - 1)
    its = [x for x in (itens if itens is not None else itens_aula()) if ini <= x[0] <= hoje]
    if not its:
        return [f"- **Calibração:** nenhum item no log da /aula de {ini:%d/%m} a {hoje:%d/%m}."]
    grupos = {"!": [], "?": [], "": []}
    for _, _, conf, res in its:
        grupos["!" if "!" in conf else "?" if "?" in conf else ""].append(res == "certa")
    def fmt(g, nome):
        v = grupos[g]
        return f"{nome} {sum(v)}/{len(v)} ({sum(v) / len(v):.0%})" if v else f"{nome} —"
    ilus = sum(1 for ok in grupos["!"] if not ok)
    L = [f"- **Calibração ({ini:%d/%m} a {hoje:%d/%m}, {len(its)} itens):** {fmt('!', 'certeza')}; "
         f"{fmt('?', 'sem certeza')}; {len(grupos[''])} sem marca ({len(grupos['']) / len(its):.0%})."]
    cert = grupos["!"]
    if len(cert) >= 10 and sum(cert) / len(cert) < 0.9:
        L.append(f"  - A certeza acertou menos de 90%: {ilus} ilusão(ões) de saber. `python3 PY/aula-fila.py --calibracao` "
                 "mostra quais; elas vão primeiro na `/revisao`.")
    duv = grupos["?"]
    if len(duv) >= 10 and sum(duv) / len(duv) > 0.8:
        L.append("  - O `?` acertou mais de 80%: você sabe mais do que acha nesses itens; pode marcar `!` com menos receio.")
    if len(grupos[""]) / len(its) > 0.2:
        L.append("  - Mais de 20% das respostas sem marca: marque `!` ou `?` em todas, senão a calibração não mede.")
    return L


def semanas(metas, hoje):
    """Uma entrada por semana já começada, da mais nova para a mais velha."""
    diario = ler_diario()
    prim = primeiros_treinos()
    aula = itens_aula()
    out = []
    for s in sorted(metas, reverse=True):
        m = metas[s]
        seg = date.fromisoformat(s)
        dom = seg + timedelta(days=6)
        if seg > hoje:
            continue  # meta de semana que ainda não começou: entra quando começar
        sem = [x for x in diario if seg <= x[0] <= dom]
        out.append({"seg": seg, "dom": dom, "meta": m["questoes"], "meta_novos": m["novos"],
                    "feitas": sum(x[1] for x in sem), "acertos": sum(x[2] for x in sem),
                    "novos": sum(1 for d in prim.values() if seg <= d <= dom),
                    "dias": len({x[0] for x in sem}), "fechada": dom < hoje,
                    "simulado": sum(1 for d, lote, _, _ in aula if seg <= d <= dom and re.match(r"SM\d", lote))})
    return out


def sugestao(hoje, meta_atual=None):
    """Linhas de markdown com a sugestão de carga e de matérias para a semana seguinte.
    Só sugere: não muda a meta_semana que o plano usa."""
    # o fechamento roda no domingo: a semana que termina hoje já conta como fechada aqui
    fechadas = [w for w in semanas(carregar_metas(), hoje) if w["dom"] <= hoje and w["meta"]][:3]
    L = []
    if not fechadas:
        L.append("- **Carga:** ainda não há semana fechada com meta para comparar; mantenha a meta calculada.")
    else:
        cump = [w["feitas"] / w["meta"] for w in fechadas]
        media_cump = sum(cump) / len(cump)
        media_feitas = sum(w["feitas"] for w in fechadas) / len(fechadas)
        base = ", ".join(f"{w['seg']:%d/%m}: {w['feitas']} de {w['meta']} ({c:.0%})" for w, c in zip(fechadas, cump))
        prop = int(round(media_feitas / 5.0) * 5)
        ref = f" (a meta calculada é {meta_atual})" if meta_atual else ""
        if media_cump < 0.85:
            L.append(f"- **Carga:** nas últimas semanas fechadas você fez em média {media_cump:.0%} da meta ({base}). "
                     f"Sugestão: mirar **{prop} questões**, o que você vem fazendo{ref}, e usar a sobra de tempo no retreino.")
        elif media_cump > 1.15:
            L.append(f"- **Carga:** você passou da meta nas últimas semanas fechadas ({base}), média {media_cump:.0%}. "
                     f"Sugestão: subir para **{prop} questões**{ref}, se o acerto se mantiver.")
        else:
            L.append(f"- **Carga:** a meta está no tamanho certo ({base}), média {media_cump:.0%}. Sugestão: manter{ref}.")
        acs = [w["acertos"] / w["feitas"] for w in fechadas if w["feitas"]]
        if len(acs) >= 2 and acs[0] < acs[1] - 0.05:
            L.append(f"- **Acerto caiu** de {acs[1]:.0%} para {acs[0]:.0%} na última semana fechada: antes de subir a carga, "
                     "priorize o retreino.")
    if fechadas:
        w = fechadas[0]
        if not w["simulado"]:
            L.append(f"- **Simulado:** nenhum na semana de {w['seg']:%d/%m} a {w['dom']:%d/%m}. O domingo da grade é de "
                     "simulado FCC: rode a `/simulado` (20, 30 ou 40 questões) no próximo domingo.")
        else:
            L.append(f"- **Simulado:** {w['simulado']} questões na semana de {w['seg']:%d/%m}.")
    L += calibracao(hoje)
    try:
        r = subprocess.run([sys.executable, str(RAIZ / "PY" / "erros-retreino.py"), "--resumo", "--hoje", hoje.isoformat()],
                           capture_output=True, text=True, check=True)
        linhas = [l.split("\t") for l in r.stdout.splitlines() if l.count("\t") == 2]
    except (OSError, subprocess.CalledProcessError):
        linhas = []
    if linhas:
        top = linhas[:3]
        txt = "; ".join(f"{m} ({n} erros pendentes" + (f", {il} ilusão(ões) de saber" if int(il) else "") + ")"
                        for m, n, il in top)
        L.append(f"- **Matérias para retreino:** {txt}. Rode a `/revisao` no modo *retreino de erros* "
                 f"(`python3 PY/erros-retreino.py --materia \"{top[0][0]}\"` mostra a sessão).")
    L.append("- Sugestão só: a meta usada pelo plano e pelo 00 INÍCIO continua a calculada acima.")
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hoje", default=None)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.hoje) if a.hoje else date.today()
    metas = carregar_metas()
    linhas = []
    for w in semanas(metas, hoje):
        pct = f"{w['feitas'] / w['meta']:.0%}" if w["meta"] else "—"
        ac = f"{w['acertos'] / w['feitas']:.0%}" if w["feitas"] else "—"
        linhas.append(f"| {w['seg']:%d/%m} a {w['dom']:%d/%m} | {'fechada' if w['fechada'] else 'em andamento'} | "
                      f"{w['meta']} | {w['feitas']} | {pct} | {ac} | {w['meta_novos']} | {w['novos']} | {w['dias']} | "
                      f"{w['simulado'] or '—'} |")

    dados = {"versao": 1, "gerado_em": hoje.isoformat(),
             "metas": [metas[s] for s in sorted(metas)]}
    L = ["---", "tipo: historico-metas", f"gerado_em: {hoje.isoformat()}", "---",
         "# Histórico de metas", "",
         "Uma linha por semana: a meta que o [[Fechamento da semana]] gravou e o que foi feito. "
         "Gerado por `PY/metas-historico.py` (o fechamento roda o script sozinho); não edite à mão.", "",
         "| Semana | Situação | Meta de questões | Feitas | % da meta | Acerto | Meta de headings novos | "
         "Headings de 1º treino | Dias com estudo | Simulado |",
         "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"] + (linhas or ["| — | sem meta gravada | | | | | | | | |"]) + [
         "",
         "> [!info]- De onde vêm os números",
         "> - **Meta**: `meta_semana` do fechamento daquela semana (existe desde 14/11/2026).",
         "> - **Feitas** e **Acerto**: soma de `total` e `acertos` do Questoes/Diario na semana, de segunda a "
         "domingo (cadernos do TEC e itens da /aula), como o card do 00 INÍCIO.",
         "> - **Headings de 1º treino**: headings que entraram no log da /aula pela primeira vez na semana. "
         "É uma aproximação: a meta conta só headings com texto das notas da grade.",
         "> - **Simulado**: questões da `/simulado` (lotes `SM…` do log da /aula) na semana. A grade prevê o simulado "
         "FCC de domingo.",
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
