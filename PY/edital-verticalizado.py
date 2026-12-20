#!/usr/bin/env python3
"""
edital-verticalizado.py — o edital da RFB (Auditor-Fiscal) item a item, pintado pelo domínio do Pedro (desde 20/12/2026).

    python3 PY/edital-verticalizado.py            # grava RFB/Edital verticalizado.md e a linha do dia no JSON
    python3 PY/edital-verticalizado.py --dry      # só o resumo no terminal
    python3 PY/edital-verticalizado.py --casamentos "Auditoria"   # mostra item → heading de uma disciplina

Lê:
  RFB/Edital 2026 - Conteúdo programático.md   itens do Anexo I (um por linha, "- **1.2.3** texto")
  RFB/Edital - domínio manual.md                ajustes à mão (tabela Disciplina | Item | Nível), vencem o automático
  MATERIAS/ + Questoes/Diario                    pelo PY/plano-dia.py (mesmo casamento de heading e de caderno)
Escreve só RFB/Edital verticalizado.md e Painel/dados/edital-rfb.json (histórico, uma linha por dia).

Nível de cada item (o do tópico do checklist que contém o heading que casou com o item):
  0 não estudado    heading sem conteúdo escrito, ou nenhum heading casou
  1 lido            tem conteúdo, nunca testado em caderno ou /aula
  2 fraco           acerto < 60% nos últimos 3 dias de teste
  3 regular         60% a 79%
  4 bom             80% ou mais
  5 dominado        80% ou mais em 2 dias diferentes e nada pendente no plano
Item sem casamento próprio herda o do item-pai. "revisar" (revisão vencida ou erro recente) vira um anel no item.
Relevância: peso da disciplina (Módulo II pesa 2) e incidência FGV do heading (PY/plano-dia.py, incidencia_banca).
"""
import argparse
import html
import importlib.util
import json
import math
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
# notas que entram no casamento além das do painel-rfb.py (o conteúdo do edital mora nelas)
EXTRAS = {"Legislação Tributária": ["P2 - Reforma Tributária", "P2 - Direito Tributário"], "Direito Tributário": ["P1 - Penal"],
          "Legislação Aduaneira": ["P2 - Reforma Tributária"]}
FONTE = RAIZ / "RFB" / "Edital 2026 - Conteúdo programático.md"
MANUAL = RAIZ / "RFB" / "Edital - domínio manual.md"
SAIDA = RAIZ / "RFB" / "Edital verticalizado.md"
DADOS = RAIZ / "Painel" / "dados" / "edital-rfb.json"
INICIO_RFB = date(2026, 12, 5)   # início do foco na RFB (memória do projeto)
NIVEIS = [
    ("nao", "Não estudado"), ("lido", "Lido, sem questões"), ("fraco", "Fraco (<60%)"),
    ("regular", "Regular (60–79%)"), ("bom", "Bom (≥80%)"), ("dominado", "Dominado"),
]
STOP = set("""a o e é de do da dos das em no na nos nas um uma por para com sem sua seu suas seus ao aos à às
que se ou as os entre sobre como mais ser sob seus suas este esta isso nº n lei decreto art versus forma formas
conceito conceitos geral gerais aspectos noções principais tratamento disposições preliminares respectivas
relativas""".split())


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def carregar(nome, arquivo):
    spec = importlib.util.spec_from_file_location(nome, RAIZ / "PY" / arquivo)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[nome] = mod
    spec.loader.exec_module(mod)
    return mod


