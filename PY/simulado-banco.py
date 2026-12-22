#!/usr/bin/env python3
"""
simulado-banco.py — o banco de questões reais (provas FGV e FCC resolvidas + cadernos do TEC) para a /simulado.

    python3 PY/simulado-banco.py --resumo                         # quantas questões por matéria, tamanho e cobertura
    python3 PY/simulado-banco.py --sortear 30                     # monta um simulado de 30 questões
    python3 PY/simulado-banco.py --sortear 20 --materias "CASP,Penal"   # só essas notas (parte do nome)
    python3 PY/simulado-banco.py --sortear 20 --modulo 2          # só o Módulo II (FGV) / bloco específico (FCC)
    python3 PY/simulado-banco.py --sortear 20 --especifico         # o mesmo que --modulo 2
    python3 PY/simulado-banco.py --sortear 30 --semente 7         # outro sorteio no mesmo dia
    python3 PY/simulado-banco.py --sortear 30 --incluir-cobertas  # deixa voltar questão já usada num log

Fontes, sem inventar critério:
  - PROVAS: `### Q<n>` de Questoes/Provas/<banca>*.md, banca-alvo e de apoio (PY/banca_alvo.py). Nota e heading =
    o primeiro [[link]] de "Na matéria" que existe em MATERIAS/. Fica de fora: questão anulada, gabarito com
    "discorda", legislação ou realidade de outro estado (GO, MT, SP, CE…) e, só com a régua FCC, inglês.
    Chave `<prova>#Q<n>`.
  - TEC: `### Q<n> · #<id>` de Questoes/Cadernos/<matéria>/*.md (bancas do banco: alvo e de apoio). Heading = a linha da nota de
    pontos cuja coluna Ref. TEC traz o #<id>. Sem heading, a questão fica de fora. Chave `<idCaderno>:Q<n>`.
  - COBERTA: a chave aparece na coluna Questão de algum log em Questoes/Aula/.
Tamanho pelo texto da questão (enunciado + alternativas): curta (até 600 caracteres), média (até 1.400), grande.
Sorteio: cota por matéria no formato da banca-alvo (FORMATOS, abaixo: FGV = edital da RFB de 2026, de RFB/RFB.md,
desde 18/12/2026, antes a prova de 2023; peso 2 no Módulo II, mostrado em cada questão; FCC = formato CE 2026 do RS arquivado), mistura de tamanhos 30/45/25, não cobertas primeiro,
depois prioridade do protocolo `.agents/skills/_shared/busca-questoes.md` (seção 4: ano, incidência nas provas
das bancas do banco, erro e acerto recente do Pedro) e cotas por fonte (seção 3), embaralhado com semente = data de hoje
(+ --semente). `--sem-pesos` volta ao critério antigo (provas antes do TEC). Só lê.
"""
import argparse
import importlib.util
import random
import re
import unicodedata
from datetime import date
from pathlib import Path
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parent))
from banca_alvo import BANCA_ALVO, BANCAS_BANCO  # noqa: E402

VAULT = Path(__file__).resolve().parent.parent
PROVAS = VAULT / "Questoes" / "Provas"
CADERNOS = VAULT / "Questoes" / "Cadernos"
AULA = VAULT / "Questoes" / "Aula"
PASTAS_NOTA = (VAULT / "MATERIAS",)  # RS arquivado (05/12/2026)
# "fora do programa RFB": rótulo da disciplina nas provas FGV estaduais (ICMS e lei estadual; desde 07/12/2026)
# Inglês só fica de fora na régua FCC: a prova da RFB (FGV) cobra Língua Inglesa (desde 07/12/2026)
FORA = re.compile(r"Legisla[cç][aã]o Tribut[aá]ria Estadual|Goi[aá]s|\(GO\)|Mato Grosso|\(MT\)|Realidade|"
                  r"Geografia|Hist[oó]ria|Auditoria fiscal \(MT\)|fora do programa RFB" + (r"|Ingl[eê]s" if BANCA_ALVO == "FCC" else ""), re.I)
RE_LINK = re.compile(r"\[\[([^\]|#]+)#([^\]|]+)(?:\|[^\]]*)?\]\]")
TAM = (("curta", 600), ("média", 1400), ("grande", 10 ** 9))
MISTURA = {"curta": 0.30, "média": 0.45, "grande": 0.25}


