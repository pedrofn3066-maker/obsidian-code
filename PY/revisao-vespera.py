#!/usr/bin/env python3
"""
revisao-vespera.py — gera REVISAO DE VESPERA/ (temporária, até a prova do ISS Santos, 18/10/2026).

    python3 PY/revisao-vespera.py            # gera/atualiza as notas
    python3 PY/revisao-vespera.py --data 2026-10-12
    python3 PY/revisao-vespera.py --seco     # só mostra o resumo, não escreve nada

Uma nota por matéria do edital de Santos (+ um painel). Cada nota traz, por tópico do edital, o heading
do cofre como embed (![[Nota#Heading]], então lupas e quadros vêm junto), os seus erros anteriores e as
questões das provas IBAM que o cobraram. A ordem vem de uma prioridade calculada com o que o vault já tem:

    score = (10 × peso do bloco × foco do Checklist Santos)
            × (1 + 1,5 × (1 − seu acerto no tópico))        # sem caderno: ×1,25
            × (1 + 0,4 × erros registrados, máx. 5)
            × (1 + 0,2 × provas que cobraram, máx. 5)

Os itens que o Pedro treinou com a skill /aula (certos e errados) ficam em Questoes/Aula/AAAA-MM-DD.md,
uma linha por item, e entram aqui: coluna "Aula" nos painéis, linha "Treino /aula" em cada tópico e, com 3 ou
mais itens no heading, o acerto da aula conta como mais um caderno no "seu acerto". Formato da tabela em
.agents/skills/aula/registro.md.

O que o Pedro escreve em "## ✍️ Minhas anotações", no fim de cada nota, é preservado a cada geração.
Só lê o cofre; escreve apenas dentro de REVISAO DE VESPERA/.
"""
import argparse
import importlib.util
import re
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "REVISAO DE VESPERA"
AULA = RAIZ / "Questoes" / "Aula"
RESULTADOS_AULA = ("certa", "errada", "certa-motivo-errado")
MARCA_MANUAL = "## ✍️ Minhas anotações"
DIA_PROVA = date(2026, 10, 18)


def carregar_modulo(nome, arquivo):
    spec = importlib.util.spec_from_file_location(nome, RAIZ / "PY" / arquivo)
    m = importlib.util.module_from_spec(spec)
    sys.modules[nome] = m
    spec.loader.exec_module(m)
    return m


pd = carregar_modulo("plano_dia", "plano-dia.py")
pr = carregar_modulo("provas_rec", "provas-recorrencia.py")
norm = pr.norm

# (arquivo, título, matérias do Diario usadas no "seu acerto")
NOTAS = {
    "dt": ("01 Direito Tributário e CTN", "Direito Tributário e CTN", ["Direito Tributário"]),
    "rt": ("02 Reforma Tributária", "Reforma Tributária", ["Reforma Tributária"]),
    "ltm": ("03 Legislação Municipal de Santos", "Legislação Tributária Municipal de Santos, PAF e Dívida Ativa",
            ["Legislação Tributária Municipal de Santos, PAF e Dívida Ativa"]),
    "fisc": ("04 Fiscalização, Simples e Tecnologia", "Fiscalização Tributária, Simples Nacional e Tecnologia", []),
    "const": ("05 Constitucional, Administrativo e LOM", "Direito Constitucional, Administrativo, Municipal e Processo",
              ["Direito Constitucional", "Direito Administrativo"]),
    "cont": ("06 Contabilidade Geral e Auditoria", "Contabilidade Geral, Societária, Análise e Auditoria",
             ["Contabilidade Geral", "Auditoria"]),
    "pub": ("07 Contabilidade Pública, Orçamento e LRF", "Contabilidade Pública, Finanças Públicas, Orçamento e LRF",
            ["Contabilidade Pública", "Direito Financeiro"]),
    "port": ("08 Língua Portuguesa", "Língua Portuguesa", ["Língua Portuguesa"]),
    "rl": ("09 Raciocínio Lógico, Estatística e Matemática Financeira",
           "Raciocínio Lógico, Estatística e Matemática Financeira",
           ["Raciocínio Lógico", "Estatística", "Matemática Financeira"]),
}
ARQ_PAINEL = "00 Painel de revisão"
FAIXAS = [("alta", "🔴 Prioridade alta"), ("media", "🟡 Prioridade média"), ("baixa", "⚪ Se sobrar tempo")]


