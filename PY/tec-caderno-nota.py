#!/usr/bin/env python3
"""
Grava o caderno inteiro do TEC (JSON do favorito 📚) como nota em Questoes/Cadernos/<Matéria>/,
para a /absorver-caderno montar itens combinados a partir dele. Todas as questões
entram (errou, sem resposta, acertou, anulada), agrupadas por assunto, com enunciado,
alternativas, gabarito, o que o Pedro marcou e o comentário do TEC recolhido.

    python3 PY/tec-caderno-nota.py                 # o tec-caderno-*.json mais novo de ~/Downloads
    python3 PY/tec-caderno-nota.py <json> [--materia "Direito Tributário"] [--seco]

--seco mostra o caminho e a contagem sem gravar. Regerar sobrescreve a nota.
"""
import argparse
import importlib.util
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

_spec = importlib.util.spec_from_file_location("tec_pontos", Path(__file__).with_name("tec-pontos.py"))
tp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tp)

PASTA = Path("Questoes/Cadernos")
ROTULO = {"errou": "errou", "acertou": "acertou", "sem_resposta": "sem resposta", "anulada": "anulada"}


def nome_arquivo(nome):
    n = re.sub(r"(?<=\w)\.(?=\s)", "", nome or "caderno")
    n = re.sub(r'[\\/:*?"<>|#^\[\]]', "-", n)
    return re.sub(r"\s+", " ", n).strip()


def data_iso(d):
    try:
        return datetime.strptime(d, "%d/%m/%Y").strftime("%Y-%m-%d")
    except (TypeError, ValueError):
        return datetime.now().strftime("%Y-%m-%d")


def limpa(t):
    t = "\n".join(l.rstrip() for l in (t or "").replace("\xa0", " ").splitlines())
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def citar(t):
    return "\n".join("> " + l if l.strip() else ">" for l in limpa(t).splitlines())


def questao(q):
    conc = q.get("concurso") or {}
    alts = q.get("alternativas") or []
    certa = next((a["letra"] for a in alts if a.get("correta")), None) or q.get("gabarito_comentario")
    if certa in (None, "None", ""):
        certa = None
    marc = next((a["letra"] for a in alts if a.get("marcada")), None)
    cab = " · ".join(x for x in [
        f"Q{q.get('numero')}", f"#{q.get('idQuestao')}",
        " ".join(str(x) for x in [q.get("banca"), conc.get("cargo"), conc.get("ano")] if x),
        ROTULO.get(q.get("status"), q.get("status") or "?"),
    ] if x)
    out = [f"### {cab}", "", limpa(q.get("enunciado")), ""]
    for a in alts:
        txt = limpa(a.get("texto")).replace("\n", " ")
        marcas = (" ✅" if a["letra"] == certa else "") + (" ← marcou" if a["letra"] == marc else "")
        linha = f"**{a['letra']})** {txt}{marcas}"
        out.append(f"- {linha}")
    out.append("")
    out.append(f"Gabarito: **{certa}**" if certa else "Gabarito: sem gabarito confiável")
    if q.get("comentario"):
        out += ["", "> [!quote]- Comentário do TEC", citar(q["comentario"])]
    if q.get("anotacao"):
        out += ["", "> [!note]- Anotação do Pedro", citar(q["anotacao"])]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json", nargs="?")
    ap.add_argument("--materia")
    ap.add_argument("--seco", action="store_true")
    a = ap.parse_args()

    caminho = a.json or tp.achar_json()
    nome, data, parcial, questoes = tp.carregar(caminho)
    import json
    bruto = json.loads(Path(caminho).read_text(encoding="utf-8"))
    id_cad = bruto.get("idCaderno") if isinstance(bruto, dict) else None
    iso = data_iso(data)
    materia = a.materia or (Counter(q.get("materia") for q in questoes).most_common(1) or [(None,)])[0][0]
    # desde 08/11/2026 uma subpasta por matéria (Questoes/Cadernos/<Matéria>/)
    pasta = PASTA / (materia or "Sem matéria")
    destino = pasta / f"{iso} {nome_arquivo(nome)}.md"
    # nota de pontos já gravada para o mesmo idCaderno manda no nome (as duas andam juntas)
    for p in Path("Questoes/Pontos").glob("*.md"):
        if id_cad and re.search(rf"^idCaderno:\s*{id_cad}\s*$", p.read_text(encoding="utf-8")[:600], re.M):
            destino = pasta / p.name
            break
    pontos = Path("Questoes/Pontos") / destino.name
    status = Counter(ROTULO.get(q.get("status"), q.get("status")) for q in questoes)
    bancas = Counter(q.get("banca") for q in questoes)

    grupos = defaultdict(list)
    for q in questoes:
        grupos[q.get("assunto") or "(sem assunto)"].append(q)

    fm = [
        "---", "tipo: caderno-tec", f"data: {iso}",
        f"idCaderno: {id_cad}" if id_cad else None,
        f'caderno: "{nome}"', f"materia: {materia}", f"questoes: {len(questoes)}",
        "parcial: true" if parcial else None,
        f'pontos: "[[{pontos.with_suffix("").as_posix()}]]"',
        "---",
    ]
    corpo = [l for l in fm if l is not None]
    corpo += [
        f"# Caderno — {nome} ({data})", "",
        "Texto do TEC, gravado por `PY/tec-caderno-nota.py` para a `/absorver-caderno` montar itens combinados. "
        "Não edite à mão: regerar sobrescreve. O ponto cobrado de cada questão fica na nota de "
        f"[[{pontos.with_suffix('').as_posix()}|pontos]].", "",
        "Status: " + ", ".join(f"{k} {v}" for k, v in status.most_common())
        + ". Bancas: " + ", ".join(f"{k} {v}" for k, v in bancas.most_common()) + ".",
    ]
    for assunto, qs in sorted(grupos.items(), key=lambda kv: -len(kv[1])):
        corpo += ["", f"## {assunto} ({len(qs)})"]
        for q in qs:
            corpo += ["", questao(q)]
    texto = "\n".join(corpo) + "\n"

    print(f"{destino} — {len(questoes)} questões ({', '.join(f'{k} {v}' for k, v in status.most_common())})"
          + (" — PARCIAL" if parcial else ""))
    if a.seco:
        return
    pasta.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto, encoding="utf-8")
    print("gravado")


if __name__ == "__main__":
    main()