def nfc(s):
    return unicodedata.normalize("NFC", s)


def tamanho(txt):
    n = len(re.sub(r"<[^>]+>|\*\*|^> ?", "", txt, flags=re.M).strip())
    return next(r for r, lim in TAM if n <= lim), n


_notas = {}


def nota_path(nome):
    nome = nfc(nome.strip())
    if nome not in _notas:
        _notas[nome] = next((p / f"{nome}.md" for p in PASTAS_NOTA if (p / f"{nome}.md").exists()), None)
    return _notas[nome]


_pontos = {}


def pontos(nota):
    """`pontos` do frontmatter: questões da nota na prova da banca-alvo (RFB: questões × peso do edital de 2026)."""
    if nota not in _pontos:
        m = re.search(r"^pontos:\s*(\d+)", nfc(nota_path(nota).read_text(encoding="utf-8"))[:2000], re.M)
        _pontos[nota] = int(m.group(1)) if m else 0
    return _pontos[nota]


RE_ALT = re.compile(r"^(?:> ?)?(?:\(A\)|- \*\*A\)\*\*|\*\*A\)\*\*|A\))")


def assinatura(linhas):
    """Começo (100 letras) e fim (60) do enunciado + começo da alternativa A (40), só letras e sem acento. A mesma questão aparece
    com duas chaves (prova resolvida e caderno do TEC); a assinatura junta as duas no sorteio e na cobertura
    (20/12/2026). O fim do enunciado e a alternativa A separam questões diferentes com o mesmo texto-base."""
    txt, alt = [], ""
    for l in linhas:
        if RE_ALT.match(l.strip()):
            alt = RE_ALT.sub("", l.strip(), count=1)
            break
        if l.lstrip("> ").startswith("*") and "·" in l:      # linha de órgão/página do caderno do TEC
            continue
        if re.match(r"^\d+\.\s+\S", l.strip()):          # título de capítulo colado pelo caderno do Estratégia
            continue
        txt.append(l)
    letras = lambda x: re.sub(r"[^a-z]", "", norm(re.sub(r"<[^>]+>", "", x)))
    so, a = letras(" ".join(txt)), letras(alt)
    return f"{so[:100]}|{so[-60:]}|{a[:40]}" if len(so) >= 60 and a else None


def cobertas():
    chaves = set()
    for f in AULA.glob("*.md"):
        for linha in nfc(f.read_text(encoding="utf-8")).split("\n"):
            if not linha.startswith("| ") or "[[" not in linha:
                continue
            col = [c.strip() for c in linha.strip().strip("|").split("|")]
            if len(col) >= 12 and col[11]:
                chaves.update(k.strip() for k in col[11].split(","))
    return chaves


def ler_provas():
    out = []
    for f in sorted(p for b in BANCAS_BANCO for p in PROVAS.glob(f"{b}*.md")):
        prova = f.stem
        linhas = nfc(f.read_text(encoding="utf-8")).split("\n")
        ini = [i for i, l in enumerate(linhas) if re.match(r"^### Q\d+\s*$", l)] + [len(linhas)]
        for a, b in zip(ini, ini[1:]):
            bloco = linhas[a:b]
            cab = next((l for l in bloco if l.startswith("> [!question]")), "")
            m = re.match(r"^> \[!question\]-? Q(\d+) · ([^·]+) ·", cab)
            if not m or FORA.search(m.group(2)) or re.search(r"anulad", cab, re.I):
                continue
            gl = next((l for l in bloco if "**Gabarito:**" in l), "")
            g = re.search(r"\*\*Gabarito:\*\*\s*\S*\s*([A-E]|Certo|Errado)\b", gl)
            if not g or "discorda" in gl or re.search(r"anulad", gl, re.I):
                continue
            corpo = []
            for l in bloco[bloco.index(cab) + 1:]:
                if "**Gabarito:**" in l:
                    break
                corpo.append(l)
            link = None
            for l in bloco:
                for n, h in RE_LINK.findall(l):
                    if nota_path(n):
                        link = (nfc(n.strip()), nfc(h.strip()))
                        break
                if link:
                    break
            if not link:
                continue
            t, n = tamanho("\n".join(corpo))
            ano, fiscal = ano_cargo(prova, True)
            out.append(dict(chave=f"{prova}#Q{m.group(1)}", fonte="prova", nota=link[0], heading=link[1],
                            ano=ano, fiscal=fiscal, assin=assinatura(corpo),
                            gab=g.group(1), tam=t, chars=n, onde=f"{f.relative_to(VAULT)}:{a + 1}",
                            tema=cab.split("—", 1)[-1].strip()[:90]))
    return out


