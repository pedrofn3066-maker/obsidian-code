#!/usr/bin/env python3
"""Auditoria de proveniência (só leitura) das notas de MATERIAS/: palavras por heading e por categoria.

Para que serve: achar onde ainda há derivação de terceiros e medir o avanço depois de cada bloco reescrito.
Categorias de cada bloco de texto (parágrafo ou blockquote contíguo), na ordem em que são testadas:
  literal       callout [!quote] (texto de lei, súmula ou norma)
  terceiro      cita Estratégia, Guruja, bizu, VINTEUM, Direção, Gran, Dizer o Direito, professor etc.
  tec           cita o TEC
  proprio       seus erros, "exemplo ilustrativo", "sem lastro", [[ERRO ...]]
  oficial_prov  menciona art., Lei, Decreto, CF, CTN, Súmula, STF, STJ... (generoso: basta mencionar)
  sem_fonte     o resto (pode ser seu, do Claude/Gemini ou texto colado sem citação)

Limites: é heurística por marcador textual. Texto copiado SEM citação cai em "oficial_prov" ou "sem_fonte".
Imagens coladas ![[...png]] e links do TEC não entram na contagem; procure-os à mão (grep "tecconcursos").

Uso (raiz do cofre):
    python3 .../auditoria_proveniencia.py <pasta_de_saida> [nota.md ...]
Gera <pasta_de_saida>/mapa.csv (nota, linha, heading, categorias) e imprime a tabela por nota.
Sem notas na linha de comando, usa a lista das matérias principais abaixo.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path.cwd()
NOTAS_PADRAO = [
    "MATERIAS/P1 - Direito Administrativo.md",
    "MATERIAS/P2 - Direito Tributário.md",
    "MATERIAS/P1 - Direito Constitucional.md",
    "MATERIAS/P2 - Reforma Tributária.md",
    "MATERIAS/P2 - Contabilidade Avançada e de Custos.md",
    "MATERIAS/P1 - Direito Financeiro.md",
    "MATERIAS/P1 - Auditoria.md",
    "MATERIAS/P2 - CASP.md",
    "MATERIAS/P1 - Penal.md",
    "MATERIAS/P2 - Tecnologia da Informação.md",
    "MATERIAS/P2 - Fluência de Dados CD.md",
    "MATERIAS/P2 - Fluência de Dados BD.md",
    "MATERIAS/P2 - Legislação Tributária Estadual (BA).md",
    "SEFAZ RS/P2 - Legislação Tributária Estadual (RS).md",
]

TERC = re.compile(
    r"\(Estratégia|Estratégia Concursos|Estratégia,|do Estratégia|pelo Estratégia|no Estratégia|Guruja|\bbizu\b|Bizu|VINTEUM|"
    r"Direção Concursos|Gran Cursos|Alfacon|Dizer o Direito|Prof\. |Professor|Mapa mental|Qconcursos|Q Concursos|Cers\b|CERS|Meu Curso"
)
TEC = re.compile(r"\bTEC\b|Tec Concursos|TecConcursos|caderno do TEC|resumo tec|tec resumo|tecconcursos|techconcursos", re.I)
PROPRIO = re.compile(r"[Ee]rros? meus?|[Mm]eu erro|exemplo ilustrativo|sem lastro|Pedro|errei|\[\[ERRO|Erradas/")
OFICIAL = re.compile(r"\bart\.|\bArt\.|\bLei\b|\bLC\b|Decreto|\bCF\b|\bCTN\b|Súmula|\bSTF\b|\bSTJ\b|§|NBC|CPC \d|Constituição|\bRE \d|\bADI\b|planalto|stf\.jus|stj\.jus|Fonte \(internet")
CATS = ["literal", "terceiro", "tec", "proprio", "oficial_prov", "sem_fonte"]


def blocos(linhas):
    out, cur, head, pilha = [], [], ("(início)", 0), {}
    em_fm = False

    def flush():
        nonlocal cur
        if cur:
            out.append((head, cur))
            cur = []

    for i, ln in enumerate(linhas):
        if i == 0 and ln.strip() == "---":
            em_fm = True
            continue
        if em_fm:
            if ln.strip() == "---":
                em_fm = False
            continue
        m = re.match(r"^(#{1,6})\s+(.*)", ln)
        if m:
            flush()
            lvl = len(m.group(1))
            pilha[lvl] = m.group(2).strip()
            for k in list(pilha):
                if k > lvl:
                    del pilha[k]
            head = (" > ".join(pilha[k] for k in sorted(pilha)), i + 1)
            continue
        if not ln.strip():
            flush()
            continue
        cur.append(ln)
    flush()
    return out


def classifica(bl):
    txt = "\n".join(bl)
    if re.search(r"^\s*>\s*\[!quote\]", bl[0]):
        return "literal"
    if re.match(r"^\s*-\s*\[.\]\s*status", bl[0]) or re.match(r"^\|?[\s:\-|]+\|?$", bl[0]):
        return None
    if TERC.search(txt):
        return "terceiro"
    if TEC.search(txt):
        return "tec"
    if PROPRIO.search(txt):
        return "proprio"
    if OFICIAL.search(txt):
        return "oficial_prov"
    return "sem_fonte"


def palavras(s):
    s = re.sub(r"\[\[([^\]|]*\|)?([^\]]*)\]\]", r"\2", s)
    s = re.sub(r"[>*_`#|\-]+", " ", s)
    return len(s.split())


def audita(caminho):
    linhas = (ROOT / caminho).read_text(encoding="utf-8").split("\n")
    por_head, tot = {}, dict.fromkeys(CATS, 0)
    for (h, ln0), bl in blocos(linhas):
        c = classifica(bl)
        if c is None:
            continue
        w = palavras("\n".join(bl))
        por_head.setdefault((h, ln0), dict.fromkeys(CATS, 0))[c] += w
        tot[c] += w
    return tot, por_head


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    saida = Path(sys.argv[1])
    saida.mkdir(parents=True, exist_ok=True)
    notas = sys.argv[2:] or NOTAS_PADRAO
    linhas, resumo = [], []
    for n in notas:
        tot, ph = audita(n)
        resumo.append((n, tot))
        for (h, ln0), d in ph.items():
            linhas.append([n, ln0, h] + [d[c] for c in CATS])
    with open(saida / "mapa.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["nota", "linha", "heading"] + CATS)
        w.writerows(linhas)
    print(f"{'nota':58s}" + "".join(f"{c:>13s}" for c in CATS) + "   %terc+tec")
    for n, t in resumo:
        s = sum(t.values()) or 1
        print(f"{Path(n).stem:58s}" + "".join(f"{t[c]:>13d}" for c in CATS) + f"   {100 * (t['terceiro'] + t['tec']) / s:5.1f}%")


main()