def limpa(s, n=320):
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\*\*|__|==", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def alvo_link(h):
    """Texto de heading seguro para wikilink."""
    return re.sub(r"\s+", " ", re.sub(r"[\[\]|#^]", " ", h)).strip()


# --------------------------------------------------------------------------- erros e provas

def indexar_erros():
    """[{'arq','dia','mes','tema','fonte','marquei','gab','resposta','links':{(nota_n, head_n)}}]"""
    pastas = [RAIZ / "Erradas", RAIZ / "LTM ISS SANTOS"]
    saida = []
    for pasta in pastas:
        for f in sorted(pasta.glob("ERRO *.md")):
            atual = None
            espera_resp = False
            for l in f.read_text(encoding="utf-8").split("\n"):
                if not l.startswith(">"):
                    atual, espera_resp = None, False
                    continue
                sem = re.sub(r"^(?:>\s*)+", "", l)
                m = re.match(r"^\[!question\]-\s*(\d{2})/(\d{2})\b(.*)", sem)
                if m:
                    tit = m.group(3)
                    tema = tit.split("—")[-1].strip() if "—" in tit else tit.strip()
                    partes = [p.strip() for p in tit.split("·")]
                    fonte = re.split(r"\s+—\s+", partes[-1])[0] if len(partes) > 1 else ""
                    atual = {"arq": f.stem, "dia": m.group(1), "mes": m.group(2), "tema": limpa(tema, 160),
                             "fonte": limpa(fonte, 120), "marquei": "", "gab": "", "resposta": "", "links": set(), "links_txt": {}}
                    saida.append(atual)
                    espera_resp = False
                    continue
                if atual is None:
                    continue
                mm = re.search(r"\*\*Marquei:\*\*\s*(.+?)\s*·\s*\*\*Gabarito:\*\*\s*(.+)$", sem)
                if mm and not atual["gab"]:
                    atual["marquei"] = limpa(re.sub(r"[🟥🟩]\s*", "", mm.group(1)), 40)
                    atual["gab"] = limpa(re.sub(r"[🟥🟩]\s*", "", mm.group(2)), 40)
                if "[!success]" in sem and not atual["resposta"]:
                    espera_resp = True
                    continue
                if espera_resp and sem.strip() and not sem.startswith("["):
                    atual["resposta"] = limpa(sem)
                    espera_resp = False
                for nota, head in re.findall(r"\[\[([^\]#|]+)#([^\]|]+)", sem):
                    atual["links"].add((norm(nota), norm(head)))
                    atual["links_txt"][(norm(nota), norm(head))] = (nota.strip(), head.strip())
    return saida


