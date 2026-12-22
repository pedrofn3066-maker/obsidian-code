#!/usr/bin/env python3
"""
aula-fila.py — o que o Pedro deve revisar hoje, a partir do log da /aula e dos cadernos de erros.

    python3 PY/aula-fila.py                              # fila de todas as matérias
    python3 PY/aula-fila.py "P2 - Direito Tributário"    # só uma nota
    python3 PY/aula-fila.py "P2 - Direito Tributário" "Lançamento"   # só headings que contêm o termo
    python3 PY/aula-fila.py --vespera [--n 12]           # baralho misto dos 🔴 (skill /vespera), só do log da /aula e dos cadernos
    python3 PY/aula-fila.py --calibracao                 # certeza (!) e chute (?) × resultado; lista as ilusões de saber
    python3 PY/aula-fila.py --concurso todos             # inclui as notas de LTM ISS SANTOS (padrão até 18/10)
    python3 PY/aula-fila.py --prova 2027-03-14           # data de prova conhecida (limita os intervalos)
    python3 PY/aula-fila.py --hoje 2026-10-14 --aula-dir <pasta>     # teste com outra data/pasta

Lê Questoes/Aula/*.md (uma linha por item treinado) e os cadernos Erradas/ERRO *.md. Só lê, não escreve.

Conceito = a linha "Conceito" do log, agrupada por heading (textos parecidos contam como o mesmo conceito).
  - Intervalos: vêm da escada única de PY/espacamento.py (a mesma do plano do dia e da Agenda de releitura).
  - Volta: o último resultado foi errado → volta 1 dia depois; 1 certa depois do erro → volta em 2 dias
    (4 dias se a certa veio com `!`). Certa com `?` é acerto frágil: não conta para a sequência.
  - A sequência conta DIAS, não linhas (desde 27/11/2026): um dia só vale como acerto se todas as respostas
    dele ao conceito contam. Errar e acertar no mesmo dia (o acerto-eco logo depois da correção) deixa o dia
    como erro: o conceito volta amanhã. Duas certas no mesmo dia valem um dia só.
    O intervalo é limitado a um terço dos dias que faltam para a prova.
  - Só acertos: conceito que nunca foi errado e tem 1 certa não entra em "Voltam hoje"; vai para "Só acertos"
    (só a contagem, ou a lista com --tudo) e a revisão dele é confirmar com outro ângulo.
  - Dominado: os 2 últimos dias com o conceito foram de acerto, com ângulos diferentes entre eles
    (ângulo em branco não impede). Dominado não some: volta em 7 dias, depois em 15, 30 e a cada 60
    (cada rodada conta uma data diferente com acerto; um erro zera e o conceito volta ao ciclo de 1 dia).
    Enquanto não vence, fica em "Dominados"; no modo véspera aparece como "manutenção".
  - Concurso: a partir de 19/10/2026 (RS_DESDE de PY/plano-dia.py) a fila oculta as notas de LTM ISS SANTOS
    (conceitos e reincidentes do caderno); --concurso todos traz tudo. Antes disso, tudo aparece.
  - Prova: só limita os intervalos (um terço dos dias que faltam) quando há data. Até 18/10 vale a do ISS
    Santos; depois, sem data (edital do RS pendente), os intervalos não têm teto, a não ser com --prova.
  - Ângulo sugerido: o primeiro de definição · caso prático · exceção · comparação · sequência que ainda não saiu
    para aquele conceito (e que não foi o último).
  - Reincidente do caderno: heading com 2+ erros no caderno (últimos 60 dias) e nenhuma linha no log da aula.
"""
import argparse
import importlib.util
import re
import sys
from datetime import date, timedelta
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import espacamento as esp  # noqa: E402  (escada única de intervalos)

RAIZ = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("rv", RAIZ / "PY" / "revisao-vespera.py")
rv = importlib.util.module_from_spec(_spec)
sys.modules["rv"] = rv
_spec.loader.exec_module(rv)
norm = rv.norm

ANGULOS = ["definição", "caso prático", "exceção", "comparação", "sequência"]
SIM_MIN = 0.72
DIAS_ERRO = 60
MAX_CONCEITOS_CARTA = 4             # conceitos mostrados por carta do baralho de véspera

