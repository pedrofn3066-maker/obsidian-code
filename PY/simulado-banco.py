#!/usr/bin/env python3
"""
simulado-banco.py — o banco de questões reais (provas FCC resolvidas + cadernos do TEC) para a /simulado.

    python3 PY/simulado-banco.py --resumo                         # quantas questões por matéria, tamanho e cobertura
    python3 PY/simulado-banco.py --sortear 30                     # monta um simulado de 30 questões
    python3 PY/simulado-banco.py --sortear 20 --materias "CASP,Penal"   # só essas notas (parte do nome)
    python3 PY/simulado-banco.py --sortear 20 --especifico         # só o bloco específico (formato CE)
    python3 PY/simulado-banco.py --sortear 30 --semente 7         # outro sorteio no mesmo dia
    python3 PY/simulado-banco.py --sortear 30 --incluir-cobertas  # deixa voltar questão já usada num log

Fontes, sem inventar critério:
  - PROVAS: `### Q<n>` de Questoes/Provas/FCC*.md. Nota e heading = o primeiro [[link]] de "Na matéria" que
    existe em MATERIAS/ ou SEFAZ RS/. Fica de fora: questão anulada, gabarito com "discorda", legislação ou
    realidade de outro estado (GO, MT, SP, CE…), inglês. Chave `<prova>#Q<n>`.
  - TEC: `### Q<n> · #<id>` de Questoes/Cadernos/<matéria>/*.md (só banca FCC). Heading = a linha da nota de
    pontos cuja coluna Ref. TEC traz o #<id>. Sem heading, a questão fica de fora. Chave `<idCaderno>:Q<n>`.
  - COBERTA: a chave aparece na coluna Questão de algum log em Questoes/Aula/.
Tamanho pelo texto da questão (enunciado + alternativas): curta (até 600 caracteres), média (até 1.400), grande.
Sorteio: cota por matéria no formato CE 2026 (FORMATO, abaixo; o de SEFAZ RS/SEFAZ RS.md), mistura de tamanhos 30/45/25, não
cobertas primeiro, provas antes do TEC, embaralhado com semente = data de hoje (+ --semente). Só lê.
"""
import argparse
import random
import re
import unicodedata
from datetime import date
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
PROVAS = VAULT / "Questoes" / "Provas"
CADERNOS = VAULT / "Questoes" / "Cadernos"
AULA = VAULT / "Questoes" / "Aula"
PASTAS_NOTA = (VAULT / "MATERIAS", VAULT / "SEFAZ RS")
FORA = re.compile(r"Legisla[cç][aã]o Tribut[aá]ria Estadual|Goi[aá]s|\(GO\)|Mato Grosso|\(MT\)|Realidade|"
                  r"Geografia|Hist[oó]ria|Ingl[eê]s|Auditoria fiscal \(MT\)", re.I)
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


_pesos = {}


def peso(nota):
    if nota not in _pesos:
        m = re.search(r"^peso:\s*(\d+)", nfc(nota_path(nota).read_text(encoding="utf-8"))[:2000], re.M)
        _pesos[nota] = int(m.group(1)) if m else 2
    return _pesos[nota]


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
    for f in sorted(PROVAS.glob("FCC*.md")):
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
            out.append(dict(chave=f"{prova}#Q{m.group(1)}", fonte="prova", nota=link[0], heading=link[1],
                            gab=g.group(1), tam=t, chars=n, onde=f"{f.relative_to(VAULT)}:{a + 1}",
                            tema=cab.split("—", 1)[-1].strip()[:90]))
    return out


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
            if not m or not m.group(3).startswith("FCC") or m.group(2) not in mapa:
                continue
            bloco = linhas[a + 1:b]
            gl = next((l for l in bloco if l.startswith("Gabarito:")), "")
            g = re.search(r"Gabarito:\s*([A-E]|Certo|Errado)\b", gl)
            corpo = [l for l in bloco if not l.startswith(("Gabarito:", "## "))]
            t, n = tamanho("\n".join(corpo))
            nota, h = mapa[m.group(2)]
            out.append(dict(chave=f"{idc.group(1)}:Q{m.group(1)}", fonte="TEC", nota=nota, heading=h,
                            gab=g.group(1) if g else "sem", tam=t, chars=n, onde=f"{f.relative_to(VAULT)}:{a + 1}",
                            tema=m.group(3)[:90]))
    return out


