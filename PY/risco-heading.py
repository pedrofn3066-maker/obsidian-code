#!/usr/bin/env python3
"""
Sinais de risco de um heading, para a skill /aula escolher o que treinar primeiro.

    python3 PY/risco-heading.py "<nota>" "<trecho do heading>"

<nota> pode ser o caminho ("MATERIAS/P2 - Direito Tributário.md"), o nome sem
.md, ou um pedaço dele; procura em MATERIAS/ e LTM ISS SANTOS/.

Imprime só evidência, sem nota nem veredito:
  - BANCA: provas absorvidas que marcaram o heading (PY/provas-recorrencia.py),
    agrupadas por banca, com o tema de cada questão.
  - SEUS ERROS: entradas de Erradas/ERRO *.md e LTM ISS SANTOS/ERRO *.md cujo
    "🔗 Na matéria" aponta para o heading (ou para um sub-heading dele), com a
    direção do erro: LITERAL (gabarito Certo: o item era cópia da lei) ou
    TROCADO (gabarito Errado: um detalhe foi trocado).
  - SUB-HEADINGS: quando o heading tem filhos, quantas provas e erros cada um tem.
  - TRACKER: dom, peso e prova da linha "- [ ] status" do heading.

Quem decide o que treinar é a skill, cruzando o tema de cada linha com os
dispositivos do trecho. Limites que valem sempre:
  - `dom:: 0` é o valor neutro de partida (09/09/2026), não avaliação de domínio.
  - Erro só conta se a entrada tem o wikilink [[Nota#Heading]]; entrada sem link
    fica de fora, então o número é piso, não total.
  - O wikilink tem de bater com o texto do heading; heading renomeado perde o histórico.
Só lê. Nunca escreve em nenhum arquivo.
"""
import importlib.util
import re
import subprocess
import sys
import unicodedata
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTAS_NOTA = ["MATERIAS", "LTM ISS SANTOS"]
PASTAS_ERRO = ["Erradas", "LTM ISS SANTOS"]
ANO = 2026
MAX_LINHAS = 12


def norm(s: str) -> str:
    s = unicodedata.normalize("NFC", s).replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip().lower()


def acha_nota(arg: str) -> Path:
    p = Path(arg)
    if not p.is_absolute():
        p = RAIZ / arg
    if p.is_file():
        return p
    alvo = norm(Path(arg).stem)
    cands = []
    for pasta in PASTAS_NOTA:
        for f in sorted((RAIZ / pasta).glob("*.md")):
            if "erro" in norm(f.stem)[:5]:
                continue
            if alvo in norm(f.stem):
                cands.append(f)
    if len(cands) == 1:
        return cands[0]
    sys.exit(("nota ambígua: " + "; ".join(c.name for c in cands)) if cands
             else f"nota não encontrada: {arg}")


def carrega_headings(linhas):
    out = []
    for i, l in enumerate(linhas):
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", l)
        if m:
            out.append((i, len(m.group(1)), m.group(2)))
    return out


def escolhe_heading(headings, trecho):
    alvo = norm(trecho)
    exatos = [h for h in headings if norm(h[2]) == alvo]
    cands = exatos or [h for h in headings if alvo in norm(h[2])]
    if len(cands) == 1:
        return cands[0]
    if not cands:
        sys.exit("nenhum heading bateu.")
    sys.exit("heading ambíguo, repita com o texto exato:\n" + "\n".join(
        f"  linha {h[0] + 1}  H{h[1]}  {h[2]!r}" for h in cands))


def secao(headings, h):
    """Índices (linha inicial, linha final exclusiva) e os sub-headings."""
    idx = headings.index(h)
    fim = None
    filhos = []
    for outro in headings[idx + 1:]:
        if outro[1] <= h[1]:
            fim = outro[0]
            break
        filhos.append(outro)
    return h[0], fim, filhos


def tracker(linhas, i):
    prox = linhas[i + 1].strip() if i + 1 < len(linhas) else ""
    if not prox.startswith("- ["):
        return None
    campos = dict(re.findall(r"\[(dom|peso|prova)::\s*([\d.]+)\]", prox))
    return campos or None


def provas(stem: str, titulo: str):
    """Chama PY/provas-recorrencia.py --heading e devolve (n_provas, linhas)."""
    r = subprocess.run(
        [sys.executable, str(RAIZ / "PY" / "provas-recorrencia.py"),
         "--heading", f"{stem}#{titulo}"],
        capture_output=True, text=True, cwd=RAIZ)
    linhas = [l for l in r.stdout.split("\n") if " · Q" in l]
    m = re.search(r"\[prova::\s*(\d+)\]", r.stdout)
    return (int(m.group(1)) if m else 0), linhas