SIGLAS = {
    "irpf": "imposto renda pessoa física", "irpj": "imposto renda pessoa jurídica", "irrf": "imposto renda fonte",
    "csll": "contribuição social lucro líquido", "pis": "pis pasep", "cofins": "contribuição financiamento seguridade social",
    "ipi": "imposto produtos industrializados", "iof": "imposto operações crédito câmbio seguro títulos valores mobiliários",
    "itr": "imposto propriedade territorial rural", "cide": "contribuição intervenção domínio econômico",
    "cbs": "contribuição social bens serviços", "ibs": "imposto bens serviços", "is": "imposto seletivo",
    "ii": "imposto importação", "ie": "imposto exportação", "oea": "operador econômico autorizado",
    "prc": "programa remessa conforme", "zfm": "zona franca manaus", "zpe": "zonas processamento exportação",
    "alc": "áreas livre comércio", "afrmm": "adicional frete renovação marinha mercante", "paf": "processo administrativo fiscal",
    "dre": "demonstração resultado exercício", "dra": "demonstração resultado abrangente",
    "dmpl": "demonstração mutações patrimônio líquido", "dfc": "demonstração fluxo caixa",
    "dva": "demonstração valor adicionado", "mep": "equivalência patrimonial", "jcp": "juros capital próprio",
    "lai": "acesso informação", "lgpd": "proteção dados pessoais", "rgps": "regime geral previdência social",
    "rpps": "regimes próprios", "cnps": "conselho nacional previdência social", "pad": "processo administrativo disciplinar",
    "adct": "ato disposições constitucionais transitórias", "stf": "supremo tribunal federal",
    "stj": "superior tribunal justiça", "tcu": "tribunal contas união", "omc": "organização mundial comércio",
    "oma": "organização mundial aduanas", "tec": "tarifa externa comum", "sh": "sistema harmonizado",
    "llm": "modelos linguagem grande escala", "pln": "processamento linguagem natural", "ia": "inteligência artificial",
    "sgbd": "sistemas gerenciadores bancos dados", "nosql": "não relacionais", "sql": "sql",
    "ecd": "sped contábil", "lalur": "lucro real",
}
RE_SIGLA = re.compile(r"\b(" + "|".join(sorted(SIGLAS, key=len, reverse=True)) + r")\b")


SUFIXOS = ("izacoes", "izacao", "acoes", "acao", "icoes", "icao", "arios", "arias", "ario", "aria", "antes", "ante",
           "idades", "idade", "mente", "ivos", "ivas", "ivo", "iva", "ais", "al", "oes", "es", "s")


def radical(w):
    """Radical grosseiro: "tributário"/"tributação"/"tributos" → "tribut"; "circulante" ≠ "circularização"."""
    if w.isdigit() or len(w) <= 4:
        return w
    for suf in SUFIXOS:
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            w = w[: -len(suf)]
            break
    if len(w) > 4 and w[-1] in "aeo":
        w = w[:-1]
    return w[:7]


def tokens(s):
    s = nfc(s).lower()
    s = RE_SIGLA.sub(lambda m: m.group(1) + " " + SIGLAS[m.group(1)], s)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", s)
    out = set()
    for w in re.findall(r"[a-z0-9]+", s):
        if w in STOP or (len(w) < 3 and not w.isdigit()):
            continue
        out.add(radical(w))
    return out


# termos que aparecem em quase todo item-pai e não definem família de headings
GENERICOS_TXT = """tributos tributário tributária tributação imposto impostos contribuição contribuições
    social sociais regras princípios constitucionais constitucional aplicáveis aplicação direito legislação normas regime
    regimes processo administrativo administrativa pública público federal"""
GENERICOS = tokens(GENERICOS_TXT)


# ---------------------------------------------------------------- edital
def ler_edital():
    discs, cur = [], None
    for l in FONTE.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^### (.+)$", l)
        if m:
            cur = {"nome": m.group(1).strip(), "itens": [], "questoes": 0, "peso": 1}
            discs.append(cur)
            continue
        m = re.match(r"^\*(\d+) questões × peso (\d)", l)
        if m and cur:
            cur["questoes"], cur["peso"] = int(m.group(1)), int(m.group(2))
            continue
        m = re.match(r"^(\s*)- \*\*([\d.]+)\*\* (.+)$", l)
        if m and cur:
            cur["itens"].append({"num": m.group(2), "texto": m.group(3).strip(), "prof": m.group(2).count(".")})
    return discs


