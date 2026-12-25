#!/usr/bin/env python3
"""Questões sorteadas em formato enxuto, com o lastro na nota: poupa tokens no /simulado, /slot, /caderno e /aula.

Uso:
    python3 PY/simulado-banco.py --sortear 20 > /tmp/sorteio.txt
    python3 PY/questao-compacta.py /tmp/sorteio.txt --itens 1-10      # lê a saída do sorteio
    python3 PY/questao-compacta.py "Questoes/Cadernos/X/Y.md:306" --nota "P1 - Direito Administrativo#Heading"
    ... | python3 PY/questao-compacta.py - --itens 11-20               # também lê do stdin

Para cada questão imprime: enunciado e alternativas (sem <mark>, sem "> "), gabarito, as 3 primeiras linhas do
comentário do professor e o LASTRO: a linha do heading na nota e as linhas da nota que citam a questão
(ID do TEC ou "<prova>#Q<n>"). Sem citação na nota, marca "⚠ sem lastro direto" (candidata à troca).
Só lê. Nunca escreve em nenhum arquivo.
"""
import argparse
import re
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(VAULT / "PY"))
from vigencia import fora as fora_vigencia  # noqa: E402
RE_ITEM = re.compile(r"^(\d+)\. (.+?)\n   \[\[(.+?)\]\]\n   (.+?):(\d+) ·", re.M)
RE_FIM = re.compile(r"^#{2,3} ")
RE_TAG = re.compile(r"</?mark[^>]*>")
COMENT_MAX = 3


def bloco(path, linha):
    L = (VAULT / path).read_text(encoding="utf-8").split("\n")
    i = linha - 1
    j = i + 1
    while j < len(L) and not RE_FIM.match(L[j]):
        j += 1
    return L[i:j]


def enxugar(linhas):
    out, coment, em_coment = [], 0, False
    for l in linhas:
        s = RE_TAG.sub("", l)
        s = re.sub(r"^(> ?)+", "", s).rstrip()
        if re.match(r"^\[!quote\]-? ?Comentário", s) or re.match(r"^\[!(success|info)\]", s):
            em_coment, coment = True, 0
            out.append("  ↳ " + re.sub(r"^\[![a-z]+\]-? ?", "", s))
            continue
        if em_coment:
            if not s.strip() or coment >= COMENT_MAX:
                continue
            coment += 1
            out.append("    " + s.strip()[:220])
            continue
        if s.strip() or (out and out[-1].strip()):
            out.append(s)
    return [x for x in out if x is not None]


def lastro(link, cabecalho, path):
    nota, _, head = link.partition("#")
    arq = VAULT / "MATERIAS" / f"{nota}.md"
    if not arq.exists():
        return [f"⚠ nota não encontrada: {nota}"]
    L = arq.read_text(encoding="utf-8").split("\n")
    res = []
    m = re.search(r"#(\d{5,})", cabecalho)
    if m and m.group(1) in fora_vigencia():
        res.append(f"⚠ NÃO USE, vigência: {fora_vigencia()[m.group(1)]}")
    hl = next((k for k, l in enumerate(L, 1) if re.match(r"^#{1,6} ", l) and l.lstrip("#").strip() == head.strip()), None)
    res.append(f"heading: {arq.name}:{hl}" if hl else f"⚠ heading não achado: {head[:80]}")
    agulhas = []
    m = re.search(r"#(\d{6,})", cabecalho)
    if m:  # ID do TEC tem 7 dígitos (a nota cita "#3791572"); o do Estratégia, 10
        agulhas.append(m.group(1) if len(m.group(1)) >= 9 else f"#{m.group(1)}")
    stem = Path(path).stem
    m = re.match(r"### (Q\d+)", cabecalho)
    if m and path.startswith("Questoes/Provas/"):
        agulhas.append(f"{stem}#{m.group(1)}")
    hits = []
    for k, l in enumerate(L, 1):
        if any(a in l for a in agulhas):
            hits.append(f"  {arq.name}:{k} · {RE_TAG.sub('', l).strip()[:200]}")
        if len(hits) >= 3:
            break
    if not hits:
        # Cadernos do Estratégia: a nota cita "Banca, Órgão Ano → ... (p. N)", sem o ID. Página + ano = provável.
        pg = re.search(r"· p\. (\d+)", cabecalho_pagina(path, cabecalho))
        ano = re.search(r"(20\d\d|19\d\d)\s*(·|$)", cabecalho)
        if pg and ano:
            cand = [k for k, l in enumerate(L, 1) if re.search(rf"p\. {pg.group(1)}\b", l) and ano.group(1) in l]
            cand.sort(key=lambda k: abs(k - (hl or k)))  # a mais perto do heading primeiro
            for k in cand[:2]:
                hits.append(f"  {arq.name}:{k} · (provável, por página e ano) {RE_TAG.sub('', L[k - 1]).strip()[:180]}")
    if not hits:
        ind = lastro_indireto(nota, path, cabecalho)
        if ind:
            hits.append(f"  indireto: {ind} (a nota não cita a questão; o gabarito confere no heading)")
    res += hits or ["⚠ sem lastro direto (a nota não cita a questão): confira ou troque"]
    return res


