#!/usr/bin/env python3
"""Gera um mapa mental do Excalidraw (.excalidraw.md) a partir de um JSON, para a skill /mapa.

Uso:
  python3 PY/mapa-excalidraw.py <spec.json>                 # grava o desenho
  python3 PY/mapa-excalidraw.py <spec.json> --embutir       # grava e embute na nota de destino
  python3 PY/mapa-excalidraw.py <spec.json> --esboco        # só imprime a árvore (para propor)

Spec (JSON):
{
  "arquivo": "Excalidraw/Direito Tributário/Mapa - Execução Fiscal.excalidraw.md",
  "titulo": "Execução Fiscal (LEF)",          # título do callout que embute o mapa
  "embutir_em": {"nota": "MATERIAS/P2 - Direito Tributário.md", "heading": "3.2. Prazo e Requisitos"},
  "raiz": {"texto": "Execução fiscal", "link": "P2 - Direito Tributário#3. Embargos",
           "filhos": [{"texto": "...", "tipo": "regra|erro|pegadinha|lei|ponte", "link": "...", "filhos": [...]}]}
}

Tipos (cor da caixa): raiz (amarelo), ramo (azul claro, padrão de nó com filhos), regra (verde,
o que a lei diz), erro (vermelho, o que o Pedro marcou), pegadinha (laranja, o que a FCC troca),
lei (azul, artigo literal), ponte (cinza, ligação a outra nota).

Layout: raiz no centro, primeiros ramos divididos à direita e à esquerda, filhos empilhados.
O desenho é gravado sem compressão (o plugin comprime ao salvar). Rodar de novo sobrescreve o
desenho; o embed não é duplicado.
"""
import json
import random
import re
import sys
import textwrap
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

CORES = {
    "raiz": ("#1e1e1e", "#ffec99"),
    "ramo": ("#1971c2", "#e7f5ff"),
    "regra": ("#2f9e44", "#b2f2bb"),
    "erro": ("#e03131", "#ffc9c9"),
    "pegadinha": ("#e8590c", "#ffd8a8"),
    "lei": ("#1971c2", "#a5d8ff"),
    "ponte": ("#495057", "#e9ecef"),
    "folha": ("#495057", "#ffffff"),
}
FONTE = {"raiz": 28, "ramo": 20}
FONTE_PADRAO = 16
LARG_CHARS = {"raiz": 22, "ramo": 26}
LARG_PADRAO = 34
GAP_X = 90
GAP_Y = 22
PAD = 14


def _id():
    return "".join(random.choice("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") for _ in range(8))


def _tipo(no, prof):
    if prof == 0:
        return "raiz"
    if no.get("tipo"):
        return no["tipo"]
    return "ramo" if no.get("filhos") else "folha"


def _medir(no, prof):
    tipo = _tipo(no, prof)
    fs = FONTE.get(tipo, FONTE_PADRAO)
    linhas = textwrap.wrap(no["texto"].strip(), LARG_CHARS.get(tipo, LARG_PADRAO)) or [""]
    no["_linhas"] = linhas
    no["_tipo"] = tipo
    no["_fs"] = fs
    no["_w"] = max(len(l) for l in linhas) * fs * 0.55 + 2 * PAD
    no["_h"] = len(linhas) * fs * 1.25 + 2 * PAD
    for f in no.get("filhos", []):
        _medir(f, prof + 1)
    filhos = no.get("filhos", [])
    if filhos:
        bloco = sum(f["_bloco"] for f in filhos) + GAP_Y * (len(filhos) - 1)
        no["_bloco"] = max(no["_h"], bloco)
    else:
        no["_bloco"] = no["_h"]


def _posicionar(no, x_borda, y_topo, lado):
    """x_borda: borda do lado do pai (esquerda se lado=+1, direita se lado=-1)."""
    no["_x"] = x_borda if lado > 0 else x_borda - no["_w"]
    no["_y"] = y_topo + (no["_bloco"] - no["_h"]) / 2
    filhos = no.get("filhos", [])
    if not filhos:
        return
    soma = sum(f["_bloco"] for f in filhos) + GAP_Y * (len(filhos) - 1)
    y = y_topo + (no["_bloco"] - soma) / 2
    prox = (no["_x"] + no["_w"] + GAP_X) if lado > 0 else (no["_x"] - GAP_X)
    for f in filhos:
        _posicionar(f, prox, y, lado)
        y += f["_bloco"] + GAP_Y