def ler_manual():
    """{(disciplina normalizada, item): nível}. Disciplina pode vir abreviada (início do nome basta)."""
    out = []
    if not MANUAL.exists():
        return out
    for l in MANUAL.read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) >= 3 and re.fullmatch(r"[\d.]+", c[1]) and re.fullmatch(r"[0-5]", c[2]):
            out.append((nfc(c[0]).lower(), c[1].strip("."), int(c[2])))
    return out


# ---------------------------------------------------------------- cofre
def nivel_da_unidade(u, estado):
    if u is None:
        return 0, None
    dias = {}
    for d, erro, pct, _ in u.ocorrencias:
        v = pct if pct is not None else (0.0 if erro else 1.0)
        dias.setdefault(d, []).append(v)
    if not dias:
        return (1 if u.conteudo else 0), None
    ult = sorted(dias)[-3:]
    acerto = sum(sum(dias[d]) / len(dias[d]) for d in ult) / len(ult)
    bons = sum(1 for d in dias if sum(dias[d]) / len(dias[d]) >= 0.80)
    if acerto < 0.60:
        return 2, acerto
    if acerto < 0.80:
        return 3, acerto
    return (5 if bons >= 2 and estado == "em_dia" else 4), acerto


def headings_da_disciplina(pd, notas, cadernos, hoje):
    """Lista de headings (nota, título, nível, chave, unidade, tokens) das notas da disciplina."""
    fluencia = {s for s, _ in pd.FLUENCIA}
    pares_vistos, out = set(), []
    for stem in notas:
        if not pd.existe_nota(stem):
            continue
        pares = list(pd.FLUENCIA) if stem in fluencia else [(stem, None)]
        chave_par = tuple(s for s, _ in pares)
        if chave_par in pares_vistos:
            continue
        pares_vistos.add(chave_par)
        try:
            unidades = pd.analisar(pares, cadernos, hoje)
        except Exception as e:
            print(f"aviso: {stem}: {e}", file=sys.stderr)
            unidades = []
        info = {}
        for u in unidades:
            r = pd.classificar(u, hoje)
            estado = {"ler": "nao_visto", "questoes": "sem_teste", "revisar": "revisar", None: "em_dia"}[r[0] if r else None]
            nv, ac = nivel_da_unidade(u, estado)
            info[id(u)] = (nv, ac, estado)
        for s, _ in pares:
            if not pd.existe_nota(s):
                continue
            nota = pd.carregar(s)
            # unidade dona de cada linha: a do heading de checklist cujo escopo contém a linha (o mais interno)
            donos = []
            for u in unidades:
                if u.heading and u.heading[0].stem == nota.stem:
                    _, i, nivel, _ = u.heading
                    donos.append((i, i + 1 + len(nota.escopo(i, nivel)), nivel, u))
            pilha = []
            for i, nivel, txt in nota.headings:
                if i < nota.fim_cabecalho or any(a0 <= i < b0 for a0, b0 in nota.meta) or \
                        re.search(r"(?i)checklist|vinteum", txt):
                    continue
                while pilha and pilha[-1][1] >= nivel:
                    pilha.pop()
                pai = pilha[-1][0] if pilha else ""
                pilha.append((txt, nivel))
                dentro = [d for d in donos if d[0] <= i < d[1]]
                u = max(dentro, key=lambda d: d[2])[3] if dentro else None
                nv, ac, est = info.get(id(u), (0, None, "nao_visto")) if u else (0, None, "nao_visto")
                if u is None and nota.tem_conteudo(i, nivel):
                    nv = 1
                limpo = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]|\[\[([^\]]*)\]\]", lambda m: m.group(1) or m.group(2), txt)
                limpo = re.sub(r"[*_`]|\^[\w-]+$", "", limpo).strip()
                out.append({
                    "nota": nota.stem, "titulo": limpo, "nivel_h": nivel,
                    "chave": pd.chave_heading(txt), "tok": tokens(limpo), "tok_pai": tokens(pai),
                    "nv": nv, "acerto": ac, "estado": est,
                    "topico": u.topico if u else None,
                })
    return out