# Mesma data de virada que PY/plano-dia.py (fonte única); o recuo é só para o script não quebrar sem ele.
try:
    _spec_pd = importlib.util.spec_from_file_location("pd_rs", RAIZ / "PY" / "plano-dia.py")
    _pd = importlib.util.module_from_spec(_spec_pd)
    _spec_pd.loader.exec_module(_pd)
    RS_DESDE = _pd.RS_DESDE
    RFB_DESDE, PROVA_RFB = _pd.RFB_DESDE, _pd.PROVA_RFB
except Exception:
    RS_DESDE = date(2026, 10, 19)
    RFB_DESDE, PROVA_RFB = date(2026, 12, 5), date(2027, 3, 21)

# Data da prova que limita os intervalos (main() pode trocar). Desde 18/12/2026 vale a da RFB (21/03/2027),
# também para quem importa este módulo (revisao-fila, plano-dia, bloco-banco).
PROVA = PROVA_RFB if RFB_DESDE <= date.today() <= PROVA_RFB else None
# LTM ISS SANTOS/ saiu do cofre em 18/10/2026 (fica no git, tag arquivo-iss-santos); o log da /aula e os
# cadernos ainda citam estas notas, então a lista é fixa em vez de lida da pasta.
NOTAS_SANTOS = {norm(n) for n in (
    "P2 - Legislação Tributária Municipal de Santos",
    "Direito Constitucional de Santos",
    "ERRO DIREITO CONSTITUCIONAL DE SANTOS",
    "ERRO LEGISLAÇÃO MUNICIPAL DE SANTOS",
    "Checklist Santos por bloco",
    "MOC - AFTM Santos",
    "LTM ISS SANTOS",
)}
# Desde 18/12/2026 também saem da fila os conceitos de notas que não estão mais em MATERIAS/ (CASP, Direito
# Financeiro, Civil, Empresarial, Matemática Financeira e a LTE do RS, tag arquivo-pre-rfb): o log fica como histórico.
NOTAS_ATIVAS = {norm(f.stem) for f in (RAIZ / "MATERIAS").glob("*.md")}


def oculta(nota):
    return nota in NOTAS_SANTOS or (bool(NOTAS_ATIVAS) and nota not in NOTAS_ATIVAS)


# --------------------------------------------------------------------------- dados

def data_do_arquivo(stem, hoje):
    try:
        return date.fromisoformat(stem[:10])
    except ValueError:
        return hoje


def semelhantes(a, b, sm=None):
    """`sm`, se vier, é um SequenceMatcher com b já posto (set_seq2): poupa refazer o índice de b."""
    if a == b or a in b or b in a:
        return True
    # Teto barato antes do ratio(): se nem o teto chega a SIM_MIN, o ratio() também não chega.
    la, lb = len(a), len(b)
    if not la or not lb or 2.0 * min(la, lb) / (la + lb) < SIM_MIN:
        return False
    if sm is None:
        sm = SequenceMatcher(None, a, b)
    else:
        sm.set_seq1(a)
    return sm.quick_ratio() >= SIM_MIN and sm.ratio() >= SIM_MIN


def agrupar(linhas):
    """Junta as linhas do log em conceitos: mesmo heading e texto parecido. Ordem cronológica.
    Compara só com os conceitos do mesmo (nota, heading), na mesma ordem de antes. Texto repetido no
    mesmo heading cai no mesmo conceito da vez anterior (os conceitos de um grupo só crescem no fim
    e o texto deles não muda, então o resultado é o mesmo da comparação completa)."""
    conceitos = []
    por_head = {}
    memo = {}
    for r in linhas:
        tn = norm(r["conceito"])
        chave = (r["nota"], r["head"])
        c = memo.get((chave, tn))
        if c is not None:
            c["hist"].append(r)
            continue
        grupo = por_head.setdefault(chave, [])
        sm = SequenceMatcher(None)
        sm.set_seq2(tn)
        for c in grupo:
            if semelhantes(c["tn"], tn, sm):
                c["hist"].append(r)
                memo[(chave, tn)] = c
                break
        else:
            c = {"nota": r["nota"], "head": r["head"], "nota_txt": r["nota_txt"],
                 "head_txt": r["head_txt"], "texto": r["conceito"], "tn": tn, "hist": [r]}
            conceitos.append(c)
            grupo.append(c)
            memo[(chave, tn)] = c
    return conceitos


