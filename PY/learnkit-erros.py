#!/usr/bin/env python3
"""
Baralhos do LearnKit a partir dos erros: uma nota por matéria em LearnKit/Erros/,
com um card de múltipla escolha (MCQ) por erro que ainda precisa de retreino.

    python3 PY/learnkit-erros.py                 # prévia: quantos cards por matéria, nada gravado
    python3 PY/learnkit-erros.py --gravar        # grava LearnKit/Erros/<Matéria>.md
    python3 PY/learnkit-erros.py --materia "LEGISLAÇÃO ADUANEIRA" --mostrar 2
    python3 PY/learnkit-erros.py --situacao "ainda errando,sem retreino,acertou depois"

De onde vem cada coisa (nada é inventado):
  quais erros     Erradas/Banco/ (gerado pelo PY/erros-banco.py): por padrão, situação
                  `ainda errando` ou `sem retreino`. Erro que vira acerto sai do baralho na
                  próxima geração, como no retreino da /revisao.
  o card          a entrada do caderno Erradas/ERRO <MATÉRIA>.md: enunciado, alternativas
                  (A) a (E), gabarito da linha **Marquei:** · **Gabarito:**, explicação do
                  callout [!success] e o heading do [!info] Na matéria.
  formato         sintaxe do LearnKit: `T |`, `MCQ |`, `A |` (a certa), `O |` (as erradas),
                  `I |` (explicação), cada campo fechado com ` |`. O LearnKit embaralha as
                  alternativas (randomizeMcqOptions).

Fica fora (e o relato conta): erro sem alternativas A–E (Certo/Errado, drill, lacuna),
gabarito que não é uma letra só, entrada sem enunciado e o caderno arquivado do RS.

O LearnKit grava uma linha de id (`^...`) acima de cada card que indexa. Regerar
preserva essas linhas (casadas pelo título `T |`), para não zerar o histórico dos cards.
Só escreve em LearnKit/Erros/. Nunca toca em MATERIAS/ nem nos cadernos de erro.
"""
import argparse
import re
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ERRADAS = RAIZ / "Erradas"
BANCO = ERRADAS / "Banco"
SAIDA = RAIZ / "LearnKit" / "Erros"
FORA = ("ERRO P2 - Legislação Tributária Estadual (RS)",)  # arquivado em 05/12/2026
SITUACOES = ("ainda errando", "sem retreino")
LETRAS = "ABCDE"
ID_LINHA = re.compile(r"^\^[\w-]+-\d{6,}\s*$")


# ---------- banco de erros ----------

def ler_banco():
    out = []
    for f in BANCO.glob("*.md"):
        t = f.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---", t, re.S)
        if not m:
            continue
        fm = {}
        for l in m.group(1).splitlines():
            if ":" in l:
                k, v = l.split(":", 1)
                v = v.strip()
                if v.startswith('"') and v.endswith('"'):
                    v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
                fm[k.strip()] = v
        if fm.get("tipo") == "erro-banco":
            out.append(fm)
    return out


# ---------- cadernos de erro ----------

def tira_quote(l, n):
    """Tira n níveis de '>' do começo da linha (com o espaço que vem depois)."""
    for _ in range(n):
        l = re.sub(r"^\s*>\s?", "", l, count=1)
    return l


def nivel(l):
    m = re.match(r"^((?:\s*>)*)", l)
    return m.group(1).count(">")


def ler_entradas(arq):
    """Uma entrada por callout [!question]-: data, hora, tema e as linhas do corpo."""
    entradas, atual, ano = [], None, 2026
    for l in arq.read_text(encoding="utf-8").split("\n"):
        mc = re.match(r"^>\s*\[!calendar\][-+]?\s*📅\s*(\d{2})/(\d{2})/(\d{4})", l)
        if mc:
            ano, atual = int(mc.group(3)), None
            continue
        if not l.startswith(">"):
            atual = None
            continue
        sem = re.sub(r"^(?:\s*>\s?)+", "", l)
        mq = re.match(r"^\[!question\][-+]?\s*(\d{2})/(\d{2})\s*(\d{1,2}:\d{2})?(.*)$", sem)
        if mq:
            d, mes = int(mq.group(1)), int(mq.group(2))
            resto = mq.group(4)
            tema = resto.rsplit("—", 1)[1].strip() if "—" in resto else ""
            atual = {"data": date(ano, mes, d).isoformat(), "hora": mq.group(3) or "",
                     "tema": tema, "nivel": nivel(l), "corpo": []}
            entradas.append(atual)
            continue
        if atual is not None:
            if nivel(l) < atual["nivel"]:
                atual = None
                continue
            atual["corpo"].append(tira_quote(l, atual["nivel"]))
    return entradas


def limpa(t):
    t = re.sub(r"</?(?:mark|span|font)[^>]*>", "", t)
    t = t.replace("==", "")
    t = re.sub(r"[🟥🟩]\s*", "", t)
    t = t.replace("|", "/")  # o | é o delimitador do LearnKit
    return re.sub(r"[ \t]+", " ", t).strip()


