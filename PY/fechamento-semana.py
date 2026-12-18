#!/usr/bin/env python3
"""
Fechamento de domingo: congela, para a semana que começa na segunda, o que o
Ganho potencial, a Fila de reforço e o edital dizem — e grava em
Painel/Fechamento da semana.md. O PY/plano-dia.py lê essa nota.

O que o fechamento decide (a grade NÃO é reescrita — ela continua sendo o piso):
  1. Ranking de blocos por ganho potencial (pontos × quanto falta até 85%).
  2. Qual matéria entra em cada rodízio da grade na semana (a grade da RFB não tem rodízio).
     Blocos e pontos vêm do frontmatter das notas de MATERIAS/ (`bloco`, `pontos`), desde 09/12/2026.
  3. Quanto cada nota pesa na ordem dos tópicos de um slot (erro em questões +
     lacuna do edital) — nota sem caderno não some: o edital cobre.
  4. Quais blocos ganham +1 item de questões/revisão (os 3 primeiros do ranking).

    python3 PY/fechamento-semana.py              # grava a nota (rode no slot de fechamento do domingo)
    python3 PY/fechamento-semana.py --dry-run    # só imprime, não grava
    python3 PY/fechamento-semana.py --data 2026-09-20   # simula outro dia

Depois de gravar, roda PY/metas-historico.py (uma linha por semana em Painel/Histórico de metas.md).
"""
import argparse
import importlib.util
import json
import re
from datetime import date, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("plano_dia", AQUI / "plano-dia.py")
pd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pd)

SAIDA = pd.VAULT / "Painel" / "Fechamento da semana.md"

# ---------------------------------------------------------------------------
# CONFIGURAÇÃO
# ---------------------------------------------------------------------------
# Desde 09/12/2026 (foco RFB), blocos e pontos vêm do frontmatter das notas de MATERIAS/ (`bloco` e
# `pontos`, desde 18/12/2026 = questões × peso do edital da RFB de 2026; ver RFB/RFB.md).
# Mudou o peso de uma matéria? Mude o `pontos` da nota.