def casar(item, ancestrais, heads, df, n_docs, nota_pai=None):
    """Melhor heading para o item: fração (ponderada por idf) dos termos do item presentes no heading."""
    alvo = tokens(item["texto"])
    if not alvo:
        return None, 0.0
    pai_tok = ancestrais[0] if ancestrais else set()
    idf = {t: math.log(1 + n_docs / (1 + df.get(t, 0))) for t in alvo | pai_tok}
    total = sum(idf[t] for t in alvo) or 1
    palavras = [t for t in alvo if not t.isdigit()] or list(alvo)
    rara = max(palavras, key=lambda t: idf[t])
    ausente = df.get(rara, 0) == 0   # o termo mais raro do item não aparece em heading nenhum da disciplina
    conhecido = sum(idf[t] for t in alvo if df.get(t)) or 1
    curto = len(alvo) <= 3
    # contexto do item-pai: o heading tem de trazer o termo mais raro do pai ("Base de Cálculo" do ITR não é a do IPI)
    pai_conh, restritos = [], []
    for anc in ancestrais:   # o pai mais próximo que tenha termo próprio ("Tributos e Contribuições" → sobe ao Simples)
        pai_conh = [t for t in anc if df.get(t) and not t.isdigit() and t not in GENERICOS]
        if pai_conh:
            break
    if pai_conh:
        idf_p = {t: math.log(1 + n_docs / (1 + df[t])) for t in pai_conh}
        familia = [t for t in pai_conh if df[t] >= 3] or pai_conh   # termo que define uma família de headings
        chave_pai = max(familia, key=idf_p.get)
        restritos = [h for h in heads if chave_pai in h["tok"] or chave_pai in h["tok_pai"]]
    def melhor_em(cands):
        melhor, ms = None, 0.0
        for h in cands:
            ganho = sum(idf[t] for t in alvo & h["tok"])
            if not ganho:
                continue
            if curto and ausente and ganho / total < 0.6:
                continue   # item curto cujo termo central o cofre não tem (ex.: "regime falimentar")
            s = ganho / conhecido
            if s < (0.5 if curto else 0.35):
                continue
            # desempate: contexto do item-pai no heading ou no pai do heading; heading enxuto e mais específico
            s += 0.15 * sum(idf[t] for t in pai_tok & (h["tok"] | h["tok_pai"])) / (sum(idf[t] for t in pai_tok) or 1)
            s += 0.2 * ganho / (sum(math.log(1 + n_docs / (1 + df.get(t, 0))) for t in h["tok"]) or 1)
            s += 0.01 * h["nivel_h"]
            if nota_pai and h["nota"] == nota_pai:
                s += 0.15   # mesma nota do heading do item-pai
            if s > ms:
                melhor, ms = h, s
        return melhor, ms

    melhor, ms = melhor_em(restritos or heads)
    # fora da família do pai só item longo ou com termo raro ("Ativos ocultos" sim; "Fato Gerador" não)
    if melhor is None and restritos and rara not in GENERICOS and (not curto or df.get(rara, 0) <= 2):
        melhor, ms = melhor_em(heads)
    return melhor, ms


# ---------------------------------------------------------------- render
def esc(s):
    return html.escape(s, quote=True)


def link(h):
    alvo = f"{h['nota']}#{h['titulo']}"
    return (f'<a class="internal-link ev-ir" data-href="{esc(alvo)}" href="{esc(alvo)}" '
            f'title="{esc(h["nota"] + " › " + h["titulo"])}">↗</a>')


