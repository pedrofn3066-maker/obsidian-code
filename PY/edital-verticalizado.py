#!/usr/bin/env python3
"""
edital-verticalizado.py — o edital da RFB (Auditor-Fiscal) item a item, pintado pelo domínio do Pedro (desde 20/12/2026).

    python3 PY/edital-verticalizado.py            # grava RFB/Edital verticalizado.md e a linha do dia no JSON
    python3 PY/edital-verticalizado.py --dry      # só o resumo no terminal
    python3 PY/edital-verticalizado.py --reconstruir   # refaz o histórico desde 05/12/2026 com o critério e as notas de hoje
    python3 PY/edital-verticalizado.py --casamentos "Auditoria"   # mostra item → heading de uma disciplina

Lê:
  RFB/Edital 2026 - Conteúdo programático.md   itens do Anexo I (um por linha, "- **1.2.3** texto")
  RFB/Edital - domínio manual.md                ajustes à mão, vencem o automático: tabela Disciplina | Item | Nível e
                                                tabela Disciplina | Item | [[Nota#Heading]] (onde o item está)
  MATERIAS/ + Questoes/Diario                    pelo PY/plano-dia.py (mesmo casamento de heading e de caderno)
Escreve só RFB/Edital verticalizado.md e Painel/dados/edital-rfb.json (`historico`, uma linha por dia, e `sem_teste`,
os headings com item do edital ainda sem questão, que o PY/plano-dia.py usa para ordenar os tópicos).

Nível de cada item (critério de 21/12/2026: a prova vem do heading que casou com o item, não do tópico inteiro):
  0 sem texto       heading sem conteúdo escrito, ou nenhum heading casou
  1 sem questões    tem texto na nota, nenhuma questão da /aula no heading (ou dentro dele) nem caderno do TEC no tópico
  2 fraco           acerto < 60% nos últimos 3 dias de teste
  3 regular         60% a 79%, ou 80%+ com menos de MIN_BOM questões, ou capítulo com menos da metade dos subtópicos testada
  4 bom             80% ou mais, com pelo menos MIN_BOM questões
  5 dominado        80% ou mais em 2 dias diferentes no próprio heading e nada pendente no plano
Item sem casamento próprio herda o do item-pai. "revisar" (revisão vencida ou erro recente) vira um anel no item.
Cota da semana: itens sem questão ÷ semanas até o prazo. Peso 2: a data de cada matéria em FECHAR_PESO_2 (PY/plano-dia.py,
desde 23/12/2026); peso 1: fim da amplitude (depois dela, da consolidação). Peso 2
conta o edital inteiro; peso 1, só os itens que a FGV já cobrou (mesma regra do plano).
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
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
# notas que entram no casamento além das do painel-rfb.py (o conteúdo do edital mora nelas)
EXTRAS = {"Legislação Tributária": ["P2 - Reforma Tributária", "P2 - Direito Tributário"], "Direito Tributário": ["P1 - Penal"],
          "Legislação Aduaneira": ["P2 - Reforma Tributária"]}
FONTE = RAIZ / "RFB" / "Edital 2026 - Conteúdo programático.md"
MANUAL = RAIZ / "RFB" / "Edital - domínio manual.md"
SAIDA = RAIZ / "RFB" / "Edital verticalizado.md"
DADOS = RAIZ / "Painel" / "dados" / "edital-rfb.json"
PAINEL = RAIZ / "Painel" / "dados" / "painel-rfb.json"
LIDOS = RAIZ / "Painel" / "dados" / "leituras.json"   # trechos marcados "Li este trecho" (PY/leitura-dia.py)
MIN_BOM = 3          # questões para um item poder ser "bom"
JANELA_RITMO = 14    # dias do ritmo real
MINIMO = {1: 30, 2: 80}   # pontos mínimos por módulo (edital, 9.6.12)
INICIO_RFB = date(2026, 12, 5)   # início do foco na RFB (memória do projeto)
NIVEIS = [
    ("nao", "Sem texto na nota"), ("lido", "Com texto, sem questões"), ("fraco", "Fraco (<60%)"),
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


def ler_ligacoes():
    """[(disciplina normalizada, item, nota, heading)] da seção "Ligações à mão" da mesma nota: dizem em que heading está o
    item, quando o título não se parece com o texto do edital. O nível continua vindo das questões do heading."""
    out = []
    if MANUAL.exists():
        for l in MANUAL.read_text(encoding="utf-8").split("\n"):
            m = re.match(r"\|\s*([^|]+?)\s*\|\s*([\d.]+)\s*\|\s*\[\[([^#\]|]+)#(.+?)\]\]\s*\|", nfc(l))
            if m:
                out.append((m[1].lower(), m[2].strip("."), m[3].strip(), m[4].strip()))
    return out


# ---------------------------------------------------------------- cofre
def provas_da_aula(pd, hoje):
    """{(nota, chave_heading): [(dia, acertou)]} do log da /aula até `hoje`. Acerto marcado `?` não conta como acerto."""
    out = {}
    for c in pd.fila_aula(hoje):
        k = (nfc(c["nota_txt"]), pd.chave_heading(c["head_txt"]))
        for r in c["hist"]:
            d = date.fromisoformat(r["arq"][:10])
            if d <= hoje:
                out.setdefault(k, []).append((d, r["res"] == "certa" and (r.get("conf") or "").strip() != "?"))
    return out


def nivel_do_heading(proprias, tec, tem_texto, pendente, cobertura):
    """(nível, acerto). proprias: [(dia, acertou)] do heading e do que está dentro dele; tec: [(dia, acerto, peso)] dos
    cadernos do TEC no tópico; cobertura: fração dos subtópicos com texto já testada (None se não é capítulo)."""
    dias = {}
    for d, ok in proprias:
        x = dias.setdefault(d, [0.0, 0.0]); x[0] += ok; x[1] += 1
    so_aula = {d: a / n for d, (a, n) in dias.items()}
    for d, pct, n in tec:
        x = dias.setdefault(d, [0.0, 0.0]); x[0] += pct * n; x[1] += n
    if not dias:
        return (1 if tem_texto else 0), None
    ult = sorted(dias)[-3:]
    acerto = sum(dias[d][0] for d in ult) / sum(dias[d][1] for d in ult)
    if acerto < 0.60:
        return 2, acerto
    if acerto < 0.80 or sum(n for _, n in dias.values()) < MIN_BOM or (cobertura is not None and cobertura < 0.5):
        return 3, acerto
    return (5 if sum(1 for v in so_aula.values() if v >= 0.80) >= 2 and not pendente else 4), acerto


def headings_da_disciplina(pd, notas, cadernos, hoje, provas):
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
            tec = [(d, pct if pct is not None else 0.0, max(1, min(10, c.total / max(1, len(c.itens)))))
                   for d, erro, pct, c in u.ocorrencias if c.origem != "aula" and c.total]
            info[id(u)] = (tec, estado)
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
            com_texto = {h[0] for h in pd.folhas_com_texto(nota, nota.headings)}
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
                tec, est = info.get(id(u), ([], "nao_visto")) if u else ([], "nao_visto")
                esc = nota.escopo(i, nivel)
                subs = [(j, pd.chave_heading(tx)) for j, _, tx in nota.headings if j in esc]
                chaves = {pd.chave_heading(txt)} | {k for _, k in subs}
                proprias = [q for k in chaves for q in provas.get((nota.stem, k), [])]
                folhas = [k for j, k in subs if j in com_texto]
                cobertura = sum(1 for k in folhas if provas.get((nota.stem, k))) / len(folhas) if len(folhas) >= 3 else None
                nv, ac = nivel_do_heading(proprias, tec, nota.tem_conteudo(i, nivel), est == "revisar", cobertura)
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
    # empate de idf resolvido pelo texto do termo: sem isso a ordem do set muda o heading (e o nível) a cada rodada
    rara = max(palavras, key=lambda t: (idf[t], t))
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
        chave_pai = max(familia, key=lambda t: (idf_p[t], t))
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
    series = [("tempo", "Tempo"), ("estudado", "Com texto"), ("dominio", "Bom ou dominado")]
    polis = "".join(f'<polyline class="ev-l-{k}" points="{" ".join(xy(i, h[k]) for i, h in enumerate(historico))}"/>'
                    for k, _ in series)
    grade = "".join(f'<line class="ev-grade" x1="{P}" x2="{W - P}" y1="{H - P - g * (H - 2 * P):.1f}" '
                    f'y2="{H - P - g * (H - 2 * P):.1f}"/>' for g in (0, 0.5, 1))
    leg = "".join(f'<span><i class="ev-traco ev-l-{k}"></i>{r}</span>' for k, r in series)
    ini, fim = date.fromisoformat(historico[0]["data"]), date.fromisoformat(historico[-1]["data"])
    return (f'<svg class="ev-linhas" viewBox="0 0 {W} {H}" preserveAspectRatio="none">{grade}{polis}</svg>'
            f'<div class="ev-eixo"><span>{ini:%d/%m}</span><span>{fim:%d/%m}</span></div>'
            f'<div class="ev-legenda">{leg}</div>')


def calcular(pd, pr, hoje, cadernos, incid, manual, casamentos=None):
    """[(disciplina com itens pintados, contagem por nível)] em `hoje`."""
    provas = provas_da_aula(pd, hoje)
    discs = ler_edital()
    if len(discs) != len(pr.DISCIPLINAS):
        sys.exit(f"edital com {len(discs)} disciplinas, painel-rfb.py com {len(pr.DISCIPLINAS)}: alinhe as duas listas")
    resumo, ligacoes, de_fora = [], ler_ligacoes(), {}
    for d, (nome_pr, modulo, notas) in zip(discs, pr.DISCIPLINAS):
        heads = headings_da_disciplina(pd, notas + EXTRAS.get(nome_pr, []), cadernos, hoje, provas)
        df = {}
        for h in heads:
            for t in h["tok"]:
                df[t] = df.get(t, 0) + 1
        fixos = {}
        for disc, num, nota, titulo in ligacoes:
            if not nfc(d["nome"]).lower().startswith(disc):
                continue
            cand = [h for h in heads if nfc(h["nota"]) == nota]
            if not cand:   # heading de nota de outra disciplina (ex.: Auditoria → Contabilidade Avançada)
                if nota not in de_fora:
                    de_fora[nota] = headings_da_disciplina(pd, [nota], cadernos, hoje, provas)
                cand = de_fora[nota]
            alvo = next((h for h in cand if h["chave"] == pd.chave_heading(titulo)), None)
            if alvo:
                fixos[num] = alvo
            else:
                print(f"ATENÇÃO: ligação à mão sem heading: {d['nome']} {num} → {nota}#{titulo}", file=sys.stderr)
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
            nucleo = re.split(r"[:,;(]", it["texto"])[0].strip(" .")
            if h is None and nucleo != it["texto"].strip(" ."):
                # item longo dilui o termo central ("Debêntures, conceito, avaliação…"): tenta só o começo dele
                h, s = casar(dict(it, texto=nucleo), ancestrais, heads, df, len(heads) or 1,
                             pai["heading"]["nota"] if pai and pai["heading"] else None)
                if s < 0.7:
                    h, s = None, 0.0   # "Participações Societárias" não é "Participações Estatutárias nos Lucros"
            if it["num"] in fixos:
                h, s = fixos[it["num"]], 9.0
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
        if casamentos and nfc(casamentos).lower() in nfc(d["nome"]).lower():
            for it in d["itens"]:
                hh = it["heading"]
                alvo = f"{hh['nota']} › {hh['titulo']}" if hh else "—"
                print(f"{it['num']:>9} [{it['nivel']}] {it['score']:.2f}{' herd' if it['herdado'] else ''}  "
                      f"{it['texto'][:55]:<55} → {alvo[:80]}")
        cont = [sum(1 for it in d["itens"] if it["nivel"] == k) for k in range(6)]
        resumo.append((d, cont))
    return resumo


def geral(resumo):
    """(com texto, testado, bom ou dominado), ponderado por pontos: cada item vale pontos da disciplina ÷ itens dela."""
    pts_total = sum(d["questoes"] * d["peso"] for d, _ in resumo)
    return tuple(sum(d["questoes"] * d["peso"] * sum(cont[k:]) / len(d["itens"]) for d, cont in resumo) / pts_total
                 for k in (1, 2, 4))


def conta_na_cota(d, it):
    return d["peso"] == 2 or bool(it["fgv"])


def linha_historico(hoje, resumo, tempo):
    e, t, b = geral(resumo)
    return {"data": hoje.isoformat(), "estudado": round(e, 4), "testado": round(t, 4), "dominio": round(b, 4),
            "tempo": round(tempo, 4),
            "sem_teste": {d["nome"]: sum(1 for it in d["itens"] if it["nivel"] < 2 and conta_na_cota(d, it)) for d, _ in resumo}}


def prazo_da_cota(pd, hoje):
    """(fase, último dia dela) em que a cobertura tem de fechar: amplitude; passada, consolidação; depois, a prova."""
    for semana, fase in pd.FASES_RFB:
        fim = pd.INICIO_CICLO_RFB + timedelta(weeks=semana) - timedelta(days=1) if semana < 1000 else pd.PROVA_RFB
        if fase != "núcleo" and hoje < fim:
            return fase, min(fim, pd.PROVA_RFB)
    return "reta final", pd.PROVA_RFB


def cotas(pd, resumo, historico, hoje, padrao):
    """[(disciplina, pontos, peso, sem teste, cota/semana, ritmo/semana ou None, dia em que fecha ou None, prazo)].
    Prazo: o de FECHAR_PESO_2 (PY/plano-dia.py); sem data lá, o padrão. Mesma conta de semanas do plano do dia."""
    base = [h for h in historico if h.get("sem_teste") and h["data"] < hoje.isoformat()
            and date.fromisoformat(h["data"]) >= hoje - timedelta(days=JANELA_RITMO)]
    out = []
    for d, _ in resumo:
        falta = sum(1 for it in d["itens"] if it["nivel"] < 2 and conta_na_cota(d, it))
        prazo = pd.FECHAR_PESO_2[d["nome"]][1] if d["nome"] in pd.FECHAR_PESO_2 else padrao
        semanas = max(1.0, ((prazo - hoje).days + 1) / 7)
        ritmo = fecha = None
        if base:
            dd = (hoje - date.fromisoformat(base[0]["data"])).days
            ritmo = max(0.0, (base[0]["sem_teste"].get(d["nome"], falta) - falta) / dd * 7)
            if falta and ritmo:
                fecha = hoje + timedelta(days=math.ceil(falta / ritmo * 7))
        out.append((d["nome"], d["questoes"] * d["peso"], d["peso"], falta, falta / semanas, ritmo, fecha, prazo))
    return sorted(out, key=lambda x: (-x[2], -x[4]))


def main():
    ap = argparse.ArgumentParser(description="Edital da RFB pintado pelo domínio")
    ap.add_argument("--data")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--casamentos", metavar="DISCIPLINA")
    ap.add_argument("--reconstruir", action="store_true", help="refaz o histórico desde 05/12/2026")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.data) if a.data else date.today()

    pd = carregar("plano_dia", "plano-dia.py")
    pr = carregar("painel_rfb", "painel-rfb.py")
    cadernos = pd.ler_cadernos()
    incid = pd.incidencia_banca()
    manual = ler_manual()
    resumo = calcular(pd, pr, hoje, cadernos, incid, manual, a.casamentos)
    if a.casamentos:
        return

    # ---- números gerais (cada item vale os pontos da disciplina divididos pelos itens dela)
    pts_total = sum(d["questoes"] * d["peso"] for d, _ in resumo)
    estudado, testado, dominio = geral(resumo)
    n_itens = sum(len(d["itens"]) for d, _ in resumo)
    prova = pd.PROVA_RFB if hasattr(pd, "PROVA_RFB") else date(2027, 3, 21)
    dias_total = (prova - INICIO_RFB).days
    dias_pass = max(0, min(dias_total, (hoje - INICIO_RFB).days))
    tempo = dias_pass / dias_total
    faltam = (prova - hoje).days
    print(f"{hoje:%d/%m/%Y}: {n_itens} itens; com texto {estudado:.0%}, testado {testado:.0%}, bom/dominado {dominio:.0%} "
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
    if a.reconstruir:
        hist, dia = {}, INICIO_RFB
        while dia < hoje:
            hist[dia.isoformat()] = linha_historico(dia, calcular(pd, pr, dia, cadernos, incid, manual),
                                                    (dia - INICIO_RFB).days / dias_total)
            dia += timedelta(days=1)
    hist[hoje.isoformat()] = linha_historico(hoje, resumo, tempo)
    historico = [hist[k] for k in sorted(hist)]
    sem_teste = {}
    for d, _ in resumo:
        for it in d["itens"]:
            if it["heading"] and it["nivel"] < 2:
                k = (it["heading"]["nota"], it["heading"]["chave"])
                sem_teste[k] = sem_teste.get(k, 0) + 1
    DADOS.parent.mkdir(parents=True, exist_ok=True)
    # linha do 00 INÍCIO: itens de peso 2 sem questão, cota e ritmo por semana, e as disciplinas que não fecham no prazo
    t2 = [x for x in cotas(pd, resumo, historico, hoje, prazo_da_cota(pd, hoje)[1]) if x[2] == 2]
    prazo_p2 = max(x[7] for x in t2)
    ritmos = [x[5] for x in t2 if x[5] is not None]
    cota_p2 = {"falta": sum(x[3] for x in t2), "cota": math.ceil(sum(x[4] for x in t2)), "prazo": prazo_p2.isoformat(),
               "ritmo": round(sum(ritmos)) if ritmos else None,
               "atrasadas": [x[0] for x in t2 if ritmos and x[3] and (x[6] is None or x[6] > x[7])]}
    DADOS.write_text(json.dumps({"gerado": hoje.isoformat(), "cota": cota_p2, "sem_teste": [[n, k, q] for (n, k), q in sorted(sem_teste.items())],
                                 "historico": historico}, ensure_ascii=False, indent=1),
                     encoding="utf-8")

    # ---- nota
    def pts(d):
        return d["questoes"] * d["peso"]
    por_nivel = [sum(pts(d) * cont[k] / len(d["itens"]) for d, cont in resumo) / pts_total for k in range(6)]
    ordem = (5, 4, 3, 2, 1, 0)
    fase_cota, prazo = prazo_da_cota(pd, hoje)
    tab = cotas(pd, resumo, historico, hoje, prazo)
    prazo_p2 = max(x[7] for x in tab if x[2] == 2)
    num = lambda x: f"{x:.1f}".replace(".", ",")
    falta2, cota2 = sum(x[3] for x in tab if x[2] == 2), sum(x[4] for x in tab if x[2] == 2)
    ritmo2 = sum(x[5] or 0 for x in tab if x[2] == 2) if any(x[5] is not None for x in tab) else None
    lidos = set(json.loads(LIDOS.read_text(encoding="utf-8"))) if LIDOS.exists() else set()
    L = ["---", "tipo: painel", "cssclasses: [edital-v]", "---", ""]

    L.append('<div class="ev-hero">')
    L.append(rosca([(NIVEIS[k][0], por_nivel[k]) for k in ordem], f"{dominio:.0%}", "bom ou dominado"))
    L.append('<div class="ev-hero-txt">')
    L.append(f'<div class="ev-dias">{faltam} dias</div>')
    L.append(f'<div class="ev-sub">até a prova · {tempo:.0%} do tempo de preparo já passou</div>')
    L.append('<div class="ev-stats">' + "".join(
        f'<div><b>{v:.0%}</b><span>{r}</span></div>'
        for r, v in (("com texto na nota", estudado), ("testado", testado), ("bom ou dominado", dominio))) + "</div>")
    L.append(f'<div class="ev-sub">Peso 2: {falta2} itens sem questão · cota de {math.ceil(cota2)} por semana · última matéria fecha em {prazo_p2:%d/%m}'
             + (f' · ritmo de {num(ritmo2)}' if ritmo2 is not None else "") + "</div>")
    try:
        prov = {m: sum(d["provaveis"] for d in json.loads(PAINEL.read_text(encoding="utf-8"))["disciplinas"]
                       if d["modulo"] == m) for m in (1, 2)}
        L.append('<div class="ev-sub">Pelo acerto em treino (otimista): ' + " · ".join(
            f'Módulo {"I" * m} {prov[m]:.0f} pts, mínimo {MINIMO[m]}' for m in (1, 2)) + "</div>")
    except (FileNotFoundError, ValueError, KeyError):
        pass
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

    L += ["## Cota da semana", "",
          f"Itens sem questão, para testar todos até o prazo de cada matéria. Peso 1: só o que a FGV já cobrou, até o fim da {fase_cota} ({prazo:%d/%m}).", "",
          "| Disciplina | Sem questão | Prazo | Cota/semana | Ritmo/semana | Nesse ritmo |", "| --- | ---: | --- | ---: | ---: | --- |"]
    sem_texto = {d["nome"]: sum(1 for it in d["itens"] if it["nivel"] == 0 and conta_na_cota(d, it)) for d, _ in resumo}
    for nome, _, _, falta, cota, rit, fecha, limite in tab:
        if falta:
            quando = "—" if rit is None else ("não fecha" if not fecha or fecha >= prova else f"{fecha:%d/%m}")
            L.append(f"| {nome} | {falta}{f' ({sem_texto[nome]} sem heading)' if sem_texto[nome] else ''} | {limite:%d/%m} | {math.ceil(cota)} | {num(rit) if rit is not None else '—'} | "
                     f"{'**' + quando + '**' if quando == 'não fecha' or (fecha and fecha > limite) else quando} |")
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
            if it["nivel"] == 1 and it["heading"] and f"{it['heading']['nota']}#{it['heading']['chave']}" in lidos:
                fim += '<span class="ev-ac">lido</span>'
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