def dias_ate_prova(hoje):
    """Dias até a prova, ou None quando não há data (edital do RS ainda não saiu)."""
    return None if PROVA is None else (PROVA - hoje).days


def limitar(dias, hoje):
    """Com prova marcada, nenhum intervalo passa de um terço dos dias que faltam."""
    return esp.limitar(dias, dias_ate_prova(hoje))


def par_confirma(a, b):
    """Duas respostas certas valem como confirmação se vieram de lotes diferentes e de ângulos diferentes
    (ângulo em branco não impede)."""
    lotes_dif = (a["arq"], a["lote"]) != (b["arq"], b["lote"])
    ang_dif = not (a["angulo"] and b["angulo"] and norm(a["angulo"]) == norm(b["angulo"]))
    return lotes_dif and ang_dif


def dias_do_hist(h, hoje):
    """Junta o histórico de um conceito por dia. Um dia é de acerto ("ok") só se todas as respostas dele
    contam (esp.conta): errar e acertar no mesmo dia (acerto-eco logo depois da correção) é dia de erro."""
    dias = []
    for r in h:
        d = data_do_arquivo(r["arq"], hoje)
        if dias and dias[-1]["dia"] == d:
            dias[-1]["rows"].append(r)
        else:
            dias.append({"dia": d, "rows": [r]})
    for x in dias:
        x["ok"] = all(esp.conta(r) for r in x["rows"])
    return dias


def dias_confirmam(a, b):
    """Dois dias de acerto confirmam o conceito se alguma resposta de um e alguma do outro vieram de ângulos
    diferentes (ângulo em branco não impede)."""
    return any(par_confirma(x, y) for x in a["rows"] for y in b["rows"])


def avaliar(c, hoje):
    """Preenche estado, venc (data), streak (em dias), angulo_sug, dominado."""
    h = c["hist"]
    dias = dias_do_hist(h, hoje)
    streak = 0
    for x in reversed(dias):
        if not x["ok"]:   # dia com errada, certa-motivo-errado ou certa no chute (`?`) interrompe
            break
        streak += 1
    ult = h[-1]
    dia_ult = dias[-1]["dia"]
    dominado = streak >= 2 and dias_confirmam(dias[-1], dias[-2])
    rodada = 0
    if dominado:
        # rodada = quantos dias de acerto vieram depois do dia em que o conceito virou dominado
        corrida = dias[-streak:]
        i0 = next(k for k in range(1, len(corrida)) if dias_confirmam(corrida[k], corrida[k - 1]))
        rodada = len(corrida) - i0 - 1
    nivel = esp.nivel_conceito(streak, ult.get("conf"), rodada if dominado else None)
    intervalo = limitar(esp.dias(nivel), hoje)
    c["rodada"] = rodada
    c["streak"] = streak
    c["errou_antes"] = any(r["res"] != "certa" for r in h)
    c["dominado"] = dominado
    c["venc"] = dia_ult + timedelta(days=intervalo)
    usados = [norm(r["angulo"]) for r in h if r["angulo"]]
    livres = [x for x in ANGULOS if norm(x) not in usados]
    ultimo = usados[-1] if usados else ""
    c["angulo_sug"] = (livres[0] if livres else next((x for x in ANGULOS if norm(x) != ultimo), ANGULOS[0]))
    c["usados"] = [x for x in ANGULOS if norm(x) in usados]
    return c


def historico(c):
    marca = {"certa": "✅", "errada": "❌", "certa-motivo-errado": "⚠️"}
    partes = []
    for r in c["hist"][-6:]:
        d = r["arq"][5:10].replace("-", "/")
        d = "/".join(reversed(d.split("/"))) if re.match(r"\d\d/\d\d$", d) else d
        extra = ", ".join(x for x in (r["estilo"], r["angulo"]) if x)
        ilusao = " 🎯certeza" if r.get("conf") == "!" and r["res"] != "certa" else ""
        partes.append(f"{marca.get(r['res'], '?')} {d}" + (f" ({extra})" if extra else "") + ilusao)
    return " → ".join(partes)