def rosca(fracoes, centro, sub):
    """Anel SVG com as frações por nível (soma 1), do dominado ao não estudado."""
    r, c = 52, 2 * math.pi * 52
    arcos, ini = [], 0.0
    for k, f in fracoes:
        if f <= 0:
            continue
        arcos.append(f'<circle class="ev-s-{k}" cx="60" cy="60" r="{r}" stroke-dasharray="{f * c:.2f} {c:.2f}" '
                     f'stroke-dashoffset="{-ini * c:.2f}"/>')
        ini += f
    return (f'<svg class="ev-rosca" viewBox="0 0 120 120"><g transform="rotate(-90 60 60)">{"".join(arcos)}</g>'
            f'<text x="60" y="58" class="ev-rosca-num">{centro}</text><text x="60" y="76" class="ev-rosca-sub">{sub}</text></svg>')


def linhas_tempo(historico):
    """Gráfico de linhas: tempo decorrido × estudado × bom ou dominado, um ponto por dia."""
    W, H, P = 600, 150, 8
    n = len(historico)
    def xy(i, v):
        return f"{P + i * (W - 2 * P) / (n - 1):.1f},{H - P - v * (H - 2 * P):.1f}"
    series = [("tempo", "Tempo"), ("estudado", "Estudado"), ("dominio", "Bom ou dominado")]
    polis = "".join(f'<polyline class="ev-l-{k}" points="{" ".join(xy(i, h[k]) for i, h in enumerate(historico))}"/>'
                    for k, _ in series)
    grade = "".join(f'<line class="ev-grade" x1="{P}" x2="{W - P}" y1="{H - P - g * (H - 2 * P):.1f}" '
                    f'y2="{H - P - g * (H - 2 * P):.1f}"/>' for g in (0, 0.5, 1))
    leg = "".join(f'<span><i class="ev-traco ev-l-{k}"></i>{r}</span>' for k, r in series)
    ini, fim = date.fromisoformat(historico[0]["data"]), date.fromisoformat(historico[-1]["data"])
    return (f'<svg class="ev-linhas" viewBox="0 0 {W} {H}" preserveAspectRatio="none">{grade}{polis}</svg>'
            f'<div class="ev-eixo"><span>{ini:%d/%m}</span><span>{fim:%d/%m}</span></div>'
            f'<div class="ev-legenda">{leg}</div>')