# Formato CE 2026 (a "aposta de trabalho" de SEFAZ RS/SEFAZ RS.md, seção 2): questões por matéria em 160.
FORMATO = {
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
}
ESPECIFICO = ("Legislação Tributária", "Direito Tributário", "Cont. Avançada e Custos", "Fluência de Dados",
              "Finanças Públicas")
GRUPO = {nfc(n): g for g, (_, ns) in FORMATO.items() for n in ns}


def repartir(n, pesos, rnd):
    """Maiores restos: n vagas na proporção dos pesos, sem mínimo garantido."""
    total = sum(pesos.values()) or 1
    base = {k: int(n * v / total) for k, v in pesos.items()}
    resto = sorted(pesos, key=lambda k: (-(n * pesos[k] / total - base[k]), rnd.random()))
    for k in resto[:n - sum(base.values())]:
        base[k] += 1
    return {k: v for k, v in base.items() if v}


def sortear(banco, n, sem, filtro):
    rnd = random.Random(f"{date.today().isoformat()}-{sem}")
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
        qs.sort(key=lambda q: (q["coberta"], q["gab"] == "sem", q["fonte"] != "prova"))
    escolha, usadas = [], set()
    vagas = [k for k, v in cota.items() for _ in range(v)]
    rnd.shuffle(vagas)
    for k, t in zip(vagas, tamanhos):
        hs = {q["heading"] for q in escolha if q["nota"] == k}
        livres = [q for q in por_nota[k] if q["chave"] not in usadas]
        q = (next((q for q in livres if q["tam"] == t and q["heading"] not in hs), None)
             or next((q for q in livres if q["heading"] not in hs), None) or (livres[0] if livres else None))
        if q:
            escolha.append(q)
            usadas.add(q["chave"])
    return escolha, cota


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--resumo", action="store_true")
    ap.add_argument("--sortear", type=int)
    ap.add_argument("--materias")
    ap.add_argument("--semente", default="0")
    ap.add_argument("--incluir-cobertas", action="store_true")
    ap.add_argument("--especifico", action="store_true", help="só o bloco específico do formato CE")
    a = ap.parse_args()
    cob = cobertas()
    banco = ler_provas() + ler_tec()
    for q in banco:
        q["coberta"] = q["chave"] in cob
    filtro = [x.strip() for x in a.materias.split(",")] if a.materias else None
    if a.especifico:
        filtro = [n for g in ESPECIFICO for n in FORMATO[g][1]]
    if a.resumo or not a.sortear:
        linhas = {}
        for q in banco:
            r = linhas.setdefault(q["nota"], {"prova": 0, "TEC": 0, "curta": 0, "média": 0, "grande": 0, "livres": 0})
            r[q["fonte"]] += 1
            r[q["tam"]] += 1
            r["livres"] += not q["coberta"]
        print("| Nota | peso | provas | TEC | curta | média | grande | não cobertas |")
        print("| --- | --- | --- | --- | --- | --- | --- | --- |")
        for k in sorted(linhas, key=lambda x: (-peso(x), x)):
            r = linhas[k]
            print(f"| {k} | {peso(k)} | {r['prova']} | {r['TEC']} | {r['curta']} | {r['média']} | {r['grande']} | {r['livres']} |")
        print(f"\nTotal: {len(banco)} questões ({sum(q['fonte'] == 'prova' for q in banco)} de provas FCC, "
              f"{sum(q['fonte'] == 'TEC' for q in banco)} do TEC), {sum(not q['coberta'] for q in banco)} não cobertas.")
        if not a.sortear:
            return
    if not a.incluir_cobertas:
        banco = [q for q in banco if not q["coberta"]]
    escolha, cota = sortear(banco, a.sortear, a.semente, filtro)
    print(f"SIMULADO — {len(escolha)} questões · semente {date.today().isoformat()}-{a.semente}")
    print("Cotas: " + " · ".join(f"{k.split(' - ', 1)[-1]} {v}" for k, v in sorted(cota.items(), key=lambda x: -x[1])))
    print("Tamanhos: " + " · ".join(f"{t} {sum(q['tam'] == t for q in escolha)}" for t in MISTURA))
    for i, q in enumerate(escolha, 1):
        print(f"\n{i}. {q['chave']} · {q['fonte']} · {q['tam']} ({q['chars']}) · gab {q['gab']}"
              f"\n   [[{q['nota']}#{q['heading']}]]\n   {q['onde']} · {q['tema']}")


if __name__ == "__main__":
    main()
