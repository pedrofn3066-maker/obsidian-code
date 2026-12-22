#!/usr/bin/env python3
"""
banco-questoes.py — índice único das questões salvas no cofre (Questoes/Provas/ + Questoes/Cadernos/),
a ferramenta do protocolo `.agents/skills/_shared/busca-questoes.md` (seções 2 a 7).

    python3 PY/banco-questoes.py --resumo                              # contagens por fonte, banca, matéria, ano, gabarito
    python3 PY/banco-questoes.py --json                                # grava .vault-meta/banco-questoes.json
    python3 PY/banco-questoes.py --buscar --materia "Tributário" --fiscal --ano-min 2024 --limite 15
    python3 PY/banco-questoes.py --buscar --heading "Extinção" --banca FCC --fonte prova
    python3 PY/banco-questoes.py --buscar --nao-vista-dias 30 --limite 20     # nunca vista ou vista há mais de 30 dias
    python3 PY/banco-questoes.py --bateria 20 --materias "Tributário,CASP"   # bateria com as cotas (seção 3) e a diversificação (seção 5)
    python3 PY/banco-questoes.py --bateria 20 --materias "Auditoria" --so-gabarito --semente 3
    python3 PY/banco-questoes.py --bateria 15 --headings "P1 - Auditoria#H1; P2 - Direito Tributário#H2"   # pelos tópicos do slot
    python3 PY/banco-questoes.py --saldo                               # o que falta sortear e o que está sem heading

Questão anulada nunca sai na busca nem na bateria (desde 21/12/2026).

Campos por questão: chave (`<idCaderno>:Q<n>` ou `<prova>#Q<n>`, a mesma da coluna Questão do log em
Questoes/Aula/), fonte (prova|tec), banca, ano, orgao, cargo, cargo_fiscal, materia, heading (`Nota#Heading`
quando há elo; vazio caso contrário), tamanho (curta|media|grande, do simulado-banco), gabarito
(oficial|confiavel|sem), pedro (acertou|errou|sem), coberta, ultima_vez, incidencia_fcc (nº de provas FCC que
cobraram o heading, do provas-recorrencia), dificuldade_1a5 (seção 7) e prioridade (seção 4).

Regras de leitura:
  - gabarito: prova com "(oficial" = oficial; letra A–E/Certo/Errado de outra origem (preliminar, TEC) = confiavel;
    anulada, "discorda" ou ausente = sem. Questão `sem` entra no índice (a skill decide se resolve na nota).
  - pedro: último resultado da chave nos logs de Questoes/Aula/ (certa/errada); sem log, o "acertou/errou" do
    cabeçalho do caderno do TEC; senão `sem`. Ponto errado/acertado (×1,5 / ×0,7 da prioridade) é por heading.
  - fora: legislação de outro estado (regex FORA do simulado-banco, na disciplina), exceto nota ou caderno do RS. Fica de
    fora do --buscar e da --bateria, salvo --incluir-fora.
  - Banca: BANCAS_BANCO de PY/banca_alvo.py (banca-alvo FGV e FCC de apoio) contam como fonte principal; a
    banca-alvo vem primeiro dentro de cada cota; outras bancas vão para a cota "outras".
  - Bateria: cotas 30% prova fiscal · 35% TEC fiscal · 15% TEC de outros cargos · 15% fila/erros do
    Pedro (questões em heading que ele já errou, ângulo novo) · 5% outras bancas (arredonda para baixo fila e
    outras, a sobra vai para o TEC fiscal); fonte esgotada passa a cota para a próxima da ordem. A mesma
    questão só volta após 30 dias; errada há 7–30 dias volta igual uma vez, marcada (reprise).
  - Não lê `vezes` do Pontos/Banco: no empate usa não-coberta, depois incidência FCC, depois sorteio (semente = data + --semente).
Só lê (o --json grava só o arquivo de índice).
"""
import argparse
import importlib.util
import json
import math
import random
import re
import unicodedata
from datetime import date, datetime
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parent))
from banca_alvo import BANCA_ALVO, BANCAS_BANCO  # noqa: E402
from pathlib import Path

PY = Path(__file__).resolve().parent
VAULT = PY.parent


def _importar(nome_arquivo, apelido):
    """Importa um script vizinho de nome com hífen (simulado-banco.py, provas-recorrencia.py)."""
    spec = importlib.util.spec_from_file_location(apelido, PY / nome_arquivo)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# Origem das funções reaproveitadas:
#   simulado-banco.py   → nfc, tamanho, nota_path, mapa_pontos, cobertas (formato do log), FORA, RE_LINK, PROVAS, CADERNOS, AULA
#   provas-recorrencia.py → linhas_registro (heading marcado por prova), norm
SB = _importar("simulado-banco.py", "simulado_banco")
PR = _importar("provas-recorrencia.py", "provas_recorrencia")
nfc, norm = SB.nfc, PR.norm
#   normalizar-diario.py → montar_mapa_materia/norm_materia (nome canônico da matéria e apelidos, como no Diario)
ND = _importar("normalizar-diario.py", "normalizar_diario")
MAPA_MATERIA = ND.montar_mapa_materia()
_PD = _importar("plano-dia.py", "plano_dia_bq")   # rótulos da Grade → notas
MAPA_MATERIA[ND.chave("lte nacional")] = "Legislação Tributária Estadual (RS)"   # segmento do slot, mora na nota do RS
ABREV = [(re.compile(r"^Dir\.\s*"), "Direito "), (re.compile(r"^Contab\.\s*"), "Contabilidade "),
         (re.compile(r"^Adm\.\s*"), "Administração ")]


