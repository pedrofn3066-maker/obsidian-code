#!/usr/bin/env python3
"""
analise-correlacao.py — Grafo de pontes [[Nota#Heading]] com difusão de risco (1-hop),
desagregação de sub-provas compostas e análise de fadiga por tamanho de caderno, dia da semana e erro_tipo.

Uso:
    python3 PY/analise-correlacao.py

Só lê o cofre. Nunca escreve em MATERIAS/.
"""
import importlib.util
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIARIO_DIR = RAIZ / "Questoes" / "Diario"
PASTAS_NOTAS = [RAIZ / "MATERIAS"]  # RS arquivado (05/12/2026)

def _mod(nome, arq):
    spec = importlib.util.spec_from_file_location(nome, RAIZ / "PY" / arq)
    m = importlib.util.module_from_spec(spec)
    sys.modules[nome] = m
    spec.loader.exec_module(m)
    return m

af = _mod("aula_fila", "aula-fila.py")
norm = af.norm
NOTAS_SANTOS = af.NOTAS_SANTOS

RE_HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
RE_WIKILINK = re.compile(r"\[\[([^\]#|]+)#([^\]|]+)(?:\|[^\]]*)?\]\]")

DIAS_SEMANA = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo")


def construir_grafo_pontes():
    """Lê MATERIAS/ e SEFAZ RS/ e constrói o grafo de pontes conceituais entre notas de estudo (nota_norm, head_norm)."""
    adj = defaultdict(set)
    rotulos = {}
    notas_validas = set()
    for pasta in PASTAS_NOTAS:
        if not pasta.exists():
            continue
        for arq in sorted(pasta.glob("*.md")):
            if not arq.stem.startswith("MOC") and norm(arq.stem) not in NOTAS_SANTOS:
                notas_validas.add(norm(arq.stem))

    for pasta in PASTAS_NOTAS:
        if not pasta.exists():
            continue
        for arq in sorted(pasta.glob("*.md")):
            if arq.stem.startswith("MOC"):
                continue
            nota_n = norm(arq.stem)
            if nota_n not in notas_validas:
                continue
            head_atual = None
            head_txt_atual = None
            em_codigo = False
            for l in arq.read_text(encoding="utf-8").split("\n"):
                if l.lstrip().startswith("```"):
                    em_codigo = not em_codigo
                    continue
                if em_codigo:
                    continue
                m = RE_HEADING.match(l)
                if m:
                    head_txt_atual = m.group(2).strip()
                    head_atual = norm(head_txt_atual)
                    rotulos[(nota_n, head_atual)] = (arq.stem, head_txt_atual)
                    continue
                if not head_atual:
                    continue
                for dest_nota, dest_head in RE_WIKILINK.findall(l):
                    dn = norm(dest_nota.rsplit("/", 1)[-1])
                    dh = norm(dest_head)
                    if dn not in notas_validas:
                        continue
                    if (dn, dh) != (nota_n, head_atual):
                        adj[(nota_n, head_atual)].add((dn, dh))
                        adj[(dn, dh)].add((nota_n, head_atual))
                        rotulos.setdefault((dn, dh), (dest_nota.strip(), dest_head.strip()))
    return adj, rotulos