def indexar_aula():
    """Uma por linha da tabela de Questoes/Aula/*.md, em ordem cronológica (arquivo = AAAA-MM-DD).
    {'arq','nota','head','nota_txt','head_txt','res','conceito','lote','estilo','angulo'}.
    Colunas lidas pelo cabeçalho (Lote | Heading | Conceito | Estilo | Ângulo | Marcou | Gab | Resultado | Caderno);
    sem cabeçalho, vale a ordem antiga de 8 colunas sem Ângulo."""
    saida = []
    if not AULA.is_dir():
        return saida
    padrao = {"lote": 0, "heading": 1, "conceito": 2, "estilo": 3, "resultado": 6}
    for f in sorted(AULA.glob("*.md")):
        col = dict(padrao)
        for l in f.read_text(encoding="utf-8").split("\n"):
            if not l.lstrip().startswith("|"):
                continue
            cel = [c.strip() for c in l.strip().strip("|").split("|")]
            nomes = [norm(c) for c in cel]
            if "resultado" in nomes and "heading" in nomes:
                col = {n: i for i, n in enumerate(nomes)}
                col["angulo"] = col.get("angulo", col.get("ângulo", -1))
                continue
            i_res = col.get("resultado", 6)
            if len(cel) <= i_res or cel[i_res].lower() not in RESULTADOS_AULA:
                continue
            m = re.search(r"\[\[([^\]#|]+)#([^\]|]+)", cel[col.get("heading", 1)])
            if not m:
                continue

            def cell(nome, i=None):
                j = col.get(nome, i if i is not None else -1)
                return cel[j] if 0 <= j < len(cel) else ""
            saida.append({"arq": f.stem, "nota": norm(m.group(1)), "head": norm(m.group(2)),
                          "nota_txt": m.group(1).strip(), "head_txt": m.group(2).strip(),
                          "res": cel[i_res].lower(), "conceito": limpa(cell("conceito", 2), 120),
                          "lote": cell("lote", 0), "estilo": cell("estilo", 3),
                          "angulo": cell("angulo").strip().lower(),
                          "conf": cell("conf").strip(),
                          "causa": cell("causa").strip().lower(),
                          "marcou": cell("marcou").strip(), "gab": cell("gab").strip()})
    return saida


def indexar_resposta_provas():
    """{(prova, q): primeira linha da Resposta}"""
    out = {}
    for arq in sorted(pr.PASTA.glob("*.md")):
        txt = arq.read_text(encoding="utf-8")
        for m in re.finditer(r"(?m)^### Q(\d+)$\n(.*?)(?=^### Q\d+$|\Z)", txt, re.S):
            espera = False
            for l in m.group(2).split("\n"):
                sem = re.sub(r"^(?:>\s*)+", "", l)
                if "[!success]" in sem:
                    espera = True
                    continue
                if espera and sem.strip() and not sem.startswith("["):
                    out[(arq.stem, m.group(1))] = limpa(sem)
                    break
    return out


# --------------------------------------------------------------------------- montagem

def acerto_unidade(u):
    pcts = []
    for _d, erro, pct, _c in u.ocorrencias:
        if pct is not None:
            pcts.append(pct)
        elif erro is False:
            pcts.append(1.0)
    return (sum(pcts) / len(pcts), len(pcts)) if pcts else (None, 0)


def montar(hoje):
    dados = pd.ler_checklist_santos()
    cadernos = pd.ler_cadernos()
    todas = []  # (bloco_nome, unidade)
    lacunas = []
    for b in dados.values():
        unidades, _pares, faltas = pd.analisar_santos([b["nome"]], cadernos, hoje)
        lacunas += [(b["nome"], f) for f in faltas]
        for u in unidades:
            todas.append((b["nome"], u))
    return dados, cadernos, todas, lacunas


def chave_u(u):
    n, i, nv, _t = u.heading
    return (n.stem, i)


def destino_nota(bloco, u):
    nb = pd.chave(bloco)
    stem = u.nota_exibida().stem if u.heading else u.nota.stem
    if nb.startswith("direito tributario, ctn"):
        return "rt" if "Reforma" in stem else "dt"
    if nb.startswith("legislacao tributaria municipal"):
        return "ltm"
    if nb.startswith("fiscalizacao tributaria"):
        return "fisc"
    if nb.startswith("direito constitucional"):
        return "const"
    if nb.startswith("contabilidade geral"):
        return "cont"
    if nb.startswith("contabilidade publica"):
        return "pub"
    if nb.startswith("lingua portuguesa"):
        return "port"
    return "rl"