def materia_canonica(nome):
    """Nome da nota (sem P1/P2) para 'Dir. Tributário', 'Contab. Avançada', 'LTE' etc.; None se não houver."""
    if not nome:
        return None
    v = nome.strip()
    for rx, sub in ABREV:
        v = rx.sub(sub, v)
    return ND.norm_materia(v, MAPA_MATERIA)


def termos_materia(termo):
    """Termos de filtro: o que o Pedro digitou e, se for apelido, o nome canônico da nota."""
    out = [norm(termo)]
    c = materia_canonica(termo)
    if c and norm(c) not in out:
        out.append(norm(c))
    for s in _PD.notas_do_rotulo(termo):   # rótulo da Grade: "Português e Inglês", "Fluência de Dados e TI"
        s = norm(re.sub(r"^P\d\s*-\s*", "", s))
        if s not in out:
            out.append(s)
    return out

PROVAS, CADERNOS, AULA = SB.PROVAS, SB.CADERNOS, SB.AULA
RE_FISCAL = re.compile(r"Auditor|Fiscal|Receita|SEFAZ|SEFIN|Tributos|AFTM|AFRE|Tributári|\bISS\b|Fazenda")
RE_NAO_FISCAL = re.compile(r"Juiz|Judici|Promotor|Defensor", re.I)   # Juiz/TJ não é cargo fiscal
RE_MARCADO = re.compile(r"\[\[([^\]#|]+)#([^\]|]+)(?:\|[^\]]*)?\]\]\s*—\s*(marcado|mapeado|aviso)")
RE_ALT = re.compile(r"(?m)^[>\s]*(?:\(A\)|- \*\*A\))")
RE_CONTA = re.compile(r"R\$|calcul", re.I)
RE_JURIS = re.compile(r"R\$|calcul|S[uú]mula|S[uú]m\.|\bSTF\b|\bSTJ\b|\bADI\b|\bADC\b|\bRE\s?\d|REsp|Tema\s?\d", re.I)
RE_INCORRETA = re.compile(r"\b(N[ÃA]O|exceto|incorret[ao]s?|errad[ao]s?)\b", re.I)
RE_CASO = re.compile(r"\b(determinad[ao]|Empresa|Sociedade|Companhia|Cia\.|Munic[ií]pio de|Estado de|Sr\.|Sra\.)")
MATERIAS_CALCULO = ("contabil", "custos", "matematica financeira", "estatistica", "raciocinio logico", "casp")
TAM_SEM_ACENTO = {"curta": "curta", "média": "media", "grande": "grande"}
HOJE = date.today()


# ---------------------------------------------------------------- logs
def ler_logs():
    """Linhas do log de Questoes/Aula/*.md: [(data, ordem, chave, resultado, heading_norm)]."""
    linhas, ordem = [], 0
    for f in sorted(AULA.glob("*.md")):
        m = re.match(r"(\d{4}-\d{2}-\d{2})", f.stem)
        if not m:
            continue
        dia = m.group(1)
        for linha in nfc(f.read_text(encoding="utf-8")).split("\n"):
            if not linha.startswith("| ") or "[[" not in linha:
                continue
            col = [c.strip() for c in linha.strip().strip("|").split("|")]
            if len(col) < 8:
                continue
            lk = SB.RE_LINK.search(col[1])
            head = norm(f"{lk.group(1)}#{lk.group(2)}") if lk else ""
            res = col[7].lower()
            chaves = [k.strip() for k in col[11].split(",") if k.strip()] if len(col) >= 12 else []
            ordem += 1
            linhas.append((dia, ordem, chaves, res, head))
    return linhas


def estatisticas_logs(linhas):
    por_chave, por_head = {}, {}
    for dia, ordem, chaves, res, head in linhas:
        for k in chaves:
            por_chave.setdefault(k, []).append((dia, ordem, res))
        if head:
            por_head.setdefault(head, []).append((dia, ordem, res))
    return por_chave, por_head


# ---------------------------------------------------------------- leitura
def materia_da_nota(nota, fallback=""):
    if nota:
        return re.sub(r"^P\d\s*-\s*", "", nota).strip()
    return fallback.strip()


def tam(txt):
    t, n = SB.tamanho(txt)
    return TAM_SEM_ACENTO[t], n


def link_da_prova(bloco):
    """Heading do elo 'Na matéria': prefere marcado/mapeado/aviso; senão o primeiro existente (como o simulado)."""
    for l in bloco:
        for n, h, _ in RE_MARCADO.findall(l):
            if SB.nota_path(n):
                return nfc(n.strip()), nfc(h.strip())
    for l in bloco:
        if "vizinho" in l:
            continue
        for n, h in SB.RE_LINK.findall(l):
            if SB.nota_path(n):
                return nfc(n.strip()), nfc(h.strip())
    return None