def erros(stem: str, titulos_norm: dict):
    """Entradas de ERRO *.md com wikilink para a nota e um dos headings."""
    achados = []
    arquivos = []
    for pasta in PASTAS_ERRO:
        arquivos += sorted((RAIZ / pasta).glob("ERRO *.md"))
    stem_n = norm(stem)
    for f in arquivos:
        atual = None
        for l in f.read_text(encoding="utf-8").split("\n"):
            if not l.startswith(">"):
                atual = None
                continue
            m = re.match(r"^>(?:\s*>)*\s*\[!question\]-\s*(\d{2})/(\d{2})\b(.*)", l)
            if m:
                atual = {"dia": int(m.group(1)), "mes": int(m.group(2)),
                         "tema": m.group(3).split("—")[-1].strip(),
                         "gab": "", "marquei": "", "hits": set(), "caderno": f.stem}
                achados.append(atual)
                continue
            if atual is None:
                continue
            mm = re.search(r"\*\*Marquei:\*\*\s*(.+?)\s*·\s*\*\*Gabarito:\*\*\s*(.+)$", l)
            if mm and not atual["gab"]:
                atual["marquei"] = limpa(re.sub(r"[🟥🟩]\s*", "", mm.group(1)))
                atual["gab"] = limpa(re.sub(r"[🟥🟩]\s*", "", mm.group(2)))
            for nota, alvo in re.findall(r"\[\[([^\]#|]+)#([^\]|]+)", l):
                if norm(nota) == stem_n and norm(alvo) in titulos_norm:
                    atual["hits"].add(titulos_norm[norm(alvo)])
    return [e for e in achados if e["hits"]]


def direcao(gab: str) -> str:
    """Gabarito Certo = LITERAL; Errado = TROCADO. Aceita "Certo (A)" e "B (Errado)"."""
    m = re.match(r"^\W*(?:[a-e]\s*\()?\s*(certo|errado)\b", gab.lower())
    if not m:
        return "múltipla/outro"
    return "LITERAL" if m.group(1) == "certo" else "TROCADO"


def limpa(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s).strip()


def recorta(lista, n=MAX_LINHAS):
    return lista[:n], max(0, len(lista) - n)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    nota = acha_nota(sys.argv[1])
    linhas = nota.read_text(encoding="utf-8").split("\n")
    headings = carrega_headings(linhas)
    h = escolhe_heading(headings, sys.argv[2])
    ini, fim, filhos = secao(headings, h)
    fim = len(linhas) if fim is None else fim
    stem = nota.stem
    titulo = h[2]

    print(f"ALVO: {stem} › {titulo}")
    print(f"  H{h[1]} · linha {ini + 1} · {fim - ini} linhas · {len(filhos)} sub-heading(s)")
    if sum(1 for x in headings if norm(x[2]) == norm(titulo)) > 1:
        print("  AVISO: há outro heading com o mesmo texto nesta nota; provas e erros podem misturar os dois.")
    tr = tracker(linhas, ini)
    if tr:
        partes = [f"{k} {v}" + (" (neutro de partida, não é avaliação)" if k == "dom" and v == "0" else "")
                  for k, v in tr.items()]
        print("  tracker: " + " · ".join(partes))
    else:
        print("  tracker: sem linha de status (contêiner)")

    # BANCA
    n_prova, q = provas(stem, titulo)
    print(f"\n== BANCA: {n_prova} prova(s) · {len(q)} questão(ões) neste heading ==")
    por_banca = {}
    for l in q:
        banca = l.split()[0]
        por_banca.setdefault(banca, set()).add(l.split(" · Q")[0])
    if por_banca:
        print("  por banca: " + " · ".join(f"{b} {len(p)}" for b, p in sorted(por_banca.items())))
    mostra, resto = recorta(q)
    for l in mostra:
        print("  " + l)
    if resto:
        print(f"  (+{resto})")

    # ERROS
    titulos_norm = {norm(x[2]): x[2] for x in [h] + filhos}
    es = erros(stem, titulos_norm)
    dentro = [e for e in es if titulo in e["hits"]]
    so_filho = [e for e in es if titulo not in e["hits"]]
    print(f"\n== SEUS ERROS: {len(es)} entrada(s) ({len(dentro)} no heading, {len(so_filho)} só em sub-heading) ==")
    cont = {}
    for e in es:
        cont[direcao(e["gab"])] = cont.get(direcao(e["gab"]), 0) + 1
    if cont:
        print("  direção: " + " · ".join(f"{k} {v}" for k, v in sorted(cont.items())))
        print("  (LITERAL alto = desconfia de cópia da lei; TROCADO alto = não compara o detalhe)")
    es_ord = sorted(es, key=lambda e: (e["mes"], e["dia"]), reverse=True)
    mostra, resto = recorta(es_ord)
    for e in mostra:
        onde = "" if titulo in e["hits"] else f" [em {', '.join(sorted(e['hits']))}]"
        print(f"  {e['dia']:02d}/{e['mes']:02d} | {direcao(e['gab']):14s} | marquei {(e['marquei'] or '?')[:20]} gab {(e['gab'] or '?')[:20]} | {e['tema'][:100]}{onde}")
    if resto:
        print(f"  (+{resto})")

    # FILHOS
    if filhos:
        nivel = min(f[1] for f in filhos)
        diretos = [f for f in filhos if f[1] == nivel]
        if diretos:
            print(f"\n== SUB-HEADINGS (nível H{nivel}) ==")
            print("  linha | provas | erros | heading")
            for f in diretos[:25]:
                _, fim_f, netos = secao(headings, f)
                nomes = {norm(x[2]): x[2] for x in [f] + netos}
                np_, _ = provas(stem, f[2])
                ne = len([e for e in es if any(norm(t) in nomes for t in e["hits"])])
                print(f"  {f[0] + 1:5d} | {np_:6d} | {ne:5d} | {f[2][:80]}")
            if len(diretos) > 25:
                print(f"  (+{len(diretos) - 25} não listados)")


if __name__ == "__main__":
    main()