RE_FISCAL = re.compile(r"Auditor|Fiscal|Receita|SEFAZ|SEFIN|Tributos|AFTM|AFRE|Tributári|ISS|Fazenda")
RE_PROVA_STEM = re.compile(r"^(\S+)\s+(\d{4})\s+-\s+(.+?)\s+-\s+(.+?)(?:\s+\((.*?)\))?$")
RE_TEC_HDR = re.compile(r"^(\S+)\s+(.*?)(?:\s+\((.*?)\))?\s*(\d{4})?\s*$")


def ano_cargo(texto, prova):
    """(ano, cargo_fiscal) do nome da prova (`FCC 2025 - Órgão - Cargo`) ou do cabeçalho do TEC (`FCC Cargo (Órgão) 2024`)."""
    if prova:
        m = RE_PROVA_STEM.match(texto)
        ano = int(m.group(2)) if m else None
    else:
        m = RE_TEC_HDR.match(texto)
        ano = int(m.group(4)) if m and m.group(4) else None
    return ano, bool(RE_FISCAL.search(texto))


def logs_por_heading():
    """`nota#heading` normalizado → [(data, resultado)] das linhas dos logs de Questoes/Aula/."""
    por = {}
    for f in AULA.glob("*.md"):
        m = re.match(r"(\d{4}-\d{2}-\d{2})", f.stem)
        if not m:
            continue
        for linha in nfc(f.read_text(encoding="utf-8")).split("\n"):
            if not linha.startswith("| ") or "[[" not in linha:
                continue
            col = [c.strip() for c in linha.strip().strip("|").split("|")]
            lk = RE_LINK.search(col[1]) if len(col) >= 8 else None
            if lk:
                por.setdefault(norm(f"{lk.group(1)}#{lk.group(2)}"), []).append((m.group(1), col[7].lower()))
    return por


def incidencia_banca():
    """`nota#heading` normalizado → nº de provas das bancas do banco (alvo e apoio) que cobraram o heading
    (provas-recorrencia.py)."""
    try:
        spec = importlib.util.spec_from_file_location("provas_recorrencia", Path(__file__).parent / "provas-recorrencia.py")
        pr = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(pr)
        inc = {}
        for r in pr.linhas_registro(PROVAS):
            if r["prova"].startswith(BANCAS_BANCO) and pr.valida(r):
                inc.setdefault(norm(f"{r['nota']}#{r['heading']}"), set()).add(r["prova"])
        return {k: len(v) for k, v in inc.items()}
    except Exception:       # sem a incidência, o fator fica 1,0
        return {}


def pesar(banco):
    """prioridade (seção 4 do protocolo) e fonte/cota (seção 3) em cada questão."""
    logs, inc, hoje = logs_por_heading(), incidencia_banca(), date.today()
    for q in banco:
        hk = norm(f"{q['nota']}#{q['heading']}")
        regs = logs.get(hk, [])
        errou = any(r.startswith("err") for _, r in regs)
        acertou_14d = any(r.startswith("cert") and (hoje - date.fromisoformat(d)).days <= 14 for d, r in regs)
        p = 1.5 if (q["ano"] or 0) >= 2024 else 1.0 if (q["ano"] or 0) >= 2020 else 0.6
        p *= 1.5 if inc.get(hk, 0) >= 2 else 1.0
        p *= 1.5 if errou else 1.0
        p *= 0.7 if acertou_14d else 1.0
        q["prioridade"] = p
        # uma categoria só por questão, na ordem da seção 1: fila/erros (heading que o Pedro errou) ->
        # prova fiscal (FGV ou FCC) -> TEC fiscal -> TEC outros cargos
        if errou:
            q["cat"] = "fila"
        elif q["fonte"] == "prova" and q["fiscal"]:
            q["cat"] = "prova"
        elif q["fonte"] == "TEC" and q["fiscal"]:
            q["cat"] = "tec_fiscal"
        else:
            q["cat"] = "tec_outros"