def calcular_risco_proprio():
    """Calcula R0(u) para cada (nota_n, head_n) a partir de Erradas/ e Questoes/Aula/."""
    risco = defaultdict(float)
    detalhes = defaultdict(lambda: {"erros_cad": 0, "erros_aula": 0, "ilusoes": 0})
    rotulos = {}

    for e in af.rv.indexar_erros():
        # Correção de 31/10/2026: todo erro da /aula também vira entrada no caderno ERRO (registro.md), e o
        # log da /aula já é contado abaixo. Sem este filtro o mesmo erro pesava duas vezes (1,5 + 1,2).
        if "item ilustrativo" in (e.get("fonte") or ""):
            continue
        for (nn, hn) in e["links"]:
            if nn in NOTAS_SANTOS:
                continue
            risco[(nn, hn)] += 1.5
            detalhes[(nn, hn)]["erros_cad"] += 1
            if (nn, hn) in e.get("links_txt", {}):
                rotulos[(nn, hn)] = e["links_txt"][(nn, hn)]

    for r in af.rv.indexar_aula():
        nn, hn = r["nota"], r["head"]
        if nn in NOTAS_SANTOS:
            continue
        rotulos[(nn, hn)] = (r["nota_txt"], r["head_txt"])
        if r["res"] != "certa":
            risco[(nn, hn)] += 1.2
            detalhes[(nn, hn)]["erros_aula"] += 1
            if r.get("conf") == "!":
                risco[(nn, hn)] += 3.0  # Ilusão de saber pesa forte
                detalhes[(nn, hn)]["ilusoes"] += 1

    return risco, detalhes, rotulos


def analisar_diario():
    """Lê todos os cadernos de Questoes/Diario/*.md e extrai estatísticas por erro_tipo, tamanho e dia."""
    cadernos = []
    for f in sorted(DIARIO_DIR.glob("*.md")):
        txt = f.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---", txt, re.S)
        if not m:
            continue
        fm = m.group(1)
        def campo(k):
            mm = re.search(rf"^{k}:[ \t]*(.*)$", fm, re.M)
            return mm.group(1).strip().strip("\"'") if mm else ""

        dt_s = campo("data") or f.stem[:10]
        try:
            dt = date.fromisoformat(dt_s[:10])
        except ValueError:
            continue
        tot_s, ac_s = campo("total"), campo("acertos")
        if not tot_s.isdigit() or not ac_s.isdigit():
            continue
        tot, ac = int(tot_s), int(ac_s)
        if tot <= 0:
            continue
        origem = campo("origem") or ("aula" if "(aula)" in f.stem else "TEC")
        erro_tipo = campo("erro_tipo") or "(vazio)"
        slot = campo("slot")
        if not slot:
            ms = re.match(r"^\d{4}-\d{2}-\d{2}\s+(S\d)\b", f.stem)
            slot = ms.group(1) if ms else ""

        # Extrair itens de "## Erros a revisar" (- Assunto — a/t)
        erros_topicos = []
        for l in txt.split("\n"):
            me = re.match(r"^-\s+(.+?)\s+—\s+(\d+)/(\d+)\b", l.strip())
            if me:
                erros_topicos.append((me.group(1).strip(), int(me.group(2)), int(me.group(3))))

        cadernos.append({
            "arq": f.stem,
            "data": dt,
            "dia_sem": DIAS_SEMANA[dt.weekday()],
            "materia": campo("materia"),
            "bloco": campo("bloco"),
            "slot": slot,
            "total": tot,
            "acertos": ac,
            "erros": tot - ac,
            "erro_tipo": erro_tipo,
            "origem": "aula" if "aula" in origem.lower() else "TEC",
            "erros_topicos": erros_topicos,
        })
    return cadernos


