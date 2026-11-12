#!/usr/bin/env python3
"""Gera os gráficos de Estatística (PNG) usados nos callouts de `MATERIAS/P1 - Estatística.md`.

Sem matplotlib: desenha com Pillow (2x e reduz, para a curva sair lisa). Todos os números
saem das fórmulas da nota (normal padrão, binomial, Poisson); os parâmetros são escolhidos
só para ilustrar e o gráfico é rotulado como ilustrativo no callout.

Uso:
  python3 PY/grafico-estatistica.py            # grava os três PNG em Excalidraw/Estatística/
  python3 PY/grafico-estatistica.py --conferir # só imprime os valores calculados
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "Excalidraw" / "Estatística"
FONTE_TTF = "/System/Library/Fonts/Supplemental/Arial.ttf"

TINTA = (30, 30, 30)
CINZA = (110, 115, 125)
AZUL = (25, 113, 194)
TEAL = (0, 145, 145)
VERDE = (47, 158, 68)
VERDE_BG = (178, 242, 187)
VERMELHO = (224, 49, 49)
VERMELHO_BG = (255, 201, 201)
LARANJA = (232, 89, 12)
LARANJA_BG = (255, 216, 168)
TEAL_BG = (191, 233, 233)
FUNDO = (255, 255, 255)

S = 2  # fator de supersampling


def fonte(t: int):
    return ImageFont.truetype(FONTE_TTF, t * S)


def phi(x: float) -> float:
    return math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)


def Phi(x: float) -> float:
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def comb(n: int, k: int) -> int:
    return math.comb(n, k)


def binom_pmf(n: int, p: float, k: int) -> float:
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def poisson_pmf(lam: float, k: int) -> float:
    return math.exp(-lam) * lam**k / math.factorial(k)


def curva_normal(x0, x1, mu, sigma, n=280):
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append((x, phi((x - mu) / sigma) / sigma))
    return pts


def tela(w, h):
    img = Image.new("RGB", (w * S, h * S), FUNDO)
    return img, ImageDraw.Draw(img)


def salvar(img, nome):
    SAIDA.mkdir(parents=True, exist_ok=True)
    w, h = img.size
    img = img.resize((w // S, h // S), Image.LANCZOS)
    destino = SAIDA / nome
    img.save(destino)
    print("gravado", destino.relative_to(RAIZ))


def texto(d, xy, txt, f, cor=TINTA, anchor="la"):
    d.text((xy[0] * S, xy[1] * S), txt, font=f, fill=cor, anchor=anchor)


def area_curva(d, pts, x_de, x_ate, y_base, para_px, cor):
    """Preenche a área sob a curva entre dois x (coords de dados)."""
    sel = [(x, y) for x, y in pts if x_de - 1e-9 <= x <= x_ate + 1e-9]
    if len(sel) < 2:
        return
    pol = [para_px(sel[0][0], y_base)]
    pol += [para_px(x, y) for x, y in sel]
    pol.append(para_px(sel[-1][0], y_base))
    pol = [(x * S, y * S) for x, y in pol]
    camada = Image.new("RGBA", d._image.size, (0, 0, 0, 0))
    ImageDraw.Draw(camada).polygon(pol, fill=cor + (255,))
    d._image.paste(Image.alpha_composite(d._image.convert("RGBA"), camada).convert("RGB"), (0, 0))


def eixo_x(d, y_base, x0_px, x1_px, rotulos, f):
    d.line([(x0_px * S, y_base * S), (x1_px * S, y_base * S)], fill=CINZA, width=S)
    for px, rot in rotulos:
        d.line([(px * S, y_base * S), (px * S, (y_base - 6) * S)], fill=CINZA, width=S)
        texto(d, (px, y_base + 6), rot, f, CINZA, anchor="ma")


# ---------------------------------------------------------------- figura 1
def fig_regioes():
    W, H = 760, 340
    img, d = tela(W, H)
    f = fonte(12)
    f_tit = fonte(14)
    paineis = [
        dict(x0=40, x1=370, titulo="Bilateral: H1 é \"≠\" · α = 5%",
             regioes=[(-4, -1.96, VERMELHO_BG), (-1.96, 1.96, TEAL_BG), (1.96, 4, VERMELHO_BG)],
             criticos=[-1.96, 1.96], rot_cauda="α/2"),
        dict(x0=400, x1=730, titulo="Unilateral à direita: H1 é \">\" · α = 5%",
             regioes=[(-4, 1.645, TEAL_BG), (1.645, 4, VERMELHO_BG)],
             criticos=[1.645], rot_cauda="α"),
    ]
    for painel in paineis:
        x0, x1 = painel["x0"], painel["x1"]
        base = 265
        topo = 95
        escala = (base - topo) / 0.4

        def px(x, y=0, x0=x0, x1=x1, base=base, escala=escala):
            return (x0 + (x + 4) / 8 * (x1 - x0), base - y * escala)

        pts = curva_normal(-4, 4, 0, 1)
        texto(d, ((x0 + x1) / 2, 34), painel["titulo"], f_tit, TINTA, anchor="ma")
        texto(d, ((x0 + x1) / 2, 54), "não rejeitar H0 = área verde · rejeitar H0 = área vermelha", fonte(11), CINZA, anchor="ma")
        for de, ate, cor in painel["regioes"]:
            area_curva(d, pts, de, ate, 0, px, cor)
        d.line([(x * S, y * S) for x, y in (px(a, b) for a, b in pts)], fill=AZUL, width=S + 1, joint="curve")
        eixo_x(d, base, x0, x1, [(px(v)[0], str(v).replace(".", ",")) for v in (-4, -2, 0, 2, 4)], f)
        texto(d, ((x0 + x1) / 2, base + 22), "valor da estatística de teste (z)", f, CINZA, anchor="ma")
        # rótulos de área
        if len(painel["criticos"]) == 2:
            texto(d, (px(-3.1)[0], base - 18), painel["rot_cauda"], f, VERMELHO, anchor="ma")
        texto(d, (px(3.1)[0], base - 18), painel["rot_cauda"], f, VERMELHO, anchor="ma")
        if len(painel["criticos"]) == 2:
            texto(d, (px(0)[0], base - 62), "não rejeita (95%)", fonte(11), TEAL, anchor="ma")
        else:
            texto(d, (px(-1.2)[0], base - 62), "não rejeita (95%)", fonte(11), TEAL, anchor="ma")
        for c in painel["criticos"]:
            cx = px(c, phi(c))[0]
            d.line([(cx * S, (topo - 6) * S), (cx * S, base * S)], fill=VERMELHO, width=S)
            texto(d, (cx, topo - 24), f"z = {str(round(c, 3)).replace('.', ',')}", fonte(11), VERMELHO, anchor="ma")
    texto(d, (W / 2, 312), "figura ilustrativa — valores da normal padrão, sem lastro de prova", fonte(11), CINZA, anchor="ma")
    salvar(img, "Grafico - regioes criticas.png")


# ---------------------------------------------------------------- figura 2
def fig_alfa_beta():
    W, H = 760, 360
    img, d = tela(W, H)
    f = fonte(12)
    f_tit = fonte(15)
    base, topo = 285, 100
    x0, x1 = 60, 700
    escala = (base - topo) / 0.42
    mu1 = 2.2

    def px(x, y=0):
        return (x0 + (x + 4) / 9 * (x1 - x0), base - y * escala)

    texto(d, (W / 2, 34), "α, β e potência na mesma figura", f_tit, TINTA, anchor="ma")
    texto(d, (W / 2, 52), "H0 ~ N(0; 1) · H1 ~ N(2,2; 1) · crítico z = 1,645 (α = 5%)", fonte(11), CINZA, anchor="ma")
    h0 = curva_normal(-4, 4, 0, 1)
    h1 = curva_normal(-1, 5, mu1, 1)
    c = 1.645
    area_curva(d, h1, -1, c, 0, px, LARANJA_BG)   # β
    area_curva(d, h0, c, 4, 0, px, VERMELHO_BG)   # α
    d.line([(x * S, y * S) for x, y in (px(a, b) for a, b in h0)], fill=AZUL, width=S + 1, joint="curve")
    d.line([(x * S, y * S) for x, y in (px(a, b) for a, b in h1)], fill=VERDE, width=S + 1, joint="curve")
    eixo_x(d, base, x0, x1, [(px(v)[0], str(v).replace(".", ",")) for v in (-2, 0, 2, 4)], f)
    cx = px(c)[0]
    d.line([(cx * S, (topo - 20) * S), (cx * S, base * S)], fill=TINTA, width=S)
    texto(d, (cx + 6, topo - 20), f"crítico z = {str(c).replace('.', ',')}", f, TINTA, anchor="ma")
    # nomes das curvas, no alto de cada uma
    texto(d, (px(0)[0], px(0, 0.40)[1] + 2), "H0", f, AZUL, anchor="ma")
    texto(d, (px(mu1)[0], px(mu1, 0.40)[1] + 2), "H1", f, VERDE, anchor="ma")
    # legenda no canto vazio (sem texto em cima das curvas)
    itens = [
        (VERMELHO_BG, VERMELHO, "α = rejeitar H0 verdadeira (5%)"),
        (LARANJA_BG, LARANJA, "β = não rejeitar H0 falsa"),
        (VERDE_BG, VERDE, "potência = 1 − β"),
    ]
    ly = 178
    for fundo_cor, cor_txt, rot in itens:
        d.rectangle([(72 * S, ly * S), ((72 + 16) * S, (ly + 11) * S)], fill=fundo_cor, outline=cor_txt, width=S)
        texto(d, (96, ly), rot, fonte(11), cor_txt)
        ly += 20
    texto(d, (W / 2, 340), "figura ilustrativa — construída com a normal padrão, sem lastro de prova", fonte(11), CINZA, anchor="ma")
    salvar(img, "Grafico - alfa beta potencia.png")


# ---------------------------------------------------------------- figura 3
def fig_binom_poisson():
    W, H = 760, 360
    img, d = tela(W, H)
    f = fonte(11)
    f_tit = fonte(15)
    n, p = 20, 0.2
    lam = n * p
    ks = list(range(0, 13))
    valores = [binom_pmf(n, p, k) for k in ks]
    pois = [poisson_pmf(lam, k) for k in ks]
    x0, x1, base, topo = 60, 700, 280, 90
    vmax = max(valores + pois) * 1.12
    passo = (x1 - x0) / (len(ks) + 1)

    def px(k):
        return x0 + passo * (k + 0.75)

    def py(v):
        return base - v / vmax * (base - topo)

    texto(d, (W / 2, 38), "Binomial(n = 20; p = 0,20) e Poisson(λ = n·p = 4)", f_tit, TINTA, anchor="ma")
    for k, v in zip(ks, valores):
        xa = px(k) - passo * 0.30
        xb = px(k) + passo * 0.30
        d.rectangle([(xa * S, py(v) * S), (xb * S, base * S)], fill=TEAL_BG, outline=TEAL, width=S)
    # pontos da Poisson
    for k, v in zip(ks, pois):
        x, y = px(k), py(v)
        r = 4
        d.ellipse([((x - r) * S, (y - r) * S), ((x + r) * S, (y + r) * S)], fill=LARANJA, outline=LARANJA)
    eixo_x(d, base, x0, x1, [(px(k), str(k)) for k in ks], f)
    texto(d, ((x0 + x1) / 2, base + 24), "número de sucessos (k)", f, CINZA, anchor="ma")
    texto(d, (x0 + 12, 60), "barras: binomial", fonte(11), TEAL)
    d.ellipse([((x0 + 150) * S, 66 * S), ((x0 + 158) * S, 74 * S)], fill=LARANJA)
    texto(d, (x0 + 164, 60), "pontos: Poisson", fonte(11), LARANJA)
    texto(d, (W / 2, 330), "figura ilustrativa — n grande e p pequeno: as duas praticamente coincidem", fonte(11), CINZA, anchor="ma")
    salvar(img, "Grafico - binomial x Poisson.png")


def conferir():
    n, p = 20, 0.2
    print("binomial n=20 p=0,2:", [round(binom_pmf(n, p, k), 4) for k in range(6)])
    print("poisson lambda=4:   ", [round(poisson_pmf(4, k), 4) for k in range(6)])
    print("z bilateral 5% = 1,96 -> cauda", round(1 - Phi(1.96), 4))
    print("z unilateral 5% = 1,645 -> cauda", round(1 - Phi(1.645), 4))
    print("beta com H1 em 2,2 e c=1,645:", round(Phi(1.645 - 2.2), 4))
    print("potencia:", round(1 - Phi(1.645 - 2.2), 4))


if __name__ == "__main__":
    if "--conferir" in sys.argv:
        conferir()
    else:
        fig_regioes()
        fig_alfa_beta()
        fig_binom_poisson()
