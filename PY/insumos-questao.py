#!/usr/bin/env python3
"""
insumos-questao.py — kit de insumos para as questões GERADAS pelas skills (/aula, /revisao, /slot, /caderno
quando não há questão pronta). Dado um heading, junta o que o cofre já tem, na ordem de preferência:

  A) cadernos do TEC absorvidos (Questoes/Pontos/*.md): ponto cobrado, detalhe que a banca troca (= distratores
     reais), vezes, desempenho do Pedro, Ref. TEC e lastro;
  B) provas antigas absorvidas (Questoes/Provas/*.md) ligadas ao heading (mesmo elo do banco-questoes.py):
     prova#Q, comando, gabarito resumido e caminho:linha (o enunciado NÃO é copiado: a skill abre o arquivo);
  C) lastro da nota: trecho literal (até ~25 linhas) da nota em MATERIAS/ ou SEFAZ RS/, com caminho:linha-linha;
  D) LACUNA/externo: só quando A, B e C não bastam. Fonte externa em último caso, citar URL e marcar [externa].

    python3 PY/insumos-questao.py --heading "P2 - Direito Tributário#Responsabilidade Tributária"
    python3 PY/insumos-questao.py --heading "P2 - Direito Tributário#Lançamento" --n 8 --semente 3
    python3 PY/insumos-questao.py --heading "P2 - Direito Tributário#Lançamento" --json

Formato do --heading: `Nota#Heading` (como no wikilink das tabelas de Pontos, sem colchetes). Casa por heading
exato; se não houver, por prefixo/sub-heading (heading dentro do território do pedido) e por trecho do nome.

Diversificação (--n, padrão 5): cadernos de origem diferentes; pelo menos 1 insumo de cada bloco A/B/C quando
existir; varia o "detalhe que a banca troca" e o comando (correta/incorreta/I-II-III/caso/cálculo); evita pontos
e questões usados nos últimos 30 dias (logs de Questoes/Aula/, como o banco-questoes.py); prioriza ponto que o
Pedro errou, depois nunca cobrado por ele. Mesma --semente = mesmo resultado (a data não entra na semente).
Só lê; não escreve nada. Reaproveita (importlib) banco-questoes.py (e, por ele, simulado-banco/provas-recorrencia).
"""
import argparse
import importlib.util
import json
import random
import re
import sys
import unicodedata
from datetime import date, datetime
from pathlib import Path

PY = Path(__file__).resolve().parent
VAULT = PY.parent
PONTOS = VAULT / "Questoes" / "Pontos"
CADERNOS = VAULT / "Questoes" / "Cadernos"
HOJE = date.today()
JANELA = 30
MAX_TRECHO = 25
RE_H = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
RE_LINK = re.compile(r"\[\[([^\]#|\\]+)#([^\]|\\]+)")


def _importar(nome, apelido):
    spec = importlib.util.spec_from_file_location(apelido, PY / nome)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[apelido] = mod
    spec.loader.exec_module(mod)
    return mod


def nfc(s):
    return unicodedata.normalize("NFC", s)


def norm(s):
    """Sem acento, sem caixa, espaços únicos, sem ';' final e sem prefixo '- ' (como os headings do cofre)."""
    s = unicodedata.normalize("NFD", nfc(s))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"\s+", " ", s).strip().rstrip(";").strip().lower()
    return re.sub(r"^-\s+", "", s)


def celulas(linha):
    partes = re.split(r"(?<!\\)\|", linha.strip())
    return [p.strip() for p in partes[1:-1]]


def col(d, *nomes):
    for k, v in d.items():
        if any(k.startswith(n) for n in nomes):
            return v
    return ""


def limpa(s):
    s = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", s)
    s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)
    return re.sub(r"[*_`]|==", "", s).strip()


# ------------------------------------------------------------------ nota e heading
def achar_nota(nome):
    n = norm(nome)
    cand = []
    for pasta in ("MATERIAS",):  # RS arquivado (05/12/2026)
        for f in (VAULT / pasta).rglob("*.md"):
            cand.append(f)
    for f in cand:
        if norm(f.stem) == n:
            return f
    for f in cand:
        if n and n in norm(f.stem):
            return f
    return None


