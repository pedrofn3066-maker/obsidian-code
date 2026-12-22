#!/usr/bin/env python3
"""
pontos-heading.py — os pontos cobrados dos cadernos do TEC (Questoes/Pontos/) que caem num território,
com o endereço da questão inteira na nota do caderno (Questoes/Cadernos/). Fonte dos itens
intermediários e avançados da /aula, da /revisao e da /slot (níveis no Passo 4 da /aula).

    python3 PY/pontos-heading.py "MATERIAS/P2 - Direito Tributário.md" "Responsabilidade Tributária"
    python3 PY/pontos-heading.py "MATERIAS/P2 - Direito Tributário.md"          # a nota inteira
    python3 PY/pontos-heading.py "MATERIAS/P2 - Direito Tributário.md" "Lançamento" --sem-filhos

Território = o heading pedido e todos os headings abaixo dele (até o próximo de mesmo nível ou
superior). Uma linha da nota de pontos entra quando o wikilink da coluna Heading aponta para a nota
e para um heading do território. Linhas "não está no cofre" ficam de fora.

Para cada ponto imprime: heading, ponto, detalhe trocado, vezes, resultado do Pedro, e para cada
#idQuestao da coluna Ref. TEC: `Questoes/Cadernos/<nota>.md:<linha> Q<n>` e o gabarito gravado
(`sem gabarito confiável` quando o JSON veio sem). Só lê, não escreve.

Lembrete de lastro: o texto do TEC é a matéria-prima do item (enunciado, distratores reais); o fato
do item continua vindo da nota da matéria e da lei, lidas na hora.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
PONTOS = VAULT / "Questoes" / "Pontos"
CADERNOS = VAULT / "Questoes" / "Cadernos"
RE_H = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
RE_LINK = re.compile(r"\[\[([^\]#|\\]+)#([^\]|\\]+)")


def nfc(s):
    return unicodedata.normalize("NFC", s)


def norm(s):
    return re.sub(r"\s+", " ", nfc(s)).strip().rstrip(";").strip().lower()


def territorio(nota, heading, filhos=True):
    linhas = nfc(nota.read_text(encoding="utf-8")).split("\n")
    hs = [(i, len(m.group(1)), m.group(2)) for i, l in enumerate(linhas) if (m := RE_H.match(l))]
    if not heading:
        return {norm(t) for _, _, t in hs}
    alvo = [k for k, (_, _, t) in enumerate(hs) if norm(t) == norm(heading)]
    if not alvo:
        alvo = [k for k, (_, _, t) in enumerate(hs) if norm(heading) in norm(t)]
    if not alvo:
        sys.exit(f"heading não achado em {nota.name}: {heading}")
    k = alvo[0]
    nivel = hs[k][1]
    out = {norm(hs[k][2])}
    if filhos:
        for _, n, t in hs[k + 1:]:
            if n <= nivel:
                break
            out.add(norm(t))
    return out


def celulas(linha):
    partes = re.split(r"(?<!\\)\|", linha.strip())
    return [p.strip() for p in partes[1:-1]]


def ler_pontos():
    """[(nota_pontos, idCaderno, nota_caderno|None, dict da linha)]"""
    out = []
    for p in sorted(PONTOS.glob("*.md")):
        t = nfc(p.read_text(encoding="utf-8"))
        idc = re.search(r"^idCaderno: (\d+)", t, re.M)
        nc = re.search(r'^nota_caderno: "\[\[Questoes/Cadernos/(.+?)\]\]"', t, re.M)
        cab = None
        for l in t.split("\n"):
            if not l.startswith("|"):
                cab = None
                continue
            c = celulas(l)
            if cab is None:
                cab = [norm(x) for x in c]
                continue
            if set("".join(c)) <= set("-: "):
                continue
            out.append((p, idc.group(1) if idc else None, nc.group(1) if nc else None, dict(zip(cab, c))))
    return out


def col(d, *nomes):
    for k, v in d.items():
        if any(k.startswith(n) for n in nomes):
            return v
    return ""


def achar_caderno(idc, nome):
    if nome and (CADERNOS / f"{nome}.md").exists():
        return CADERNOS / f"{nome}.md"
    if idc:
        for c in CADERNOS.rglob("*.md"):
            if re.search(rf"^idCaderno: {idc}$", c.read_text(encoding="utf-8"), re.M):
                return c
    return None


def questao(caderno, qid):
    if not caderno:
        return None
    L = nfc(caderno.read_text(encoding="utf-8")).split("\n")
    for i, l in enumerate(L):
        m = re.match(rf"^### (Q\d+) · #{qid}\b", l)
        if m:
            gab = "?"
            for x in L[i + 1:i + 60]:
                if x.startswith("### "):
                    break
                g = re.match(r"^Gabarito:\s*(.*)$", x)
                if g:
                    gab = g.group(1).replace("*", "").strip()
                    break
            return f"{caderno.relative_to(VAULT)}:{i + 1} {m.group(1)} (gab: {gab})"
    return None


def caminho_nota(txt):
    """Aceita "MATERIAS/<nota>.md", caminho absoluto ou só o nome da nota."""
    p = Path(txt)
    raiz = Path(__file__).resolve().parent.parent
    for c in (p, raiz / p, raiz / "MATERIAS" / txt, raiz / "MATERIAS" / f"{txt}.md"):
        if c.is_file():
            return c
    sys.exit(f"ERRO: nota não encontrada: {txt}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nota")
    ap.add_argument("heading", nargs="?")
    ap.add_argument("--sem-filhos", action="store_true", help="só o heading pedido")
    ap.add_argument("--incluir-sem-lastro", action="store_true",
                    help="não marca as questões que a nota não cita (questao-compacta.tem_lastro)")
    a = ap.parse_args()
    nota = caminho_nota(a.nota)
    terr = territorio(nota, a.heading, not a.sem_filhos)
    nome_nota = norm(nota.stem)
    achados = []
    for p, idc, nc, d in ler_pontos():
        h = col(d, "heading")
        m = RE_LINK.search(h)
        if not m or norm(m.group(1)) != nome_nota or norm(m.group(2)) not in terr:
            continue
        achados.append((m.group(2).strip(), p, idc, nc, d))
    print(f"# Pontos dos cadernos em {nota.stem}" + (f" › {a.heading}" if a.heading else ""))
    print(f"território: {len(terr)} heading(s) · pontos: {len(achados)}")
    if not achados:
        print("nenhum ponto de caderno neste território: itens só de nota e lei (iniciante e intermediário simples).")
        return
    achados.sort(key=lambda x: x[0])
    import importlib.util
    spec = importlib.util.spec_from_file_location("questao_compacta", VAULT / "PY" / "questao-compacta.py")
    qc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(qc)
    fora = 0
    atual = None
    for h, p, idc, nc, d in achados:
        if h != atual:
            print(f"\n## {h}")
            atual = h
        print(f"- {col(d, 'ponto')}")
        dt = col(d, "detalhe")
        if dt and dt != "—":
            print(f"  troca: {dt}")
        info = " · ".join(x for x in (f"vezes {col(d, 'vezes')}" if col(d, 'vezes') else "", col(d, "pedro"), f"pontos: {p.stem}") if x)
        print(f"  {info}")
        cad = achar_caderno(idc, nc)
        for qid in re.findall(r"#(\d{4,})", col(d, "ref")):
            q = questao(cad, qid)
            marca = ""
            if q and not a.incluir_sem_lastro and not qc.tem_lastro(nota.stem, q.split(".md:", 1)[0] + ".md:" + q.split(".md:", 1)[1].split(" ", 1)[0]):
                fora += 1  # desde 20/12/2026: a nota não cita a questão; serve de caso e distrator, não de gabarito
                marca = " · ⚠ sem lastro: gabarito só pela nota e pela lei"
            print(f"  #{qid} → {q or 'questão não achada na nota do caderno'}{marca}")
    if fora:
        print(f"\nSem lastro na nota: {fora} questão(ões) marcadas ⚠ (use como caso e distrator; o gabarito vem da nota e da lei)")


if __name__ == "__main__":
    main()