def montar(e):
    """Enunciado, alternativas, gabarito, explicação e heading de uma entrada; None se não der MCQ."""
    enun, alts, gab, expl, link, fonte = [], {}, "", [], "", ""
    modo = "enun"
    for l in e["corpo"]:
        if re.match(r"^\s*>", l):  # callout aninhado (resposta, quadro, literal, na matéria)
            dentro = tira_quote(l, 1)
            ms = re.match(r"^\[!(\w+)\]", dentro)
            if ms:
                modo = ms.group(1).lower()
                continue
            if modo == "success" and dentro.strip():
                expl.append(dentro)
            elif modo == "info":
                ml = re.search(r"\[\[([^\]|]+#[^\]|]+)\]\]", dentro)
                if ml and not link:
                    link = ml.group(1)
                mf = re.search(r"\*\*Fonte:\*\*\s*(.+)$", dentro)
                if mf:
                    fonte = mf.group(1)
            continue
        ma = re.match(r"^\(([A-E])\)\s*(.+)$", l.strip())
        if ma and modo in ("enun", "alts"):
            modo = "alts"
            alts[ma.group(1)] = f"({ma.group(1)}) " + limpa(ma.group(2))
            continue
        mm = re.search(r"\*\*Gabarito:\*\*\s*(.+)$", l)
        if mm:
            gab = limpa(mm.group(1)).strip(" .")
            modo = "fim"
            continue
        if modo == "enun" and l.strip():
            enun.append(limpa(l))
    if not enun or len(alts) < 4 or not re.fullmatch(r"[A-E]", gab) or gab not in alts:
        return None
    return {"enun": enun, "alts": alts, "gab": gab,
            "expl": limpa(" ".join(expl)), "link": link, "fonte": limpa(fonte)}


# Afirmativas I., II., III. ... coladas num parágrafo só viram uma linha cada,
# e a pergunta final ("Está correto...") também. Só corta numeral romano depois
# de fim de frase (". ", ": ", "; ", "? "), para não quebrar "art. 195, I.".
AFIRM = re.compile(r"(?<=[.:;?])\s+(?=(?:I|II|III|IV|V|VI|VII|VIII)\.\s)")
FECHO = re.compile(r"(?<=[.;])\s+(?=(?:Está|Estão|É correto|São corretas|Assinale|Quais|Das afirmativas|"
                   r"Somente|Apenas|Agora|Considerando as afirmativas|Sobre as afirmativas|Com base)\b)")


def quebra_afirmativas(linha):
    partes = AFIRM.split(linha)
    if len(partes) < 3:  # ao menos I e II, senão não é questão de afirmativas
        return [linha]
    fim = FECHO.split(partes[-1], maxsplit=1)
    return partes[:-1] + fim


# ---------- saída ----------

def titulo(fm):
    d = date.fromisoformat(fm["data"])
    return limpa(f"{d:%d/%m} {fm.get('hora', '')} · {fm.get('tema') or fm.get('conceito') or 'erro'}")


def card(fm, c):
    linhas = [f"T | {titulo(fm)} |"]
    enun = [p for l in c["enun"] for p in quebra_afirmativas(l)]
    if len(enun) == 1:
        linhas.append(f"MCQ | {enun[0]} |")
    else:
        linhas.append(f"MCQ | {enun[0]}")
        linhas += enun[1:-1]
        linhas.append(f"{enun[-1]} |")
    linhas.append(f"A | {c['alts'][c['gab']]} |")
    for letra in LETRAS:
        if letra in c["alts"] and letra != c["gab"]:
            linhas.append(f"O | {c['alts'][letra]} |")
    info = []
    if fm.get("marquei"):
        info.append(f"Você marcou {fm['marquei']}; gabarito {c['gab']}.")
    if fm.get("causa"):
        info.append(f"Causa: {fm['causa']}.")
    if c["expl"]:
        info.append(c["expl"])
    if c["fonte"]:
        info.append(f"Fonte: {c['fonte']}.")
    if c["link"]:
        info.append(f"[[{c['link']}]]")
    if info:
        linhas.append(f"I | {' '.join(info)} |")
    return linhas


def ids_existentes(arq):
    """Título do card → linha de id que o LearnKit gravou acima dele."""
    if not arq.exists():
        return {}
    ids, pendente = {}, None
    for l in arq.read_text(encoding="utf-8").split("\n"):
        if ID_LINHA.match(l):
            pendente = l.strip()
            continue
        mt = re.match(r"^T \| (.*) \|\s*$", l)
        if mt and pendente:
            ids[mt.group(1)] = pendente
        if l.strip():
            pendente = None
    return ids


def nome_materia(caderno):
    return re.sub(r"^ERRO (P[12] - )?", "", caderno).strip()


SIGLAS = {"CASP", "BD", "CD", "SGE", "TI", "RFB"}
MINUSC = {"E", "DE", "DA", "DO", "DAS", "DOS"}


