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

Opcionais no spec (desde 05/11/2026, pedido do Pedro: menos esticado na horizontal, cara de lápis):
  "layout": "vertical"   raiz no topo; os ramos em colunas ("colunas": 2 por padrão) e, dentro de
                         cada ramo, os filhos descem em escada (recuo + seta em L), como esquema de caderno.
  "layout": "misto"      meio-termo: ramos em colunas, como no vertical, mas cada erro aponta para a
                         regra à DIREITA dele, numa linha só (o par erro → regra fica lado a lado).
  "lado" (ramo de 1º nível)  "dir" ou "esq": fixa o lado no layout padrão (raiz no centro); sem
                         ele, os lados se equilibram pela altura (23/12/2026).
  "rotulo" (em um nó)    texto curto escrito na seta que chega ao nó (ex.: por que errei). No misto,
                         o rótulo do erro vai na seta horizontal erro → regra, nunca na linha do
                         ramo (06/11/2026). É sempre rótulo preso à seta (containerId), nunca
                         texto solto: move junto com ela (09/11/2026).
  "estilo": "lapis"      fonte manuscrita (Excalifont) e traço fino mais solto, com fundo LISO e
                         claro nas caixas (desde 06/11/2026, pedido do Pedro: a hachura interna
                         atrapalhava a leitura).
  "preenchimento": "hachura"  só se pedido: volta o hachurado de lápis de cor dentro das caixas.
Frames por ramo (desde 23/11/2026; Excalidraw 2.29.3+):
  Cada ramo de 1º nível sai dentro de um frame com o nome dele ("frame" no nó troca o nome, se o
  texto da caixa for longo). O ID do frame é estável (hash do arquivo + nome do ramo), então o embed
  `![[<desenho>#^frame=<id>]]` continua valendo quando o mapa é regerado. "frames": false desliga.
  "embutir_em" num ramo de 1º nível: com --embutir, esse ramo entra SÓ com o frame dele, no heading
  dele (um mapa por matéria, cada heading mostra o seu pedaço). O "embutir_em" do topo continua
  embutindo o mapa inteiro; pode omitir.
  "largura": px do embed na nota (padrão 700; 0 = sem largura).