def calibracao(args, hoje):
    """Confiança declarada (! certeza, ? chute) × resultado, por conceito-item do log (coluna Conf)."""
    linhas = [r for r in rv.indexar_aula() if r.get("conf") in ("!", "?", "")]
    if args.concurso == "rs":
        linhas = [r for r in linhas if not oculta(r["nota"])]
    com = [r for r in linhas if r.get("conf")]
    print(f"CALIBRAÇÃO — {hoje.strftime('%d/%m/%Y')} · {len(com)} de {len(linhas)} item(ns) com marca de confiança")
    if not com:
        print("  (ainda sem marcas: responda os lotes com ! para certeza e ? para chute, ex.: 1 B!, 2 D?, 3 A)")
        return
    for sim, nome in (("!", "certeza"), ("", "sem marca"), ("?", "chute")):
        g = [r for r in linhas if r.get("conf", "") == sim]
        if g:
            ok = sum(r["res"] == "certa" for r in g)
            print(f"  {nome:<10} {ok}/{len(g)} certas ({ok * 100 // len(g)}%)")
    ilusoes = [r for r in com if r["conf"] == "!" and r["res"] != "certa"]
    frageis = [r for r in com if r["conf"] == "?" and r["res"] == "certa"]
    print(f"\n== Certeza errada = ilusão de saber ({len(ilusoes)}) — estes voltam primeiro ==")
    for r in ilusoes[-15:]:
        print(f"- {r['arq']} · [[{r['nota_txt']}#{r['head_txt']}]] — {r['conceito']}")
    print(f"\n== Chute certo = acerto frágil ({len(frageis)}) — confirmar com outro ângulo ==")
    for r in frageis[-15:]:
        print(f"- {r['arq']} · [[{r['nota_txt']}#{r['head_txt']}]] — {r['conceito']}")


def erros_do_caderno(hoje, dias=DIAS_ERRO):
    """{(nota_n, head_n): {'txt': (nota, head), 'erros': [erro...]}} só dos últimos `dias`."""
    por = {}
    for e in rv.indexar_erros():
        mes, dia = int(e["mes"]), int(e["dia"])
        ano = 2027 if mes <= 6 else 2026
        try:
            d = date(ano, mes, dia)
        except ValueError:
            continue
        if (hoje - d).days > dias or d > hoje:
            continue
        e["data"] = d
        for chave in e["links"]:
            g = por.setdefault(chave, {"txt": e["links_txt"].get(chave, chave), "erros": []})
            g["erros"].append(e)
    return por


def prova_txt(hoje):
    faltam = dias_ate_prova(hoje)
    return "sem data de prova (edital pendente)" if faltam is None else f"prova em {faltam} dia(s)"


def passa(nota_n, head_n, filtro_nota, filtro_head):
    if filtro_nota and filtro_nota not in nota_n and nota_n not in filtro_nota:
        return False
    if filtro_head and filtro_head not in head_n:
        return False
    return True


# --------------------------------------------------------------------------- saídas

def linha_conceito(c, hoje, extra=""):
    L = [f"- [[{c['nota_txt']}#{c['head_txt']}]] — {c['texto']}",
         f"    histórico: {historico(c)}"]
    if c["streak"] == 0:
        L.append(f"    por quê: errou na última vez; volta desde {c['venc'].strftime('%d/%m')}")
    else:
        L.append(f"    por quê: {c['streak']} certa(s) seguida(s), falta confirmar com outro lote e outro ângulo")
    L.append(f"    ângulo sugerido: {c['angulo_sug']}" + (f" · já usados: {', '.join(c['usados'])}" if c["usados"] else "")
             + extra)
    return L