def titulo_materia(mat):
    out = []
    for i, w in enumerate(mat.split()):
        if w in SIGLAS:
            out.append(w)
        elif i and w.upper() in MINUSC:
            out.append(w.lower())
        else:
            out.append(w.capitalize())
    return " ".join(out)


def pontos_nota(nota):
    """`pontos` do frontmatter de MATERIAS/<nota>.md (questões da prova-alvo); 0 se não houver."""
    f = RAIZ / "MATERIAS" / f"{nota}.md"
    if not f.exists():
        return 0
    m = re.search(r"^pontos:\s*(\d+)", f.read_text(encoding="utf-8")[:3000], re.M)
    return int(m.group(1)) if m else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gravar", action="store_true", help="grava LearnKit/Erros/ (sem isso, só a prévia)")
    ap.add_argument("--materia", help="só um caderno, ex.: 'LEGISLAÇÃO ADUANEIRA'")
    ap.add_argument("--situacao", default=",".join(SITUACOES),
                    help="situações do banco que entram (padrão: ainda errando,sem retreino)")
    ap.add_argument("--rfb", action="store_true",
                    help="só erros de notas com pontos na prova-alvo (frontmatter `pontos` > 0)")
    ap.add_argument("--mostrar", type=int, default=0, help="imprime os N primeiros cards de cada matéria")
    a = ap.parse_args()

    situacoes = {s.strip() for s in a.situacao.split(",") if s.strip()}
    banco = [fm for fm in ler_banco() if fm.get("situacao") in situacoes]
    if a.rfb:
        banco = [fm for fm in banco if pontos_nota(fm.get("nota", "")) > 0]

    cadernos = {}
    for arq in sorted(ERRADAS.glob("ERRO *.md")):
        if arq.stem in FORA:
            continue
        if a.materia and nome_materia(arq.stem).upper() != a.materia.upper():
            continue
        idx = {}
        for e in ler_entradas(arq):
            idx.setdefault((e["data"], e["hora"], limpa(e["tema"])), e)
        cadernos[arq.stem] = idx

    por_mat, fora = {}, {"sem alternativas A–E ou gabarito de uma letra": 0, "entrada não achada no caderno": 0}
    for fm in sorted(banco, key=lambda x: (x.get("data", ""), x.get("hora", ""))):
        cad = re.sub(r"^\[\[|\]\]$", "", fm.get("caderno", ""))
        if cad not in cadernos:
            continue
        e = cadernos[cad].get((fm.get("data", ""), fm.get("hora", ""), limpa(fm.get("tema", ""))))
        if e is None:
            fora["entrada não achada no caderno"] += 1
            continue
        c = montar(e)
        if c is None:
            fora["sem alternativas A–E ou gabarito de uma letra"] += 1
            continue
        por_mat.setdefault(cad, []).append((fm, c))

    total = 0
    for cad, itens in sorted(por_mat.items()):
        mat = nome_materia(cad)
        arq = SAIDA / f"{titulo_materia(mat)}.md"
        ids = ids_existentes(arq)
        corpo = [f"# Erros · {titulo_materia(mat)}", "",
                 f"Gerado por `python3 PY/learnkit-erros.py` em {date.today():%d/%m/%Y}: "
                 f"erros {', '.join(sorted(situacoes))} do `Erradas/Banco`"
                 + (" das matérias da prova-alvo" if a.rfb else "") + ". **Não edite à mão**: "
                 "regerar sobrescreve (as linhas de id do LearnKit são mantidas). As letras (A)–(E) "
                 "são as da questão original, para a explicação fazer sentido mesmo com as alternativas embaralhadas.", ""]
        vistos, mantidos = set(), 0
        for fm, c in itens:
            linhas = card(fm, c)
            t = titulo(fm)
            if t in vistos:
                continue
            vistos.add(t)
            if t in ids:
                corpo.append(ids[t])
                mantidos += 1
            corpo += linhas + [""]
        n = len(vistos)
        total += n
        print(f"{titulo_materia(mat):45} {n:4d} card(s)" + (f" · {mantidos} id(s) do LearnKit mantido(s)" if mantidos else ""))
        if a.mostrar:
            bloco, k = [], 0
            for l in corpo[4:]:
                bloco.append(l)
                if l == "":
                    k += 1
                    if k >= a.mostrar:
                        break
            print("\n".join(bloco))
        if a.gravar:
            SAIDA.mkdir(parents=True, exist_ok=True)
            arq.write_text("\n".join(corpo).rstrip() + "\n", encoding="utf-8")

    print(f"\nTotal: {total} card(s) em {len(por_mat)} baralho(s)"
          + (f" gravados em {SAIDA.relative_to(RAIZ)}/" if a.gravar else " (prévia; use --gravar)"))
    for motivo, n in fora.items():
        if n:
            print(f"Fora: {n} erro(s) — {motivo}")


if __name__ == "__main__":
    sys.exit(main())