def ler_provas():
    out = []
    for f in sorted(PROVAS.glob("*.md")):
        stem = f.stem
        m = re.match(r"^(\S+)\s+(\d{4})\s+-\s+(.+?)\s+-\s+(.+?)(?:\s+\((.*?)\))?$", stem)
        banca, ano, orgao, cargo = (m.group(1), int(m.group(2)), m.group(3), m.group(4)) if m else (stem.split()[0], None, "", stem)
        linhas = nfc(f.read_text(encoding="utf-8")).split("\n")
        ini = [i for i, l in enumerate(linhas) if re.match(r"^### Q\d+\s*$", l)] + [len(linhas)]
        for a, b in zip(ini, ini[1:]):
            bloco = linhas[a:b]
            cab = next((l for l in bloco if l.startswith("> [!question]")), "")
            mc = re.match(r"^> \[!question\]-? Q(\d+) · ([^·]+) ·", cab)
            if not mc:
                continue
            disc = mc.group(2).strip()
            gl = next((l for l in bloco if "**Gabarito:**" in l), "")
            g = re.search(r"\*\*Gabarito:\*\*\s*\S*\s*([A-E]|Certo|Errado|ANULADA)\b(?:\s*\(([^)]*)\))?", gl)
            if not g or g.group(1) == "ANULADA" or "discorda" in gl or re.search(r"anulad", cab, re.I):
                gab = "sem"
            elif "oficial" in (g.group(2) or ""):
                gab = "oficial"
            else:
                gab = "confiavel"
            corpo = []
            for l in bloco[bloco.index(cab) + 1:]:
                if "**Gabarito:**" in l:
                    break
                corpo.append(l)
            texto = "\n".join(corpo)
            link = link_da_prova(bloco)
            t, n = tam(texto)
            out.append(dict(
                anulada=bool((g and g.group(1) == "ANULADA") or re.search(r"anulad", cab + gl, re.I)),
                chave=f"{stem}#Q{mc.group(1)}", fonte="prova", banca=banca, ano=ano, orgao=orgao, cargo=cargo,
                nota=link[0] if link else "", heading=f"{link[0]}#{link[1]}" if link else "",
                materia=materia_da_nota(link[0] if link else "", disc), tamanho=t, gabarito=gab,
                pedro_cab="sem", onde=f"{f.relative_to(VAULT)}:{a + 1}", tema=cab.split("—", 1)[-1].strip()[:90],
                _disc=disc, _texto=texto, _chars=n, _arquivo=stem))
    return out


def fm(txt, campo):
    """Campo de frontmatter sem aspas nem espaços sobrando, em NFC (ou None)."""
    m = re.search(rf"^{campo}:[ \t]*(.+)$", txt, re.M)
    return nfc(m.group(1)).strip().strip("\"'").strip() if m else None


def banca_canonica(b):
    """`Tec`/`TEC` = questão inédita do próprio TEC (conta como outras bancas)."""
    return "TEC" if b.strip().upper() == "TEC" else b


def ler_tec():
    out = []
    for f in sorted(CADERNOS.rglob("*.md")):
        txt = nfc(f.read_text(encoding="utf-8"))
        idc = re.search(r"^idCaderno:\s*(\d+)", txt, re.M)
        if not idc:
            continue
        mat = fm(txt, "materia")
        pts = re.search(r'^pontos:\s*"\[\[(.+?)\]\]"', txt, re.M)
        mapa = SB.mapa_pontos(VAULT / f"{pts.group(1)}.md" if pts else None)
        linhas = txt.split("\n")
        ini = [i for i, l in enumerate(linhas) if l.startswith("### Q")] + [len(linhas)]
        for a, b in zip(ini, ini[1:]):
            m = re.match(r"^### Q(\d+) · #(\d+) · (.*) · ([^·]+?)\s*$", linhas[a]) or \
                re.match(r"^### Q(\d+) · #(\d+) · (.*?)()\s*$", linhas[a])
            if not m:
                continue
            hdr, res = m.group(3).strip(), m.group(4).strip().lower()
            mh = re.match(r"^(\S+)\s+(.*?)(?:\s+\((.*?)\))?\s*(\d{4})?\s*$", hdr)
            banca, cargo, orgao, ano = (mh.group(1), mh.group(2), mh.group(3) or "", int(mh.group(4)) if mh.group(4) else None) \
                if mh else (hdr.split()[0], hdr, "", None)
            banca = banca_canonica(banca)
            bloco = linhas[a + 1:b]
            gl = next((l for l in bloco if l.startswith("Gabarito:")), "")
            g = re.search(r"Gabarito:\s*\**\s*([A-E]|Certo|Errado)\b", gl)
            texto = "\n".join(l for l in bloco if not l.startswith(("Gabarito:", "## ")))
            nota, h = mapa.get(m.group(2), ("", ""))
            t, n = tam(texto)
            out.append(dict(
                anulada=bool(re.search(r"anulad", f"{res} {hdr} {gl}", re.I)),
                chave=f"{idc.group(1)}:Q{m.group(1)}", fonte="tec", banca=banca, ano=ano, orgao=orgao, cargo=cargo,
                nota=nota, heading=f"{nota}#{h}" if nota else "",
                materia=materia_da_nota(nota, mat or ""), tamanho=t,
                gabarito="confiavel" if g else "sem",
                pedro_cab="acertou" if res.startswith("acert") else "errou" if res.startswith("err") else "sem",
                onde=f"{f.relative_to(VAULT)}:{a + 1}", tema=hdr[:90],
                _disc=mat or "", _texto=texto, _chars=n, _arquivo=f.stem))
    return out


# ---------------------------------------------------------------- classificação
def comando(q):
    """Comando FCC (seção 5): calculo | caso | I-II-III | incorreta | correta (heurística de regex)."""
    txt = q["_texto"]
    partes = RE_ALT.split(txt, maxsplit=1)
    enun = partes[0]
    if RE_CONTA.search(txt):
        return "calculo"
    if re.search(r"(?m)^[>\s]*(\*\*)?I\s*[.\-–)]", txt) and re.search(r"(?m)^[>\s]*(\*\*)?II\s*[.\-–)]", txt):
        return "I-II-III"
    if RE_INCORRETA.search(enun):
        return "incorreta"
    if len(enun) > 350 and RE_CASO.search(enun):
        return "caso"
    return "correta"


