#!/usr/bin/env python3
"""
bloco-banco.py — o banco de questões de um BLOCO de uma nota de MATERIAS/, tópico por tópico, para a /caderno.

    python3 PY/bloco-banco.py "MATERIAS/P2 - Direito Tributário.md" "Bloco A"
    python3 PY/bloco-banco.py "P2 - Direito Tributário" "Bloco A" --pendentes      # só questões do TEC não cobertas
    python3 PY/bloco-banco.py "P2 - Direito Tributário" "Bloco A" --assuntos-todos  # todos os assuntos do TEC sem heading
    python3 PY/bloco-banco.py "P2 - Direito Tributário" --blocos                    # lista os blocos (# Bloco …) da nota

Bloco = o heading pedido (normalmente o `# Bloco X:`); tópico = cada filho direto dele (o `##`), com o território
inteiro abaixo (### e ####). Para cada tópico junta, sem inventar critério:
  - LOG: itens da /aula no território (Questoes/Aula/*.md), erros e a data do último.
  - FILA: conceitos do log que voltam hoje, só-acertos vencidos, dominados que vencem e ilusões de saber
    (mesma conta do PY/aula-fila.py) e os erros do caderno de erros (Erradas/) que apontam para o território.
  - TEC: questões dos cadernos (Questoes/Cadernos/) ligadas ao território pela nota de pontos (coluna Heading),
    com a chave `<idCaderno>:Q<n>` da coluna Questão, status, gabarito, endereço e se já foi coberta.
  - PROVAS: questões das provas resolvidas (Questoes/Provas/) marcadas num heading do território, com o endereço
    e a chave `<prova>#Q<n>`, coberta quando aparece num log da /aula.
No fim, os assuntos do TEC (`##` das notas de caderno da matéria) cujas questões não têm heading na nota de pontos,
com o tópico sugerido por palavras em comum (`?` = nenhuma): quem decide se entram no bloco é a skill, lendo a questão.
Só lê; não grava nada.
"""
import argparse
import importlib.util
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
MATERIAS = VAULT / "MATERIAS"
CADERNOS = VAULT / "Questoes" / "Cadernos"
PROVAS = VAULT / "Questoes" / "Provas"
RE_H = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
STOP = set("a o e de da do das dos em na no nas nos para por com sem sobre ao aos à às um uma "
           "arts art cf ctn lc lei nº n 1988 tributos tributo tributaria tributario tributarias tributarios "
           "imposto impostos jurisprudencia tribunais superiores geral gerais disposicoes conceito conceitos "
           "especies classificacao natureza juridica".split())


# Blocos liberados do filtro de lastro (20/12/2026): o caderno cobre o bloco, mas a nota ainda não cita as questões.
# Entram marcadas "⚠ sem lastro": o gabarito sai do heading e do cálculo, na hora. Tire daqui quando a nota citar.
LIBERAR_SEM_LASTRO = set()  # Estatística Bloco A saiu em 20/12/2026, depois de a nota citar as questões


def carregar(nome, arq):
    spec = importlib.util.spec_from_file_location(nome, VAULT / "PY" / arq)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def norm(s):
    s = unicodedata.normalize("NFKD", (s or "").replace("\xa0", " "))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip().rstrip(";:").strip().lower()


def palavras(s):
    return {w for w in re.findall(r"[a-z0-9]+", norm(s)) if len(w) > 2 and w not in STOP}


def achar_nota(arg):
    p = Path(arg)
    for c in (p, VAULT / p, MATERIAS / p, MATERIAS / f"{arg}.md"):
        if c.is_file():
            return c
    cand = [f for f in MATERIAS.glob("*.md") if norm(arg) in norm(f.stem)]
    if len(cand) == 1:
        return cand[0]
    sys.exit(f"nota não achada (ou ambígua) em MATERIAS/: {arg}" + "".join(f"\n- {c.name}" for c in cand))


def headings(nota):
    linhas = nota.read_text(encoding="utf-8").split("\n")
    hs = []
    for i, l in enumerate(linhas):
        m = RE_H.match(l)
        if m:
            dom = None
            for x in linhas[i + 1:i + 4]:
                d = re.search(r"\[dom:: (\d)\]", x)
                if d:
                    dom = d.group(1)
                    break
            hs.append({"i": i + 1, "nivel": len(m.group(1)), "txt": m.group(2).strip(), "dom": dom})
    return hs