def mapa_pontos(arq):
    """#id do TEC → (nota, heading), pela coluna Ref. TEC da nota de pontos."""
    mapa = {}
    if not arq or not arq.exists():
        return mapa
    cab = None
    for linha in nfc(arq.read_text(encoding="utf-8")).split("\n"):
        if not linha.startswith("|"):
            cab = None
            continue
        col = [c.strip() for c in linha.strip().strip("|").split("|")]
        if col and col[0] == "#":
            cab = col
            continue
        if not cab or set(linha) <= set("|- "):
            continue
        ih = next((i for i, c in enumerate(cab) if c.startswith("Heading")), None)
        ir = next((i for i, c in enumerate(cab) if c.startswith("Ref. TEC")), None)
        if ih is None or ir is None or len(col) <= max(ih, ir):
            continue
        lk = RE_LINK.search(col[ih])
        if not lk or not nota_path(lk.group(1)):
            continue
        for i in re.findall(r"#(\d+)", col[ir]):
            mapa.setdefault(i, (nfc(lk.group(1).strip()), nfc(lk.group(2).strip())))
    return mapa


def ler_tec():
    out = []
    for f in sorted(CADERNOS.rglob("*.md")):
        txt = nfc(f.read_text(encoding="utf-8"))
        idc = re.search(r"^idCaderno:\s*(\d+)", txt, re.M)
        pts = re.search(r'^pontos:\s*"\[\[(.+?)\]\]"', txt, re.M)
        if not idc:
            continue
        mapa = mapa_pontos(VAULT / f"{pts.group(1)}.md" if pts else None)
        linhas = txt.split("\n")
        ini = [i for i, l in enumerate(linhas) if l.startswith("### Q")] + [len(linhas)]
        for a, b in zip(ini, ini[1:]):
            m = re.match(r"^### Q(\d+) · #(\d+) · (.*?) · ", linhas[a])
            if not m or not m.group(3).startswith(BANCAS_BANCO) or m.group(2) not in mapa:
                continue
            bloco = linhas[a + 1:b]
            gl = next((l for l in bloco if l.startswith("Gabarito:")), "")
            g = re.search(r"Gabarito:\s*\**\s*([A-E]|Certo|Errado)\b", gl)
            corpo = [l for l in bloco if not l.startswith(("Gabarito:", "## "))]
            t, n = tamanho("\n".join(corpo))
            nota, h = mapa[m.group(2)]
            ano, fiscal = ano_cargo(m.group(3), False)
            out.append(dict(chave=f"{idc.group(1)}:Q{m.group(1)}", fonte="TEC", nota=nota, heading=h,
                            ano=ano, fiscal=fiscal, assin=assinatura(corpo),
                            gab=g.group(1) if g else "sem", tam=t, chars=n, onde=f"{f.relative_to(VAULT)}:{a + 1}",
                            tema=m.group(3)[:90]))
    return out