O desenho é gravado sem compressão (o plugin comprime ao salvar). Rodar de novo sobrescreve o
desenho; o embed não é duplicado.
"""
import hashlib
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
FONTE = {"raiz": 36, "ramo": 26}   # 06/11: letras maiores (pedido do Pedro: lia-se mal)
FONTE_PADRAO = 21
FONTE_ROT = 17
LARG_CHARS = {"raiz": 22, "ramo": 26}
LARG_PADRAO = 34
GAP_X = 90
GAP_Y = 28
PAD = 14
GAP_ROT = 250       # layout misto: espaço da seta horizontal (o rótulo vai em cima dela)
TINTA = "#000000"   # texto em preto puro (pedido de 05/11: leitura mais destacada)
RECUO = 34          # layout vertical: recuo de cada nível dentro da coluna
GAP_COL = 80        # layout vertical: espaço entre colunas
ESTILO = {"fonte": 2, "rough": 1, "traco": 2, "fill": "solid", "larg_char": 0.55}
# estilo lápis: hachura precisa de tom médio (o pastel some na hachura)
FUNDO_LAPIS = {
    "raiz": "#ffe066", "ramo": "#a5d8ff", "regra": "#8ce99a", "erro": "#ffa8a8",
    "pegadinha": "#ffc078", "lei": "#74c0fc", "ponte": "#ced4da", "folha": "#ffffff",
}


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
    no["_w"] = max(len(l) for l in linhas) * fs * ESTILO["larg_char"] + 2 * PAD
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
    # com frames, os ramos se afastam para uma moldura (e o nome dela) não cobrir a outra (23/12/2026)
    gap = GAP_Y + (2 * PAD_FRAME + 40 if FRAMES["on"] else 0)
    # divide os ramos em dois lados equilibrando a altura
    dir_, esq, hd, he = [], [], 0, 0
    for f in filhos:
        if (f.get("lado") or ("dir" if hd <= he else "esq")) == "dir":
            dir_.append(f); hd += f["_bloco"] + gap
        else:
            esq.append(f); he += f["_bloco"] + gap
    raiz["_x"], raiz["_y"] = -raiz["_w"] / 2, -raiz["_h"] / 2
    for grupo, lado in ((dir_, 1), (esq, -1)):
        if not grupo:
            continue
        soma = sum(f["_bloco"] for f in grupo) + gap * (len(grupo) - 1)
        y = -soma / 2
        borda = raiz["_w"] / 2 + GAP_X * 1.4 if lado > 0 else -raiz["_w"] / 2 - GAP_X * 1.4
        for f in grupo:
            _posicionar(f, borda, y, lado)
            y += f["_bloco"] + gap
        for f in grupo:
            f["_lado"] = lado


MISTO = {"on": False}
FRAMES = {"on": True, "arquivo": "", "lista": []}
PAD_FRAME = 30      # folga entre as caixas do ramo e a borda do frame
LARG_EMBED = 700    # largura padrão do embed na nota (px)


def _coluna(no, x, y):
    """Layout vertical: põe o nó em (x, y) e os filhos abaixo, recuados. Devolve (base, largura)."""
    filhos = no.get("filhos", [])
    if MISTO["on"] and filhos and all(not f.get("filhos") for f in filhos):
        # par lado a lado: o nó à esquerda, as folhas empilhadas à direita
        alt_f = sum(f["_h"] for f in filhos) + GAP_Y * 0.6 * (len(filhos) - 1)
        alt = max(no["_h"], alt_f)
        no["_x"], no["_y"] = x, y + (alt - no["_h"]) / 2
        xf, yf, larg_f = x + no["_w"] + GAP_ROT, y + (alt - alt_f) / 2, 0
        for f in filhos:
            f["_lado"] = 2
            f["_x"], f["_y"] = xf, yf
            yf += f["_h"] + GAP_Y * 0.6
            larg_f = max(larg_f, f["_w"])
        return y + alt, no["_w"] + GAP_ROT + larg_f
    no["_x"], no["_y"] = x, y
    base, larg = y + no["_h"], no["_w"]
    for f in no.get("filhos", []):
        f["_lado"] = 0
        b, l = _coluna(f, x + RECUO, base + GAP_Y)
        base, larg = b, max(larg, l + RECUO)
    return base, larg


def _layout_vertical(raiz, ncol):
    _medir(raiz, 0)
    filhos = raiz.get("filhos", [])
    # mede cada ramo numa coluna provisória
    medidas = []
    for f in filhos:
        b, l = _coluna(f, 0, 0)
        medidas.append((b, l))
    ncol = max(1, min(ncol, len(filhos)))
    # reparte equilibrando a altura (maior ramo primeiro na coluna mais baixa) e mantém a ordem do spec
    cols_i, alt = [[] for _ in range(ncol)], [0] * ncol
    for i in sorted(range(len(filhos)), key=lambda i: -medidas[i][0]):
        c = alt.index(min(alt))
        cols_i[c].append(i); alt[c] += medidas[i][0] + GAP_Y * 2.5
    cols = [[(filhos[i], *medidas[i]) for i in sorted(c)] for c in cols_i if c]
    cols.sort(key=lambda c: filhos.index(c[0][0]))
    largs = [max(l for _, _, l in c) for c in cols]
    # com frames (23/11): colunas mais afastadas e ramos mais abaixo, para a descida da seta e o
    # barramento correrem por fora dos frames, sem riscar o nome deles
    gap_col = GAP_COL + 2 * PAD_FRAME if FRAMES["on"] else GAP_COL
    total_w = sum(largs) + gap_col * (len(cols) - 1)
    raiz["_x"], raiz["_y"] = -raiz["_w"] / 2, 0
    y0 = raiz["_h"] + (80 + PAD_FRAME + 40 if FRAMES["on"] else 80)
    raiz["_barra_y"] = raiz["_h"] + 40   # barramento: a seta corre por cima das colunas
    x = -total_w / 2
    for c, w in zip(cols, largs):
        y = y0
        for f, b, l in c:
            b2, _ = _coluna(f, x, y)
            f["_lado"] = 0
            y = b2 + GAP_Y * 2.5
        x += w + gap_col


def _base(tipo_el, x, y, w, h, cor, fundo):
    return {
        "id": _id(), "type": tipo_el, "x": round(x, 2), "y": round(y, 2),
        "width": round(w, 2), "height": round(h, 2), "angle": 0,
        "strokeColor": cor, "backgroundColor": fundo, "fillStyle": ESTILO["fill"],
        "strokeWidth": ESTILO["traco"], "strokeStyle": "solid", "roughness": ESTILO["rough"], "opacity": 100,
        "groupIds": [], "frameId": None, "roundness": {"type": 3},
        "seed": random.randint(1, 2**31), "version": 1, "versionNonce": random.randint(1, 2**31),
        "isDeleted": False, "boundElements": [], "updated": int(time.time() * 1000),
        "link": None, "locked": False,
    }


def _id_frame(arquivo, texto):
    """ID estável do frame (mesmo arquivo + mesmo ramo = mesmo ID), para o embed #^frame= não
    quebrar quando o mapa é regerado."""
    return "fr" + hashlib.sha1(f"{Path(arquivo).name}|{_norm(texto)}".encode()).hexdigest()[:10]


def _elementos(no, pai, els, textos, lado=1, frame=None):
    if FRAMES["on"] and pai is not None and pai["_tipo"] == "raiz":
        # cada ramo de 1º nível ganha um frame com o nome dele (23/11/2026, Excalidraw 2.29.3)
        frame = {"id": _id_frame(FRAMES["arquivo"], no.get("frame") or no["texto"]),
                 "nome": (no.get("frame") or no["texto"]).strip(), "no": no, "els": []}
        FRAMES["lista"].append(frame)
    ini = len(els)
    cor, fundo = CORES[no["_tipo"]]
    if ESTILO.get("hachura"):
        fundo = FUNDO_LAPIS[no["_tipo"]]
    caixa = _base("rectangle", no["_x"], no["_y"], no["_w"], no["_h"], cor, fundo)
    if no.get("link"):
        caixa["link"] = "[[" + no["link"].strip("[]") + "]]"
    texto_str = "\n".join(no["_linhas"])
    tx = _base("text", no["_x"] + PAD, no["_y"] + PAD, no["_w"] - 2 * PAD, no["_h"] - 2 * PAD, TINTA, "transparent")
    tx["fillStyle"] = "solid"
    tx.update({
        "roundness": None, "text": texto_str, "originalText": texto_str, "rawText": texto_str,
        "fontSize": no["_fs"], "fontFamily": ESTILO["fonte"], "textAlign": "center", "verticalAlign": "middle",
        "containerId": caixa["id"], "lineHeight": 1.25, "autoResize": True,
    })
    caixa["boundElements"].append({"type": "text", "id": tx["id"]})
    els += [caixa, tx]
    textos.append((tx["id"], texto_str))
    if pai is not None:
        lado = no.get("_lado", lado)
        cor_seta = CORES[pai["_tipo"]][0]
        bind_ini = {"elementId": pai["_caixa"], "focus": 0, "gap": 4}
        if lado == 0 and pai["_tipo"] == "raiz":
            # vertical, raiz → ramo: desce da raiz, corre pelo barramento, desce pela margem da coluna
            x0, y0 = pai["_x"] + pai["_w"] / 2, pai["_y"] + pai["_h"]
            x1, y1 = no["_x"], no["_y"] + no["_h"] / 2
            recuo = PAD_FRAME + 18 if FRAMES["on"] else 18   # com frame, desce por fora dele
            xm, yb = no["_x"] - recuo - x0, pai["_barra_y"] - y0
            pts = [[0, 0], [0, round(yb, 2)], [round(xm, 2), round(yb, 2)],
                   [round(xm, 2), round(y1 - y0, 2)], [round(x1 - x0, 2), round(y1 - y0, 2)]]
        elif lado == 2:
            # misto: seta horizontal do lado direito do pai ao lado esquerdo do filho
            x0, y0 = pai["_x"] + pai["_w"], pai["_y"] + pai["_h"] / 2
            x1, y1 = no["_x"], no["_y"] + no["_h"] / 2
            pts = [[0, 0], [round(x1 - x0, 2), round(y1 - y0, 2)]]
        elif lado == 0:
            # vertical, dentro da coluna: seta em L, desce do pai e entra pela esquerda do filho
            x0, y0 = pai["_x"] + RECUO / 2, pai["_y"] + pai["_h"]
            x1, y1 = no["_x"], no["_y"] + no["_h"] / 2
            pts = [[0, 0], [0, round(y1 - y0, 2)], [round(x1 - x0, 2), round(y1 - y0, 2)]]
            bind_ini = None
        else:
            if lado > 0:
                x0, x1 = pai["_x"] + pai["_w"], no["_x"]
            else:
                x0, x1 = pai["_x"], no["_x"] + no["_w"]
            y0, y1 = pai["_y"] + pai["_h"] / 2, no["_y"] + no["_h"] / 2
            pts = [[0, 0], [round(x1 - x0, 2), round(y1 - y0, 2)]]
        seta = _base("arrow", x0, y0, abs(x1 - x0), abs(y1 - y0), cor_seta, "transparent")
        seta.update({
            "roundness": {"type": 2} if len(pts) == 2 else None, "points": pts,
            "lastCommittedPoint": None, "startArrowhead": None, "endArrowhead": "arrow",
            "startBinding": bind_ini,
            "endBinding": {"elementId": caixa["id"], "focus": 0, "gap": 4}, "elbowed": False,
        })
        seta["fillStyle"] = "solid"
        caixa["boundElements"].append({"type": "arrow", "id": seta["id"]})
        if bind_ini:
            pai["_caixa_el"]["boundElements"].append({"type": "arrow", "id": seta["id"]})
        els.append(seta)
        # rótulo: no misto, sempre em cima da seta horizontal erro → regra (o do erro passa para ela);
        # nas setas em L da coluna ele ficava em cima da linha do ramo (06/11)
        rotulo = no.get("rotulo")
        if MISTO["on"]:
            # o rótulo do pai vai só na 1ª seta do par (com origem + regra, não repete; 09/11)
            herdado = pai.get("rotulo") if pai.get("filhos", [None])[0] is no else None
            rotulo = (rotulo or herdado) if lado == 2 else (None if lado == 0 else rotulo)
        if rotulo:
            rot = "\n".join(textwrap.wrap(rotulo.strip(), 22))
            nl = rot.count("\n") + 1
            fs = FONTE_ROT
            w = max(len(l) for l in rot.split("\n")) * fs * ESTILO["larg_char"]
            h = nl * fs * 1.25
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            # rótulo preso à seta (containerId): o Excalidraw o centra na linha, abre a linha atrás
            # dele e o move junto com a seta. Antes (06/11), no misto, era texto solto acima da
            # seta e ficava "voando" ao mexer nas caixas (pedido do Pedro, 09/11).
            rt = _base("text", mx - w / 2, my - h / 2, w, h, TINTA, "transparent")
            rt.update({"containerId": seta["id"]})
            seta["boundElements"].append({"type": "text", "id": rt["id"]})
            rt.update({"roundness": None, "fillStyle": "solid", "text": rot, "originalText": rot, "rawText": rot,
                       "fontSize": fs, "fontFamily": ESTILO["fonte"], "textAlign": "center",
                       "verticalAlign": "middle", "lineHeight": 1.25,
                       "autoResize": True})
            els.append(rt)
            textos.append((rt["id"], rot))
    no["_caixa"], no["_caixa_el"] = caixa["id"], caixa
    if frame is not None:
        for e in els[ini:]:
            # a seta raiz → ramo (e o rótulo dela) fica fora do frame: liga o centro ao frame
            if pai is not None and pai["_tipo"] == "raiz" and e["type"] == "arrow":
                continue
            if e.get("containerId") and any(x["id"] == e["containerId"] and x["type"] == "arrow"
                                            and x.get("frameId") is None for x in els[ini:]):
                continue
            e["frameId"] = frame["id"]
            frame["els"].append(e)
    for f in no.get("filhos", []):
        f.setdefault("_lado", no.get("_lado", lado))
        _elementos(f, no, els, textos, f["_lado"], frame)


def _caixa_limite(e):
    if e["type"] == "arrow":
        xs = [e["x"] + p[0] for p in e["points"]]
        ys = [e["y"] + p[1] for p in e["points"]]
        return min(xs), min(ys), max(xs), max(ys)
    return e["x"], e["y"], e["x"] + e["width"], e["y"] + e["height"]


def _montar_frames(els):
    """Cria um elemento frame por ramo, em volta das caixas dele, e reordena: no Excalidraw os
    filhos de um frame vêm logo antes do frame na lista de elementos."""
    if not FRAMES["lista"]:
        return els
    dentro = {id(e) for fr in FRAMES["lista"] for e in fr["els"]}
    saida = [e for e in els if id(e) not in dentro]
    for fr in FRAMES["lista"]:
        caixas = [_caixa_limite(e) for e in fr["els"]]
        x0 = min(c[0] for c in caixas) - PAD_FRAME
        y0 = min(c[1] for c in caixas) - PAD_FRAME
        x1 = max(c[2] for c in caixas) + PAD_FRAME
        y1 = max(c[3] for c in caixas) + PAD_FRAME
        el = _base("frame", x0, y0, x1 - x0, y1 - y0, "#bbbbbb", "transparent")
        el.update({"id": fr["id"], "name": fr["nome"], "roundness": None, "strokeWidth": 1, "roughness": 0})
        saida += fr["els"] + [el]
    return saida


def _esboco(no, prof=0):
    tipo = no.get("tipo") or ("raiz" if prof == 0 else "")
    link = f"  → [[{no['link']}]]" if no.get("link") else ""
    print("  " * prof + f"- {no['texto']}" + (f"  ({tipo})" if tipo else "") + link)
    for f in no.get("filhos", []):
        _esboco(f, prof + 1)


def _norm(s):
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip().rstrip(";").strip().lower()


def _embutir(alvo, titulo, destino, largura):
    """Embute `destino` (o desenho inteiro, ou `<desenho>#^frame=<id>` para um ramo só) num callout
    recolhido logo abaixo do heading de `alvo`. Não duplica: o mesmo destino na mesma nota é pulado."""
    nota = RAIZ / alvo["nota"]
    linhas = nota.read_text(encoding="utf-8").split("\n")
    if any(re.search(re.escape(f"![[{destino}") + r"[\]|]", l) for l in linhas):
        print(f"embed já existe em {alvo['nota']} ({destino})")
        return
    embed = f"> ![[{destino}|{largura}]]" if largura else f"> ![[{destino}]]"
    if not alvo.get("heading"):
        linhas += ["", f"> [!example]- 🗺️ Mapa mental: {titulo}", embed, ""]
        nota.write_text("\n".join(linhas), encoding="utf-8")
        print(f"embed no fim de {alvo['nota']}")
        return
    h = _norm(alvo["heading"])
    idx = next((i for i, l in enumerate(linhas)
                if re.match(r"^#{1,6} ", l) and _norm(re.sub(r"^#{1,6} ", "", l)) == h), None)
    if idx is None:
        sys.exit(f"heading não encontrado: {alvo['heading']} (use PY/achar-heading.py)")
    j = idx + 1
    bloco = [f"> [!example]- 🗺️ Mapa mental: {titulo}", embed, ""]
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
    if spec.get("estilo") == "lapis":
        ESTILO.update({"fonte": 5, "rough": 1, "traco": 2, "fill": "solid", "larg_char": 0.6, "lapis": True})
        if spec.get("preenchimento") == "hachura":
            ESTILO.update({"fill": "hachure", "hachura": True})
    if spec.get("layout") == "misto":
        MISTO["on"] = True
        LARG_CHARS.update({"ramo": 30})
        globals()["LARG_PADRAO"] = 24
    # IDs e seeds fixos por arquivo (23/11/2026): regerar com o desenho aberto no Obsidian fazia o
    # plugin juntar a cena velha e a nova (IDs sorteados) e duplicar as caixas; com o mesmo ID, a
    # caixa nova substitui a velha
    random.seed(hashlib.sha1(Path(arquivo).name.encode()).hexdigest())
    FRAMES.update({"on": spec.get("frames", True) is not False, "arquivo": arquivo, "lista": []})
    if spec.get("layout") in ("vertical", "misto"):
        _layout_vertical(spec["raiz"], spec.get("colunas", 2))
    else:
        _layout(spec["raiz"])
    els, textos = [], []
    _elementos(spec["raiz"], None, els, textos)
    els = _montar_frames(els)
    dados = {
        "type": "excalidraw", "version": 2, "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
        "elements": els,
        "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff", "currentItemFontFamily": ESTILO["fonte"]},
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
    print(f"gravado {arquivo} ({n} nós, {len(links)} com link, {len(FRAMES['lista'])} frames)")
    nome = Path(arquivo).name.removesuffix(".md")
    for fr in FRAMES["lista"]:
        print(f"  frame '{fr['nome']}' → ![[{nome}#^frame={fr['id']}]]")
    if "--embutir" in args:
        largura = spec.get("largura", LARG_EMBED)
        if spec.get("embutir_em"):
            _embutir(spec["embutir_em"], spec["titulo"], nome, largura)
        # cada ramo com "embutir_em" próprio entra só com o frame dele no heading dele
        for fr in FRAMES["lista"]:
            alvo = fr["no"].get("embutir_em")
            if alvo:
                _embutir(alvo, fr["nome"], f"{nome}#^frame={fr['id']}", largura)


if __name__ == "__main__":
    main()