def headings(linhas):
    return [(i, len(m.group(1)), m.group(2)) for i, l in enumerate(linhas) if (m := RE_H.match(l))]


def territorio(linhas, heading):
    """(set de headings normalizados do território, índice do heading exato ou None, nível)."""
    hs = headings(linhas)
    alvo = [k for k, (_, _, t) in enumerate(hs) if norm(t) == norm(heading)]
    exato = bool(alvo)
    if not alvo:
        alvo = [k for k, (_, _, t) in enumerate(hs) if norm(t).startswith(norm(heading)) or norm(heading) in norm(t)]
    if not alvo:
        return set(), None, 0, exato
    k = alvo[0]
    nivel = hs[k][1]
    out = {norm(hs[k][2])}
    for _, n, t in hs[k + 1:]:
        if n <= nivel:
            break
        out.add(norm(t))
    return out, hs[k][0], nivel, exato


def trecho_nota(arq, heading):
    """Trecho literal sob o heading: (caminho:ini-fim, texto) ou None. Até MAX_TRECHO linhas úteis."""
    linhas = nfc(arq.read_text(encoding="utf-8")).split("\n")
    _, ini, nivel, _ = territorio(linhas, heading)
    if ini is None:
        return None
    fim = len(linhas)
    for i in range(ini + 1, len(linhas)):
        m = RE_H.match(linhas[i])
        if m:                                  # primeiro heading seguinte (qualquer nível) fecha o trecho direto
            fim = i
            break
    corpo = [(i, linhas[i]) for i in range(ini + 1, fim)]
    while corpo and not corpo[0][1].strip():
        corpo.pop(0)
    while corpo and not corpo[-1][1].strip():
        corpo.pop()
    if not corpo:                              # heading só com filhos: pega o texto do primeiro filho
        for i in range(ini + 1, len(linhas)):
            m = RE_H.match(linhas[i])
            if m and m.group(1).__len__() <= nivel:
                break
            if not m and linhas[i].strip():
                corpo = [(j, linhas[j]) for j in range(i, min(i + MAX_TRECHO, len(linhas)))
                         if not RE_H.match(linhas[j])]
                break
    corpo = corpo[:MAX_TRECHO]
    if not corpo:
        return None
    rel = arq.relative_to(VAULT)
    return f"{rel}:{corpo[0][0] + 1}-{corpo[-1][0] + 1}", "\n".join(l for _, l in corpo)


# ------------------------------------------------------------------ bloco A
def meta_pontos(txt):
    idc = re.search(r"^idCaderno:\s*(\d+)", txt, re.M)
    nc = re.search(r'^nota_caderno:\s*"\[\[Questoes/Cadernos/(.+?)\]\]"', txt, re.M)
    dt = re.search(r"^(?:data|date|criado|absorvido|atualizado)\w*:\s*\"?(\d{4}-\d{2}-\d{2})", txt, re.M)
    return (idc.group(1) if idc else None, nc.group(1) if nc else None, dt.group(1) if dt else None)


def data_do_nome(nome):
    m = re.search(r"(\d{4}-\d{2}-\d{2})", nome)
    return m.group(1) if m else None


def ler_pontos_heading(nome_nota, terr, exato_h, heading):
    out = []
    nn = norm(nome_nota)
    for p in sorted(PONTOS.glob("*.md")):
        txt = nfc(p.read_text(encoding="utf-8"))
        idc, nc, dt = meta_pontos(txt)
        dt = dt or data_do_nome(p.stem) or data_do_nome(nc or "")
        cab = None
        for i, l in enumerate(txt.split("\n")):
            if not l.startswith("|"):
                cab = None
                continue
            c = celulas(l)
            if cab is None:
                cab = [norm(x) for x in c]
                continue
            if set("".join(c)) <= set("-: "):
                continue
            d = dict(zip(cab, c))
            m = RE_LINK.search(col(d, "heading"))
            if not m or norm(m.group(1)) != nn:
                continue
            h = norm(m.group(2))
            if h not in terr:
                continue
            nivel = "exato" if h == norm(heading) else "sub"
            lastro = col(d, "lastro")
            vz = re.search(r"\d+", col(d, "vezes"))
            out.append(dict(
                bloco="A", caderno=nc or p.stem, caderno_id=idc, data=dt, pontos_arquivo=str(p.relative_to(VAULT)),
                linha_arquivo=i + 1, heading=limpa(m.group(2)), casamento=nivel, ponto=limpa(col(d, "ponto")),
                troca=limpa(col(d, "detalhe")), vezes=int(vz.group()) if vz else 1,
                pedro=limpa(col(d, "pedro")), ref_tec=limpa(col(d, "ref")), lastro=limpa(lastro)))
    return out