def fila(args, hoje):
    linhas = rv.indexar_aula()
    ocultos = 0
    if args.concurso == "rs":
        total = len(linhas)
        linhas = [r for r in linhas if not oculta(r["nota"])]
        ocultos = total - len(linhas)
    conceitos = [avaliar(c, hoje) for c in agrupar(linhas)]
    fn, fh = norm(args.nota or ""), norm(args.heading or "")
    sel = [c for c in conceitos if passa(c["nota"], c["head"], fn, fh)]
    venc = [c for c in sel if not c["dominado"] and c["venc"] <= hoje]
    dom_vencem = sorted([c for c in sel if c["dominado"] and c["venc"] <= hoje], key=lambda c: (c["rodada"], c["venc"]))
    voltam = sorted([c for c in venc if c["errou_antes"]], key=lambda c: (c["streak"], c["venc"]))
    so_acertos = [c for c in venc if not c["errou_antes"]]
    depois = sorted([c for c in sel if not c["dominado"] and c["venc"] > hoje], key=lambda c: c["venc"])
    dom = sorted([c for c in sel if c["dominado"] and c["venc"] > hoje], key=lambda c: c["venc"])

    com_aula = {(c["nota"], c["head"]) for c in conceitos}
    reinc = []
    for chave, g in erros_do_caderno(hoje).items():
        if args.concurso == "rs" and oculta(chave[0]):
            continue
        if len(g["erros"]) >= 2 and chave not in com_aula and passa(chave[0], chave[1], fn, fh):
            reinc.append((len(g["erros"]), max(e["data"] for e in g["erros"]), g))
    reinc.sort(key=lambda x: (-x[0], -x[1].toordinal()))

    print(f"FILA /aula — {hoje.strftime('%d/%m/%Y')} · {prova_txt(hoje)} · "
          f"{len(conceitos)} conceito(s) no log, {len(linhas)} item(ns)"
          + (f" · {ocultos} item(ns) de notas fora da RFB ocultos (--concurso todos mostra)" if ocultos else ""))
    print(f"\n== Voltam hoje ({len(voltam)}) — conceitos que você já errou ==")
    for c in voltam[:args.max_fila]:
        print("\n".join(linha_conceito(c, hoje)))
    if len(voltam) > args.max_fila:
        print(f"  (+{len(voltam) - args.max_fila} conceito(s); use --max-fila N para ver mais)")
    print(f"\n== Só acertos até agora ({len(so_acertos)}) — confirmar com outro ângulo ==")
    if args.tudo:
        for c in so_acertos:
            print(f"- [[{c['nota_txt']}#{c['head_txt']}]] — {c['texto']} ({historico(c)})")
    # sem nota no filtro, as listas longas levam teto: a /aula usa 3 conceitos e lia mais de 100 KB
    teto = None if (args.nota or args.tudo) else args.max_outros

    def sobra(lista):
        if teto is not None and len(lista) > teto:
            print(f"  (+{len(lista) - teto}; passe a nota, --tudo ou --max-outros N para ver mais)")

    print(f"\n== Dominados que vencem hoje ({len(dom_vencem)}) — revisão espaçada de 7/15/30/60 dias ==")
    for c in dom_vencem[:teto]:
        print(f"- [[{c['nota_txt']}#{c['head_txt']}]] — {c['texto']} (rodada {c['rodada'] + 1}, "
              f"vence desde {c['venc'].strftime('%d/%m')}; {historico(c)})")
    sobra(dom_vencem)
    print(f"\n== Reincidentes do caderno, ainda sem treino na /aula ({len(reinc)}) ==")
    for n, ult, g in reinc[:args.max_reinc]:
        nota, head = g["txt"]
        print(f"- [[{nota}#{head}]] — {n} erros, o último em {ult.strftime('%d/%m')}")
        for e in sorted(g["erros"], key=lambda e: e["data"], reverse=True)[:3]:
            marc = f" (marquei {e['marquei']}, gab {e['gab']})" if e["gab"] else ""
            print(f"    {e['data'].strftime('%d/%m')} · {e['tema']}{marc}")
    if len(reinc) > args.max_reinc:
        print(f"  (+{len(reinc) - args.max_reinc} heading(s))")
    print(f"\n== Em andamento, voltam depois ({len(depois)}) ==")
    for c in depois[:teto]:
        print(f"- {c['venc'].strftime('%d/%m')} · [[{c['nota_txt']}#{c['head_txt']}]] — {c['texto']} ({historico(c)})")
    sobra(depois)
    print(f"\n== Dominados ({len(dom)}) — voltam na data indicada ==")
    for c in dom[:teto]:
        print(f"- {c['venc'].strftime('%d/%m')} · [[{c['nota_txt']}#{c['head_txt']}]] — {c['texto']}")
    sobra(dom)