def main():
    adj, rot_grafo = construir_grafo_pontes()
    r0, det, rot_r0 = calcular_risco_proprio()
    rotulos = {**rot_grafo, **rot_r0}

    n_nos = len(adj)
    n_arestas = sum(len(v) for v in adj.values()) // 2
    print("====================================================================================================")
    print(f"1. GRAFO DE PONTES DO COFRE ([[Nota#Heading]]) E DIFUSÃO DE RISCO (1-Hop Propagation, gamma = 0.25)")
    print("====================================================================================================")
    print(f"  * Topologia ativa (MATERIAS/ + SEFAZ RS/): {n_nos} headings conectados por {n_arestas} pontes bidirecionais")

    # Difusão de risco 1-hop: R_prop(u) = gamma * sum_{v in N(u)} R0(v) / sqrt(deg(u)*deg(v))
    GAMMA = 0.25
    contaminados = []
    cross_materia = []
    for u, vizinhos in adj.items():
        if not vizinhos:
            continue
        deg_u = len(vizinhos)
        soma_viz = 0.0
        fontes = []
        for v in vizinhos:
            if r0.get(v, 0.0) > 0:
                deg_v = max(1, len(adj.get(v, ())))
                contrib = GAMMA * r0[v] / ((deg_u * deg_v) ** 0.5)
                soma_viz += contrib
                fontes.append((r0[v], v))
                if u[0] != v[0] and r0.get(u, 0.0) > 0:
                    cross_materia.append((r0[u] + r0[v], u, v))
        if soma_viz > 0:
            fontes.sort(reverse=True)
            contaminados.append((soma_viz, r0.get(u, 0.0), u, fontes))

    # Destacar primeiro os "Pontos Cegos Vizinhos" (headings com risco próprio baixo/zero mas vizinhos de alto erro!)
    pontos_cegos = [x for x in contaminados if x[1] <= 1.5]
    pontos_cegos.sort(key=lambda x: -x[0])
    print("\n  -- Top 10 'Pontos Cegos por Vizinhança' (Headings com pouco/nenhum teste, mas ligados por ponte a erros seus) --")
    for i, (r_viz, r_prop, u, fontes) in enumerate(pontos_cegos[:10], 1):
        nu, hu = rotulos.get(u, u)
        _, vf = fontes[0]
        nv, hv = rotulos.get(vf, vf)
        dv = det[vf]
        print(f"  {i:2d}. [[{nu}#{hu[:42]}]] (risco próprio={r_prop:.1f}, risco herdado=+{r_viz:.2f})")
        print(f"      <- contaminado por [[{nv}#{hv[:42]}]] ({dv['erros_cad']} err. caderno, {dv['erros_aula']} err. aula, {dv['ilusoes']} ilusões)")

    # Pares entre matérias diferentes onde AMBOS os lados da ponte já tiveram erro (dependência local confirmada!)
    vistos_pares = set()
    pares_confirmados = []
    for score_par, u, v in sorted(cross_materia, reverse=True):
        chave = tuple(sorted([u, v]))
        if chave in vistos_pares:
            continue
        vistos_pares.add(chave)
        pares_confirmados.append((score_par, u, v))

    if pares_confirmados:
        print("\n  -- Dependência Local Confirmada entre Matérias Diferentes (Erro nos DOIS lados da ponte) --")
        for i, (sc, u, v) in enumerate(pares_confirmados[:8], 1):
            nu, hu = rotulos.get(u, u)
            nv, hv = rotulos.get(v, v)
            du, dv = det[u], det[v]
            print(f"  {i:2d}. [[{nu}#{hu[:35]}]] ({du['erros_cad']+du['erros_aula']} err) <-> [[{nv}#{hv[:35]}]] ({dv['erros_cad']+dv['erros_aula']} err)")

    # 2. Análise do Diario: erro_tipo, tamanho da bateria e dia da semana
    cads = analisar_diario()
    cads_tec = [c for c in cads if c["origem"] == "TEC"]
    cads_aula = [c for c in cads if c["origem"] == "aula"]

    print("\n====================================================================================================")
    print(f"2. ANÁLISE DO DIARIO ({len(cads)} registros: {len(cads_tec)} cadernos TEC + {len(cads_aula)} baterias /aula)")
    print("====================================================================================================")

    print("\n  -- A. Decomposição por Natureza da Falha (erro_tipo nos cadernos TEC) --")
    por_tipo = defaultdict(lambda: [0, 0, 0])  # [cadernos, total_q, erros_q]
    for c in cads_tec:
        t = c["erro_tipo"]
        por_tipo[t][0] += 1
        por_tipo[t][1] += c["total"]
        por_tipo[t][2] += c["erros"]

    tot_erros_tec = sum(v[2] for v in por_tipo.values()) or 1
    for t, (nc, tq, eq) in sorted(por_tipo.items(), key=lambda x: -x[1][2]):
        ac_pct = 100.0 * (tq - eq) / tq if tq else 0
        fatia_erro = 100.0 * eq / tot_erros_tec
        print(f"  * {t:18s}: {nc:2d} caderno(s) | {eq:3d} erros em {tq:4d} questões (acerto {ac_pct:5.1f}%) | {fatia_erro:4.1f}% do total de erros")

    # Correção de 31/10/2026: comparar acerto bruto entre grupos confunde fadiga com MATÉRIA (o sábado e as
    # baterias longas não têm a mesma mistura de blocos). O "ajustado" desconta o acerto médio do bloco de cada
    # caderno; o erro-padrão é por caderno (questões do mesmo caderno não são independentes).
    tot_b = defaultdict(lambda: [0, 0])
    for c in cads_tec:
        tot_b[c["bloco"]][0] += c["total"]
        tot_b[c["bloco"]][1] += c["acertos"]
    p_bloco = {b: a / t for b, (t, a) in tot_b.items() if t}

    def ajustado(sub):
        tq = sum(c["total"] for c in sub)
        res = [c["acertos"] - c["total"] * p_bloco.get(c["bloco"], 0.0) for c in sub]
        dif = sum(res) / tq
        se = math.sqrt(sum(r * r for r in res)) / tq
        p = math.erfc(abs(dif / se) / math.sqrt(2)) if se else 1.0
        return (f"ajustado pela matéria: {100*dif:+5.1f} p.p. (p = {p:.2f})"
                + (" ⚠ poucos cadernos" if len(sub) < 20 else ""))

    print("\n  -- B. Efeito do Tamanho da Bateria (Fadiga / Vigilance Decrement em Cadernos TEC) --")
    faixas_tam = [
        ("Curta (1 a 15 questões)", lambda n: 1 <= n <= 15),
        ("Média (16 a 25 questões)", lambda n: 16 <= n <= 25),
        ("Longa (26+ questões)",     lambda n: n >= 26),
    ]
    for rot, f_cond in faixas_tam:
        sub = [c for c in cads_tec if f_cond(c["total"])]
        if not sub:
            continue
        tq = sum(c["total"] for c in sub)
        aq = sum(c["acertos"] for c in sub)
        desat = sum(1 for c in sub if c["erro_tipo"] == "desatencao")
        exc = sum(1 for c in sub if c["erro_tipo"] == "excecao")
        print(f"  * {rot:26s}: {len(sub):2d} cadernos | {aq:4d}/{tq:4d} certas ({100*aq/tq:5.1f}%) | {ajustado(sub)} | desatenção: {desat} cad, exceção: {exc} cad")

    print("\n  -- C. Rendimento e Tipo de Erro por Dia da Semana (Cadernos TEC) --")
    por_dia = defaultdict(list)
    for c in cads_tec:
        por_dia[c["dia_sem"]].append(c)
    for d in DIAS_SEMANA:
        sub = por_dia.get(d, [])
        if not sub:
            continue
        tq = sum(c["total"] for c in sub)
        aq = sum(c["acertos"] for c in sub)
        tipos = Counter(c["erro_tipo"] for c in sub if c["erro_tipo"] != "(vazio)")
        t_str = ", ".join(f"{k}:{v}" for k, v in tipos.most_common(2)) or "sem erro_tipo"
        print(f"  * {d:10s}: {len(sub):2d} cadernos | {aq:3d}/{tq:3d} certas ({100*aq/tq:5.1f}%) | {ajustado(sub)} | predominância: {t_str}")
    sem_tipo = sum(1 for c in cads_tec if c["erro_tipo"] == "(vazio)")
    print(f"  ⚠ {sem_tipo} de {len(cads_tec)} cadernos estão sem erro_tipo: a predominância vale só para os classificados.")


if __name__ == "__main__":
    main()