def pedro_errou(s):
    return bool(re.search(r"err|✗|❌|\bX\b", s, re.I)) and not re.fullmatch(r"\s*(—|-)?\s*", s)


def pedro_nunca(s):
    return bool(re.fullmatch(r"\s*(—|-|sem|nunca|n/a)?\s*", s, re.I)) or "nunca" in s.lower()


# ------------------------------------------------------------------ bloco B
def resumo_certa(q):
    """Alternativa certa resumida (até 160 caracteres) ou o gabarito, a partir do texto da questão."""
    txt = q["_texto"]
    g = None
    try:
        arq = VAULT / q["onde"].rsplit(":", 1)[0]
        ini = int(q["onde"].rsplit(":", 1)[1]) - 1
        blk = nfc(arq.read_text(encoding="utf-8")).split("\n")[ini:ini + 80]
        gl = next((x for x in blk[1:] if "**Gabarito:**" in x), "")
        mg = re.search(r"\*\*Gabarito:\*\*\s*\S*\s*([A-E]|Certo|Errado)", gl)
        g = mg.group(1) if mg else None
        marcada = next((x for x in blk if "<mark" in x and re.match(r"^[>\s]*[-*]?\s*\*{0,2}\(?[A-E]\)", x)), None)
        if marcada:
            t = re.sub(r"</?mark[^>]*>|^[>\s\-*]+|\*\*", "", marcada).strip()
            return g, t[:160]
        if g in list("ABCDE"):
            alt = next((x for x in blk if re.match(rf"^[>\s]*[-*]?\s*\*{{0,2}}\(?{g}[\).]", x)), None)
            if alt:
                return g, re.sub(r"</?mark[^>]*>|^[>\s\-*]+|\*\*", "", alt).strip()[:160]
    except (OSError, ValueError):
        pass
    return g, ""


def provas_do_heading(BQ, banco, nome_nota, terr, exato_h, heading, ult30):
    out = []
    for q in banco:
        if q["fonte"] != "prova" or not q["heading"]:
            continue
        nota, _, h = q["heading"].partition("#")
        if norm(nota) != norm(nome_nota) or norm(h) not in terr:
            continue
        gab, certa = resumo_certa(q)
        d = BQ.dias_desde(q)
        out.append(dict(
            bloco="B", chave=q["chave"], prova=q["_arquivo"], banca=q["banca"], ano=q["ano"], orgao=q["orgao"],
            cargo=q["cargo"], heading=h, casamento="exato" if norm(h) == norm(heading) else "sub",
            comando=q["comando"], gabarito=gab or "?", gabarito_tipo=q["gabarito"], certa=certa,
            cargo_fiscal=q["cargo_fiscal"], pedro=q["pedro"], incidencia_fcc=q["incidencia_fcc"],
            dias_desde_uso=d, usada_30d=(d is not None and d <= JANELA and not (q["pedro"] == "errou" and d >= 7)),
            onde=q["onde"], dificuldade=q["dificuldade_1a5"], prioridade=q["prioridade"]))
    return out


# ------------------------------------------------------------------ seleção
def ult_uso_heading(BQ, nome_nota, terr):
    """Dias desde o último log em Questoes/Aula/ por heading do território."""
    por = {}
    for dia, _, _, res, head in BQ.ler_logs():
        nota, _, h = head.partition("#")
        if norm(nota) == norm(nome_nota) and norm(h) in terr:
            por.setdefault(norm(h), []).append((dia, res))
    return por


def dias(dia):
    return (HOJE - datetime.strptime(dia, "%Y-%m-%d").date()).days


