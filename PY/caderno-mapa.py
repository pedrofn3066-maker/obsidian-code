#!/usr/bin/env python3
"""
Mapa e cobertura de um caderno do TEC já incorporado (Questoes/Cadernos/), para a /caderno.

    python3 PY/caderno-mapa.py                    # cadernos da janela da Meta Guruja + pendentes da meta
    python3 PY/caderno-mapa.py "C04 DCON"         # mapa de um caderno (todas as palavras no nome do arquivo)
    python3 PY/caderno-mapa.py "C04 DCON" --pendentes   # só as questões ainda não cobertas

Cobertura: uma questão está coberta quando alguma linha de Questoes/Aula/*.md tem, na coluna
`Questão`, a chave `<idCaderno>:Q<n>` (várias separadas por vírgula no item combinado).
O heading de cada questão vem da nota de pontos (coluna `Ref. TEC` = #idQuestao), quando existe.
Só lê; não grava nada.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

CADERNOS = Path("Questoes/Cadernos")
AULA = Path("Questoes/Aula")
META = Path("Detalhes/SEFAZ RS/Meta Guruja.md")


def frontmatter(texto):
    m = re.match(r"---\n(.*?)\n---", texto, re.S)
    fm = {}
    if m:
        for linha in m.group(1).splitlines():
            if ":" in linha and not linha.startswith(" "):
                k, v = linha.split(":", 1)
                fm[k.strip()] = v.strip().strip('"')
    return fm


def cobertura():
    """{idCaderno: {n: [(data, lote, resultado)]}} lido da coluna Questão dos logs."""
    cob = defaultdict(lambda: defaultdict(list))
    for arq in sorted(AULA.glob("*.md")):
        cab = None
        for linha in arq.read_text(encoding="utf-8").splitlines():
            if not linha.startswith("|"):
                cab = None
                continue
            cel = [c.strip() for c in linha.strip().strip("|").split("|")]
            if cab is None:
                cab = [c.lower() for c in cel]
                continue
            if set(linha) <= set("|- "):
                continue
            if "questão" not in cab:
                continue
            reg = dict(zip(cab, cel))
            for chave in re.findall(r"(\d+):Q(\d+)", reg.get("questão", "")):
                cob[chave[0]][int(chave[1])].append((arq.stem, reg.get("lote", ""), reg.get("resultado", "")))
    return cob


def headings_dos_pontos(fm):
    """{idQuestao: heading} da nota de pontos ligada ao caderno."""
    alvo = re.search(r"\[\[(.+?)(\|.*)?\]\]", fm.get("pontos", ""))
    if not alvo:
        return {}
    arq = Path(alvo.group(1) + ".md")
    if not arq.exists():
        return {}
    mapa = {}
    for linha in arq.read_text(encoding="utf-8").splitlines():
        if not linha.startswith("| ") or "#" not in linha:
            continue
        hd = re.search(r"\[\[[^\]]*?#([^\]|]+)", linha)
        for qid in re.findall(r"#(\d{5,})", linha):
            if hd:
                mapa.setdefault(qid, hd.group(1).strip())
    return mapa


def ler_caderno(arq):
    texto = arq.read_text(encoding="utf-8")
    fm = frontmatter(texto)
    assunto, qs, atual = None, [], None
    for linha in texto.splitlines():
        if linha.startswith("## "):
            assunto = re.sub(r"\s*\(\d+\)\s*$", "", linha[3:]).strip()
        m = re.match(r"### Q(\d+) · #(\d+) · (.*) · ([^·]+)$", linha)
        if m:
            atual = {"n": int(m.group(1)), "id": m.group(2), "prova": m.group(3).strip(),
                     "status": m.group(4).strip(), "assunto": assunto, "gab": "?"}
            qs.append(atual)
        g = re.match(r"Gabarito: (?:\*\*([A-E]|Certo|Errado)\*\*|(.+))", linha)
        if g and atual:
            atual["gab"] = g.group(1) or ("sem" if "sem gabarito" in (g.group(2) or "") else (g.group(2) or "?").strip())
    return fm, qs


def achar(termos):
    palavras = [p.lower() for p in termos.split()]
    return [a for a in sorted(CADERNOS.rglob("*.md")) if all(p in a.name.lower() for p in palavras)]


def meta():
    if not META.exists():
        return None, [], set()
    fm = frontmatter(META.read_text(encoding="utf-8"))
    feitas = {int(x) for x in re.findall(r"\d+", fm.get("feitas", ""))}
    ativ = []
    cap = Path(fm.get("captura", ""))
    if cap.exists():
        for linha in cap.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\| (\d+) \| ([^|]+) \| ([^|]+) \|", linha)
            if m:
                ativ.append((int(m.group(1)), m.group(2).strip(), m.group(3).strip()))
    return fm.get("inicio", ""), ativ, feitas


def listar():
    inicio, ativ, feitas = meta()
    cob = cobertura()
    print(f"Cadernos incorporados desde {inicio or '(sem janela da meta)'}:")
    for arq in sorted(CADERNOS.rglob("*.md")):
        if inicio and arq.name[:10] < inicio:
            continue
        fm, qs = ler_caderno(arq)
        feitas_q = len(cob.get(fm.get("idCaderno", ""), {}))
        print(f"- {arq.relative_to(CADERNOS)} · {len(qs)} questões · cobertas {feitas_q}")
    pend = [a for a in ativ if a[0] not in feitas]
    if pend:
        print("\nMeta Guruja pendente (case pela disciplina e pelos assuntos `##` do caderno):")
        for n, disc, tit in pend:
            print(f"- #{n} {disc} — {tit}")


def mapa(arq, so_pendentes):
    fm, qs = ler_caderno(arq)
    cid = fm.get("idCaderno", "")
    cob = cobertura().get(cid, {})
    hd = headings_dos_pontos(fm)
    gab_ok = sum(1 for q in qs if q["gab"] not in ("sem", "?"))
    print(f"{fm.get('caderno', arq.stem)} · {fm.get('materia', '?')} · {len(qs)} questões · "
          f"cobertas {sum(1 for q in qs if q['n'] in cob)} · gabarito confiável {gab_ok}")
    print(f"nota: {arq}")
    print(f"chave da coluna Questão: {cid}:Q<n>\n")
    por_assunto = defaultdict(list)
    for q in qs:
        por_assunto[q["assunto"]].append(q)
    for assunto, lista in por_assunto.items():
        feitas = sum(1 for q in lista if q["n"] in cob)
        if so_pendentes and feitas == len(lista):
            continue
        print(f"## {assunto} ({feitas}/{len(lista)} cobertas)")
        for q in lista:
            if so_pendentes and q["n"] in cob:
                continue
            marca = "✓ " + ", ".join(f"{d[5:]} {l} {r}" for d, l, r in cob[q["n"]]) if q["n"] in cob else "—"
            print(f"  Q{q['n']} #{q['id']} · {q['status']} · gab {q['gab']} · heading: {hd.get(q['id'], '?')} · {marca}")
        print()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        listar()
        return
    achados = achar(" ".join(args))
    if not achados:
        sys.exit(f"nenhum caderno com '{' '.join(args)}' no nome em {CADERNOS}/")
    if len(achados) > 1:
        print("mais de um caderno casa; seja mais específico:")
        for a in achados:
            print(f"- {a.relative_to(CADERNOS)}")
        return
    mapa(achados[0], "--pendentes" in sys.argv)


if __name__ == "__main__":
    main()