def consolidar(todas):
    """Dedup global por heading; filho dentro do escopo de um pai (mesma nota) é absorvido pelo pai."""
    vistos, com_heading, sem_heading = {}, [], []
    for bloco, u in todas:
        if not u.heading:
            sem_heading.append((bloco, u))
            continue
        k = chave_u(u)
        if k in vistos:
            vistos[k][1].extras.append(u.santos or u.topico)
            continue
        u.extras, u.incluidos = [], []
        vistos[k] = (bloco, u)
        com_heading.append((bloco, u))
    # absorver filhos
    por_stem = {}
    for bloco, u in com_heading:
        por_stem.setdefault(chave_u(u)[0], []).append((bloco, u))
    mantidos = []
    for stem, itens in por_stem.items():
        for bloco, u in itens:
            n, i, nv, _ = u.heading
            pai = None
            for b2, p in itens:
                if p is u:
                    continue
                n2, i2, nv2, _ = p.heading
                if nv2 < nv and i in n2.escopo(i2, nv2) and (pai is None or nv2 > pai.heading[2]):
                    pai = p
            if pai:
                pai.incluidos.append(u.santos or u.topico)
                pai.peso = max(pai.peso, u.peso)
                if u.ibam and not pai.ibam:
                    pai.ibam = u.ibam
            else:
                mantidos.append((bloco, u))
    return mantidos, sem_heading


def descendentes(u):
    n, i, nv, txt = u.heading
    fim = n.escopo(i, nv)
    alvos = {norm(txt)}
    for j, nvj, tj in n.headings:
        if j in fim and nvj > nv:
            alvos.add(norm(tj))
    return alvos


def enriquecer(mantidos, erros, provas, aula=()):
    prov_rows = list(pr.linhas_registro(pr.PASTA))
    for _b, u in mantidos:
        stem = u.nota_exibida().stem
        alvos = descendentes(u)
        stem_n = norm(stem)
        u.erros = sorted([e for e in erros if any(a == stem_n and h in alvos for a, h in e["links"])],
                         key=lambda e: (e["mes"], e["dia"]), reverse=True)
        u.provas_q = [r for r in prov_rows if norm(r["nota"]) == stem_n and norm(r["heading"]) in alvos]
        u.provas_n = len({r["prova"] for r in u.provas_q if pr.valida(r)})
        a, ncad = acerto_unidade(u)
        u.aula = [x for x in aula if x["nota"] == stem_n and x["head"] in alvos]
        u.aula_ok = sum(1 for x in u.aula if x["res"] == "certa")
        if len(u.aula) >= 3:
            ap = u.aula_ok / len(u.aula)
            a = ap if a is None else (a * ncad + ap) / (ncad + 1)
        u.acerto, u.ncad = a, ncad
        fd = 1 + 1.5 * (1 - a) if a is not None else 1.25
        fe = 1 + 0.4 * min(len(u.erros), 5)
        fp = 1 + 0.2 * min(u.provas_n, 5)
        u.score = u.peso * fd * fe * fp
    return mantidos


def faixas(unidades):
    ordem = sorted(unidades, key=lambda u: -u.score)
    n = len(ordem)
    for k, u in enumerate(ordem):
        u.faixa = "alta" if k < round(n * 0.30) else ("media" if k < round(n * 0.70) else "baixa")


# --------------------------------------------------------------------------- escrita

def motivos(u):
    p = [f"bloco peso {u.bloco_peso:g}", f"foco {u.foco:g}"]
    p.append(f"acerto {u.acerto * 100:.0f}% em {u.ncad} caderno(s)" if u.acerto is not None else "sem caderno ainda")
    p.append(f"{len(u.erros)} erro(s)")
    p.append(f"{u.provas_n} prova(s) IBAM")
    if u.aula:
        p.append(f"aula {u.aula_ok}/{len(u.aula)} certas")
    return " · ".join(p)


def aula_txt(u):
    return f"{u.aula_ok}/{len(u.aula)}" if u.aula else "—"


def nome_h(u):
    return pd.limpar_titulo(u.heading[3]).strip("- ;").strip() or u.heading[3]