def escolher(A, B, C, n, rnd, usos):
    """Seleciona n insumos: >=1 de cada bloco existente, cadernos distintos, detalhes/comandos variados."""
    for a in A:
        # anti-repetição por ponto: o log só registra heading; heading usado há <=30 dias em A com ponto igual
        # já usado (mesmo texto do ponto no log) não é verificável, então a janela vale por heading (peso).
        h = norm(a["heading"])
        recentes = [d for d, _ in usos.get(h, []) if dias(d) <= JANELA]
        a["_recente"] = len(recentes)
        a["_score"] = ((3 if pedro_errou(a["pedro"]) else 2 if pedro_nunca(a["pedro"]) else 0)
                       + min(a["vezes"], 4) * 0.25 - 0.5 * min(len(recentes), 3)
                       + (0.5 if a["casamento"] == "exato" else 0) + rnd.random() * 0.4)
    for b in B:
        b["_score"] = ((3 if b["pedro"] == "errou" else 2 if b["pedro"] == "sem" else 0.5)
                       + b["prioridade"] + (1 if b["cargo_fiscal"] else 0) - (3 if b["usada_30d"] else 0)
                       + (0.5 if b["casamento"] == "exato" else 0) + rnd.random() * 0.4)
    A = sorted(A, key=lambda x: -x["_score"])
    B = sorted([b for b in B if not b["usada_30d"]] or B, key=lambda x: -x["_score"])
    escolha, cadernos, trocas, comandos, anos = [], set(), set(), set(), set()

    def origem(x):
        return x["caderno"] if x["bloco"] == "A" else x["prova"] if x["bloco"] == "B" else "nota"

    def pega(x):
        escolha.append(x)
        cadernos.add(origem(x))
        if x["bloco"] == "A":
            trocas.add(norm(x["troca"])[:60])
        if x["bloco"] == "B":
            comandos.add(x["comando"])
            anos.add(x["ano"])

    # (ii) 1 de cada bloco existente
    if A:
        pega(A[0])
    if B:
        pega(B[0])
    if C:
        pega(C[0])
    # (i, iii) completa alternando A e B, preferindo origem nova, detalhe novo e comando novo
    resto = [x for x in A + B if x not in escolha]
    while len(escolha) < n and resto:
        def chave(x):
            nova = origem(x) not in cadernos
            var = (norm(x["troca"])[:60] not in trocas) if x["bloco"] == "A" else (x["comando"] not in comandos)
            ano_novo = x["bloco"] == "B" and x["ano"] not in anos
            return (nova, var, ano_novo, x["_score"])
        resto.sort(key=chave, reverse=True)
        pega(resto.pop(0))
    return escolha


def linha_A(x):
    ref = f" · Ref. TEC {x['ref_tec']}" if x["ref_tec"] else ""
    lastro = f"\n      lastro: {x['lastro']}" if x["lastro"] and x["lastro"] != "—" else ""
    troca = x["troca"] if x["troca"] and x["troca"] != "—" else "(sem detalhe registrado)"
    return (f"  [A] {x['caderno']}{' · ' + x['data'] if x['data'] else ''}\n"
            f"      ponto: {x['ponto']}\n"
            f"      a banca troca (distratores reais): {troca}\n"
            f"      vezes {x['vezes']} · Pedro: {x['pedro'] or '—'} · heading {x['heading']} ({x['casamento']}){ref}{lastro}\n"
            f"      abrir: {x['pontos_arquivo']}:{x['linha_arquivo']}")


def linha_B(x):
    certa = f" — certa: {x['certa']}" if x["certa"] else ""
    return (f"  [B] {x['chave']} · {x['banca']} {x['ano'] or '?'} {x['orgao']} · {x['comando']} · "
            f"gab {x['gabarito']} ({x['gabarito_tipo']}){certa}\n"
            f"      heading {x['heading']} ({x['casamento']}) · Pedro: {x['pedro']} · dif {x['dificuldade']}"
            f"{' · fiscal' if x['cargo_fiscal'] else ''}\n"
            f"      abrir: {x['onde']}")