# Formatos por banca (desde 07/12/2026): questões por grupo na prova e as notas de MATERIAS/ de cada grupo.
# Nota fora do formato (Civil, Empresarial, Penal, Dir. Financeiro, Mat. Financeira na RFB) entra com peso 1:
# decisão do Pedro em 07/12/2026, ficam ativas no simulado.
FORMATOS = {
    # Edital da RFB de 2026 (FGV), RFB/RFB.md (seção 2, pesos do edital): Módulo I com 60 questões de peso 1,
    # Módulo II com 80 de peso 2. Até 17/12/2026 era a prova de 2023. CASP ficou fora (complementar).
    "FGV": {
        "Língua Portuguesa": (10, ["P1 - Língua Portuguesa"]),
        "Língua Inglesa": (6, ["P1 - Língua Inglesa"]),
        "Raciocínio Lógico e Estatística": (6, ["P1 - Raciocínio Lógico", "P1 - Estatística",
                                                "P2 - Estatística Aplicada"]),
        "Direito Constitucional": (8, ["P1 - Direito Constitucional"]),
        "Direito Administrativo": (8, ["P1 - Direito Administrativo"]),
        "Economia e Finanças Públicas": (6, ["P1 - Micro e Finanças Públicas", "P1 - Macro Economia",
                                             "P2 - Finanças Públicas"]),
        "Administração Geral e Pública": (6, ["P1 - Administração Geral",
                                              "P1 - Administração e Governança Pública"]),
        "Fluência de Dados": (10, ["P2 - Tecnologia da Informação", "P2 - Fluência de Dados BD",
                                   "P2 - Fluência de Dados CD", "P2 - Fluência de Dados SGE",
                                   "P2 - Fluência de Dados SGE-C"]),
        "Contabilidade Geral e Avançada": (12, ["P1 - Contabilidade Geral",
                                                "P2 - Contabilidade Avançada e de Custos"]),
        "Auditoria": (10, ["P1 - Auditoria"]),
        "Direito Tributário": (12, ["P2 - Direito Tributário", "P2 - Reforma Tributária"]),
        "Direito Previdenciário": (10, ["P2 - Direito Previdenciário"]),
        "Legislação Tributária": (12, ["P2 - Legislação Tributária Federal"]),
        "Comércio Internacional": (12, ["P2 - Comércio Internacional"]),
        "Legislação Aduaneira": (12, ["P2 - Legislação Aduaneira"]),
    },
    # Formato CE 2026 (a "aposta de trabalho" do RS, Detalhes/SEFAZ RS/SEFAZ RS.md, seção 2): questões em 160.
    "FCC": {
        "Legislação Tributária": (20, ["P2 - Legislação Tributária Estadual (RS)"]),
        "Direito Tributário": (20, ["P2 - Direito Tributário", "P2 - Reforma Tributária"]),
        "Cont. Avançada e Custos": (20, ["P2 - Contabilidade Avançada e de Custos"]),
        "Fluência de Dados": (10, ["P2 - Fluência de Dados BD", "P2 - Fluência de Dados CD", "P2 - Fluência de Dados SGE",
                                   "P2 - Fluência de Dados SGE-C", "P2 - Tecnologia da Informação"]),
        "Finanças Públicas": (10, ["P2 - Finanças Públicas"]),
        "Língua Portuguesa": (10, ["P1 - Língua Portuguesa"]),
        "MF/Estat./RL": (12, ["P2 - Matemática Financeira", "P1 - Estatística", "P2 - Estatística Aplicada",
                              "P1 - Raciocínio Lógico"]),
        "Adm. Pública": (10, ["P1 - Administração Geral", "P1 - Administração e Governança Pública"]),
        "Economia": (10, ["P1 - Macro Economia", "P1 - Micro e Finanças Públicas"]),
        "Direito": (12, ["P1 - Direito Constitucional", "P1 - Direito Administrativo", "P1 - Direito Civil",
                         "P1 - Penal", "P1 - Direito Empresarial"]),
        "Dir. Financeiro": (8, ["P1 - Direito Financeiro"]),
        "Cont. Geral e Pública": (10, ["P1 - Contabilidade Geral", "P2 - CASP"]),
        "Auditoria": (8, ["P1 - Auditoria"]),
    },
}
# Módulo II = tarde da RFB (FGV) ou bloco específico do CE (FCC); Módulo I = o resto do formato.
MODULO_2 = {
    "FGV": ("Contabilidade Geral e Avançada", "Auditoria", "Direito Tributário", "Direito Previdenciário",
            "Legislação Tributária", "Comércio Internacional", "Legislação Aduaneira"),
    "FCC": ("Legislação Tributária", "Direito Tributário", "Cont. Avançada e Custos", "Fluência de Dados",
            "Finanças Públicas"),
}
REGUA = BANCA_ALVO if BANCA_ALVO in FORMATOS else "FCC"
# Peso de cada questão no placar (edital RFB 2026: Módulo II vale 2). FCC: tudo peso 1.
PESO_GRUPO = {g: (2 if REGUA == "FGV" and g in MODULO_2["FGV"] else 1) for g in FORMATOS[REGUA]}
FORMATO = FORMATOS[REGUA]
MODULOS = {"2": MODULO_2[REGUA], "1": tuple(g for g in FORMATO if g not in MODULO_2[REGUA])}
GRUPO = {nfc(n): g for g, (_, ns) in FORMATO.items() for n in ns}


