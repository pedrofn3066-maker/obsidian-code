#!/usr/bin/env python3
"""
estrategia-caderno.py — questões FGV dos PDFs do Estratégia RFB (texto em inbox/RFB/<pasta>/md/) viram notas
de caderno em Questoes/Cadernos/<Matéria>/, no mesmo formato do PY/tec-caderno-nota.py, para o /caderno, o
/simulado e o banco-questoes enxergarem o banco FGV (desde 13/12/2026).

    python3 PY/estrategia-caderno.py --pastas                          # pastas de inbox/RFB com quantas FGV cada
    python3 PY/estrategia-caderno.py Raciocinio-Logico-Matematico      # prévia (não grava)
    python3 PY/estrategia-caderno.py Raciocinio-Logico-Matematico --gravar
    python3 PY/estrategia-caderno.py Raciocinio-Logico-Matematico --amostra 3   # mostra 3 questões montadas

O que faz:
  - lê só o layout padrão do Estratégia/TEC: "Questão / <id> / <ano> / FGV / <órgão> / <cargo>", enunciado,
    "A)"…"E)", "Gabarito: X)" e "Comentário do professor:". Outros layouts (Economia "(ano/FGV/órgão)",
    Inglês por lista) ainda NÃO são lidos: o --pastas avisa. Português "N. FGV / órgão / ano" é lido desde 20/12/2026
    (questoes_lista: id sintético 7xxxxxxxxx; item certo/errado fica de fora).
  - uma nota por PDF, `tipo: caderno-estrategia`, `idCaderno` sintético (9 dígitos começando por 9, estável:
    crc32 de "<pasta>/<pdf>"), `banca: "FGV"`. A mesma questão (#id) em dois PDFs da pasta entra só no primeiro.
  - heading de cada questão: pelos callouts "Cobrado em prova" das notas de MATERIAS/ que citam "PDF <n>" e
    "p. <página>" (as pontes das fichas de RFB/<disciplina>/ dizem que nota olhar). Sem página exata, vale o
    heading que cita a página mais próxima do mesmo PDF (até 6 páginas). O mapa vai numa tabela no fim da
    própria nota (`pontos:` aponta para ela), lida pelo simulado-banco, banco-questoes e bloco-banco sem mudança.
  - fica FORA do mapa (a questão continua na nota, mas o /simulado e o /caderno não a sorteiam): sem gabarito,
    anulada, menos de 2 alternativas, e a que provavelmente depende de figura/tabela que não veio no texto
    ou tem fórmula quebrada pela extração (marcada ⚠️ no cabeçalho).
  - o comentário do professor vai recolhido e cortado em ~2.500 caracteres. Texto de curso: fica só em
    Questoes/Cadernos/, nunca em MATERIAS/.
  - ligação feita à mão (desde 17/12/2026): PY/estrategia-headings/<pasta>.json, {"<id>": {"heading": "<Nota>#<Heading>"}}
    ou {"<id>": {"fora": "<motivo>"}} (não sorteia). Vale antes dos callouts e sobrevive à regeração; heading que
    não existe mais na nota é avisado e ignorado.
Regerar sobrescreve. Não edite as notas à mão.
"""
import argparse
import json
import re
import sys
import unicodedata
import zlib
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
INBOX = VAULT / "inbox" / "RFB"
RFB = VAULT / "RFB"
MATERIAS = VAULT / "MATERIAS"
CADERNOS = VAULT / "Questoes" / "Cadernos"
CURADORIA = VAULT / "PY" / "estrategia-headings"
FISCAL = re.compile(r"Auditor|Fiscal|Receita|SEFAZ|SEFIN|Tributos|AFTM|AFRE|Tributári|ISS|Fazenda", re.I)
RE_FIG = re.compile(r"\b(figura|gráfico|grafico|imagem|ilustra|quadro a seguir|tabela a seguir|tabela abaixo|"
                    r"figura abaixo|a seguir:?\s*$|abaixo:?\s*$|diagrama a seguir)\b", re.I | re.M)
MAX_COM = 2500
JANELA = 6


def nfc(s):
    return unicodedata.normalize("NFC", s)


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return re.sub(r"\s+", " ", "".join(c for c in s if not unicodedata.combining(c))).strip()