def vespera(args, hoje):
    """Baralho misto do modo véspera, montado só com o log da /aula e os cadernos de erros (RS, sem o
    checklist nem as provas de Santos, que saíram do cofre em 18/10/2026). Uma carta por heading,
    em rodízio entre notas, as 🔴 primeiro. Conceito nunca visto na /aula não vira carta a frio."""
    linhas = rv.indexar_aula()
    if args.concurso == "rs":
        linhas = [r for r in linhas if not oculta(r["nota"])]
    conceitos = [avaliar(c, hoje) for c in agrupar(linhas)]
    fn = norm(args.nota or "")
    erros = {k: g for k, g in erros_do_caderno(hoje).items()
             if not (args.concurso == "rs" and oculta(k[0]))}

    por_head = {}
    for c in conceitos:
        por_head.setdefault((c["nota"], c["head"]), []).append(c)
    for k in erros:
        if len(erros[k]["erros"]) >= 2:
            por_head.setdefault(k, [])

    cartas = []
    for chave, cs in por_head.items():
        if not passa(chave[0], chave[1], fn, ""):
            continue
        g = erros.get(chave)
        n_err = len(g["erros"]) if g else 0
        volta = [c for c in cs if not c["dominado"] and c["errou_antes"] and c["venc"] <= hoje]
        ilusao = [c for c in cs if any(r.get("conf") == "!" and r["res"] != "certa" for r in c["hist"])]
        confirmar = [c for c in cs if not c["dominado"] and not c["errou_antes"] and c["venc"] <= hoje]
        manut = [c for c in cs if c["dominado"]]
        reincidente = n_err >= 2
        if not (volta or ilusao or confirmar or manut or reincidente):
            continue
        score = 4 * len(volta) + 5 * len(ilusao) + 1.5 * min(n_err, 5) + len(confirmar) + 0.3 * len(manut)
        faixa = "alta" if (volta or ilusao or reincidente) else ("media" if confirmar else "baixa")
        nota_txt, head_txt = (cs[0]["nota_txt"], cs[0]["head_txt"]) if cs else g["txt"]
        cartas.append({"chave": chave, "nota_txt": nota_txt, "head_txt": head_txt, "cs": cs, "g": g,
                       "n_err": n_err, "score": score, "faixa": faixa})

    por_nota = {}
    for ca in cartas:
        por_nota.setdefault(ca["chave"][0], []).append(ca)
    ordem_faixa = {"alta": 0, "media": 1, "baixa": 2}
    for k in por_nota:
        por_nota[k].sort(key=lambda ca: (ordem_faixa[ca["faixa"]], -ca["score"]))
    ordem_notas = sorted(por_nota, key=lambda k: (ordem_faixa[por_nota[k][0]["faixa"]], -por_nota[k][0]["score"]))
    baralho, i = [], 0
    while len(baralho) < args.n and any(por_nota.values()):
        k = ordem_notas[i % len(ordem_notas)]
        i += 1
        if por_nota[k]:
            baralho.append(por_nota[k].pop(0))

    simb = {"alta": "🔴", "media": "🟡", "baixa": "⚪"}
    print(f"BARALHO DE VÉSPERA — {hoje.strftime('%d/%m/%Y')} · {prova_txt(hoje)} · {len(baralho)} carta(s) "
          f"de {len(cartas)} possível(is)")
    print("(uma carta por heading, em rodízio entre notas; 🔴 primeiro; só o que já passou pela /aula ou pelo caderno)\n")
    for n, ca in enumerate(baralho, 1):
        cs = ca["cs"]
        feitas = sum(len(c["hist"]) for c in cs)
        certas = sum(r["res"] == "certa" for c in cs for r in c["hist"])
        print(f"#{n} {simb[ca['faixa']]} {ca['nota_txt']} — [[{ca['nota_txt']}#{ca['head_txt']}]] (score {ca['score']:.0f})")
        print(f"    aula {certas}/{feitas} · {ca['n_err']} erro(s) no caderno (60 dias)")
        if not cs:
            print("    conceitos: nenhum registrado na /aula — use os erros abaixo, ou cubra antes com a /aula; não cobrar a frio")
        def urgencia(c):
            ilus = any(r.get("conf") == "!" and r["res"] != "certa" for r in c["hist"])
            return (not ilus, c["dominado"], not (c["errou_antes"] and c["venc"] <= hoje), c["venc"])
        ordenados = sorted(cs, key=urgencia)
        for c in ordenados[:MAX_CONCEITOS_CARTA]:
            if c["dominado"]:
                tag = "manutenção (dominado)"
            elif c["venc"] <= hoje:
                tag = "volta hoje" if c["errou_antes"] else "só acertos, confirmar"
            else:
                tag = f"volta {c['venc'].strftime('%d/%m')}"
            print(f"    conceito [{tag}]: {c['texto']} — {historico(c)} · ângulo: {c['angulo_sug']}")
        if len(ordenados) > MAX_CONCEITOS_CARTA:
            print(f"    (+{len(ordenados) - MAX_CONCEITOS_CARTA} conceito(s) neste heading)")
        if ca["g"]:
            for e in sorted(ca["g"]["erros"], key=lambda e: e["data"], reverse=True)[:3]:
                marc = f" (marquei {e['marquei']}, gab {e['gab']})" if e["gab"] else ""
                print(f"    erro {e['data'].strftime('%d/%m')}: {e['tema']}{marc}")