def repartir(n, pesos, rnd):
    """Maiores restos: n vagas na proporção dos pesos, sem mínimo garantido."""
    total = sum(pesos.values()) or 1
    base = {k: int(n * v / total) for k, v in pesos.items()}
    resto = sorted(pesos, key=lambda k: (-(n * pesos[k] / total - base[k]), rnd.random()))
    for k in resto[:n - sum(base.values())]:
        base[k] += 1
    return {k: v for k, v in base.items() if v}


def sortear(banco, n, sem, filtro, sem_pesos=False):
    rnd = random.Random(f"{date.today().isoformat()}-{sem}")
    if not sem_pesos:       # protocolo, seções 2/3: o simulado só usa gabarito oficial ou confiável
        banco = [q for q in banco if q["gab"] != "sem"]
    por_nota = {}
    for q in banco:
        por_nota.setdefault(q["nota"], []).append(q)
    if filtro:
        por_nota = {k: v for k, v in por_nota.items() if any(norm(x) in norm(k) for x in filtro)}
    grupos = {}
    for k in por_nota:
        grupos.setdefault(GRUPO.get(k, k), []).append(k)
    cota_grupo = repartir(n, {g: FORMATO[g][0] if g in FORMATO else 1 for g in grupos}, rnd)
    cota = {}
    for g, v in cota_grupo.items():         # dentro do grupo, pelo tamanho do banco de cada nota
        livre = {k: len(por_nota[k]) for k in grupos[g]}
        cota.update(repartir(min(v, sum(livre.values())), livre, rnd))
    tamanhos = [t for t, p in MISTURA.items() for _ in range(round(n * p))][:n]
    tamanhos += ["média"] * (n - len(tamanhos))
    rnd.shuffle(tamanhos)
    for qs in por_nota.values():
        rnd.shuffle(qs)
        for q in qs:
            q["_rnd"] = rnd.random()
        if sem_pesos:      # comportamento antigo: provas antes do TEC
            qs.sort(key=lambda q: (q["coberta"], q["gab"] == "sem", q["fonte"] != "prova"))
        else:              # protocolo seção 4: amostragem ponderada (chave = u^(1/prioridade)), não cobertas primeiro
            for q in qs:
                q["_key"] = q["_rnd"] ** (1 / q["prioridade"])
            qs.sort(key=lambda q: (q["coberta"], -q["_key"]))
    restante = {} if sem_pesos else cotas_fonte(n)
    escolha, usadas = [], set()
    vagas = [k for k, v in cota.items() for _ in range(v)]
    rnd.shuffle(vagas)
    for k, t in zip(vagas, tamanhos):
        hs = {q["heading"] for q in escolha if q["nota"] == k}
        livres = [q for q in por_nota[k] if q["chave"] not in usadas and q.get("assin") not in usadas]
        q = achar(livres, t, hs, restante)
        if q:
            escolha.append(q)
            usadas.add(q["chave"])
            if q.get("assin"):
                usadas.add(q["assin"])        # a mesma questão com a outra chave (prova × TEC) não volta
            if restante:
                restante[q["cat"]] -= 1       # negativo = teto relaxado (q["_estouro"])
    # vaga sem questão vai para outra matéria do mesmo módulo (depois, qualquer uma); o main() avisa o que faltou
    faltam = len(vagas) - len(escolha) + (n - len(vagas))
    perdeu = {k: v - sum(q["nota"] == k for q in escolha) for k, v in cota.items()}
    perdeu = {k: v for k, v in perdeu.items() if v > 0}
    mod2 = set(MODULO_2[REGUA])
    alvo2 = sum(v for k, v in perdeu.items() if GRUPO.get(k, k) in mod2)
    for i in range(faltam):
        ordem = sorted(por_nota, key=lambda k: ((GRUPO.get(k, k) in mod2) != (i < alvo2 or not perdeu),
                                                sum(q["nota"] == k for q in escolha), rnd.random()))
        for k in ordem:
            livres = [q for q in por_nota[k] if q["chave"] not in usadas and q.get("assin") not in usadas]
            q = achar(livres, "média", {q["heading"] for q in escolha if q["nota"] == k}, restante)
            if q:
                escolha.append(q)
                usadas.add(q["chave"])
                if q.get("assin"):
                    usadas.add(q["assin"])
                if restante:
                    restante[q["cat"]] -= 1
                break
    return escolha, cota