def faixa_ano(ano):
    if ano is None:
        return None
    return "2024+" if ano >= 2024 else "2020-23" if ano >= 2020 else "<2020"


def e_calculo(materia):
    n = norm(materia)
    return any(k in n for k in MATERIAS_CALCULO)


def construir():
    banco = ler_provas() + ler_tec()
    por_chave, por_head = estatisticas_logs(ler_logs())
    # incidência: nº de provas da banca-alvo ou de apoio (PY/banca_alvo.py) com gabarito A–E que marcaram o heading
    inc = {}
    for r in PR.linhas_registro(PROVAS):
        if r["prova"].startswith(BANCAS_BANCO) and PR.valida(r):
            inc.setdefault(norm(f"{r['nota']}#{r['heading']}"), set()).add(r["prova"])
    rnd = random.Random(f"{HOJE.isoformat()}-ordem")
    for q in banco:
        regs = sorted(por_chave.get(q["chave"], []))
        q["coberta"] = bool(regs)
        q["ultima_vez"] = regs[-1][0] if regs else None
        if regs:
            q["pedro"] = "errou" if regs[-1][2].startswith("err") else "acertou" if regs[-1][2].startswith("cert") else q["pedro_cab"]
        else:
            q["pedro"] = q["pedro_cab"]
        hk = norm(q["heading"]) if q["heading"] else ""
        q["incidencia_fcc"] = len(inc.get(hk, ()))
        hreg = sorted(por_head.get(hk, [])) if hk else []
        errou_ponto = q["pedro"] == "errou" or any(r[2].startswith("err") for r in hreg)
        acertou_14d = any(r[2].startswith("cert") and (HOJE - datetime.strptime(r[0], "%Y-%m-%d").date()).days <= 14 for r in hreg)
        ult2 = [r[2] for r in hreg[-2:]]
        seq2 = len(ult2) == 2 and all(x.startswith("cert") for x in ult2)
        q["_errou_ponto"], q["_acertou_14d"] = errou_ponto, acertou_14d
        q["cargo_fiscal"] = bool(RE_FISCAL.search(f"{q['cargo']} {q['orgao']} {q['_arquivo'] if q['fonte'] == 'prova' else ''}")) \
            and not RE_NAO_FISCAL.search(q["cargo"])
        # caderno do TEC arquivado na matéria do RS (LTE Expert do Guruja) traz ICMS nacional de vários estados: fica
        q["fora"] = bool(SB.FORA.search(q["_disc"]) and "(RS)" not in q["nota"] and "(RS)" not in q["materia"])
        if not q["fora"]:   # sem elo, a matéria vem da disciplina da prova ("Dir. Tributário"): passa ao nome da nota
            q["materia"] = materia_canonica(q["materia"]) or q["materia"]
        q["comando"] = comando(q)
        # dificuldade (seção 7)
        d = 2 + errou_ponto
        d += q["comando"] in ("I-II-III", "incorreta")
        d += bool(RE_JURIS.search(q["_texto"]))
        d += q["tamanho"] == "grande"
        d -= seq2
        q["dificuldade_1a5"] = max(1, min(5, d))
        # prioridade (seção 4)
        p = 1.5 if (q["ano"] or 0) >= 2024 else 1.0 if (q["ano"] or 0) >= 2020 else 0.6
        p *= 1.5 if q["incidencia_fcc"] >= 2 else 1.0
        p *= 1.5 if errou_ponto else 1.0
        p *= 0.7 if acertou_14d else 1.0
        q["prioridade"] = round(p, 3)
        q["_rnd"] = rnd.random()
    return banco


def publico(q):
    return {k: v for k, v in q.items() if not k.startswith("_") and k not in ("nota", "pedro_cab", "tema", "comando")} | {
        "comando": q["comando"], "onde": q["onde"]}


# ---------------------------------------------------------------- filtros
_QC = None


def com_lastro(q, a):
    """Desde 20/12/2026, como no simulado-banco e no bloco-banco: questão que a nota não cita fica fora."""
    global _QC
    if getattr(a, "incluir_sem_lastro", False):
        return True
    if _QC is None:
        _QC = _importar("questao-compacta.py", "questao_compacta")
    return bool(q["nota"]) and _QC.tem_lastro(q["nota"], q["onde"])


def filtrar(banco, a):
    out = []
    for q in banco:
        if q["anulada"] or q["fora"] and not a.incluir_fora:
            continue
        if getattr(a, "materia", None) and not any(f in norm(f"{q['materia']} {q['nota']}") for f in termos_materia(a.materia)):
            continue
        if getattr(a, "heading", None) and norm(a.heading) not in norm(q["heading"]):
            continue
        if getattr(a, "banca", None) and norm(a.banca) != norm(q["banca"]):
            continue
        if getattr(a, "fiscal", False) and not q["cargo_fiscal"]:
            continue
        if getattr(a, "ano_min", None) and (q["ano"] or 0) < a.ano_min:
            continue
        if getattr(a, "fonte", None) and q["fonte"] != a.fonte:
            continue
        if getattr(a, "nao_vista_dias", None) is not None and q["ultima_vez"]:
            if (HOJE - datetime.strptime(q["ultima_vez"], "%Y-%m-%d").date()).days <= a.nao_vista_dias:
                continue
        if getattr(a, "so_gabarito", False) and q["gabarito"] == "sem":
            continue
        out.append(q)
    return sorted(out, key=chave_ordem)