def main():
    ap = argparse.ArgumentParser(description="Edital da RFB pintado pelo domínio")
    ap.add_argument("--data")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--casamentos", metavar="DISCIPLINA")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.data) if a.data else date.today()

    pd = carregar("plano_dia", "plano-dia.py")
    pr = carregar("painel_rfb", "painel-rfb.py")
    cadernos = pd.ler_cadernos()
    incid = pd.incidencia_banca()
    manual = ler_manual()
    discs = ler_edital()
    if len(discs) != len(pr.DISCIPLINAS):
        sys.exit(f"edital com {len(discs)} disciplinas, painel-rfb.py com {len(pr.DISCIPLINAS)}: alinhe as duas listas")

    resumo = []
    for d, (nome_pr, modulo, notas) in zip(discs, pr.DISCIPLINAS):
        heads = headings_da_disciplina(pd, notas + EXTRAS.get(nome_pr, []), cadernos, hoje)
        df = {}
        for h in heads:
            for t in h["tok"]:
                df[t] = df.get(t, 0) + 1
        pais = {}
        for it in d["itens"]:
            pai_num = it["num"].rsplit(".", 1)[0] if "." in it["num"] else None
            pai = pais.get(pai_num)
            ancestrais, p_ = [], pai
            while p_:
                ancestrais.append(tokens(p_["texto"]))
                p_ = pais.get(p_["num"].rsplit(".", 1)[0]) if "." in p_["num"] else None
            h, s = casar(it, ancestrais, heads, df, len(heads) or 1,
                         pai["heading"]["nota"] if pai and pai["heading"] else None)
            it["heading"], it["score"], it["herdado"] = h, s, False
            if h is None and pai and pai["heading"]:
                it["heading"], it["herdado"] = pai["heading"], True
            hh = it["heading"]
            it["nivel"] = hh["nv"] if hh else 0
            it["acerto"] = hh["acerto"] if hh else None
            it["revisar"] = bool(hh and hh["estado"] == "revisar")
            it["fgv"] = incid.get((hh["nota"], hh["chave"]), 0) if hh and not it["herdado"] else 0
            it["manual"] = False
            for disc, num, nv in manual:
                if nfc(d["nome"]).lower().startswith(disc) and num == it["num"]:
                    it["nivel"], it["manual"] = nv, True
            pais[it["num"]] = it
        d["modulo"] = modulo
        if a.casamentos and nfc(a.casamentos).lower() in nfc(d["nome"]).lower():
            for it in d["itens"]:
                hh = it["heading"]
                alvo = f"{hh['nota']} › {hh['titulo']}" if hh else "—"
                print(f"{it['num']:>9} [{it['nivel']}] {it['score']:.2f}{' herd' if it['herdado'] else ''}  "
                      f"{it['texto'][:55]:<55} → {alvo[:80]}")
        cont = [sum(1 for it in d["itens"] if it["nivel"] == k) for k in range(6)]
        resumo.append((d, cont))

    if a.casamentos:
        return

    # ---- números gerais (cada item vale os pontos da disciplina divididos pelos itens dela)
    pts_total = sum(d["questoes"] * d["peso"] for d, _ in resumo)
    def frac(cond):
        return sum(d["questoes"] * d["peso"] * sum(1 for it in d["itens"] if cond(it)) / len(d["itens"])
                   for d, _ in resumo) / pts_total
    estudado, testado, dominio = frac(lambda i: i["nivel"] >= 1), frac(lambda i: i["nivel"] >= 2), \
        frac(lambda i: i["nivel"] >= 4)
    n_itens = sum(len(d["itens"]) for d, _ in resumo)
    prova = pd.PROVA_RFB if hasattr(pd, "PROVA_RFB") else date(2027, 3, 21)
    dias_total = (prova - INICIO_RFB).days
    dias_pass = max(0, min(dias_total, (hoje - INICIO_RFB).days))
    tempo = dias_pass / dias_total
    faltam = (prova - hoje).days
    sem_dom = sum(1 for d, _ in resumo for it in d["itens"] if it["nivel"] < 4)

    print(f"{hoje:%d/%m/%Y}: {n_itens} itens; estudado {estudado:.0%}, testado {testado:.0%}, bom/dominado {dominio:.0%} "
          f"(ponderado por pontos); tempo decorrido {tempo:.0%}, faltam {faltam} dias")
    for d, cont in resumo:
        print(f"  {d['nome'][:34]:<34} P{d['modulo']} {d['questoes']:>2}q  " + " ".join(f"{c:>3}" for c in cont))
    if a.dry:
        return

    # ---- histórico
    hist = {}
    if DADOS.exists():
        try:
            hist = {h["data"]: h for h in json.loads(DADOS.read_text(encoding="utf-8")).get("historico", [])}
        except (ValueError, KeyError):
            hist = {}
    hist[hoje.isoformat()] = {"data": hoje.isoformat(), "estudado": round(estudado, 4), "testado": round(testado, 4),
                              "dominio": round(dominio, 4), "tempo": round(tempo, 4)}
    historico = [hist[k] for k in sorted(hist)]
    DADOS.parent.mkdir(parents=True, exist_ok=True)
    DADOS.write_text(json.dumps({"gerado": hoje.isoformat(), "historico": historico}, ensure_ascii=False, indent=1),
                     encoding="utf-8")

    # ---- nota
    def pts(d):
        return d["questoes"] * d["peso"]
    por_nivel = [sum(pts(d) * cont[k] / len(d["itens"]) for d, cont in resumo) / pts_total for k in range(6)]
    ordem = (5, 4, 3, 2, 1, 0)
    ritmo = f"{sem_dom / faltam:.1f}".replace(".", ",") if faltam > 0 else "—"
    L = ["---", "tipo: painel", "cssclasses: [edital-v]", "---", ""]

    L.append('<div class="ev-hero">')
    L.append(rosca([(NIVEIS[k][0], por_nivel[k]) for k in ordem], f"{dominio:.0%}", "bom ou dominado"))
    L.append('<div class="ev-hero-txt">')
    L.append(f'<div class="ev-dias">{faltam} dias</div>')
    L.append(f'<div class="ev-sub">até a prova · {tempo:.0%} do tempo de preparo já passou</div>')
    L.append('<div class="ev-stats">' + "".join(
        f'<div><b>{v:.0%}</b><span>{r}</span></div>'
        for r, v in (("estudado", estudado), ("testado", testado), ("bom ou dominado", dominio))) + "</div>")
    L.append(f'<div class="ev-sub">{sem_dom} itens abaixo de bom: {ritmo} por dia até a prova</div>')
    L.append("</div></div>")
    L.append("")

    L += ["## Onde estão os pontos", ""]
    maxp = max(pts(d) for d, _ in resumo)
    L.append('<div class="ev-pontos">')
    for peso in (2, 1):
        L.append(f'<div class="ev-grupo">Peso {peso}</div>')
        for d, cont in sorted([r for r in resumo if r[0]["peso"] == peso], key=lambda r: -pts(r[0])):
            n = len(d["itens"])
            segs = "".join(f'<span class="ev-{NIVEIS[k][0]}" style="width:{cont[k] / n * 100:.2f}%"></span>'
                           for k in ordem if cont[k])
            bom = (cont[4] + cont[5]) / n
            L.append(f'<div class="ev-linha"><span class="ev-rot">{esc(d["nome"])}</span>'
                     f'<span class="ev-pista"><span class="ev-barra" style="width:{pts(d) / maxp * 100:.1f}%">{segs}</span></span>'
                     f'<span class="ev-val">{pts(d)} pts · {bom:.0%}</span></div>')
    L.append("</div>")
    L.append('<div class="ev-legenda">' + "".join(f'<span><i class="ev-{k}"></i>{r}</span>' for k, r in NIVEIS) + "</div>")
    L.append("")

    if len(historico) > 1:
        L += ["## Ritmo", "", linhas_tempo(historico), ""]

    L += ["## Itens do edital", ""]
    for d, cont in resumo:
        n = len(d["itens"])
        bom = (cont[4] + cont[5]) / n
        L.append(f'> [!edital]- {d["nome"]} · {pts(d)} pts · {bom:.0%} bom')
        L.append('> <ul class="ev-lista">')
        for it in d["itens"]:
            k = NIVEIS[it["nivel"]][0]
            fim = ""
            if it["fgv"]:
                fim += f'<span class="ev-fgv" title="FGV cobrou (incidência {it["fgv"]})">★</span>'
            if it["manual"]:
                fim += '<span class="ev-man" title="nível ajustado à mão">✎</span>'
            if it["acerto"] is not None:
                fim += f'<span class="ev-ac">{it["acerto"]:.0%}</span>'
            if it["heading"]:
                fim += link(it["heading"])
            dica = NIVEIS[it["nivel"]][1] + (" · revisar" if it["revisar"] else "")
            L.append(f'> <li class="ev-it ev-prof{min(it["prof"], 3)}"><i class="ev-{k}{" ev-rev" if it["revisar"] else ""}" '
                     f'title="{dica}"></i><span class="ev-num">{it["num"]}</span>'
                     f'<span class="ev-txt">{esc(it["texto"])}</span><span class="ev-fim">{fim}</span></li>')
        L.append("> </ul>")
        L.append("")

    L += ["", f"*Atualizado em {hoje:%d/%m/%Y} · itens em [[Edital 2026 - Conteúdo programático]] · "
          "ajustes à mão em [[Edital - domínio manual]]*", ""]
    SAIDA.write_text("\n".join(L), encoding="utf-8")
    print(f"gravado: {SAIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