def main():
    ap = argparse.ArgumentParser(description="Kit de insumos para questões geradas (ver docstring).")
    ap.add_argument("--heading", required=True, help='"Nota#Heading" (sem colchetes)')
    ap.add_argument("--n", type=int, default=5)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--semente", default="0")
    a = ap.parse_args()

    if "#" not in a.heading:
        sys.exit('use --heading "Nota#Heading" (como no wikilink das tabelas de Pontos, sem colchetes)')
    nome_nota, _, heading = a.heading.strip().strip("[]").partition("#")
    nome_nota, heading = nfc(nome_nota.strip()), nfc(heading.strip())
    rnd = random.Random(f"insumos-{a.semente}-{norm(a.heading)}")

    arq = achar_nota(nome_nota)
    terr, exato_h = set(), False
    if arq:
        linhas = nfc(arq.read_text(encoding="utf-8")).split("\n")
        terr, _, _, exato_h = territorio(linhas, heading)
        nome_nota = arq.stem
    if not terr:
        terr = {norm(heading)}

    BQ = _importar("banco-questoes.py", "banco_questoes")
    banco = BQ.construir()
    usos = ult_uso_heading(BQ, nome_nota, terr)

    A = ler_pontos_heading(nome_nota, terr, exato_h, heading)
    B = provas_do_heading(BQ, banco, nome_nota, terr, exato_h, heading, usos)
    C = []
    if arq:
        t = trecho_nota(arq, heading)
        if t:
            C.append(dict(bloco="C", onde=t[0], heading=heading, texto=t[1]))

    escolha = escolher(A, B, C, a.n, rnd, usos)
    nA = sum(1 for x in escolha if x["bloco"] == "A")
    nB = sum(1 for x in escolha if x["bloco"] == "B")
    nC = sum(1 for x in escolha if x["bloco"] == "C")
    uteis = len(escolha)
    lacuna = uteis < a.n or not C
    externa = 1 if lacuna else 0
    cads = {x["caderno"] for x in escolha if x["bloco"] == "A"} | {x["prova"] for x in escolha if x["bloco"] == "B"}
    anos = sorted({x["ano"] for x in escolha if x["bloco"] == "B" and x["ano"]})
    faixa = f"{anos[0]}–{anos[-1]}" if anos else "—"
    motivo = []
    if not C:
        motivo.append("nota/heading sem trecho literal" + ("" if arq else f" (nota '{nome_nota}' não achada em MATERIAS/ nem SEFAZ RS/)"))
    if uteis < a.n:
        motivo.append(f"só {uteis} insumo(s) úteis para n={a.n}")
    ficha = (f"Ficha de insumos — A {nA} · B {nB} · C {nC} · externa {externa} | cadernos distintos {len(cads)} | "
             f"anos {faixa}")

    if a.json:
        pub = [{k: v for k, v in x.items() if not k.startswith("_")} for x in escolha]
        print(json.dumps(dict(
            heading=f"{nome_nota}#{heading}", n=a.n, semente=a.semente,
            disponiveis=dict(A=len(A), B=len(B), C=len(C)), insumos=pub,
            lacuna=("; ".join(motivo) + ". Fonte externa só em último caso, citar URL e marcar [externa]") if lacuna else None,
            ficha=ficha), ensure_ascii=False, indent=1))
        return

    print(f"# Insumos de questão — [[{nome_nota}#{heading}]]")
    print(f"disponíveis: A {len(A)} · B {len(B)} · C {len(C)} | n={a.n} semente={a.semente} | "
          f"território {len(terr)} heading(s) | janela anti-repetição {JANELA} dias\n")
    for bloco, titulo, f in (("A", "A) CADERNOS ABSORVIDOS (distratores reais)", linha_A),
                             ("B", "B) PROVAS ANTIGAS (abra o arquivo; não copie o enunciado inteiro)", linha_B)):
        xs = [x for x in escolha if x["bloco"] == bloco]
        print(f"## {titulo}")
        print("\n".join(f(x) for x in xs) if xs else "  (nenhum insumo)")
        print()
    print("## C) LASTRO DA NOTA (citar literalmente)")
    if C:
        print(f"  [C] {C[0]['onde']}")
        print("\n".join("      " + l for l in C[0]["texto"].split("\n")))
    else:
        print("  (sem trecho literal)")
    print()
    if lacuna:
        print("## D) LACUNA/EXTERNO")
        print(f"LACUNA: {'; '.join(motivo)}. Fonte externa só em último caso, citar URL e marcar [externa].\n")
    print(ficha)


if __name__ == "__main__":
    main()
