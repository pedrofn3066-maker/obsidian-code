#!/usr/bin/env python3
"""
aula-fila.py — o que o Pedro deve revisar hoje, a partir do log da /aula e dos cadernos de erros.

    python3 PY/aula-fila.py                              # fila de todas as matérias
    python3 PY/aula-fila.py "P2 - Direito Tributário"    # só uma nota
    python3 PY/aula-fila.py "P2 - Direito Tributário" "Lançamento"   # só headings que contêm o termo
    python3 PY/aula-fila.py --vespera [--n 12]           # baralho misto dos 🔴 (skill /vespera, só Santos)
    python3 PY/aula-fila.py --concurso todos             # inclui as notas de LTM ISS SANTOS (padrão até 18/10)
    python3 PY/aula-fila.py --prova 2027-03-14           # data de prova conhecida (limita os intervalos)
    python3 PY/aula-fila.py --hoje 2026-10-14 --aula-dir <pasta>     # teste com outra data/pasta

Lê Questoes/Aula/*.md (uma linha por item treinado) e os cadernos Erradas/ERRO *.md. Só lê, não escreve.

Conceito = a linha "Conceito" do log, agrupada por heading (textos parecidos contam como o mesmo conceito).
  - Volta: o último resultado foi errado → volta 1 dia depois; 1 certa depois do erro → volta em 2 dias.
    O intervalo é limitado a um terço dos dias que faltam para a prova.
  - Só acertos: conceito que nunca foi errado e tem 1 certa não entra em "Voltam hoje"; vai para "Só acertos"
    (só a contagem, ou a lista com --tudo) e a revisão dele é confirmar com outro ângulo.
  - Dominado: as 2 últimas respostas foram certas, em lotes diferentes e com ângulos diferentes
    (ângulo em branco não impede). Dominado não some: volta em 7 dias, depois em 21 e depois a cada 45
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

RAIZ = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("rv", RAIZ / "PY" / "revisao-vespera.py")
rv = importlib.util.module_from_spec(_spec)
sys.modules["rv"] = rv
_spec.loader.exec_module(rv)
norm = rv.norm

ANGULOS = ["definição", "caso prático", "exceção", "comparação", "sequência"]
SIM_MIN = 0.72
DIAS_ERRO = 60
INTERVALOS_DOMINADO = (7, 21, 45)   # dias até a próxima revisão de um conceito dominado, por rodada

# Mesma data de virada que PY/plano-dia.py (fonte única); o recuo é só para o script não quebrar sem ele.
try:
    _spec_pd = importlib.util.spec_from_file_location("pd_rs", RAIZ / "PY" / "plano-dia.py")
    _pd = importlib.util.module_from_spec(_spec_pd)
    _spec_pd.loader.exec_module(_pd)
    RS_DESDE = _pd.RS_DESDE
except Exception:
    RS_DESDE = date(2026, 10, 19)

PROVA = None   # data da prova que limita os intervalos; definida em main()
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


# --------------------------------------------------------------------------- dados

def data_do_arquivo(stem, hoje):
    try:
        return date.fromisoformat(stem[:10])
    except ValueError:
        return hoje


def semelhantes(a, b):
    return a == b or a in b or b in a or SequenceMatcher(None, a, b).ratio() >= SIM_MIN


def agrupar(linhas):
    """Junta as linhas do log em conceitos: mesmo heading e texto parecido. Ordem cronológica."""
    conceitos = []
    for r in linhas:
        tn = norm(r["conceito"])
        for c in conceitos:
            if c["nota"] == r["nota"] and c["head"] == r["head"] and semelhantes(c["tn"], tn):
                c["hist"].append(r)
                break
        else:
            conceitos.append({"nota": r["nota"], "head": r["head"], "nota_txt": r["nota_txt"],
                              "head_txt": r["head_txt"], "texto": r["conceito"], "tn": tn, "hist": [r]})
    return conceitos


def dias_ate_prova(hoje):
    """Dias até a prova, ou None quando não há data (edital do RS ainda não saiu)."""
    return None if PROVA is None else (PROVA - hoje).days


def limitar(dias, hoje):
    """Com prova marcada, nenhum intervalo passa de um terço dos dias que faltam."""
    faltam = dias_ate_prova(hoje)
    return max(1, min(dias, faltam // 3)) if faltam is not None and faltam > 0 else dias


def par_confirma(a, b):
    """Duas respostas certas valem como confirmação se vieram de lotes diferentes e de ângulos diferentes
    (ângulo em branco não impede)."""
    lotes_dif = (a["arq"], a["lote"]) != (b["arq"], b["lote"])
    ang_dif = not (a["angulo"] and b["angulo"] and norm(a["angulo"]) == norm(b["angulo"]))
    return lotes_dif and ang_dif


def avaliar(c, hoje):
    """Preenche estado, venc (data), streak, angulo_sug, dominado."""
    h = c["hist"]
    streak = 0
    for r in reversed(h):
        if r["res"] != "certa":
            break
        streak += 1
    ult = h[-1]
    dia_ult = data_do_arquivo(ult["arq"], hoje)
    dominado = streak >= 2 and par_confirma(h[-1], h[-2])
    rodada = 0
    if dominado:
        # rodada = quantas datas com acerto vieram depois do dia em que o conceito virou dominado
        corrida = h[-streak:]
        i0 = next(k for k in range(1, len(corrida)) if par_confirma(corrida[k], corrida[k - 1]))
        dia_dom = data_do_arquivo(corrida[i0]["arq"], hoje)
        rodada = len({data_do_arquivo(r["arq"], hoje) for r in corrida[i0 + 1:]} - {dia_dom})
        base = INTERVALOS_DOMINADO[min(rodada, len(INTERVALOS_DOMINADO) - 1)]
    else:
        base = 1 if streak == 0 else 2
    intervalo = limitar(base, hoje)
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
        partes.append(f"{marca.get(r['res'], '?')} {d}" + (f" ({extra})" if extra else ""))
    return " → ".join(partes)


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
        linhas = [r for r in linhas if r["nota"] not in NOTAS_SANTOS]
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
        if args.concurso == "rs" and chave[0] in NOTAS_SANTOS:
            continue
        if len(g["erros"]) >= 2 and chave not in com_aula and passa(chave[0], chave[1], fn, fh):
            reinc.append((len(g["erros"]), max(e["data"] for e in g["erros"]), g))
    reinc.sort(key=lambda x: (-x[0], -x[1].toordinal()))

    print(f"FILA /aula — {hoje.strftime('%d/%m/%Y')} · {prova_txt(hoje)} · "
          f"{len(conceitos)} conceito(s) no log, {len(linhas)} item(ns)"
          + (f" · {ocultos} item(ns) de Santos ocultos (--concurso todos mostra)" if ocultos else ""))
    print(f"\n== Voltam hoje ({len(voltam)}) — conceitos que você já errou ==")
    for c in voltam[:args.max_fila]:
        print("\n".join(linha_conceito(c, hoje)))
    if len(voltam) > args.max_fila:
        print(f"  (+{len(voltam) - args.max_fila} conceito(s); use --max-fila N para ver mais)")
    print(f"\n== Só acertos até agora ({len(so_acertos)}) — confirmar com outro ângulo ==")
    if args.tudo:
        for c in so_acertos:
            print(f"- [[{c['nota_txt']}#{c['head_txt']}]] — {c['texto']} ({historico(c)})")
    print(f"\n== Dominados que vencem hoje ({len(dom_vencem)}) — revisão espaçada de 7/21/45 dias ==")
    for c in dom_vencem:
        print(f"- [[{c['nota_txt']}#{c['head_txt']}]] — {c['texto']} (rodada {c['rodada'] + 1}, "
              f"vence desde {c['venc'].strftime('%d/%m')}; {historico(c)})")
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
    for c in depois:
        print(f"- {c['venc'].strftime('%d/%m')} · [[{c['nota_txt']}#{c['head_txt']}]] — {c['texto']} ({historico(c)})")
    print(f"\n== Dominados ({len(dom)}) — voltam na data indicada ==")
    for c in dom:
        print(f"- {c['venc'].strftime('%d/%m')} · [[{c['nota_txt']}#{c['head_txt']}]] — {c['texto']}")


def vespera(args, hoje):
    """Baralho misto: um heading por matéria em rodízio, os 🔴 antes, com conceitos e erros de cada um."""
    dados, cadernos, todas, _lac = rv.montar(hoje)
    mantidos, _sem = rv.consolidar(todas)
    erros = rv.indexar_erros()
    rv.RESPOSTAS.update(rv.indexar_resposta_provas())
    linhas = rv.indexar_aula()
    rv.enriquecer(mantidos, erros, rv.RESPOSTAS, linhas)
    unidades = [u for _b, u in mantidos]
    rv.faixas(unidades)
    conceitos = [avaliar(c, hoje) for c in agrupar(linhas)]

    por = {}
    for b, u in mantidos:
        por.setdefault(rv.destino_nota(b, u), []).append(u)
    ordem_mat = sorted(por, key=lambda k: -sum(u.score for u in por[k] if u.faixa == "alta"))
    for k in por:
        por[k].sort(key=lambda u: (u.faixa != "alta", -u.score))
    fn = norm(args.nota or "")
    baralho, i = [], 0
    while len(baralho) < args.n and any(por.values()):
        k = ordem_mat[i % len(ordem_mat)]
        i += 1
        if por[k]:
            baralho.append((k, por[k].pop(0)))
    simb = {"alta": "🔴", "media": "🟡", "baixa": "⚪"}
    print(f"BARALHO DE VÉSPERA — {hoje.strftime('%d/%m/%Y')} · {prova_txt(hoje)} · {len(baralho)} carta(s)")
    print("(uma carta por heading, em rodízio entre matérias; 🔴 primeiro)\n")
    for n, (k, u) in enumerate(baralho, 1):
        stem = u.nota_exibida().stem
        alvos = rv.descendentes(u)
        cs = [c for c in conceitos if c["nota"] == norm(stem) and c["head"] in alvos]
        if fn and fn not in norm(stem):
            continue
        print(f"#{n} {simb[u.faixa]} {rv.NOTAS[k][1]} — [[{stem}#{rv.alvo_link(u.heading[3])}]] (score {u.score:.0f})")
        print(f"    edital: {u.santos or u.topico}")
        desemp = []
        if u.acerto is not None:
            desemp.append(f"acerto {u.acerto * 100:.0f}%")
        if u.aula:
            desemp.append(f"aula {u.aula_ok}/{len(u.aula)}")
        desemp.append(f"{len(u.erros)} erro(s) no caderno")
        desemp.append(f"{u.provas_n} prova(s) IBAM")
        print(f"    {' · '.join(desemp)}")
        if not cs:
            print("    conceitos: nenhum registrado na /aula" + (" — use os erros abaixo" if u.erros else " — cobrir antes com /aula, não cobrar a frio"))
        for c in sorted(cs, key=lambda c: (c["dominado"], c["venc"])):
            if c["dominado"]:
                tag = "manutenção (dominado)"
            elif c["venc"] <= hoje:
                tag = "volta hoje" if c["errou_antes"] else "só acertos, confirmar"
            else:
                tag = f"volta {c['venc'].strftime('%d/%m')}"
            print(f"    conceito [{tag}]: {c['texto']} — {historico(c)} · ângulo: {c['angulo_sug']}")
        for e in u.erros[:3]:
            marc = f" (marquei {e['marquei']}, gab {e['gab']})" if e["gab"] else ""
            print(f"    erro {e['dia']}/{e['mes']}: {e['tema']}{marc}")


def main():
    ap = argparse.ArgumentParser(description="Fila de revisão da /aula e baralho do modo véspera")
    ap.add_argument("nota", nargs="?", help="nota (ou parte do nome) para filtrar")
    ap.add_argument("heading", nargs="?", help="termo do heading para filtrar")
    ap.add_argument("--vespera", action="store_true", help="baralho misto dos 🔴 para a skill /vespera")
    ap.add_argument("--n", type=int, default=12, help="cartas do baralho (padrão 12)")
    ap.add_argument("--max-reinc", type=int, default=8, help="quantos reincidentes do caderno listar (padrão 8)")
    ap.add_argument("--max-fila", type=int, default=25, help="quantos conceitos de 'voltam hoje' listar (padrão 25)")
    ap.add_argument("--tudo", action="store_true", help="lista também os conceitos só com acertos")
    ap.add_argument("--concurso", choices=["rs", "todos"],
                    help="rs oculta as notas de LTM ISS SANTOS; todos traz tudo (padrão: rs desde 19/10, todos antes)")
    ap.add_argument("--prova", help="AAAA-MM-DD da prova, para limitar os intervalos (padrão: 18/10 até a prova de "
                                    "Santos; depois, sem data)")
    ap.add_argument("--hoje", help="AAAA-MM-DD (padrão: hoje)")
    ap.add_argument("--aula-dir", help="outra pasta de logs, para teste")
    args = ap.parse_args()
    hoje = date.fromisoformat(args.hoje) if args.hoje else date.today()
    if args.aula_dir:
        rv.AULA = Path(args.aula_dir)
    global PROVA
    if args.prova:
        PROVA = date.fromisoformat(args.prova)
    elif args.vespera or hoje < RS_DESDE:
        PROVA = rv.DIA_PROVA
    args.concurso = args.concurso or ("rs" if hoje >= RS_DESDE else "todos")
    (vespera if args.vespera else fila)(args, hoje)


if __name__ == "__main__":
    main()