def cabecalho_pagina(path, cabecalho):
    """Linha '*Órgão* · p. N' logo abaixo do cabeçalho da questão no caderno."""
    L = (VAULT / path).read_text(encoding="utf-8").split("\n")
    for k, l in enumerate(L):
        if l == cabecalho:
            for x in L[k + 1:k + 4]:
                if "· p. " in x:
                    return x
    return ""


_texto, _paginas, _linhas = {}, {}, {}


def _ler(path):
    if path not in _linhas:
        _linhas[path] = (VAULT / path).read_text(encoding="utf-8").split("\n")
    return _linhas[path]


def _indice_nota(nota):
    """(texto inteiro, {página: [linhas que citam 'p. N']}) da nota, uma vez por nota."""
    if nota not in _texto:
        arq = VAULT / "MATERIAS" / f"{nota}.md"
        t = arq.read_text(encoding="utf-8") if arq.exists() else ""
        pg = {}
        for l in t.split("\n"):
            for m in re.finditer(r"p\. (\d+)\b", l):
                pg.setdefault(m.group(1), []).append(l)
        _texto[nota], _paginas[nota] = t, pg
    return _texto[nota], _paginas[nota]


_pontos_idx = None


def _indice_pontos():
    """{ID do TEC: {notas}} das tabelas de Questoes/Pontos/: a linha liga o ponto cobrado ao [[Nota#Heading]]
    (aprovada na /absorver-caderno). Lido uma vez."""
    global _pontos_idx
    if _pontos_idx is None:
        _pontos_idx = {}
        for arq in (VAULT / "Questoes" / "Pontos").glob("*.md"):
            for l in arq.read_text(encoding="utf-8").split("\n"):
                if not l.startswith("|"):
                    continue
                notas = {m.split("#", 1)[0] for m in re.findall(r"\[\[([^\]|]+)", l)}
                for qid in re.findall(r"#(\d{6,})", l):
                    _pontos_idx.setdefault(qid, set()).update(notas)
    return _pontos_idx


LIGA_FORTE = {"curadoria", "ID", "página", "órgão+ano+p."}  # tabela do estrategia-caderno.py; "PDF de um tema" é palpite
_tabela_estr = {}


def _tabela_estrategia(path):
    """{ID: (nota, como)} da tabela de headings no fim do caderno do Estratégia. Lido uma vez por caderno."""
    if path not in _tabela_estr:
        t = {}
        for l in _ler(path):
            m = re.match(r"^\| *\d+ *\| *\[\[([^\]#|]+)#[^\]]*\]\] *\| *#(\d{6,}) *\| *([^|]+?) *\|$", l)
            if m:
                t[m.group(2)] = (m.group(1), m.group(3))
        _tabela_estr[path] = t
    return _tabela_estr[path]