def achar(livres, t, hs, restante):
    """Sem pesos: primeira da ordem (tamanho e heading novo primeiro). Com pesos: a cota por fonte é TETO em
    todas as etapas; a fila/erros é a primeira a receber vaga (nunca passa da cota); entre as demais com vaga
    e candidato vence a de maior saldo; só sem nenhuma, o teto é relaxado."""
    if not restante:
        for filtra_tam, filtra_h in [(True, True), (False, True), (False, False)]:
            for q in livres:
                if (not filtra_tam or q["tam"] == t) and (not filtra_h or q["heading"] not in hs):
                    return q
        return None
    etapas = [(True, True, True), (True, False, True), (True, False, False),
              (False, True, True), (False, False, True), (False, False, False)]
    for com_teto, filtra_tam, filtra_h in etapas:
        melhor = {}          # primeiro candidato (na ordem ponderada) de cada fonte
        for q in livres:
            c = q["cat"]
            if c in melhor or (com_teto and restante.get(c, 0) <= 0):
                continue
            # a fila só passa da cota na última etapa: quando é a única questão que resta da matéria
            if c == "fila" and restante.get(c, 0) <= 0 and (com_teto or filtra_h):
                continue
            if (filtra_tam and q["tam"] != t) or (filtra_h and q["heading"] in hs):
                continue
            melhor[c] = q
        if melhor:
            q = max(melhor.values(), key=lambda x: (x["cat"] == "fila", restante.get(x["cat"], 0), x["_key"]))
            q["_estouro"] = not com_teto
            return q
    return None


def cotas_fonte(n):
    """Seção 3 do protocolo. O banco do simulado só tem as bancas do banco (alvo e apoio), então 'outras bancas'
    (5%) vai para o TEC fiscal."""
    fila, prova, outros = int(n * 0.15), round(n * 0.30), round(n * 0.15)
    return {"fila": fila, "prova": prova, "tec_outros": outros, "tec_fiscal": n - fila - prova - outros}