def topicos(hs, bloco):
    alvo = [k for k, h in enumerate(hs) if norm(h["txt"]) == norm(bloco)] or \
           [k for k, h in enumerate(hs) if norm(bloco) in norm(h["txt"])]
    if not alvo:
        sys.exit(f"bloco não achado: {bloco}")
    k = alvo[0]
    nivel = hs[k]["nivel"]
    abaixo = []
    for h in hs[k + 1:]:
        if h["nivel"] <= nivel:
            break
        abaixo.append(h)
    if not abaixo:
        return hs[k], [dict(hs[k], terr={norm(hs[k]["txt"])})]
    nfilho = min(h["nivel"] for h in abaixo)
    tops = []
    for h in abaixo:
        if h["nivel"] == nfilho:
            tops.append(dict(h, terr={norm(h["txt"])}))
        elif tops:
            tops[-1]["terr"].add(norm(h["txt"]))
    return hs[k], tops


def ler_cadernos(materia):
    """[{key, n, id, status, assunto, gab, end}] das notas de caderno da matéria (frontmatter `materia:`)."""
    out = []
    for arq in sorted(CADERNOS.rglob("*.md")):
        t = arq.read_text(encoding="utf-8")
        mt = re.search(r"^materia: (.+)$", t, re.M)
        idc = re.search(r"^idCaderno: (\d+)", t, re.M)
        if not (mt and idc) or norm(mt.group(1).strip('"')) != norm(materia):
            continue
        assunto, atual = None, None
        for i, l in enumerate(t.split("\n")):
            if l.startswith("## "):
                assunto = re.sub(r"\s*\(\d+\)\s*$", "", l[3:]).strip()
            m = re.match(r"### Q(\d+) · #(\d+) · (.*) · ([^·]+)$", l)
            if m:
                atual = {"key": f"{idc.group(1)}:Q{m.group(1)}", "n": int(m.group(1)), "id": m.group(2),
                         "prova": m.group(3).strip(), "status": m.group(4).strip(), "assunto": assunto,
                         "gab": "?", "end": f"{arq.relative_to(VAULT)}:{i + 1}", "pontos": None}
                out.append(atual)
            g = re.match(r"Gabarito: (?:\*\*([A-E]|Certo|Errado)\*\*|(.+))", l)
            if g and atual and atual["gab"] == "?":
                atual["gab"] = g.group(1) or ("sem" if "sem gabarito" in (g.group(2) or "") else "?")
        fm = re.search(r'^pontos: "\[\[(.+?)(\|.*)?\]\]"', t, re.M)
        if fm and (VAULT / f"{fm.group(1)}.md").exists():
            ids = {q["id"]: q for q in out if q["key"].startswith(idc.group(1) + ":")}
            for l in (VAULT / f"{fm.group(1)}.md").read_text(encoding="utf-8").split("\n"):
                hd = re.search(r"\[\[([^\]#|]+)#([^\]|]+)", l)
                if l.startswith("| ") and hd:
                    for qid in re.findall(r"#(\d{5,})", l):
                        if qid in ids and not ids[qid]["pontos"]:
                            ids[qid]["pontos"] = (hd.group(1).strip(), hd.group(2).strip())
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nota")
    ap.add_argument("bloco", nargs="?")
    ap.add_argument("--pendentes", action="store_true")
    ap.add_argument("--assuntos-todos", action="store_true")
    ap.add_argument("--blocos", action="store_true")
    ap.add_argument("--hoje")
    ap.add_argument("--incluir-sem-lastro", action="store_true",
                    help="mantém as questões que a nota não cita (PY/questao-compacta.py, tem_lastro)")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.hoje) if a.hoje else date.today()
    nota = achar_nota(a.nota)
    hs = headings(nota)
    if a.blocos or not a.bloco:
        print(f"Blocos de {nota.stem}:")
        for h in hs:
            if h["nivel"] == 1 and norm(h["txt"]).startswith("bloco"):
                _, tops = topicos(hs, h["txt"])
                print(f"- {h['txt']} (linha {h['i']}) · {len(tops)} tópico(s): " + "; ".join(t["txt"].rstrip(";") for t in tops))
        return
    bloco, tops = topicos(hs, a.bloco)
    nn = norm(nota.stem)
    materia = re.sub(r"^P\d+\s*-\s*", "", nota.stem)

    import os
    os.chdir(VAULT)
    af = carregar("af", "aula-fila.py")
    cm = carregar("cm", "caderno-mapa.py")
    pr = carregar("pr", "provas-recorrencia.py")

    def onde(nota_txt, head_txt):
        if norm(nota_txt) != nn:
            return None
        h = norm(head_txt)
        for k, t in enumerate(tops):
            if h in t["terr"]:
                return k
        return None

    por = [{"log": [], "fila": [], "erros": [], "tec": [], "provas": []} for _ in tops]

    for r in af.rv.indexar_aula():
        k = onde(r["nota_txt"], r["head_txt"])
        if k is not None:
            por[k]["log"].append(r)
    for c in (af.avaliar(c, hoje) for c in af.agrupar(af.rv.indexar_aula())):
        k = onde(c["nota_txt"], c["head_txt"])
        if k is None:
            continue
        ilusao = any(r.get("conf") == "!" and r["res"] != "certa" for r in c["hist"])
        if c["venc"] <= hoje:
            tipo = "dominado vence" if c["dominado"] else ("volta hoje" if c["errou_antes"] else "só acertos")
        elif ilusao:
            tipo = "ilusão de saber"
        else:
            continue
        if ilusao and tipo != "ilusão de saber":
            tipo += " · ilusão de saber"
        por[k]["fila"].append((tipo, c["texto"], af.historico(c)))
    for g in af.erros_do_caderno(hoje, dias=3650).values():
        k = onde(*g["txt"])
        if k is not None:
            por[k]["erros"].extend(g["erros"])

    cob = cm.cobertura()
    qs = ler_cadernos(materia)
    sem_heading = []
    for q in qs:
        idc, n = q["key"].split(":Q")
        q["cob"] = int(n) in cob.get(idc, {})
        if q["pontos"]:
            k = onde(*q["pontos"])
            if k is not None:
                por[k]["tec"].append(q)
        elif not q["cob"] or not a.pendentes:
            sem_heading.append(q)

    logs = "\n".join(f.read_text(encoding="utf-8") for f in (VAULT / "Questoes" / "Aula").glob("*.md"))
    vistas = set()
    for r in pr.linhas_registro(PROVAS):
        k = onde(r["nota"], r["heading"])
        if k is None or (k, r["prova"], r["q"]) in vistas:
            continue
        vistas.add((k, r["prova"], r["q"]))
        arq = PROVAS / f"{r['prova']}.md"
        linha = next((i + 1 for i, l in enumerate(arq.read_text(encoding="utf-8").split("\n"))
                      if l.strip() == f"### Q{r['q']}"), "?")
        r["key"] = f"{r['prova']}#Q{r['q']}"
        r["cob"] = r["key"] in logs
        if not (a.pendentes and r["cob"]):
            por[k]["provas"].append((r, f"{arq.relative_to(VAULT)}:{linha}"))

    fora_lastro = 0
    liberado = any(nota.stem == n and bloco["txt"].startswith(b) for n, b in LIBERAR_SEM_LASTRO)
    marcadas = 0
    if not a.incluir_sem_lastro:  # desde 20/12/2026, como no simulado-banco: questão que a nota não cita fica fora
        qc = carregar("qc", "questao-compacta.py")
        for p in por:
            n0 = len(p["tec"]) + len(p["provas"])
            for q in p["tec"]:
                q["sem_lastro"] = not qc.tem_lastro(nota.stem, q["end"])
            if liberado:
                marcadas += sum(q["sem_lastro"] for q in p["tec"])
                continue
            p["tec"] = [q for q in p["tec"] if not q["sem_lastro"]]
            p["provas"] = [(r, end) for r, end in p["provas"] if end.endswith(":?") or qc.tem_lastro(nota.stem, end)]
            fora_lastro += n0 - len(p["tec"]) - len(p["provas"])

    tot_tec = sum(len(p["tec"]) for p in por)
    pend_tec = sum(1 for p in por for q in p["tec"] if not q["cob"])
    print(f"# Banco do bloco — {nota.stem} › {bloco['txt']} (linha {bloco['i']}) · {hoje.strftime('%d/%m/%Y')}")
    print(f"{len(tops)} tópico(s) · TEC ligado por pontos {tot_tec} (não cobertas {pend_tec}) · "
          f"provas {sum(len(p['provas']) for p in por)} · fila {sum(len(p['fila']) for p in por)} · "
          f"log {sum(len(p['log']) for p in por)} item(ns)")
    if fora_lastro:
        print(f"Sem lastro na nota (fora do banco): {fora_lastro} · --incluir-sem-lastro para usar")
    if marcadas:
        print(f"Bloco liberado do filtro (LIBERAR_SEM_LASTRO): {marcadas} questão(ões) ⚠ sem lastro, gabarito pelo heading e pelo cálculo")
    print("chave da coluna Questão: `<idCaderno>:Q<n>` (TEC) ou `<prova>#Q<n>` (prova resolvida)\n")

    for k, (t, p) in enumerate(zip(tops, por), 1):
        erros_log = [r for r in p["log"] if r["res"] != "certa"]
        ult = max((r["arq"] for r in p["log"]), default="—")
        print(f"## {k}. {t['txt'].rstrip(';')}  (linha {t['i']} · dom {t['dom'] or '—'} · {len(t['terr'])} heading(s))")
        print(f"   log: {len(p['log'])} item(ns), {len(erros_log)} erro(s), último {ult}"
              + ("  ← NUNCA TREINADO" if not p["log"] else ""))
        if p["fila"]:
            print(f"   fila ({len(p['fila'])}):")
            ordem = {"volta hoje": 0, "ilusão de saber": 1, "dominado vence": 2, "só acertos": 3}
            for tipo, txt, hist in sorted(p["fila"], key=lambda x: ordem.get(x[0].split(" ·")[0], 9)):
                print(f"   - [{tipo}] {txt} ({hist})")
        if p["erros"]:
            es = sorted(p["erros"], key=lambda e: e["data"], reverse=True)
            print(f"   caderno de erros ({len(es)}): " + "; ".join(
                f"{e['data'].strftime('%d/%m')} {e['tema'][:70]}" for e in es[:4]))
        tec = [q for q in p["tec"] if not (a.pendentes and q["cob"])]
        if tec:
            ordem = {"errou": 0, "sem resposta": 1, "acertou": 2}
            print(f"   TEC ({len(tec)}):")
            for q in sorted(tec, key=lambda q: (q["cob"], ordem.get(q["status"], 1))):
                print(f"   - {q['key']} · {q['status']} · gab {q['gab']} · {q['end']} · {q['pontos'][1]}"
                      + (" · ✓ coberta" if q["cob"] else "") + (" · ⚠ sem lastro" if q.get("sem_lastro") else ""))
        if p["provas"]:
            print(f"   provas ({len(p['provas'])}):")
            for r, end in p["provas"]:
                print(f"   - {r['key']} · gab {r['gab']} · {end} — {r['regra'][:90]}" + (" · ✓ coberta" if r["cob"] else ""))
        if not (tec or p["provas"] or p["fila"]):
            print("   sem questão de banco: itens só da nota e da lei")
        print()

    grupos = {}
    for q in sem_heading:
        grupos.setdefault(q["assunto"], []).append(q)
    linhas = []
    for assunto, lista in grupos.items():
        w = palavras(assunto)
        score = [(len(w & set().union(*(palavras(h) for h in t["terr"]))), k) for k, t in enumerate(tops, 1)]
        melhor = max(score)
        if melhor[0] == 0 and not a.assuntos_todos:
            continue
        pend = [q for q in lista if not q["cob"]]
        linhas.append(f"- {assunto} → {('tópico ' + str(melhor[1])) if melhor[0] else '?'} · {len(lista)} questão(ões), "
                      f"{len(pend)} não coberta(s): " + ", ".join(f"{q['key']} {q['end'].rsplit(':', 1)[1]}" for q in lista[:8])
                      + (" …" if len(lista) > 8 else ""))
    print(f"## Assuntos do TEC sem heading na nota de pontos ({materia})"
          + ("" if a.assuntos_todos else " — só os com palavra em comum com o bloco; --assuntos-todos mostra todos"))
    print("\n".join(linhas) if linhas else "nenhum")
    if linhas:
        arqs = sorted({(q["key"].split(":")[0], q["end"].rsplit(":", 1)[0]) for q in sem_heading})
        print("idCaderno → nota (o número depois da chave é a linha da `### Q<n>`):")
        for idc, arq in arqs:
            print(f"  {idc} → {arq}")


if __name__ == "__main__":
    main()