def bloco_topico(u):
    stem = u.nota_exibida().stem
    head_txt = u.heading[3]
    link = f"{stem}#{alvo_link(head_txt)}"
    L = [f"### {nome_h(u)}", ""]
    L.append(f"*Tópico do edital:* {u.santos or u.topico}")
    L.append("")
    L.append(f"*{motivos(u)}* · score {u.score:.0f} · [[{link}|abrir no cofre]]")
    if u.ibam:
        L += ["", f"> [!tip] Como o IBAM cobra\n> {limpa(u.ibam, 600)}"]
    extra = sorted(set((u.extras or []) + (u.incluidos or [])) - {u.santos or u.topico})
    if extra:
        L += ["", f"> Também cobre no edital: {'; '.join(extra[:8])}"]
    L += ["", f"![[{link}]]", ""]
    if u.aula:
        L.append(f"> [!abstract]- 🎓 Treino /aula neste tópico ({u.aula_ok} de {len(u.aula)} certas)")
        for x in u.aula[:12]:
            marca = "✅" if x["res"] == "certa" else ("⚠️ acertou com motivo errado" if x["res"] == "certa-motivo-errado" else "❌")
            L.append(f"> - {marca} {x['conceito']} ({x['arq']})")
        if len(u.aula) > 12:
            L.append(f"> - (+{len(u.aula) - 12} item(ns))")
        L.append("")
    if u.erros:
        L.append(f"> [!failure]- 🟥 Meus erros anteriores neste tópico ({len(u.erros)})")
        for e in u.erros[:12]:
            fonte = f" · {e['fonte']}" if e["fonte"] else ""
            marc = f" Marquei **{e['marquei']}**, gabarito **{e['gab']}**." if e["gab"] else ""
            L.append(f"> - **{e['dia']}/{e['mes']}**{fonte} — {e['tema']}.{marc} [[{e['arq']}#{e['dia']}/{e['mes']}|entrada]]")
            if e["resposta"]:
                L.append(f">   - ✅ {e['resposta']}")
        if len(u.erros) > 12:
            L.append(f"> - (+{len(u.erros) - 12} entrada(s) mais antigas)")
        L.append("")
    if u.provas_q:
        validas = [r for r in u.provas_q]
        L.append(f"> [!example]- 📚 Provas anteriores que cobraram este tópico ({u.provas_n} prova(s), {len(validas)} questão(ões))")
        for r in validas[:14]:
            resp = RESPOSTAS.get((r["prova"], r["q"]), "")
            L.append(f"> - **{r['prova']}** · Q{r['q']} · gab **{r['gab']}** — {limpa(r['regra'], 140)} [[{r['prova']}#Q{r['q']}|questão]]")
            if resp:
                L.append(f">   - ✅ {resp}")
        if len(validas) > 14:
            L.append(f"> - (+{len(validas) - 14} questão(ões))")
        L.append("")
    return L


RESPOSTAS = {}


def manual_antigo(arq):
    if not arq.exists():
        return ""
    t = arq.read_text(encoding="utf-8")
    i = t.find(MARCA_MANUAL)
    return t[i + len(MARCA_MANUAL):].lstrip("\n") if i >= 0 else ""


def escrever(arq, texto, seco):
    corpo = texto.rstrip("\n") + "\n\n" + MARCA_MANUAL + "\n\n"
    antigo = manual_antigo(arq)
    corpo += antigo if antigo.strip() else "*(escreva aqui o que quiser guardar; esta seção não é apagada ao regerar)*\n"
    if not seco:
        SAIDA.mkdir(exist_ok=True)
        arq.write_text(corpo.rstrip("\n") + "\n", encoding="utf-8")


def desempenho_diario(cadernos, materias):
    alvo = {pd.chave(m) for m in materias}
    t = a = 0
    for c in cadernos:
        if pd.chave(c.materia) in alvo and c.total is not None and c.acertos is not None:
            t += c.total
            a += c.acertos
    return (a / t, t) if t else (None, 0)