def main():
    ap = argparse.ArgumentParser(description="Fila de revisão da /aula e baralho do modo véspera")
    ap.add_argument("nota", nargs="?", help="nota (ou parte do nome) para filtrar")
    ap.add_argument("heading", nargs="?", help="termo do heading para filtrar")
    ap.add_argument("--vespera", action="store_true", help="baralho misto dos 🔴 para a skill /vespera")
    ap.add_argument("--n", type=int, default=12, help="cartas do baralho (padrão 12)")
    ap.add_argument("--max-reinc", type=int, default=8, help="quantos reincidentes do caderno listar (padrão 8)")
    ap.add_argument("--max-outros", type=int, default=10, help="sem nota no filtro: teto de dominados e em andamento (padrão 10)")
    ap.add_argument("--max-fila", type=int, default=25, help="quantos conceitos de 'voltam hoje' listar (padrão 25)")
    ap.add_argument("--tudo", action="store_true", help="lista também os conceitos só com acertos")
    ap.add_argument("--calibracao", action="store_true",
                    help="confiança declarada (! certeza, ? chute) × resultado, com as ilusões de saber")
    ap.add_argument("--concurso", choices=["rs", "todos"],
                    help="rs oculta as notas de LTM ISS SANTOS; todos traz tudo (padrão: rs desde 19/10, todos antes)")
    ap.add_argument("--prova", help="AAAA-MM-DD da prova, para limitar os intervalos (padrão: 18/10 até a prova de "
                                    "Santos; desde 05/12/2026, 21/03/2027 da RFB)")
    ap.add_argument("--hoje", help="AAAA-MM-DD (padrão: hoje)")
    ap.add_argument("--aula-dir", help="outra pasta de logs, para teste")
    args = ap.parse_args()
    hoje = date.fromisoformat(args.hoje) if args.hoje else date.today()
    if args.aula_dir:
        rv.AULA = Path(args.aula_dir)
    global PROVA
    if args.prova:
        PROVA = date.fromisoformat(args.prova)
    elif hoje < RS_DESDE:
        PROVA = rv.DIA_PROVA
    elif RFB_DESDE <= hoje <= PROVA_RFB:
        PROVA = PROVA_RFB
    else:
        PROVA = None
    args.concurso = args.concurso or ("rs" if hoje >= RS_DESDE else "todos")
    (vespera if args.vespera else calibracao if args.calibracao else fila)(args, hoje)


if __name__ == "__main__":
    main()