def lastro_indireto(nota, path, cab):
    """Lastro que não depende de a nota citar a questão (20/12/2026):
    - prova resolvida (Questoes/Provas/): a /absorver-provas resolveu a questão pelo cofre e a ligou ao heading;
    - caderno do TEC: o ID está numa linha de Questoes/Pontos/ que aponta para esta nota;
    - caderno do Estratégia: a tabela do próprio caderno liga a questão a esta nota por curadoria, ID, página ou
      órgão+ano+página. "PDF de um tema" (palpite pelo assunto do PDF) não basta: precisa de citação na nota."""
    if path.startswith("Questoes/Provas/"):
        return "prova resolvida ligada ao heading"
    if "Estratégia RFB" in path:
        m = re.search(r"#(\d{6,})", cab)
        nt, como = _tabela_estrategia(path).get(m.group(1), (None, None)) if m else (None, None)
        if nt == nota and como in LIGA_FORTE:
            return f"tabela do caderno ({como})"
        return ""
    if path.startswith("Questoes/Cadernos/") and "Estratégia RFB" not in path:
        m = re.search(r"#(\d{6,})", cab)
        if m and nota in _indice_pontos().get(m.group(1), ()):
            return "ponto cobrado em Questoes/Pontos/"
    return ""


def tem_lastro(nota, onde):
    """True se a nota cita a questão (ID do TEC ou <prova>#Q<n>), se há lastro indireto (prova resolvida ou linha
    de Questoes/Pontos/) ou, no caderno do Estratégia, uma linha com a mesma página e o mesmo ano. É o mesmo
    critério do LASTRO impresso, em versão rápida para o sorteio."""
    path, _, ln = onde.rpartition(":")
    try:
        L = _ler(path)
    except OSError:
        return True  # sem como conferir: não exclui
    i = int(ln) - 1
    cab = L[i] if 0 <= i < len(L) else ""
    m = re.search(r"#(\d{5,})", cab)
    if m and m.group(1) in fora_vigencia():
        return False  # gabarito superado ou não confirmado (seção Vigência de Questoes/Pontos/)
    texto, paginas = _indice_nota(nota)
    if not texto:
        return False
    m = re.search(r"#(\d{6,})", cab)
    if m and (m.group(1) if len(m.group(1)) >= 9 else f"#{m.group(1)}") in texto:
        return True
    m = re.match(r"### (Q\d+)", cab)
    if m and path.startswith("Questoes/Provas/") and f"{Path(path).stem}#{m.group(1)}" in texto:
        return True
    if lastro_indireto(nota, path, cab):
        return True
    pg = next((re.search(r"· p\. (\d+)", x) for x in L[i + 1:i + 4] if "· p. " in x), None)
    ano = re.search(r"(20\d\d|19\d\d)\s*(·|$)", cab)
    return bool(pg and ano and any(ano.group(1) in l for l in paginas.get(pg.group(1), ())))


def faixa(s, n):
    if not s:
        return set(range(1, n + 1))
    out = set()
    for parte in s.split(","):  # "1-10", "2,4", "1-3,7"
        a, _, b = parte.strip().partition("-")
        out |= set(range(int(a), int(b or a) + 1))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fonte", help="saída do simulado-banco.py (arquivo ou -) ou arquivo:linha")
    ap.add_argument("--itens", help="ex.: 1-10, 2,4 ou 1-3,7")
    ap.add_argument("--nota", help="Nota#Heading, quando a fonte é arquivo:linha")
    a = ap.parse_args()
    if re.search(r"\.md:\d+$", a.fonte):
        p, _, ln = a.fonte.rpartition(":")
        itens = [("1", p, a.nota or "", p, ln)]
    else:
        txt = sys.stdin.read() if a.fonte == "-" else Path(a.fonte).read_text(encoding="utf-8")
        itens = RE_ITEM.findall(txt)
    quero = faixa(a.itens, len(itens))
    for n, desc, link, path, ln in itens:
        if int(n) not in quero:
            continue
        b = bloco(path, int(ln))
        print(f"===== {n} · {desc}")
        print("\n".join(enxugar(b)))
        if link:
            print("LASTRO: " + "\n".join(lastro(link, b[0], path)))
        print()


if __name__ == "__main__":
    main()