def _layout(raiz):
    _medir(raiz, 0)
    filhos = raiz.get("filhos", [])
    # divide os ramos em dois lados equilibrando a altura
    dir_, esq, hd, he = [], [], 0, 0
    for f in filhos:
        if hd <= he:
            dir_.append(f); hd += f["_bloco"] + GAP_Y
        else:
            esq.append(f); he += f["_bloco"] + GAP_Y
    raiz["_x"], raiz["_y"] = -raiz["_w"] / 2, -raiz["_h"] / 2
    for grupo, lado in ((dir_, 1), (esq, -1)):
        if not grupo:
            continue
        soma = sum(f["_bloco"] for f in grupo) + GAP_Y * (len(grupo) - 1)
        y = -soma / 2
        borda = raiz["_w"] / 2 + GAP_X * 1.4 if lado > 0 else -raiz["_w"] / 2 - GAP_X * 1.4
        for f in grupo:
            _posicionar(f, borda, y, lado)
            y += f["_bloco"] + GAP_Y
        for f in grupo:
            f["_lado"] = lado


def _base(tipo_el, x, y, w, h, cor, fundo):
    return {
        "id": _id(), "type": tipo_el, "x": round(x, 2), "y": round(y, 2),
        "width": round(w, 2), "height": round(h, 2), "angle": 0,
        "strokeColor": cor, "backgroundColor": fundo, "fillStyle": "solid",
        "strokeWidth": 2, "strokeStyle": "solid", "roughness": 1, "opacity": 100,
        "groupIds": [], "frameId": None, "roundness": {"type": 3},
        "seed": random.randint(1, 2**31), "version": 1, "versionNonce": random.randint(1, 2**31),
        "isDeleted": False, "boundElements": [], "updated": int(time.time() * 1000),
        "link": None, "locked": False,
    }


def _elementos(no, pai, els, textos, lado=1):
    cor, fundo = CORES[no["_tipo"]]
    caixa = _base("rectangle", no["_x"], no["_y"], no["_w"], no["_h"], cor, fundo)
    if no.get("link"):
        caixa["link"] = "[[" + no["link"].strip("[]") + "]]"
    texto_str = "\n".join(no["_linhas"])
    tx = _base("text", no["_x"] + PAD, no["_y"] + PAD, no["_w"] - 2 * PAD, no["_h"] - 2 * PAD, "#1e1e1e", "transparent")
    tx.update({
        "roundness": None, "text": texto_str, "originalText": texto_str, "rawText": texto_str,
        "fontSize": no["_fs"], "fontFamily": 2, "textAlign": "center", "verticalAlign": "middle",
        "containerId": caixa["id"], "lineHeight": 1.25, "autoResize": True,
    })
    caixa["boundElements"].append({"type": "text", "id": tx["id"]})
    els += [caixa, tx]
    textos.append((tx["id"], texto_str))
    if pai is not None:
        lado = no.get("_lado", lado)
        if lado > 0:
            x0, x1 = pai["_x"] + pai["_w"], no["_x"]
        else:
            x0, x1 = pai["_x"], no["_x"] + no["_w"]
        y0, y1 = pai["_y"] + pai["_h"] / 2, no["_y"] + no["_h"] / 2
        seta = _base("arrow", x0, y0, abs(x1 - x0), abs(y1 - y0), CORES[pai["_tipo"]][0], "transparent")
        seta.update({
            "roundness": {"type": 2}, "points": [[0, 0], [round(x1 - x0, 2), round(y1 - y0, 2)]],
            "lastCommittedPoint": None, "startArrowhead": None, "endArrowhead": "arrow",
            "startBinding": {"elementId": pai["_caixa"], "focus": 0, "gap": 4},
            "endBinding": {"elementId": caixa["id"], "focus": 0, "gap": 4}, "elbowed": False,
        })
        caixa["boundElements"].append({"type": "arrow", "id": seta["id"]})
        pai["_caixa_el"]["boundElements"].append({"type": "arrow", "id": seta["id"]})
        els.append(seta)
    no["_caixa"], no["_caixa_el"] = caixa["id"], caixa
    for f in no.get("filhos", []):
        f.setdefault("_lado", no.get("_lado", lado))
        _elementos(f, no, els, textos, f["_lado"])