def _regua_das_notas():
    """(PONTOS, NOTA_BLOCO): bloco -> soma dos `pontos` das notas; nota (stem) -> bloco."""
    pontos, nota_bloco = {}, {}
    for f in sorted(pd.MATERIAS.glob("P*.md")):
        m = re.match(r"---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S)
        if not m:
            continue
        b = re.search(r"^bloco:\s*(.+)$", m.group(1), re.M)
        if not b:
            continue
        bloco = pd.nfc(b.group(1).strip().strip("\"'"))
        p = re.search(r"^pontos:\s*(\d+)", m.group(1), re.M)
        nota_bloco[pd.nfc(f.stem)] = bloco
        pontos[bloco] = pontos.get(bloco, 0) + (int(p.group(1)) if p else 0)
    return pontos, nota_bloco


PONTOS, NOTA_BLOCO = _regua_das_notas()
META = 0.85
JANELA = 30            # dias de Diario que entram na conta
K_BLOCO = 60           # "questões fantasma" na média geral: amostra pequena puxa para a média
K_NOTA = 30            # idem, da nota para o acerto do seu bloco
AMOSTRA_Q, AMOSTRA_CAD = 60, 3
TOP = 3                # blocos que ganham cota extra no plano
PESO_ERRO, PESO_EDITAL = 0.7, 0.3   # mistura da ordem entre notas: erro em questões × lacuna do edital
FOME = 0.25            # rodízio: +25% no score por semana sem aparecer (máx. 4 semanas)
HISTORICO = 8

NOME_RODIZIO = {
    "rodizio 4 (constitucional, administrativo, civil, penal)": "Rodízio 4 (S5 de quarta)",
    "cont. geral (impares)/cont. publica (pares)": "Cont. Geral/Pública (S3 de sábado)",
    "micro (impares)/macro (pares)": "Micro/Macro (S4 de sábado)",
}


# Barra de botões dos painéis (estilo em .obsidian/snippets/painel.css)
BOTOES = '<div class="botoes-painel"><a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=planodia01">📅 Plano do dia</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=s1ontem01">🧠 S1 - Revisão de ontem</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=fechasemana01">📊 Fechamento da semana</a></div>'

def proxima_segunda(hoje):
    """Domingo -> amanhã. Segunda -> hoje (esqueceu no domingo). Terça a sábado -> a próxima."""
    return hoje if hoje.weekday() == 0 else hoje + timedelta(days=7 - hoje.weekday())


def blocos_do_diario():
    """stem do caderno -> valor do campo `bloco` (o Ganho potencial agrupa por ele)."""
    out = {}
    for f in pd.DIARIO.glob("*.md"):
        m = re.match(r"---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S)
        b = re.search(r"^bloco:\s*(.+)$", m.group(1), re.M) if m else None
        if b:
            out[f.stem] = pd.nfc(b.group(1).strip().strip("\"'"))
    return out


def nome_curto(stem):
    return re.sub(r"^P\d - ", "", stem)


def calcular(hoje):
    cads = [c for c in pd.ler_cadernos()
            if c.total and c.acertos is not None and hoje - timedelta(days=JANELA) <= c.data <= hoje]
    do_bloco = blocos_do_diario()
    avisos = []

    agg = {b: [0, 0, 0] for b in PONTOS}          # bloco -> [questões, acertos, cadernos]
    alvo = {}                                     # caderno -> notas que recebem o crédito dele
    fora = {}                                     # bloco fora da régua -> cadernos ignorados
    for c in cads:
        b = do_bloco.get(c.nome)
        if b not in PONTOS:
            fora[b] = fora.get(b, 0) + 1
            continue
        agg[b][0] += c.total
        agg[b][1] += c.acertos
        agg[b][2] += 1
        stems = {s for s, _ in c.pares}
        # o caderno "Contabilidade Geral" também mapeia para a nota Avançada (plano-dia.py); aqui só
        # recebe crédito a nota do mesmo bloco do caderno. Sem nenhuma do bloco, vale o mapeamento inteiro.
        alvo[c.nome] = {s for s in stems if NOTA_BLOCO.get(s) == b} or stems
        for s in alvo[c.nome] - {s for s in stems if NOTA_BLOCO.get(s) == b}:
            avisos.append(f"{c.materia}: cadernos com bloco {b!r}, mas a nota {s!r} está fixa em "
                          f"{NOTA_BLOCO.get(s)!r} — crédito dado à nota mesmo assim (confira NOTA_BLOCO ou o `bloco` do caderno)")

    for b, n in sorted(fora.items(), key=lambda kv: str(kv[0])):
        avisos.append(f"bloco {b!r} não é de nenhuma nota de MATERIAS (régua RFB): {n} caderno(s) ignorado(s)")

    tot_q = sum(v[0] for v in agg.values())
    media = sum(v[1] for v in agg.values()) / tot_q if tot_q else 0.6

    blocos = []
    for b, (t, a, n) in agg.items():
        suav = (a + K_BLOCO * media) / (t + K_BLOCO)
        amostra = "sem dado" if t == 0 else ("baixa" if t < AMOSTRA_Q or n < AMOSTRA_CAD else "ok")
        blocos.append({"bloco": b, "pontos": PONTOS[b], "questoes": t, "cadernos": n,
                       "acerto_bruto": round(a / t, 4) if t else None, "acerto": round(suav, 4),
                       "ganho": round(PONTOS[b] * max(0.0, META - suav), 2), "amostra": amostra})
    blocos.sort(key=lambda x: -x["ganho"])
    for i, b in enumerate(blocos, 1):
        b["posicao"] = i
    por_bloco = {b["bloco"]: b for b in blocos}

    # ---- por nota: erro em questões (30d) + lacuna do edital (dom do checklist VINTEUM)
    notas = {}
    for stem, bloco in NOTA_BLOCO.items():
        t = a = 0
        for c in cads:
            if stem in alvo.get(c.nome, ()):
                t += c.total
                a += c.acertos
        suav = (a + K_NOTA * por_bloco[bloco]["acerto"]) / (t + K_NOTA)
        lac = None
        if (pd.MATERIAS / f"{stem}.md").exists():
            itens = [(d, p) for _, _, its in pd.carregar(stem).checklists for _, d, p in its]
            soma = sum(p for _, p in itens)
            lac = sum(p * (5 - d) / 5 for d, p in itens) / soma if soma else None
        notas[stem] = {"bloco": bloco, "questoes": t, "acerto": round(suav, 4),
                       "necessidade": round(max(0.0, META - suav), 4),
                       "lacuna_edital": round(lac, 4) if lac is not None else None}
    max_nec = max((n["necessidade"] for n in notas.values()), default=0) or 1
    lacs = [n["lacuna_edital"] for n in notas.values() if n["lacuna_edital"] is not None]
    max_lac = max(lacs, default=0) or 1
    lac_med = (sum(lacs) / len(lacs) / max_lac) if lacs else 0.5
    for n in notas.values():
        lac_rel = n["lacuna_edital"] / max_lac if n["lacuna_edital"] is not None else lac_med
        n["peso_ordem"] = round(PESO_ERRO * n["necessidade"] / max_nec + PESO_EDITAL * lac_rel, 4)

    reforco = sorted(
        [c for c in cads if c.acertos / c.total < pd.CORTE_ERRO and not fora_do_cofre(c.materia)],
        key=lambda c: c.acertos / c.total)
    return cads, blocos, por_bloco, notas, reforco, avisos, media


# Matérias que saíram do cofre em 18/12/2026 (tag arquivo-pre-rfb): o Diario guarda o histórico, mas não
# vira releitura nem reforço.
FORA_DO_COFRE = ("casp", "direito financeiro", "direito civil", "direito empresarial", "matematica financeira",
                 "legislacao tributaria estadual", "estatuto dos servidores do rs")


def fora_do_cofre(materia):
    return any(f in pd.sem_acento(materia or "").lower() for f in FORA_DO_COFRE)


def texto_ausencia(h, stem):
    if stem not in h:
        return "sem escolha recente"
    i = h.index(stem)
    return "escolhida na semana passada" if i == 0 else f"escolhida há {i + 1} semanas"


def rodizios_da_grade(seg):
    """Rótulos de rodízio (pd.RODIZIOS) que aparecem na grade da semana. A grade da RFB não tem nenhum;
    os do SEFAZ-RS e de Santos só valem para datas anteriores a RFB_DESDE."""
    na_grade = {pd.chave(rot) for slots in pd.ler_grade(seg).values() for _, _, rot in slots}
    return {rot: op for rot, op in pd.RODIZIOS.items() if rot in na_grade}


def escolher_rodizios(seg, notas, antigo):
    """Um rodízio por rótulo de S5. Score = ordem da nota × (1 + FOME × semanas sem aparecer)."""
    semana = (seg - pd.inicio_ciclo(seg)).days // 7 + 1
    hist_antigo = (antigo or {}).get("historico_rodizios", {})
    mesma = (antigo or {}).get("semana_inicio") == seg.isoformat()
    rodizios, historico = {}, {}
    for rot, opcoes in rodizios_da_grade(seg).items():
        if any(op[0][0] not in notas for op in opcoes):
            continue  # rodízio com nota fora de MATERIAS/ (arquivada): não escolhe
        h = list(hist_antigo.get(rot) or [])
        if mesma and h:
            h = h[1:]                       # refazendo a mesma semana: descarta a escolha anterior
        if not h:                           # sem histórico: assume que as semanas passadas seguiram o padrão
            for k in range(1, len(opcoes) + 1):
                if semana - k >= 1:
                    h.append(opcoes[(semana - k - 1) % len(opcoes)][0][0])
        melhor = None
        for op in opcoes:
            stem = op[0][0]
            ausente = min(h.index(stem), 4) if stem in h else 4
            score = notas[stem]["peso_ordem"] * (1 + FOME * ausente)
            if melhor is None or score > melhor[0]:
                melhor = (score, op, stem, ausente)
        _, op, stem, ausente = melhor
        n = notas[stem]
        rodizios[rot] = {
            "escolha": [[s, g] for s, g in op],
            "motivo": (f"{nome_curto(stem)} — acerto {n['acerto']:.0%} ({n['questoes']} questões em {JANELA}d), "
                       f"lacuna do edital {pct(n['lacuna_edital'])}, "
                       f"{texto_ausencia(h, stem)} · fechamento de domingo"),
        }
        historico[rot] = ([stem] + h)[:HISTORICO]
    return rodizios, historico


def ler_antigo():
    if not SAIDA.exists():
        return None
    m = re.search(r"```json\n(.*?)\n```", SAIDA.read_text(encoding="utf-8"), re.S)
    try:
        return json.loads(m.group(1)) if m else None
    except json.JSONDecodeError:
        return None


def pct(x):
    return "—" if x is None else f"{x * 100:.1f}%".replace(".", ",")


def selo(x):
    """% em selo colorido (.nx-selo do painel.css): vermelho < 60%, amarelo < 80%, verde."""
    if x is None:
        return "—"
    c = "ruim" if x < 0.6 else "medio" if x < 0.8 else "bom"
    return f'<span class="nx-selo {c}">{pct(x)}</span>'


def cards(itens):
    """Fileira de cards no padrão do 00 INÍCIO: [(número, rótulo), ...]."""
    return '<div class="nx-cards">' + "".join(
        f'<div class="nx-card"><div class="nx-num">{n}</div><div class="nx-rot">{r}</div></div>' for n, r in itens) + "</div>"


def num(x):
    return f"{x:.2f}".replace(".", ",")


def md(s):
    return str(s).replace("|", "/").replace("\n", " ")


def tabela_slots(seg, rodizios, por_bloco, notas):
    semana = (seg - pd.inicio_ciclo(seg)).days // 7 + 1
    grade = pd.ler_grade(seg)
    linhas = ["| Dia | S2 | S3 | S4 | S5 |", "| --- | --- | --- | --- | --- |"]
    for k, dia in enumerate(pd.DIAS[:6]):
        cel = {}
        for slot, _, rot in grade.get(dia, []):
            if pd.especial(rot):
                cel[slot] = md(rot)
                continue
            pares, _ = pd.resolver(rot, semana)
            escolha = rodizios.get(pd.chave(rot))
            if escolha:
                pares = [tuple(x) for x in escolha["escolha"]]
                rot = f"{NOME_RODIZIO.get(pd.chave(rot), rot).split(' (')[0]} → **{nome_curto(pares[0][0])}**"
            b = NOTA_BLOCO.get(pares[0][0]) if pares else None
            cel[slot] = md(rot) + (f" · #{por_bloco[b]['posicao']}" if b else "")
        linhas.append(f"| {pd.NOME_DIA[k].capitalize()} | " +
                      " | ".join(cel.get(s, "—") for s in ("S2", "S3", "S4", "S5")) + " |")
    return "\n".join(linhas)


SEMANAS_RITMO = 4      # semanas de Diario que dão o ritmo (questões por minuto de grade)
NOVOS_POR_SLOT = 2     # headings de primeiro treino por slot de 90 min (o plano reserva essa vaga em "Completar o slot")


def meta_semana(seg, rodizios, hoje):
    """Meta da semana do cofre (desde 14/11/2026, no lugar da meta do Guruja): por bloco, os minutos que a
    grade dá, as questões que cabem neles no ritmo das últimas semanas e os headings de primeiro treino."""
    semana = (seg - pd.inicio_ciclo(seg)).days // 7 + 1
    grade = pd.ler_grade(seg)
    minutos, stems_bloco = {b: 0 for b in PONTOS}, {b: set() for b in PONTOS}
    for dia in pd.DIAS:
        for slot, mins, rot in grade.get(dia, []):
            if pd.especial(rot):
                continue
            pares, _ = pd.resolver(rot, semana)
            escolha = rodizios.get(pd.chave(rot))
            if escolha:
                pares = [tuple(x) for x in escolha["escolha"]]
            bs = [NOTA_BLOCO[s] for s, _ in pares or [] if s in NOTA_BLOCO]
            for b in set(bs):  # slot de duas matérias divide o tempo entre os blocos
                minutos[b] += (mins or 0) * bs.count(b) / len(bs)
            for s, _ in pares or []:
                if s in NOTA_BLOCO:
                    stems_bloco[NOTA_BLOCO[s]].add(s)
    ini = hoje - timedelta(days=7 * SEMANAS_RITMO - 1)
    feitas = sum(c.total for c in pd.ler_cadernos() if c.total and ini <= c.data <= hoje)
    total_min = sum(minutos.values())
    ritmo = feitas / (SEMANAS_RITMO * total_min) if total_min else 0
    blocos = {}
    for b in PONTOS:
        trein = tot = 0
        for stem, bl in NOTA_BLOCO.items():
            if bl == b and pd.existe_nota(stem):
                a, n = pd.cobertura_aula(stem, hoje)
                trein, tot = trein + a, tot + n
        sem = tot - trein
        blocos[b] = {"min": round(minutos[b]), "questoes": int(round(minutos[b] * ritmo / 5.0) * 5),
                     "treinados": trein, "headings": tot,
                     "novos": min(sem, round(minutos[b] / 90 * NOVOS_POR_SLOT))}
    return {"ritmo": round(ritmo, 3), "base_questoes": feitas, "semanas": SEMANAS_RITMO,
            "total": sum(v["questoes"] for v in blocos.values()),
            "novos": sum(v["novos"] for v in blocos.values()), "blocos": blocos}


def equilibrio(blocos):
    """Alerta de equilíbrio por peso: questões por ponto da prova em JANELA dias, bloco a bloco,
    contra a média. Só avisa (o ranking continua pelo ganho potencial)."""
    tot_q = sum(b["questoes"] for b in blocos)
    tot_p = sum(b["pontos"] for b in blocos if b["pontos"])
    if not tot_q or not tot_p:
        return []
    media = tot_q / tot_p
    pouco, muito = [], []
    for b in sorted(blocos, key=lambda b: b["questoes"] / b["pontos"] if b["pontos"] else 0):
        if not b["pontos"]:
            continue
        r = b["questoes"] / b["pontos"]
        txt = f"{b['bloco']} ({r:.0f} por ponto, {b['pontos']} pontos)"
        if r < media * 0.5:
            pouco.append(txt)
        elif r > media * 2:
            muito.append(txt)
    L = []
    if pouco:
        L.append(f"- **Equilíbrio por peso ({JANELA} dias):** a média é {media:.0f} questões por ponto da prova. "
                 f"Abaixo da metade: {'; '.join(pouco)}. Ponto de prova vale igual em qualquer bloco: "
                 "puxe esses na escolha dos rodízios e do *Completar o slot*.")
    if muito:
        L.append(f"- **Acima do dobro da média:** {'; '.join(muito)}. Se o acerto já passa da meta, dá para tirar "
                 "tempo dele.")
    return L


def montar(hoje, seg):
    cads, blocos, por_bloco, notas, reforco, avisos, media = calcular(hoje)
    antigo = ler_antigo()
    rodizios, historico = escolher_rodizios(seg, notas, antigo)
    top = [b["bloco"] for b in blocos[:TOP]]
    dados = {"versao": 1, "semana_inicio": seg.isoformat(), "gerado_em": hoje.isoformat(),
             "janela_dias": JANELA, "meta": META, "top": top, "blocos": blocos, "notas": notas,
             "rodizios": rodizios, "historico_rodizios": historico}
    ms = dados["meta_semana"] = meta_semana(seg, rodizios, hoje)

    L = ["---", "tipo: fechamento", f"semana_inicio: {seg.isoformat()}", f"gerado_em: {hoje.isoformat()}", "---",
         "# Fechamento da semana", "", BOTOES, "",
         f"Semana de **{seg.strftime('%d/%m/%Y')}** · fechado em {hoje.strftime('%d/%m/%Y')} · janela de {JANELA} dias "
         f"({len(cads)} cadernos) · meta {META:.0%}.", "",
         cards([(sum(b["questoes"] for b in blocos), f"Questões em {JANELA} dias"), (len(cads), "Cadernos"),
                (selo(media), "Acerto médio"), (blocos[0]["bloco"] if blocos else "—", "Prioridade nº 1")]), "",
         "Gerado por `PY/fechamento-semana.py` — não edite à mão, "
         "[▶ rode de novo](obsidian://shell-commands/?vault=nexus&execute=fechasemana01). O [[Plano do dia]] lê o bloco "
         "`json` no fim desta nota e só o aplica nos dias da semana acima.", "",
         "A grade continua sendo o piso: o fechamento só decide o rodízio (quando a grade tem um), a ordem dos tópicos dentro do slot "
         f"e o item extra de questões/revisão dos {TOP} primeiros blocos.", "",
         "## Ganho potencial", "",
         f"`pontos × máx(0, {META:.0%} − acerto)`. O acerto é **suavizado** com {K_BLOCO} questões fantasma na média "
         f"geral ({pct(media)}): bloco com poucas questões não sobe nem some por acaso, e bloco sem caderno usa a média.", "",
         "| # | Bloco | Pontos | Questões | Cadernos | Acerto (bruto) | Acerto (usado) | Ganho | Amostra |",
         "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for b in blocos:
        L.append(f"| {b['posicao']} | {b['bloco']} | {b['pontos']} | {b['questoes']} | {b['cadernos']} | "
                 f"{selo(b['acerto_bruto'])} | {pct(b['acerto'])} | {num(b['ganho'])} | {b['amostra']} |")
    L += ["", "## Meta da semana", "",
          f"A meta do cofre para a semana de {seg.strftime('%d/%m')} (substitui a meta do Guruja desde 14/11/2026): "
          f"**{ms['total']} questões** e **{ms['novos']} headings de primeiro treino**. Questões = minutos que a "
          f"grade dá ao bloco × o seu ritmo das últimas {ms['semanas']} semanas ({ms['base_questoes']} questões, "
          f"{num(ms['ritmo'])} por minuto de slot); contam cadernos do TEC e itens da /aula. Headings novos = "
          f"{NOVOS_POR_SLOT} por slot de 90 min, tirados dos que têm texto e nunca foram treinados (o [[Plano do dia]] "
          "os traz em *Completar o slot*). O feito × meta aparece ao vivo no [[00 INÍCIO]]; a série semana a semana "
          "fica no [[Histórico de metas]].", "",
          "| Bloco | Minutos na grade | Meta de questões | Headings novos | Cobertura da /aula (treinados de com texto) |",
          "| --- | --- | --- | --- | --- |"]
    for b in blocos:
        m = ms["blocos"][b["bloco"]]
        cob = f"{m['treinados']} de {m['headings']}" + (f" ({m['treinados'] / m['headings']:.0%})" if m["headings"] else "")
        L.append(f"| {b['bloco']} | {m['min'] or 'sem slot'} | {m['questoes'] or '—'} | {m['novos'] or '—'} | {cob} |")
    try:  # sugestão de carga e de matérias (PY/metas-historico.py); se falhar, o fechamento segue sem ela
        _sm = importlib.util.spec_from_file_location("metas_historico", AQUI / "metas-historico.py")
        _mh = importlib.util.module_from_spec(_sm)
        _sm.loader.exec_module(_mh)
        sug = _mh.sugestao(hoje, ms["total"])
    except Exception as e:  # noqa: BLE001
        sug = [f"- (sugestão indisponível: {e})"]
    L += ["", "### Sugestão para a semana", "",
          "Lida do [[Histórico de metas]] e do banco de erros (`Erradas/Banco/`).", ""] + equilibrio(blocos) + sug
    L += ["", f"**Prioridade da semana:** {', '.join(f'{i}. {b}' for i, b in enumerate(top, 1))}.", "",
          "## Slots da semana", "",
          "`#` é a posição do bloco no ranking. Rodízios, quando a grade tem, mostram a matéria escolhida.", "",
          tabela_slots(seg, rodizios, por_bloco, notas), "", "### Rodízios", ""]
    for rot, r in rodizios.items():
        L.append(f"- **{NOME_RODIZIO.get(rot, rot)}**: {r['motivo']}")
    if not rodizios:
        L.append("A grade desta semana não tem rodízio: cada slot já tem matéria fixa (grade da RFB).")
    L += ["", "## Fila de reforço", "",
          f"Cadernos dos últimos {JANELA} dias abaixo de {pd.CORTE_ERRO:.0%}: abaixo de {pd.CORTE_RELEITURA:.0%} volta para "
          "releitura; entre os dois, nova bateria em 7 dias. O plano do dia já puxa isso **por tópico**, ao vivo "
          "(seção *Revisar*, mesmo corte) — esta tabela é o mapa da semana.", ""]
    if reforco:
        L += ["| Data | Matéria | Assuntos | % | Ação |", "| --- | --- | --- | --- | --- |"]
        for c in reforco:
            assuntos = [t for t, e, _ in c.itens if e is not False] or [t for t, _, _ in c.itens]
            p = c.acertos / c.total
            resumo = "; ".join(assuntos[:3])
            resumo = resumo if len(resumo) <= 140 else resumo[:137] + "…"
            L.append(f"| {pd.data_txt(c.data)} | {md(c.materia)} | {md(resumo)} | {selo(p)} | "
                     f"{'Releitura' if p < pd.CORTE_RELEITURA else 'Refazer em 7d'} |")
    else:
        L.append("Nenhum caderno abaixo de 70% na janela.")
    L += ["", "## Ordem das notas dentro do slot", "",
          f"`peso_ordem = {PESO_ERRO:g} × necessidade (erro em questões, suavizado) + {PESO_EDITAL:g} × lacuna do edital` "
          "(ambos relativos ao maior). Vale só quando o slot tem mais de uma nota; multiplica o score dos tópicos por "
          f"1 + 0,5 × peso_ordem. Lacuna do edital = média de (5 − dom)/5 ponderada pelo peso VINTEUM do checklist.", "",
          "| Nota | Bloco | Questões (30d) | Acerto usado | Lacuna do edital | peso_ordem |",
          "| --- | --- | --- | --- | --- | --- |"]
    for stem, n in sorted(notas.items(), key=lambda kv: -kv[1]["peso_ordem"]):
        L.append(f"| {nome_curto(stem)} | {n['bloco']} | {n['questoes']} | {selo(n['acerto'])} | "
                 f"{pct(n['lacuna_edital'])} | {num(n['peso_ordem'])} |")
    if avisos:
        L += ["", "## Avisos", ""] + [f"- {a}" for a in sorted(set(avisos))]
    L += ["", "## Dados (lidos pelo plano-dia.py)", "", "```json",
          json.dumps(dados, ensure_ascii=False, indent=1), "```", ""]
    return "\n".join(L), blocos, top, rodizios, avisos


def main():
    ap = argparse.ArgumentParser(description="Fechamento de domingo: ganho potencial + fila de reforço + edital.")
    ap.add_argument("--data", help="AAAA-MM-DD (padrão: hoje)")
    ap.add_argument("--dry-run", action="store_true", help="imprime a nota sem gravar")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.data) if a.data else date.today()
    seg = proxima_segunda(hoje)
    texto, blocos, top, rodizios, avisos = montar(hoje, seg)
    if hoje.weekday() != 6:
        print(f"⚠ hoje é {pd.NOME_DIA[hoje.weekday()]}, não domingo — o fechamento vale para a semana de {seg:%d/%m}. "
              "Simulado e correção de domingo só entram se rodar depois deles.")
    if a.dry_run:
        print(texto)
        return
    SAIDA.write_text(texto, encoding="utf-8")
    print(f"Gravado: {SAIDA.relative_to(pd.VAULT)} · semana de {seg:%d/%m/%Y}")
    # Histórico de metas (Painel/Histórico de metas.md): guarda a meta desta semana e fecha a anterior.
    import subprocess, sys
    r = subprocess.run([sys.executable, str(AQUI / "metas-historico.py"), "--hoje", hoje.isoformat()],
                       capture_output=True, text=True)
    print((r.stdout + r.stderr).strip() or "Histórico de metas: sem saída", "" if r.returncode == 0 else "· ATENÇÃO: falhou")
    print("Prioridade:", "; ".join(f"{i}. {b}" for i, b in enumerate(top, 1)))
    for rot, r in rodizios.items():
        print(f"{NOME_RODIZIO.get(rot, rot)}: {r['motivo']}")
    for av in sorted(set(avisos)):
        print("⚠", av)


if __name__ == "__main__":
    main()