def chave_ordem(q):
    return (q["gabarito"] == "sem", q["banca"].upper() != BANCA_ALVO, -q["prioridade"], q["coberta"], -q["incidencia_fcc"], q["_rnd"])


def linha(q, extra=""):
    h = f"[[{q['heading']}]]" if q["heading"] else "(sem elo)"
    return (f"{q['chave']} · {q['fonte']} · {q['banca']} {q['ano'] or '?'} {q['orgao']} · {q['materia']} · "
            f"dif {q['dificuldade_1a5']} · prio {q['prioridade']} · gab {q['gabarito']} · pedro {q['pedro']} · "
            f"{q['tamanho']} · {q['comando']}{extra}\n   {h}\n   {q['onde']} · {q['tema']}")


# ---------------------------------------------------------------- bateria
def dias_desde(q):
    return (HOJE - datetime.strptime(q["ultima_vez"], "%Y-%m-%d").date()).days if q["ultima_vez"] else None


def elegivel(q):
    """Anti-repetição (seção 6): >30 dias, ou errada há 7–30 dias como reprise única."""
    d = dias_desde(q)
    if d is None or d > 30:
        return True, False
    if q["pedro"] == "errou" and d >= 7:
        return True, True
    return False, False


def categoria(q, por_head_errou):
    if q["_errou_ponto"] and q["pedro"] != "errou" or (q["pedro"] == "errou" and q.get("_reprise")):
        return "fila"
    if q["banca"].upper() not in BANCAS_BANCO:
        return "outras"
    if q["fonte"] == "prova" and q["cargo_fiscal"]:
        return "prova"
    if q["fonte"] == "tec" and q["cargo_fiscal"]:
        return "tec_fiscal"
    return "tec_outros"


ORDEM_CAT = ["fila", "prova", "tec_fiscal", "tec_outros", "outras"]
ROTULO = {"fila": "fila/erros", "prova": "prova fiscal", "tec_fiscal": "TEC fiscal",
          "tec_outros": "TEC outros cargos", "outras": "outras bancas"}