def main():
    ap = argparse.ArgumentParser(description="Gera REVISAO DE VESPERA/")
    ap.add_argument("--data")
    ap.add_argument("--seco", action="store_true")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.data) if a.data else date.today()

    dados, cadernos, todas, lacunas = montar(hoje)
    mantidos, sem_heading = consolidar(todas)
    erros = indexar_erros()
    RESPOSTAS.update(indexar_resposta_provas())
    aula_todas = indexar_aula()
    enriquecer(mantidos, erros, RESPOSTAS, aula_todas)
    unidades = [u for _b, u in mantidos]
    faixas(unidades)

    por_nota = {k: [] for k in NOTAS}
    for bloco, u in mantidos:
        por_nota[destino_nota(bloco, u)].append(u)
    sem_h = {k: [] for k in NOTAS}
    for bloco, u in sem_heading:
        sem_h[destino_nota(bloco, u)].append(u.santos or u.topico)
    falt = {k: [] for k in NOTAS}
    for bloco, f in lacunas:
        falt[destino_nota(bloco, type("X", (), {"heading": None, "nota": type("N", (), {"stem": ""})})())].append(f)

    dias_p = (DIA_PROVA - hoje).days
    resumo = []
    for k, (arq, titulo, mats) in NOTAS.items():
        us = sorted(por_nota[k], key=lambda u: -u.score)
        ac, tq = desempenho_diario(cadernos, mats)
        L = ["---", "tipo: revisao-vespera", "concurso: ISS Santos (AFTM, edital nº 74/2026, IBAM)",
             f"materia: {titulo}", f"gerado: {hoje.isoformat()}", "temporario: true", "---", "",
             f"# Revisão de véspera — {titulo}", ""]
        desemp = f"{ac * 100:.0f}% em {tq} questões" if ac is not None else "sem dado no Diario"
        L.append(f"> [!info] Como ler esta nota\n> Faltam **{dias_p} dia(s)** para a prova. Seu desempenho geral na matéria (Diario): **{desemp}**. "
                 f"Os tópicos estão ordenados por prioridade (peso do bloco × foco × seu acerto × seus erros × provas IBAM). "
                 f"Em cada tópico: o conteúdo do cofre (com lupas e quadros), seus erros anteriores e as questões das provas, em callouts recolhidos. "
                 f"Para regerar: `python3 PY/revisao-vespera.py` (o que você escreve no fim da nota é preservado).")
        L.append("")
        cont = {f: sum(1 for u in us if u.faixa == f) for f, _ in FAIXAS}
        L.append("## Visão geral")
        L.append("")
        L.append("| Faixa | Heading do cofre | Tópico do edital | Acerto | Aula | Erros | Provas IBAM |")
        L.append("| --- | --- | --- | --- | --- | --- | --- |")
        simb = {"alta": "🔴", "media": "🟡", "baixa": "⚪"}
        for u in us:
            ac_u = f"{u.acerto * 100:.0f}%" if u.acerto is not None else "—"
            L.append(f"| {simb[u.faixa]} | {nome_h(u)} | {u.santos or u.topico} | {ac_u} | {aula_txt(u)} | {len(u.erros)} | {u.provas_n} |")
        L.append("")
        for faixa, rotulo in FAIXAS:
            sel = [u for u in us if u.faixa == faixa]
            if not sel:
                continue
            L.append(f"## {rotulo} ({len(sel)})")
            L.append("")
            for u in sel:
                L += bloco_topico(u)
        if sem_h[k] or falt[k]:
            L.append("## Lacunas")
            L.append("")
            for t in sem_h[k]:
                L.append(f"- **{t}**: tópico do edital sem heading no cofre (não há o que embutir; criar/absorver se sobrar tempo).")
            for f in falt[k]:
                L.append(f"- {f}")
            L.append("")
        escrever(SAIDA / f"{arq}.md", "\n".join(L), a.seco)
        resumo.append((k, arq, titulo, us, cont, ac, tq))

    # painel
    L = ["---", "tipo: revisao-vespera", f"gerado: {hoje.isoformat()}", "temporario: true", "---", "",
         "# Revisão de véspera — ISS Santos", "",
         f"> [!warning] Temporário\n> Pasta de revisão até a prova de **18/10/2026** (faltam {dias_p} dia(s)). Gerada por `PY/revisao-vespera.py`; "
         f"fora do git. Apague a pasta depois da prova.", "",
         "## Matérias, da mais urgente para a menos", "",
         "| # | Matéria | Peso do bloco | Acerto (Diario) | Aula (certas/feitas) | 🔴 | 🟡 | ⚪ | Erros | Provas IBAM |",
         "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    ordem = sorted(resumo, key=lambda r: -sum(u.score for u in r[3] if u.faixa == "alta"))
    for n, (k, arq, titulo, us, cont, ac, tq) in enumerate(ordem, 1):
        pesos = {u.bloco_peso for u in us}
        peso = f"{max(pesos):g}" if pesos else "—"
        ac_t = f"{ac * 100:.0f}% ({tq})" if ac is not None else "—"
        feitas = sum(len(u.aula) for u in us)
        aula_t = f"{sum(u.aula_ok for u in us)}/{feitas}" if feitas else "—"
        L.append(f"| {n} | [[{arq}]] | {peso} | {ac_t} | {aula_t} | {cont['alta']} | {cont['media']} | {cont['baixa']} | "
                 f"{sum(len(u.erros) for u in us)} | {sum(u.provas_n for u in us)} |")
    if aula_todas:
        por_dia = {}
        for x in aula_todas:
            ok, tot = por_dia.get(x["arq"], (0, 0))
            por_dia[x["arq"]] = (ok + (x["res"] == "certa"), tot + 1)
        L += ["", "## Treino /aula (todas as matérias)", "", "| Dia | Certas / feitas |", "| --- | --- |"]
        for dia, (ok, tot) in sorted(por_dia.items(), reverse=True):
            L.append(f"| [[{dia}]] | {ok}/{tot} |")
        L.append("")
        L.append("> Itens que acertou com motivo errado contam como não certos. Os errados também entram no caderno de erros e aparecem em \"Meus erros anteriores\" de cada tópico.")
    L += ["", "## Sequência sugerida", "",
          "Divide as matérias pelos dias em que ainda dá tempo, equilibrando a carga (🔴 pesa 1, 🟡 pesa 0,5, ⚪ pesa 0,2). "
          "O último dia antes da prova fica livre para reler só os 🔴 e os seus erros.", ""]
    dias = []
    d = hoje
    while d < DIA_PROVA:
        dias.append(d)
        d = date.fromordinal(d.toordinal() + 1)
    uteis = dias[:-1] if len(dias) > 1 else dias
    carga = {x: 0.0 for x in uteis}
    plano = {x: [] for x in uteis}
    for k, arq, titulo, us, cont, ac, tq in ordem:
        peso_k = sum(u.score * {"alta": 1.0, "media": 0.5, "baixa": 0.2}[u.faixa] for u in us) or 1.0
        alvo = min(uteis, key=lambda x: carga[x])
        carga[alvo] += peso_k
        plano[alvo].append(arq)
    L += ["| Dia | Matérias |", "| --- | --- |"]
    for x in uteis:
        L.append(f"| {x.strftime('%d/%m')} | {'; '.join(f'[[{a}]]' for a in plano[x]) or '—'} |")
    if dias:
        L.append(f"| {dias[-1].strftime('%d/%m')} (véspera) | Reler só os 🔴 de todas as notas, os erros anteriores e o seu caderno de erros recente |")
    L += ["", "> [!note] Limites\n> O acerto vem do `Diario` e do casamento dos assuntos do TEC com o heading, que é aproximado. "
          "Erro só conta se a entrada do caderno de erros tem o wikilink `[[Nota#Heading]]` (é piso, não total). "
          "Tópico sem caderno ainda recebe ×1,25 e não significa que você erra nele."]
    escrever(SAIDA / f"{ARQ_PAINEL}.md", "\n".join(L), a.seco)

    print(f"{'(seco) ' if a.seco else ''}{len(unidades)} tópico(s) em {len(NOTAS)} nota(s) + painel → {SAIDA.name}/")
    for k, arq, titulo, us, cont, ac, tq in ordem:
        print(f"  {arq:60s} 🔴{cont['alta']:2d} 🟡{cont['media']:2d} ⚪{cont['baixa']:2d}")
    if sem_heading:
        print(f"  {len(sem_heading)} tópico(s) do edital sem heading no cofre (seção Lacunas)")


if __name__ == "__main__":
    main()