ROTULO = {"prova": "prova fiscal", "tec_fiscal": "TEC fiscal", "tec_outros": "TEC outros cargos",
          "fila": "fila/erros"}


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--resumo", action="store_true")
    ap.add_argument("--sortear", type=int)
    ap.add_argument("--materias")
    ap.add_argument("--semente", default="0")
    ap.add_argument("--incluir-cobertas", action="store_true")
    ap.add_argument("--modulo", choices=("1", "2"), help="só um módulo do formato (FGV: manhã 1, tarde 2)")
    ap.add_argument("--especifico", action="store_true", help="o mesmo que --modulo 2")
    ap.add_argument("--incluir-sem-lastro", action="store_true",
                    help="não tira do sorteio as questões que a nota não cita (PY/questao-compacta.py, tem_lastro)")
    ap.add_argument("--sem-pesos", action="store_true",
                    help="comportamento antigo: não cobertas, depois provas antes do TEC (sem prioridade nem cotas por fonte)")
    a = ap.parse_args()
    cob = cobertas()
    banco = ler_provas() + ler_tec()
    assin_cob = {q["assin"] for q in banco if q["chave"] in cob and q.get("assin")}
    for q in banco:
        q["coberta"] = q["chave"] in cob or q.get("assin") in assin_cob
    if not a.sem_pesos:
        pesar(banco)
    filtro = [x.strip() for x in a.materias.split(",")] if a.materias else None
    modulo = "2" if a.especifico else a.modulo
    if modulo:
        filtro = [n for g in MODULOS[modulo] for n in FORMATO[g][1]]
    if a.resumo or not a.sortear:
        linhas = {}
        for q in banco:
            r = linhas.setdefault(q["nota"], {"prova": 0, "TEC": 0, "curta": 0, "média": 0, "grande": 0, "livres": 0})
            r[q["fonte"]] += 1
            r[q["tam"]] += 1
            r["livres"] += not q["coberta"]
        print(f"Formato: {REGUA} · " + " · ".join(f"{g} {q}" for g, (q, _) in FORMATO.items()))
        print("| Nota | grupo | pontos | provas | TEC | curta | média | grande | não cobertas |")
        print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for k in sorted(linhas, key=lambda x: (GRUPO.get(x) is None, -pontos(x), x)):
            r = linhas[k]
            print(f"| {k} | {GRUPO.get(k, 'fora do formato')} | {pontos(k)} | {r['prova']} | {r['TEC']} | {r['curta']} | {r['média']} | {r['grande']} | {r['livres']} |")
        print(f"\nTotal: {len(banco)} questões ({sum(q['fonte'] == 'prova' for q in banco)} de provas "
              f"({sum(q['chave'].startswith(BANCA_ALVO) and q['fonte'] == 'prova' for q in banco)} {BANCA_ALVO}), "
              f"{sum(q['fonte'] == 'TEC' for q in banco)} do TEC), {sum(not q['coberta'] for q in banco)} não cobertas.")
        if not a.sortear:
            return
    if not a.incluir_cobertas:
        banco = [q for q in banco if not q["coberta"]]
    fora_lastro = 0
    if not a.incluir_sem_lastro:  # desde 20/12/2026: questão que a nota não cita fica fora (era ~23% do sorteio)
        import importlib.util
        spec = importlib.util.spec_from_file_location("questao_compacta", Path(__file__).with_name("questao-compacta.py"))
        qc = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(qc)
        antes = len(banco)
        banco = [q for q in banco if qc.tem_lastro(q["nota"], q["onde"])]
        fora_lastro = antes - len(banco)
    escolha, cota = sortear(banco, a.sortear, a.semente, filtro, a.sem_pesos)
    print(f"SIMULADO — {len(escolha)} questões · semente {date.today().isoformat()}-{a.semente}")
    print("Cotas: " + " · ".join(f"{k.split(' - ', 1)[-1]} {v}" for k, v in sorted(cota.items(), key=lambda x: -x[1])))
    grupos = {g: q for g, (q, ns) in FORMATO.items() if not filtro or any(norm(x) in norm(n) for x in filtro for n in ns)}
    total = sum(grupos.values()) or 1
    faltou = []
    for g, q in grupos.items():      # proporção do edital × o que o banco conseguiu dar
        esperado, veio = int(a.sortear * q / total), sum(GRUPO.get(nfc(x["nota"])) == g for x in escolha)
        if veio < esperado:
            faltou.append(f"{g} {veio}/{esperado}")
    if faltou or len(escolha) < a.sortear:
        print(f"⚠️ BANCO CURTO: {len(escolha)} de {a.sortear} · abaixo do edital: {' · '.join(faltou) or '—'} (vagas repassadas a outras matérias)")
    print("Tamanhos: " + " · ".join(f"{t} {sum(q['tam'] == t for q in escolha)}" for t in MISTURA))
    if fora_lastro:
        print(f"Sem lastro na nota (fora do sorteio): {fora_lastro} · --incluir-sem-lastro para usar")
    if not a.sem_pesos:
        alvo = cotas_fonte(a.sortear)
        anos = [q["ano"] for q in escolha if q["ano"]]
        estouro = sum(bool(q.get("_estouro")) for q in escolha)
        print("Fontes (obtido/cota): " + " · ".join(f"{ROTULO[c]} {sum(q['cat'] == c for q in escolha)}/{alvo[c]}" for c in ROTULO)
              + f" | anos {min(anos) if anos else '?'}–{max(anos) if anos else '?'}"
              + (f" | teto relaxado em {estouro} (sem candidato de outra fonte)" if estouro else ""))
        print(f"anos: 2024+ {sum(a >= 2024 for a in anos)} · 2020-23 {sum(2020 <= a < 2024 for a in anos)}"
              f" · <2020 {sum(a < 2020 for a in anos)}")
    for i, q in enumerate(escolha, 1):
        peso = PESO_GRUPO.get(GRUPO.get(nfc(q['nota'])), 1)
        print(f"\n{i}. {q['chave']} · {q['fonte']} · {q['tam']} ({q['chars']}) · gab {q['gab']} · peso {peso}"
              f"\n   [[{q['nota']}#{q['heading']}]]\n   {q['onde']} · {q['tema']}")


if __name__ == "__main__":
    main()