def cotas(n):
    fila, outras = int(n * 0.15), -(-n // 20)       # teto de outras bancas: 1 a cada 20, arredondado para cima
    prova, outros = round(n * 0.30), round(n * 0.15)
    return {"fila": fila, "prova": prova, "tec_fiscal": n - fila - outras - prova - outros, "tec_outros": outros, "outras": outras}


def cabe(q, escolha):
    hk = q["heading"]
    if hk and sum(1 for x in escolha if x["heading"] == hk) >= 2:
        return False
    fk = f"{q['orgao']} {q['ano']}"
    return sum(1 for x in escolha if f"{x['orgao']} {x['ano']}" == fk) < 3


def propriedades(escolha):
    """(nome, ok?, quer(q)) das regras de variedade da seção 5 que ainda cabem verificar."""
    props = []
    cmds = {q["comando"] for q in escolha}
    props.append(("3 comandos", len(cmds) >= 3 or len(escolha) < 6,
                  lambda c, cm=cmds: c["comando"] not in cm))
    faixas = {faixa_ano(q["ano"]) for q in escolha}
    props.append(("2 faixas de ano", len(faixas) >= 2 or len(escolha) < 4,
                  lambda c, fx=faixas: faixa_ano(c["ano"]) not in fx))
    por_mat = {}
    for q in escolha:
        por_mat.setdefault(q["materia"], []).append(q)
    for m, qs in por_mat.items():
        if e_calculo(m) and len(qs) >= 2:
            props.append((f"conta em {m}", any(RE_CONTA.search(x["_texto"]) for x in qs),
                          lambda c, m=m: c["materia"] == m and bool(RE_CONTA.search(c["_texto"]))))
            props.append((f"conceito em {m}", any(not RE_CONTA.search(x["_texto"]) for x in qs),
                          lambda c, m=m: c["materia"] == m and not RE_CONTA.search(c["_texto"])))
    return props


def reparar(escolha, pool):
    """Troca itens de menor prioridade por candidatos que cumpram regra de variedade ainda não cumprida."""
    for _ in range(6):
        falhas = [(n, w) for n, ok, w in propriedades(escolha) if not ok]
        if not falhas:
            break
        mexeu = False
        for nome, quer in falhas:
            antes = {n for n, ok, _ in propriedades(escolha) if ok}
            for c in pool:
                if c in escolha or not quer(c):
                    continue
                for v in sorted(escolha, key=lambda x: x["prioridade"]):
                    teste = [x for x in escolha if x is not v]
                    if not cabe(c, teste) or v["_cat"] == "fila" or c["_cat"] != v["_cat"]:
                        continue            # a troca preserva a cota: o rótulo é sempre o da categoria real
                    novo = teste + [c]
                    depois = {n for n, ok, _ in propriedades(novo) if ok}
                    if antes <= depois and nome in depois:
                        escolha[escolha.index(v)] = c
                        mexeu = True
                        break
                if mexeu:
                    break
            if mexeu:
                break
        if not mexeu:
            break
    return escolha


def intercalar(escolha):
    """Matérias intercaladas e nunca dois headings iguais seguidos."""
    por_mat = {}
    for q in sorted(escolha, key=chave_ordem):
        por_mat.setdefault(q["materia"], []).append(q)
    filas = sorted(por_mat.values(), key=lambda v: -len(v))
    seq = []
    while any(filas):
        for f in filas:
            if f:
                seq.append(f.pop(0))
    for i in range(1, len(seq)):
        if seq[i]["heading"] and seq[i]["heading"] == seq[i - 1]["heading"]:
            j = next((k for k in range(i + 1, len(seq)) if seq[k]["heading"] != seq[i]["heading"]), None)
            if j:
                seq[i], seq[j] = seq[j], seq[i]
    return seq


def territorios(texto):
    """[(rótulo, {headings normalizados "nota#heading" do tópico e dos sub-headings})] de "Nota#H1; Nota#H2"."""
    IQ = _importar("insumos-questao.py", "insumos_questao")
    out = []
    # o próprio heading pode ter ";": só separa onde começa outra nota
    for p in re.split(r";\s*(?=\[*P\d - |\[\[)", texto):
        p = p.strip().strip("[]; ")
        if not p:
            continue
        nota, _, head = p.partition("#")
        arq = IQ.achar_nota(nota)
        if not arq or not head:
            raise SystemExit(f"ERRO: use 'Nota#Heading' ({p[:80]})")
        terr = IQ.territorio(nfc(arq.read_text(encoding="utf-8")).split("\n"), nfc(head))[0]
        if not terr:
            raise SystemExit(f"ERRO: heading não achado em {arq.name}: {head[:80]}")
        out.append((f"{arq.stem}#{head}", {f"{norm(arq.stem)}#{h}" for h in terr}))
    return out


def _termos(txt):
    return [w[:7] for w in re.findall(r"[a-z]{4,}", norm(re.sub(r"<[^>]+>|\[\[|\]\]", "", txt)))]


def candidatas(banco, rot, maximo=5):
    """Questões da matéria ainda sem heading, pela semelhança do texto (TF-IDF) com o tópico da nota.
    Medido em 21/12/2026 nas questões já ligadas: acerta o tópico em ~6 de 10 nas jurídicas e em Auditoria e em
    ~4 de 10 em Contabilidade. Por isso é candidata: só entra depois de achar a linha do lastro na nota."""
    IQ = _importar("insumos-questao.py", "insumos_questao")
    nota, _, head = rot.partition("#")
    L = nfc(IQ.achar_nota(nota).read_text(encoding="utf-8")).split("\n")
    _, ini, nivel, _ = IQ.territorio(L, nfc(head))
    fim = next((i for i, nv, _ in IQ.headings(L) if i > ini and nv <= nivel), len(L))
    mat = materia_canonica(re.sub(r"^P\d - ", "", nota)) or re.sub(r"^P\d - ", "", nota)
    daqui = [q for q in banco if norm(q["materia"]) == norm(mat) and not q["fora"]]
    termos = {q["chave"]: _termos(q["_texto"]) for q in daqui}
    df = {}
    for ws in termos.values():
        for w in set(ws):
            df[w] = df.get(w, 0) + 1

    def vetor(ws, titulo=()):
        c = {}
        for w in ws:
            c[w] = c.get(w, 0) + 1
        topo = max(c.values(), default=1)
        for w in titulo:
            c[w] = c.get(w, 0) + topo
        v = {w: (1 + math.log(x)) * math.log((len(daqui) + 1) / (df[w] + 1)) for w, x in c.items() if w in df}
        z = math.sqrt(sum(x * x for x in v.values())) or 1
        return {w: x / z for w, x in v.items()}
    alvo = vetor(_termos("\n".join(L[ini:fim])), _termos(re.sub(r"\([^)]*\)", "", head)))
    notas = []
    for q in daqui:
        if q["heading"] or q["anulada"] or q["gabarito"] == "sem" or not elegivel(q)[0]:
            continue
        v = vetor(termos[q["chave"]])
        s = sum(x * alvo.get(w, 0) for w, x in v.items())
        if s >= 0.18:
            notas.append((s, q))
    return [q for _, q in sorted(notas, key=lambda x: -x[0])[:maximo]]


def bateria_topicos(banco, n, texto, a):
    """Questões reais dos tópicos pedidos, uma de cada tópico por vez, com o que ainda há de inédito em cada um."""
    ters = territorios(texto)
    filas, saldo = [], []
    for rot, terr in ters:
        todas = [q for q in banco if not q["anulada"] and not q["fora"] and norm(q["heading"]) in terr
                 and not (a.so_gabarito and q["gabarito"] == "sem") and com_lastro(q, a)]
        pool = []
        for q in todas:
            ok, rep = elegivel(q)
            if ok:
                q["_reprise"] = rep
                q["_cat"] = categoria(q, None)
                pool.append(q)
        filas.append(sorted(pool, key=chave_ordem))
        saldo.append((rot, len(todas), len(pool)))
    # um tópico farto não ocupa a vaga dos outros; dentro dele, um sub-heading por vez
    teto = n if len(ters) == 1 else -(-n // len(ters)) + 1
    escolha, por_top = [], [0] * len(ters)
    while len(escolha) < n:
        antes = len(escolha)
        for k, f in enumerate(filas):
            f[:] = [q for q in f if q not in escolha]
            if f and por_top[k] < teto and len(escolha) < n:
                usos = {}
                for q in escolha:
                    usos[q["heading"]] = usos.get(q["heading"], 0) + 1
                # outra banca só quando FGV e FCC acabam; empate: a ordem de prioridade da fila
                q = min(f, key=lambda q: (q["banca"].upper() not in BANCAS_BANCO, usos.get(q["heading"], 0)))
                escolha.append(q)
                por_top[k] += 1
        if len(escolha) == antes:
            break
    print(f"BATERIA POR TÓPICO — {len(escolha)} de {n} questões")
    for i, q in enumerate(escolha, 1):
        extra = "" if q["banca"].upper() == BANCA_ALVO else f" · [{q['banca']}, reescrita em estilo {BANCA_ALVO}]"
        print(f"\n{i}. {linha(q, extra + (' · (reprise)' if q['_reprise'] else ''))}")
    print("\nSaldo por tópico (disponíveis agora / no banco):")
    for rot, tot, disp in saldo:
        print(f"  {disp:3d} / {tot:3d}  {rot}")
    for rot, tot, disp in saldo:
        if disp >= 3:
            continue
        cand = candidatas(banco, rot)
        print(f"\n{rot}\n  " + ("CANDIDATAS sem heading (umas 4 em 10 são de outro tópico: ache a linha do lastro na nota antes de usar):"
                                 if cand else "ESGOTADO: gere pelos insumos (insumos-questao.py) e avise o Pedro."))
        for q in cand:
            print(f"  - {q['chave']} · {q['banca']} {q['ano'] or '?'} {q['orgao']} · {q['tamanho']} · {q['onde']}")


def saldo_materias(banco, a):
    """O que ainda pode ser sorteado em cada matéria do cofre, e o que está parado por falta de heading."""
    ativas = {norm(re.sub(r"^P\d - ", "", f.stem)) for f in (VAULT / "MATERIAS").glob("P*.md")}
    d = {}
    for q in banco:
        if q["fora"] or q["anulada"] or norm(q["materia"]) not in ativas:
            continue
        r = d.setdefault(q["materia"], [0, 0, 0, 0])
        r[0] += 1
        if not q["heading"]:
            r[3] += 1
        elif com_lastro(q, a) and elegivel(q)[0]:
            r[1] += 1
            r[2] += q["banca"].upper() == BANCA_ALVO
    print("| Matéria | No banco | Prontas para sortear | Das prontas, FGV | Sem heading (paradas) |\n| --- | ---: | ---: | ---: | ---: |")
    for m, r in sorted(d.items(), key=lambda x: x[1][1]):
        print(f"| {m} | " + " | ".join(str(x) for x in r) + " |")


def bateria(banco, n, materias, a):
    rnd_sem = a.semente
    random.seed(f"{HOJE.isoformat()}-{rnd_sem}")
    filtro = [termos_materia(x) for x in materias.split(",") if x.strip()] if materias else None
    pool, faltas_materia = [], []
    for q in banco:
        if q["anulada"] or q["fora"] and not a.incluir_fora:
            continue
        if filtro and not any(f in norm(f"{q['materia']} {q['nota']}") for fs in filtro for f in fs):
            continue
        if a.so_gabarito and q["gabarito"] == "sem":
            continue
        ok, rep = elegivel(q)
        if not ok or not com_lastro(q, a):
            continue
        q["_reprise"] = rep
        q["_cat"] = categoria(q, None)
        pool.append(q)
    pool.sort(key=chave_ordem)
    if filtro:
        faltas_materia = [fs[0] for fs in filtro if not any(f in norm(f"{q['materia']} {q['nota']}") for q in pool for f in fs)]
    for q in pool:  # reprise só conta como "fila" quando o ponto foi errado; senão cai na categoria da fonte
        if q["_reprise"] and q["_cat"] != "fila":
            q["_cat"] = "fila"
    quota = cotas(n)
    escolha, deficit, por_cat_obtido = [], 0, {c: 0 for c in ORDEM_CAT}
    for cat in ORDEM_CAT:
        alvo = quota[cat] + (0 if cat == "outras" else deficit)   # a sobra nunca vai para outras bancas
        pegou = 0
        for q in pool:
            if pegou >= alvo:
                break
            if q["_cat"] == cat and q not in escolha and cabe(q, escolha):
                escolha.append(q)
                pegou += 1
        por_cat_obtido[cat] = pegou
        deficit = alvo - pegou
    # sobra de déficit: completa pela ordem da seção 1 com qualquer candidato que ainda caiba
    if len(escolha) < n:
        for q in pool:
            if len(escolha) >= n:
                break
            if q["_cat"] == "outras" and por_cat_obtido["outras"] >= quota["outras"]:
                continue                    # teto de 5%: o que falta vira inédita (vaga para a skill)
            if q not in escolha and cabe(q, escolha):
                escolha.append(q)
                por_cat_obtido[q["_cat"]] += 1
    escolha = reparar(escolha, pool)
    return intercalar(escolha), quota, faltas_materia


def imprimir_bateria(escolha, n, quota, faltas_materia):
    print(f"BATERIA — {len(escolha)} de {n} questões · semente {HOJE.isoformat()}")
    for i, q in enumerate(escolha, 1):
        extra = ""
        if q["banca"].upper() != BANCA_ALVO:
            extra += f" · [{q['banca']}, reescrita em estilo {BANCA_ALVO}]"
        if q.get("_reprise"):
            extra += " · (reprise)"
        extra += f" · cota {ROTULO[q['_cat']]}"
        print(f"\n{i}. {linha(q, extra)}")
    cont = {c: sum(1 for q in escolha if q["_cat"] == c) for c in ORDEM_CAT}
    anos = [q["ano"] for q in escolha if q["ano"]]
    dif = sum(q["dificuldade_1a5"] for q in escolha) / len(escolha) if escolha else 0
    faltas = [f"{ROTULO[c]} {cont[c]}/{quota[c]}" for c in ORDEM_CAT if cont[c] < quota[c]]
    faltas += [f"sem banco: {m}" for m in faltas_materia]
    if len(escolha) < n:
        faltas.append(f"faltam {n - len(escolha)} (completar com inédita, avisando)")
    prova = cont["prova"]
    print("\nFicha — Fontes: "
          f"prova FCC {prova} · TEC FCC fiscal {cont['tec_fiscal']} · TEC outros {cont['tec_outros']} · "
          f"fila {cont['fila']} · outras bancas {cont['outras']} · inéditas {max(0, n - len(escolha))} | "
          f"anos {min(anos) if anos else '?'}–{max(anos) if anos else '?'} | dificuldade média {dif:.1f} | "
          f"faltas: {'; '.join(faltas) or 'nenhuma'}")
    print(f"Variedade — comandos: {sorted({q['comando'] for q in escolha})} · "
          f"faixas de ano: {sorted({faixa_ano(q['ano']) for q in escolha if q['ano']})} · "
          f"matérias: {len({q['materia'] for q in escolha})}")
    print("Regra para as skills: confira o checklist da seção 8 e o de _shared/banca-alvo.md (estilo FGV) e releia o lastro na nota antes de enviar.")


# ---------------------------------------------------------------- resumo
def resumo(banco):
    def conta(chave_fn):
        d = {}
        for q in banco:
            k = chave_fn(q)
            if k is not None:
                d[k] = d.get(k, 0) + 1
        return d

    def mostra(titulo, d):
        print(f"\n{titulo}")
        for k, v in sorted(d.items(), key=lambda x: (-x[1], str(x[0]))):
            print(f"  {v:5d}  {k}")

    print(f"Total: {len(banco)} questões · {sum(q['coberta'] for q in banco)} cobertas · "
          f"{sum(q['cargo_fiscal'] for q in banco)} de cargo fiscal · {sum(q['fora'] for q in banco)} fora (outro estado)")
    mostra("Por fonte", conta(lambda q: q["fonte"]))
    mostra("Por banca", conta(lambda q: q["banca"]))
    mostra("Por matéria (sem as de outro estado)", conta(lambda q: (q["materia"] or "(sem)") if not q["fora"] else None))
    mostra("Fora (legislação de outro estado, só com --incluir-fora)", conta(lambda q: q["materia"] if q["fora"] else None))
    mostra("Por ano", conta(lambda q: q["ano"] or "?"))
    mostra("Por gabarito", conta(lambda q: q["gabarito"]))
    mostra("Sem elo com heading", conta(lambda q: "sem heading" if not q["heading"] else "com heading"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", action="store_true", help="grava .vault-meta/banco-questoes.json")
    ap.add_argument("--resumo", action="store_true")
    ap.add_argument("--buscar", action="store_true")
    ap.add_argument("--materia")
    ap.add_argument("--heading")
    ap.add_argument("--banca")
    ap.add_argument("--fiscal", action="store_true")
    ap.add_argument("--ano-min", type=int)
    ap.add_argument("--fonte", choices=["prova", "tec"])
    ap.add_argument("--nao-vista-dias", type=int)
    ap.add_argument("--limite", type=int, default=20)
    ap.add_argument("--bateria", type=int)
    ap.add_argument("--materias")
    ap.add_argument("--headings", help='com --bateria: "Nota#H1; Nota#H2" (cada tópico inclui os sub-headings)')
    ap.add_argument("--saldo", action="store_true", help="questões prontas para sortear e paradas sem heading, por matéria")
    ap.add_argument("--so-gabarito", action="store_true", help="só gabarito oficial ou confiável (/simulado)")
    ap.add_argument("--incluir-fora", action="store_true")
    ap.add_argument("--incluir-sem-lastro", action="store_true",
                    help="mantém na busca e na bateria as questões que a nota não cita (questao-compacta.tem_lastro)")
    ap.add_argument("--semente", default="0")
    a = ap.parse_args()
    banco = construir()
    if a.json:
        destino = VAULT / ".vault-meta" / "banco-questoes.json"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(json.dumps({"gerado": HOJE.isoformat(), "total": len(banco),
                                       "questoes": [publico(q) for q in banco]}, ensure_ascii=False, indent=1),
                           encoding="utf-8")
        print(f"gravado {destino.relative_to(VAULT)} ({len(banco)} questões)")
    if a.resumo:
        resumo(banco)
    if a.buscar:
        achadas = [q for q in filtrar(banco, a) if com_lastro(q, a)]
        for q in achadas[:a.limite]:
            print(linha(q) + "\n")
        print(f"{min(len(achadas), a.limite)} de {len(achadas)} que casam.")
    if a.saldo:
        saldo_materias(banco, a)
    if a.bateria and a.headings:
        bateria_topicos(banco, a.bateria, a.headings, a)
    elif a.bateria:
        escolha, quota, faltas = bateria(banco, a.bateria, a.materias, a)
        imprimir_bateria(escolha, a.bateria, quota, faltas)
    if not (a.json or a.resumo or a.buscar or a.bateria or a.saldo):
        resumo(banco)


if __name__ == "__main__":
    main()