# ---------------------------------------------------------------- leitura do PDF (.md)
def linhas_limpas(md):
    """[(página, linha)] sem rodapé/cabeçalho de página nem marcadores."""
    bruto = nfc(md.read_text(encoding="utf-8", errors="ignore")).split("\n")
    out, pag = [], 0
    curso = None
    for i, l in enumerate(bruto):
        s = l.strip()
        m = re.match(r"^\[p\. (\d+)\]$", s)
        if m:
            pag = int(m.group(1))
            continue
        if re.match(r"^\d+/\d+$", s):
            # rodapé: "<título do PDF>" / "<curso>" / "n/N" — tira as duas linhas anteriores também
            for _ in range(2):
                if out and out[-1][0] == pag and (out[-1][1].strip().startswith(md.stem) or "Receita Federal" in out[-1][1]
                                                  or (curso and out[-1][1].strip() == curso)):
                    if "Receita Federal" in out[-1][1]:
                        curso = out[-1][1].strip()
                    out.pop()
            continue
        if s.startswith(("PDF de origem:", "Numero de paginas:")):
            continue
        out.append((pag, l.rstrip()))
    return out


ALT = re.compile(r"^([A-E])\)\s*(.*)$")


def questoes_do_md(md):
    ls = linhas_limpas(md)
    ini = [i for i in range(len(ls) - 3)
           if ls[i][1].strip() == "Questão" and re.match(r"^\d{6,}$", ls[i + 1][1].strip())]
    out = []
    for k, a in enumerate(ini):
        b = ini[k + 1] if k + 1 < len(ini) else len(ls)
        bloco = ls[a:b]
        txt = [l for _, l in bloco]
        qid, ano, banca = txt[1].strip(), txt[2].strip(), txt[3].strip()
        if not re.match(r"^FGV\b", banca):
            continue
        orgao = txt[4].strip() if len(txt) > 4 else ""
        cargo = txt[5].strip() if len(txt) > 5 else ""
        resto = txt[6:]
        # enunciado até a primeira alternativa
        j = next((i for i, l in enumerate(resto) if ALT.match(l.strip())), None)
        sol = next((i for i, l in enumerate(resto) if l.strip() == "Solução:"), None)
        if j is None or (sol is not None and sol < j):
            j = sol if sol is not None else len(resto)
            enun, alts_l = resto[:j], []
        else:
            enun = resto[:j]
            fim = sol if sol is not None else len(resto)
            alts_l = resto[j:fim]
        alts, atual = [], None
        for l in alts_l:
            m = ALT.match(l.strip())
            if m and (not alts or ord(m.group(1)) == ord(alts[-1][0]) + 1) and (alts or m.group(1) == "A"):
                atual = [m.group(1), m.group(2).strip()]
                alts.append(atual)
            elif atual is not None:
                atual[1] = (atual[1] + " " + l.strip()).strip()
        depois = resto[sol + 1:] if sol is not None else []
        gab_l = next((l for l in depois if l.strip().startswith("Gabarito:")), "")
        g = re.match(r"Gabarito:\s*(?:Alternativa\s+|Letra\s+)?([A-E])\b", gab_l.strip(), re.I)
        gab = g.group(1).upper() if g else None
        if not gab and re.search(r"anulad", gab_l, re.I):
            gab = "anulada"
        ci = next((i for i, l in enumerate(depois) if l.strip().startswith("Comentário do professor")), None)
        com_l = depois[ci + 1:] if ci is not None else []
        # a lista de questões do fim do PDF ("15. (FGV/SEFAZ-ES/2022) ...") não é comentário
        corte = next((i for i, l in enumerate(com_l)
                      if re.match(r"^\s*\d+\.\s*\(\s*[A-ZÇ]+[^)]*/\d{4}\s*\)", l)
                      or re.match(r"^\s*(LISTA DE QUESTÕES|Lista de Questões|QUESTÕES COMENTADAS)", l)), None)
        com = "\n".join(com_l[:corte]).strip()
        if len(com) > MAX_COM:
            com = com[:MAX_COM].rsplit("\n", 1)[0] + "\n[…]"
        # título de seção do PDF colado no começo do enunciado ("22. 19. Lei de Acesso…", "8. Questões Comentadas FGV")
        while enun and (not enun[0].strip() or re.match(r"^\s*\d+\.\s+(\d+\.\s|Aula\b)", enun[0])
                        or (len(enun[0].strip()) < 30 and enun[0].strip().endswith(")"))
                        or re.search(r"Questões Comentadas|Lista de Questões", enun[0], re.I)):
            enun = enun[1:]
        enun = [l for l in enun if not re.search(r"^\s*\d+\.\s*Questões Comentadas", l, re.I)]
        enun_t = re.sub(r"\n{3,}", "\n\n", "\n".join(enun)).strip()
        corpo = enun_t + " " + " ".join(t for _, t in alts)
        avisos = []
        if RE_FIG.search(enun_t):
            avisos.append("figura")
        if "​" in corpo or re.search(r"(^|\n)\s*[=×÷√∑]\s*(\n|$)", enun_t) or any(not t for _, t in alts):
            avisos.append("fórmula")
        tams = sorted(len(t) for _, t in alts)
        med = tams[len(tams) // 2] if tams else 0
        if any(re.search(r"Gabarito|GABARITO|Comentário|Questões Comentadas", t) for _, t in alts) or \
                (tams and tams[-1] > max(150, 4 * med)) or re.search(r"Gabarito|GABARITO|Comentários?:", enun_t):
            avisos.append("texto misturado")
        gc = re.search(r"GABARITO:\s*LETRA\s+([A-E])", com_l and "\n".join(com_l[:6]) or "")
        if gc and gab in list("ABCDE") and gc.group(1) != gab:
            avisos.append("gabarito divergente")
        out.append(dict(id=qid, ano=ano, banca=banca, orgao=orgao, cargo=cargo, pag=bloco[0][0],
                        enun=enun_t, alts=alts, gab=gab, com=com, avisos=avisos))
    return out + questoes_lista(md, ls, out)


RE_LISTA = re.compile(r"^\s*\d+\.\s*FGV\s*/\s*(.+?)\s*/\s*(\d{4})\s*$")
# "N. (FGV / órgão[ - UF] - ano) enunciado…" com alternativas a)…e): só nas pastas conferidas (outras pastas usam o mesmo
# cabeçalho na lista sem comentário do fim do PDF, e ainda não foram revistas)
RE_PAR_INI = re.compile(r"^\s*\d+\.\s*\(\s*FGV\b")
RE_PAR = re.compile(r"^\s*\d+\.\s*\(\s*FGV\s*/\s*(.+?)\s*[-–/]\s*(\d{4})\s*\)\s*(.*)$")
PASTAS_PARENTESES = {"Fluencia-Dados", "Auditoria", "Contabilidade-Geral"}
ALT_CI = re.compile(r"^([A-Ea-e])\)\s*(.*)$")


def questoes_lista(md, ls, padrao):
    """Layout "N. FGV / órgão[ / cargo] / ano" (Português, desde 20/12/2026) e "N. (FGV / órgão - ano) enunciado"
    (PASTAS_PARENTESES, desde 20/12/2026): enunciado, "A)"…"E)" ou "a)"…"e)", "Comentário(s):" e "Gabarito Letra X".
    Item certo/errado fica de fora. Sem #id no PDF: o id é sintético (10 dígitos começando por 7, crc32 do enunciado e das
    alternativas), estável enquanto o texto não mudar. Questão que já veio no layout padrão (mesmo texto) não repete."""
    freq = Counter(l.strip() for _, l in ls if len(l.strip()) > 15)
    # cabeçalho/rodapé corrido (linha longa que se repete em muitas páginas); "Gabarito Letra B." também se repete
    ruido = lambda s: (s.startswith(("#VamosPraticar", "Questões Comentadas"))
                       or (freq[s] >= 5 and not re.match(r"^(Gabarito|Coment|Está|[A-Ea-e]\))", s)))
    par = md.parent.parent.name in PASTAS_PARENTESES
    cabs = {}  # índice → (órgão, cargo, ano, resto da 1ª linha, linhas consumidas)
    for i, (_, l) in enumerate(ls):
        m = RE_LISTA.match(l)
        if m:
            partes = [p.strip() for p in m.group(1).split("/")]
            cabs[i] = (partes[0], " / ".join(partes[1:]), m.group(2), "", 1)
        elif par and RE_PAR_INI.match(l):
            junto, n = l.strip(), 1
            while ")" not in junto and n < 3 and i + n < len(ls):
                junto, n = junto + " " + ls[i + n][1].strip(), n + 1
            m = RE_PAR.match(junto)
            if m:
                partes = [p.strip() for p in re.split(r"\s+–\s+|\s*/\s*", m.group(1)) if p.strip()]
                cabs[i] = (partes[0], " – ".join(partes[1:]), m.group(2), m.group(3).strip(), n)
    ini = sorted(cabs)
    if not ini:
        return []
    ja = {norm(q["enun"])[:160] for q in padrao}
    out = []
    for k, a in enumerate(ini):
        b = ini[k + 1] if k + 1 < len(ini) else len(ls)
        orgao, cargo, ano, resto, n = cabs[a]
        txt = ([resto] if resto else []) + [l for _, l in ls[a + n:b] if not ruido(l.strip())]
        txt = [x for l in txt for x in alts_na_linha(l)]
        j = next((i for i, l in enumerate(txt) if ALT_CI.match(l.strip())), None)
        ci = next((i for i, l in enumerate(txt) if re.match(r"^\s*Coment[aá]rios?( do professor)?:?\s*$", l)), None)
        if j is None or (ci is not None and ci < j):
            continue
        enun = txt[:j]
        alts, atual = [], None
        for l in txt[j:ci if ci is not None else len(txt)]:
            mm = ALT_CI.match(l.strip())
            le = mm.group(1).upper() if mm else None
            if mm and (not alts or ord(le) == ord(alts[-1][0]) + 1) and (alts or le == "A"):
                atual = [le, mm.group(2).strip()]
                alts.append(atual)
            elif atual is not None:
                atual[1] = (atual[1] + " " + l.strip()).strip()
        depois = txt[ci + 1:] if ci is not None else []
        # "Gabarito: Letra D", "Gabarito: D)", "Gabarito: “D”"; "Gabarito, portanto, é a letra D" só se não houver outro
        gi = next((i for i, l in enumerate(depois) if re.match(r"^\s*Gabarito\s*:", l, re.I)), None)
        if gi is None:
            gi = next((i for i, l in enumerate(depois) if re.match(r"^\s*Gabarito\b", l, re.I)), None)
        gab = None
        if gi is not None:
            g = re.match(r"^\s*Gabarito:?\s*(?:Letra|Alternativa)?\s*[\"“”']?([A-E])\b", depois[gi], re.I)
            gab = g.group(1).upper() if g else ("anulada" if re.search(r"anulad", depois[gi], re.I) else None)
        com = "\n".join(depois[:gi] if gi is not None else depois).strip()
        if len(com) > MAX_COM:
            com = com[:MAX_COM].rsplit("\n", 1)[0] + "\n[…]"
        enun_t = re.sub(r"\n{3,}", "\n\n", "\n".join(enun)).strip()
        if not enun_t or norm(enun_t)[:160] in ja:
            continue
        if len(alts) <= 2 and all(norm(t).strip(" .") in ("certo", "errado", "correto", "incorreto") for _, t in alts):
            continue  # item certo/errado escrito como "A) Certo / B) Errado"
        corpo = enun_t + " " + " ".join(t for _, t in alts)
        qid = str(7000000000 + zlib.crc32(norm(corpo).encode()) % 1000000000)
        avisos = []
        if RE_FIG.search(enun_t):
            avisos.append("figura")
        if "​" in corpo or re.search(r"(^|\n)\s*[=×÷√∑]\s*(\n|$)", enun_t) or any(not t for _, t in alts):
            avisos.append("fórmula")
        tams = sorted(len(t) for _, t in alts)
        med = tams[len(tams) // 2] if tams else 0
        if any(re.search(r"Gabarito|GABARITO|Comentário|Questões Comentadas", t) for _, t in alts) or \
                (tams and tams[-1] > max(150, 4 * med)) or re.search(r"Gabarito|GABARITO|Comentários?:", enun_t):
            avisos.append("texto misturado")
        out.append(dict(id=qid, ano=ano, banca="FGV", orgao=orgao, cargo=cargo, pag=ls[a][0],
                        enun=enun_t, alts=alts, gab=gab, com=com, avisos=avisos))
    # a mesma questão na seção comentada e na lista sem comentário do fim do PDF: fica a que tem gabarito
    melhor = {}
    for q in out:
        k = norm(q["enun"])[:160]
        if k not in melhor or (melhor[k]["gab"] is None and q["gab"] is not None):
            melhor[k] = q
    return [q for q in out if melhor[norm(q["enun"])[:160]] is q]


def alts_na_linha(l):
    """"a) 24%. b) 28%. c) 52%." numa linha só vira uma linha por alternativa (letras em sequência a partir da 1ª)."""
    m = ALT_CI.match(l.strip())
    if not m:
        return [l]
    pedacos = re.split(r"\s+(?=[B-Eb-e]\)\s)", l.strip())
    letras = [p[0].upper() for p in pedacos]
    if len(pedacos) > 1 and all(ord(letras[i]) == ord(letras[0]) + i for i in range(len(letras))):
        return pedacos
    return [l]


# ---------------------------------------------------------------- mapa PDF/página → heading
def fichas_da_pasta(pasta):
    """{nº do PDF: [nota de MATERIAS]} pelas fichas de RFB/ cujas fontes são desta pasta."""
    alvo = {}
    for f in RFB.rglob("*.md"):
        t = nfc(f.read_text(encoding="utf-8", errors="ignore"))
        fontes = re.findall(rf"inbox/RFB/{re.escape(pasta)}/md/(\d+)\.", t)
        if not fontes:
            continue
        notas = {n.strip() for n in re.findall(r"\[\[(P\d - [^\]#|]+)", t)}
        for n in fontes:
            alvo.setdefault(int(n), set()).update(notas)
    return alvo


def headings_citados(nota, pdfs):
    """[(pdf, página, heading)] dos callouts 'Cobrado em prova' da nota que citam PDF n e p. N."""
    arq = MATERIAS / f"{nota}.md"
    if not arq.exists():
        return []
    out, head, pdf_call, pdf_bul, dentro = [], None, None, None, False
    for l in nfc(arq.read_text(encoding="utf-8")).split("\n"):
        h = re.match(r"^(#{1,6})\s+(.+?)\s*$", l)
        if h:
            head, dentro = h.group(2), False
            continue
        if re.match(r"^>\s*\[!\w+\][-+]?\s*Cobrado em prova", l):
            dentro = True
            nums = re.findall(r"PDFs?\s+(?:[A-Za-zçãé.]+\s+)?(\d+)", l)
            nums += re.findall(r"\be\s+(?:PDF\s+)?(\d+)\b", l.split("—")[-1]) if "PDF" in l else []
            pdf_call = [int(n) for n in nums if int(n) in pdfs] or None
            pdf_bul = None
            continue
        if dentro and not l.startswith(">"):
            dentro = False
        if not dentro or head is None:
            continue
        b = re.search(r"\*\*PDF\s+(?:[A-Za-zçãé.]+\s+)?(\d+)", l)
        if b and int(b.group(1)) in pdfs:
            pdf_bul = [int(b.group(1))]
        alvo = pdf_bul or pdf_call
        if not alvo:
            continue
        for p in re.findall(r"\bp\.\s*(\d+)(?:\s*[–-]\s*(\d+))?", l):
            a, z = int(p[0]), int(p[1] or p[0])
            for pdf in alvo:
                for pg in range(a, min(z, a + 3) + 1):
                    out.append((pdf, pg, nota, head))
    return out


def montar_mapa(pasta, pdfs):
    """Só vale a citação de "PDF n" numa nota que a ficha daquele PDF liga (a numeração de PDF se repete entre
    pastas: o "PDF 8" da Estatística não é o da RLM). Se a nota principal da pasta (a mais ligada pelas fichas)
    cita o PDF, as outras notas ficam de fora para ele."""
    alvo = fichas_da_pasta(pasta)
    principal = Counter(n for v in alvo.values() for n in v).most_common(1)
    principal = principal[0][0] if principal else None
    por_nota = {n: headings_citados(n, pdfs) for n in sorted({n for v in alvo.values() for n in v})}
    cita_principal = {pdf for pdf, *_ in por_nota.get(principal, [])}
    pares = defaultdict(Counter)  # (pdf, pg) -> Counter((nota, head))
    for n, cits in por_nota.items():
        for pdf, pg, nota, head in cits:
            if n not in alvo.get(pdf, ()):
                continue
            if pdf in cita_principal and n != principal:
                continue
            pares[(pdf, pg)][(nota, head)] += 1
    return pares


def chave(s):
    return re.sub(r"[^a-z0-9]", "", norm(s))


def linhas_das_notas(notas):
    """[(nota, heading, linha normalizada, PDFs citados na linha)] de todas as linhas com heading acima."""
    out = []
    for nota in notas:
        arq = MATERIAS / f"{nota}.md"
        if not arq.exists():
            continue
        head = None
        for l in nfc(arq.read_text(encoding="utf-8")).split("\n"):
            h = re.match(r"^(#{1,6})\s+(.+?)\s*$", l)
            if h:
                head = h.group(2)
                continue
            if head and re.search(r"\b(19|20)\d\d\b", l):
                pdfs = {int(n) for n in re.findall(r"PDF\s+(?:[A-Za-zçãé.]+\s+)?(\d+)", l)}
                out.append((nota, head, l, pdfs))
    return out


VAZIAS = set("acerca assinale alternativa correta correto afirmar seguir sobre considere quanto entre sendo sobre "
              "pode podem deve devem nesse nessa desse dessa sendo questão texto abaixo acima apenas exceto".split())


def palavras(s):
    return {w for w in re.findall(r"[a-z0-9]{5,}", norm(s)) if w not in VAZIAS}


def sigla(q):
    """Sigla do órgão como o TEC escreve no cargo: "Analista (MP GO)" → "mpgo"; "(Pref Manaus/AM)" → "prefmanaus"."""
    m = re.findall(r"\(([^()]+)\)", q["cargo"])
    s = m[-1].split("/")[0] if m else ""
    return chave(s)


def curadoria_da_pasta(pasta):
    """({id: (nota, heading)}, {id: motivo}) de PY/estrategia-headings/<pasta>.json; vazio se não houver."""
    arq = CURADORIA / f"{pasta}.json"
    if not arq.exists():
        return {}, {}
    ligadas, fora, heads = {}, {}, {}
    for i, v in json.loads(nfc(arq.read_text(encoding="utf-8"))).items():
        if "fora" in v:
            fora[i] = v["fora"]
            continue
        nota, head = v["heading"].split("#", 1)
        if nota not in heads:
            f = MATERIAS / f"{nota}.md"
            heads[nota] = set(re.findall(r"^#{1,6}\s+(.+?)\s*$", nfc(f.read_text(encoding="utf-8")), re.M)) if f.exists() else set()
        if head in heads[nota]:
            ligadas[i] = (nota, head)
        else:
            print(f"! curadoria #{i}: heading não encontrado em {nota}: {head}", file=sys.stderr)
    return ligadas, fora


class Mapa:
    """Heading de cada questão, nesta ordem: o #id aparece na nota (ID); o callout com "PDF n … p. N" (página);
    uma linha da nota com o ano, a sigla do órgão e a página da questão (órgão+ano+p.); a questão já casada
    mais próxima no mesmo PDF, até JANELA páginas (vizinha)."""

    def __init__(self, pasta, pdfs):
        self.alvo = fichas_da_pasta(pasta)
        mc = Counter(n for v in self.alvo.values() for n in v).most_common(1)
        self.principal = mc[0][0] if mc else None
        self.pares = montar_mapa(pasta, pdfs)
        notas = sorted({n for v in self.alvo.values() for n in v})
        self.linhas = linhas_das_notas(notas)
        self.curadas, self.fora = curadoria_da_pasta(pasta)
        self.ids = {}
        for nota, head, l, _ in self.linhas:
            for i in re.findall(r"(?:ID|#)\s*(\d{8,})", l):
                self.ids.setdefault(i, (nota, head))

    def direto(self, q, pdf):
        if q["id"] in self.curadas:
            return self.curadas[q["id"]], "curadoria"
        if q["id"] in self.ids:
            return self.ids[q["id"]], "ID"
        exato = self.pares.get((pdf, q["pag"]))
        if exato:
            return exato.most_common(1)[0][0], "página"
        sg, ano = sigla(q), q["ano"]
        if len(sg) < 3:
            return None, None
        ok_notas = self.alvo.get(pdf, set())
        qpal = palavras(q["enun"] + " " + " ".join(x for _, x in q["alts"]))
        melhor = None
        for nota, head, l, pdfs_l in self.linhas:
            if nota not in ok_notas or ano not in l or (pdfs_l and pdf not in pdfs_l):
                continue
            if sg not in chave(l):
                continue
            pags = [(int(a), int(z or a)) for a, z in re.findall(r"\bp\.\s*(\d+)(?:\s*[–-]\s*(\d+))?", l)]
            d = min((0 if a <= q["pag"] <= z else min(abs(q["pag"] - a), abs(q["pag"] - z)) for a, z in pags), default=None)
            if d is None or d > 1:
                continue
            # palavras em comum entre a linha da nota e a questão (a mesma banca/ano/página pode repetir em outro
            # PDF ligado à mesma nota): sem nenhuma, não casa
            comum = len(palavras(l) & qpal)
            if comum < 1:
                continue
            if melhor is None or (comum, -d) > melhor[0]:
                melhor = ((comum, -d), (nota, head))
        return (melhor[1], "órgão+ano+p.") if melhor else (None, None)

    def resolver(self, qs, pdf):
        """{id: ((nota, heading), como)} para as questões de um PDF, com a vizinha no fim."""
        res = {q["id"]: self.direto(q, pdf) for q in qs}
        casadas = sorted((q["pag"], res[q["id"]][0]) for q in qs if res[q["id"]][0])
        unico = {h for _, h in casadas}
        # PDF de um tema só (todas as casadas no mesmo heading): as outras vão para ele
        if len(unico) == 1 and len(casadas) >= 3:
            h = next(iter(unico))
            for q in qs:
                if not res[q["id"]][0]:
                    res[q["id"]] = (h, "PDF de um tema")
            return res
        # senão, só a questão "ensanduichada": a casada de antes e a de depois têm o mesmo heading
        for q in qs:
            if res[q["id"]][0]:
                continue
            antes = [(p, h) for p, h in casadas if p <= q["pag"]]
            depois = [(p, h) for p, h in casadas if p >= q["pag"]]
            if antes and depois and antes[-1][1] == depois[0][1] \
                    and q["pag"] - antes[-1][0] <= JANELA and depois[0][0] - q["pag"] <= JANELA:
                res[q["id"]] = (antes[-1][1], "entre")
        return res


def heading_antigo(q, pdf, pares):
    melhor = None
    for (p, pg), c in pares.items():
        if p != pdf:
            continue
        d = abs(pg - q["pag"])
        if d <= JANELA and (melhor is None or d < melhor[0]):
            melhor = (d, c.most_common(1)[0][0])
    return (melhor[1], "vizinha") if melhor else (None, None)


# ---------------------------------------------------------------- saída
def id_caderno(pasta, stem):
    return str(900000000 + zlib.crc32(f"{pasta}/{stem}".encode()) % 100000000)


def nome_arq(s):
    return re.sub(r"\s+", " ", re.sub(r'[\\/:*?"<>|#^\[\]]', "-", s)).strip()


def cab(n, q):
    cargo = q["cargo"] or q["orgao"]
    av = " ⚠️ " + "/".join(q["avisos"]) if q["avisos"] else ""
    return f"### Q{n} · #{q['id']} · FGV {cargo} {q['ano']} · sem resposta{av}"


def citar(t):
    return "\n".join("> " + l if l.strip() else ">" for l in t.splitlines())


def nota_caderno(pasta, md, qs, mapa, idc, rel, principal=None):
    materia = Counter(re.sub(r"^P\d+\s*-\s*", "", m[0]) for m in mapa.values() if m) \
        or Counter({re.sub(r"^P\d+\s*-\s*", "", principal or "Sem matéria"): 1})
    materia = materia.most_common(1)[0][0]
    anos = [int(q["ano"]) for q in qs if q["ano"].isdigit()]
    fisc = round(100 * sum(bool(FISCAL.search(q["cargo"] or q["orgao"])) for q in qs) / len(qs)) if qs else 0
    pasta_out = CADERNOS / materia
    destino = pasta_out / f"Estratégia RFB - {nome_arq(md.stem)}.md"
    if destino.exists() and not re.search(rf"^idCaderno: {idc}$", destino.read_text(encoding="utf-8")[:800], re.M):
        destino = pasta_out / f"Estratégia RFB - {nome_arq(md.stem)} ({pasta}).md"  # mesmo nome de PDF em outra pasta
    link_self = destino.relative_to(VAULT).with_suffix("").as_posix()
    fm = ["---", "tipo: caderno-estrategia", f"data: {date.today().isoformat()}", f"idCaderno: {idc}",
          f'caderno: "Estratégia RFB · {md.stem}"', f"materia: {materia}", f"questoes: {len(qs)}",
          'banca: "FGV"', f'bancas: {{"FGV": {len(qs)}}}',
          f"ano_min: {min(anos)}" if anos else None, f"ano_max: {max(anos)}" if anos else None,
          f"fiscal_pct: {fisc}", f'fonte: "{rel}"', f'pontos: "[[{link_self}]]"', "---"]
    no_mapa = sum(1 for q in qs if mapa.get(q["id"]))
    corpo = [l for l in fm if l]
    corpo += [f"# Caderno — Estratégia RFB · {md.stem}", "",
              f"Questões FGV do PDF do curso (`{rel}`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: "
              "regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim "
              "(o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula "
              "quebrada na extração, fora da tabela).", "",
              f"Questões: {len(qs)}. No mapa de headings: {no_mapa}."]
    grupos = defaultdict(list)
    for n, q in enumerate(qs, 1):
        h = mapa.get(q["id"])
        grupos[h[1] if h else "(sem heading)"].append((n, q))
    for assunto, lista in sorted(grupos.items(), key=lambda kv: min(n for n, _ in kv[1])):
        corpo += ["", f"## {assunto.strip(' ;.-').strip() or assunto} ({len(lista)})"]
        for n, q in lista:
            corpo += ["", cab(n, q), "", f"*{q['orgao']}* · p. {q['pag']}", "", q["enun"], ""]
            for l, t in q["alts"]:
                corpo.append(f"- **{l})** {t}" + (" ✅" if l == q["gab"] else ""))
            corpo.append("")
            corpo.append(f"Gabarito: **{q['gab']}**" if q["gab"] in list("ABCDE") else
                         ("Gabarito: anulada" if q["gab"] == "anulada" else "Gabarito: sem gabarito confiável"))
            if q["com"]:
                corpo += ["", "> [!quote]- Comentário do professor (Estratégia)", citar(q["com"])]
    corpo += ["", "## Mapa de headings", "",
              "Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).", "",
              "| # | Heading | Ref. TEC | Como |", "| --- | --- | --- | --- |"]
    for n, q in enumerate(qs, 1):
        h = mapa.get(q["id"])
        if h:
            corpo.append(f"| {n} | [[{h[0]}#{h[1]}]] | #{q['id']} | {h[2]} |")
    return destino, "\n".join(corpo) + "\n"


def pastas_resumo():
    for p in sorted(x for x in INBOX.iterdir() if (x / "md").is_dir()):
        n = len({q["id"] for md in (p / "md").glob("*.md") for q in questoes_do_md(md)})
        outro = sum(len(re.findall(r"\(\d{4}/FGV/|Questões Comentadas.{0,5}FGV",
                                   nfc(md.read_text(errors="ignore")), re.M)) for md in (p / "md").glob("*.md"))
        print(f"{p.name:40s} FGV layout padrão: {n:5d}" + (f"   · outro layout: ~{outro} (não lido)" if outro else ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pasta", nargs="?")
    ap.add_argument("--gravar", action="store_true")
    ap.add_argument("--pastas", action="store_true")
    ap.add_argument("--amostra", type=int, default=0)
    a = ap.parse_args()
    if a.pastas or not a.pasta:
        pastas_resumo()
        return
    base = INBOX / a.pasta / "md"
    if not base.is_dir():
        sys.exit(f"pasta não encontrada: {base}")
    mds = sorted(base.glob("*.md"), key=lambda p: int(re.match(r"(\d+)", p.name).group(1)) if re.match(r"\d+", p.name) else 999)
    pdfs = {int(re.match(r"(\d+)", m.name).group(1)): m for m in mds if re.match(r"\d+", m.name)}
    pares = Mapa(a.pasta, set(pdfs))
    vistos = set()
    tot = Counter()
    existentes = {}
    for f in CADERNOS.rglob("*.md"):
        m = re.search(r"^idCaderno:\s*(\d+)", f.read_text(encoding="utf-8", errors="ignore")[:800], re.M)
        if m:
            existentes[m.group(1)] = f
    amostras = []
    for num, md in pdfs.items():
        # a mesma questão aparece na teoria e na lista do fim: fica a primeira (a que tem o comentário mais completo
        # costuma ser a da lista comentada; vale a de menos avisos, depois a primeira)
        cand = defaultdict(list)
        for q in questoes_do_md(md):
            if q["id"] not in vistos:
                cand[q["id"]].append(q)
        qs = [min(v, key=lambda q: (len(q["avisos"]), q["gab"] not in list("ABCDE"), -len(q["com"]))) for v in cand.values()]
        qs.sort(key=lambda q: q["pag"])
        vistos.update(cand)
        if not qs:
            continue
        mapa = {}
        res = pares.resolver(qs, num)
        for q in qs:
            h, como = res[q["id"]]
            ok = h and q["id"] not in pares.fora and q["gab"] in list("ABCDE") and len(q["alts"]) >= 2 and not q["avisos"]
            mapa[q["id"]] = (h[0], h[1], como) if ok else None
            tot["questões"] += 1
            tot["com heading" if h else "sem heading"] += 1
            tot["no mapa"] += bool(ok)
            for av in q["avisos"]:
                tot["⚠️ " + av] += 1
            if q["gab"] not in list("ABCDE"):
                tot["sem gabarito/anulada"] += 1
            if len(q["alts"]) < 2:
                tot["< 2 alternativas"] += 1
        idc = id_caderno(a.pasta, md.stem)
        rel = md.relative_to(VAULT).as_posix()
        destino, texto = nota_caderno(a.pasta, md, qs, mapa, idc, rel, pares.principal)
        antigo = None
        if idc in existentes and existentes[idc].resolve() != destino.resolve():
            # o mesmo PDF mudou de matéria (a maioria dos headings agora é de outra nota): o caderno muda de pasta
            if "tipo: caderno-estrategia" not in existentes[idc].read_text(encoding="utf-8")[:400]:
                sys.exit(f"idCaderno {idc} já usado por {existentes[idc]}")
            antigo = existentes[idc]
            print(f"  ↳ muda de pasta: {antigo.relative_to(VAULT)} → {destino.relative_to(VAULT)}")
        n_map = sum(1 for v in mapa.values() if v)
        print(f"PDF {num:2d} · {len(qs):3d} FGV · {n_map:3d} no mapa → {destino.relative_to(VAULT)}")
        amostras += [(destino, texto)]
        if a.gravar:
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(texto, encoding="utf-8")
            if antigo:
                antigo.unlink()
    print("\nTotal: " + " · ".join(f"{k} {v}" for k, v in tot.items()))
    if a.amostra and amostras:
        import random
        rnd = random.Random(13)
        blocos = [b for _, t in amostras for b in re.split(r"\n(?=### Q)", t.split("\n## Mapa de headings")[0])[1:]]
        for b in rnd.sample(blocos, min(a.amostra, len(blocos))):
            print("\n" + "-" * 70 + "\n" + b[:1800])
    if not a.gravar:
        print("\n(prévia: nada gravado; use --gravar)")
    else:
        # fiscal_pct/anos pela mesma régua dos outros cadernos (idempotente; só regrava o que difere)
        import subprocess
        subprocess.run([sys.executable, str(VAULT / "PY" / "caderno-frontmatter.py"), "--aplicar"],
                       cwd=VAULT, stdout=subprocess.DEVNULL, check=False)


if __name__ == "__main__":
    main()