def _esboco(no, prof=0):
    tipo = no.get("tipo") or ("raiz" if prof == 0 else "")
    link = f"  → [[{no['link']}]]" if no.get("link") else ""
    print("  " * prof + f"- {no['texto']}" + (f"  ({tipo})" if tipo else "") + link)
    for f in no.get("filhos", []):
        _esboco(f, prof + 1)


def _norm(s):
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip().rstrip(";").strip().lower()


def _embutir(spec, arquivo):
    alvo = spec["embutir_em"]
    nota = RAIZ / alvo["nota"]
    linhas = nota.read_text(encoding="utf-8").split("\n")
    nome = Path(arquivo).name.removesuffix(".md")
    if any(f"![[{nome}" in l for l in linhas):
        print(f"embed já existe em {alvo['nota']}")
        return
    if not alvo.get("heading"):
        linhas += ["", f"> [!example]- 🗺️ Mapa mental: {spec['titulo']}", f"> ![[{nome}]]", ""]
        nota.write_text("\n".join(linhas), encoding="utf-8")
        print(f"embed no fim de {alvo['nota']}")
        return
    h = _norm(alvo["heading"])
    idx = next((i for i, l in enumerate(linhas)
                if re.match(r"^#{1,6} ", l) and _norm(re.sub(r"^#{1,6} ", "", l)) == h), None)
    if idx is None:
        sys.exit(f"heading não encontrado: {alvo['heading']} (use PY/achar-heading.py)")
    j = idx + 1
    bloco = [f"> [!example]- 🗺️ Mapa mental: {spec['titulo']}", f"> ![[{nome}]]", ""]
    # a linha "- [ ] status" pode vir colada no heading ou depois de uma linha em branco
    k = j
    while k < len(linhas) and not linhas[k].strip():
        k += 1
    if k < len(linhas) and re.match(r"^- \[.\] status", linhas[k]):
        j = k
    while j < len(linhas) and re.match(r"^- \[.\] status", linhas[j]):
        j += 1
    if j < len(linhas) and not linhas[j].strip():
        bloco = ["", *bloco[:2]]  # aproveita a linha em branco que já vem depois do status
    linhas[j:j] = bloco
    nota.write_text("\n".join(linhas), encoding="utf-8")
    print(f"embed em {alvo['nota']}:{j + 1} (logo abaixo de '{linhas[idx].strip()}')")


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    spec = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    if "--esboco" in args:
        _esboco(spec["raiz"])
        return
    arquivo = spec["arquivo"]
    if not arquivo.endswith(".excalidraw.md"):
        sys.exit("arquivo precisa terminar em .excalidraw.md")
    _layout(spec["raiz"])
    els, textos = [], []
    _elementos(spec["raiz"], None, els, textos)
    dados = {
        "type": "excalidraw", "version": 2, "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
        "elements": els,
        "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff", "currentItemFontFamily": 2},
        "files": {},
    }
    corpo = [
        "---", "excalidraw-plugin: parsed", "tags: [excalidraw, mapa-mental]", "---",
        "==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== "
        "You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. "
        "For more info check in plugin settings under 'Saving'",
        "", "", "# Excalidraw Data", "", "## Text Elements",
    ]
    for tid, t in textos:
        corpo += [f"{t} ^{tid}", ""]
    links = [(e["id"], e["link"]) for e in els if e.get("link")]
    if links:
        corpo += ["## Element Links"] + [f"{i}: {l}" for i, l in links] + [""]
    corpo += ["%%", "## Drawing", "```json", json.dumps(dados, ensure_ascii=False, indent="\t"), "```", "%%", ""]
    destino = RAIZ / arquivo
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text("\n".join(corpo), encoding="utf-8")
    n = sum(1 for e in els if e["type"] == "rectangle")
    print(f"gravado {arquivo} ({n} nós, {len(links)} com link)")
    if "--embutir" in args and spec.get("embutir_em"):
        _embutir(spec, arquivo)


if __name__ == "__main__":
    main()
