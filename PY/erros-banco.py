#!/usr/bin/env python3
"""
Banco de erros: transforma cada entrada dos cadernos Erradas/ERRO *.md (os callouts
`[!question]-` de "💭 Dúvidas respondidas") numa nota com propriedades em
Erradas/Banco/, que o Erradas/Banco.base junta numa tabela filtrável
(por matéria, por heading, ilusões de saber, ainda errando, reincidentes).

    python3 PY/erros-banco.py            # regera o banco
    python3 PY/erros-banco.py --dry      # só mostra o que faria (e o resumo)
    python3 PY/erros-banco.py --hoje 2026-12-04 --out <pasta>   # teste

Mesmo molde do PY/pontos-banco.py: a fonte continua sendo o caderno de erros (e o
log da /aula em Questoes/Aula/); as notas do Banco são derivadas, não edite à mão
(regerar sobrescreve). O PY/aula-registrar.py regera no fim de cada lote. Nunca apaga nada: nota do Banco cuja entrada sumiu da fonte
só é listada no fim.

De onde vem cada propriedade (nada é inventado; o que a fonte não traz fica vazio):
  data, hora      cabeçalho `📅 DD/MM/AAAA` do bloco do dia e título do callout
  materia         nome do caderno (ERRO <MATÉRIA>), que é estável; o rótulo do título varia
  origem, banca, id_tec, tema   título do callout ("DD/MM HH:MM · Matéria · fonte — tema")
  marquei, gab    linha "**Marquei:** X · **Gabarito:** Y" (quando existe)
  heading, nota, secao   primeiro wikilink [[Nota#Heading]] da entrada
  conceito, conf, nivel, lote   linha `errada` do log da /aula que aponta para este caderno
                  no mesmo dia e heading (só para erros da /aula, /slot, /revisao, /caderno...)
  causa           a coluna Causa do log da /aula (desde 04/12/2026: `não sabia`, `desatenção`,
                  `exceção` ou `ilusão de saber`); sem ela, `ilusão de saber` (errou marcando `!`)
                  ou `chute` (errou marcando `?`); vazio quando nada disso existe.
  situacao        pelo conceito do log, com a mesma regra da fila (avaliar do PY/aula-fila.py):
                  `dominado`, `acertou depois` (1+ dia de acerto desde o último erro) ou
                  `ainda errando`. Erro sem conceito no log (TEC, prova, dúvida):
                  `acertou o heading depois` se há item certo da /aula no mesmo heading
                  depois da data do erro, senão `sem retreino`.
  volta_em        data em que o conceito volta na fila (só com conceito no log)
  erros_heading   quantas entradas do caderno de erros apontam para o mesmo heading (reincidência)
"""
import argparse
import importlib.util
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "PY"))

_spec = importlib.util.spec_from_file_location("aula_fila", RAIZ / "PY" / "aula-fila.py")
af = importlib.util.module_from_spec(_spec)
sys.modules["aula_fila"] = af
_spec.loader.exec_module(af)
rv = af.rv
norm = rv.norm

ORIGENS = [  # (padrão no texto da fonte, origem) — o primeiro que casar vale
    (r"/aula\b", "aula"), (r"/slot\b", "slot"), (r"/revis[aã]o\b", "revisao"),
    (r"/caderno\b", "caderno"), (r"/simulado\b", "simulado"), (r"/v[eé]spera\b", "vespera"),
    (r"/treino\b", "treino"), (r"questflow", "questflow"), (r"/tutor\b", "tutor"),
]
# origem sem skill no título: `treino` (item ilustrativo), `tec` (tem #id do TEC),
# `questao real` (banca e ano, sem id) ou `outro`.
CAUSA_TXT = {"desconhecimento": "não sabia", "desatencao": "desatenção", "excecao": "exceção",
             "confianca": "ilusão de saber"}
BANCAS = ["FCC", "CEBRASPE", "CESPE", "FGV", "VUNESP", "IBAM", "FUNDATEC", "FADESP", "ESAF", "Inéditas"]


def yq(t):
    return '"' + str(t).replace("\\", "\\\\").replace('"', '\\"') + '"'


def origem_de(fonte, titulo):
    baixa = titulo.lower()
    for pad, nome in ORIGENS:
        if re.search(pad, baixa):
            return nome
    if "item ilustrativo" in baixa:
        return "treino"
    if re.search(r"#\d{6,}", titulo):
        return "tec"
    if re.search(r"\b(19|20)\d{2}\b", fonte):
        return "questao real"
    return "outro"


def banca_de(titulo):
    if "item ilustrativo" in titulo or "sem lastro de prova" in titulo:
        return ""
    for b in BANCAS:
        if re.search(rf"\b{re.escape(b)}\b", titulo, re.I):
            return "CEBRASPE" if b.upper() == "CESPE" else b
    return ""


def ler_cadernos(pasta):
    """Uma entrada por callout [!question]-, com a data do bloco [!calendar] que a contém."""
    saida = []
    for f in sorted(pasta.glob("ERRO *.md")):
        dia_bloco = None
        atual = None
        for l in f.read_text(encoding="utf-8").split("\n"):
            mc = re.match(r"^>\s*\[!calendar\][-+]?\s*📅\s*(\d{2})/(\d{2})/(\d{4})", l)
            if mc:
                dia_bloco = date(int(mc.group(3)), int(mc.group(2)), int(mc.group(1)))
                atual = None
                continue
            if not l.startswith(">"):
                atual = None
                continue
            sem = re.sub(r"^(?:>\s*)+", "", l)
            m = re.match(r"^\[!question\][-+]?\s*(\d{2})/(\d{2})\b(.*)", sem)
            if m:
                d, mes, resto = int(m.group(1)), int(m.group(2)), m.group(3)
                if dia_bloco and (dia_bloco.day, dia_bloco.month) == (d, mes):
                    dt = dia_bloco
                else:  # entrada fora do bloco do próprio dia: ano do bloco, ou 2026
                    dt = date(dia_bloco.year if dia_bloco else 2026, mes, d)
                hm = re.match(r"\s*(\d{1,2}:\d{2})", resto)
                partes = [p.strip() for p in resto.split("·")]
                materia = partes[1] if len(partes) > 2 else ""
                fonte_tema = "·".join(resto.split("·")[2:]) if len(partes) > 2 else resto
                # a fonte termina no parêntese que traz "sem lastro de prova", o #id do TEC ou o ano;
                # o tema é o que vem depois do travessão seguinte (a fonte pode ter travessão também)
                mf = re.match(r"^(.*?\([^()]*?(?:sem lastro de prova|#\d{6,}|\b(?:19|20)\d{2}\b)[^()]*\))\s*—\s*(.*)$",
                              fonte_tema.strip())
                if mf:
                    fonte, tema = mf.group(1).strip(), mf.group(2).strip()
                else:
                    fonte, _, tema = (x.strip() for x in fonte_tema.partition("—"))
                idt = re.search(r"#(\d{6,})", fonte_tema)
                atual = {"arq": f.stem, "data": dt, "hora": hm.group(1) if hm else "",
                         "materia": re.sub(r"^ERRO (P[12] - )?", "", f.stem), "rotulo": rv.limpa(materia, 80), "fonte": rv.limpa(fonte, 200),
                         "tema": rv.limpa(tema, 240), "origem": origem_de(fonte, resto),
                         "banca": banca_de(fonte), "id_tec": idt.group(1) if idt else "",
                         "marquei": "", "gab": "", "links": []}
                saida.append(atual)
                continue
            if atual is None:
                continue
            mm = re.search(r"\*\*Marquei:\*\*\s*(.+?)\s*·\s*\*\*Gabarito:\*\*\s*(.+)$", sem)
            if mm and not atual["gab"]:
                atual["marquei"] = rv.limpa(re.sub(r"[🟥🟩]\s*", "", mm.group(1)), 40)
                atual["gab"] = rv.limpa(re.sub(r"[🟥🟩]\s*", "", mm.group(2)), 40)
            for nota, head in re.findall(r"\[\[([^\]#|]+)#([^\]|]+)", sem):
                if not nota.strip().startswith("ERRO "):
                    atual["links"].append((nota.strip(), head.strip()))
    return saida


def indexar_log(hoje):
    """Linhas do log da /aula com o conceito avaliado (mesma regra da fila) pendurado em cada linha."""
    linhas = rv.indexar_aula()
    # coluna Caderno e Nível não vêm do indexar_aula: relê só essas duas, na mesma ordem
    extra = []
    for f in sorted(rv.AULA.glob("*.md")):
        col = None
        for l in f.read_text(encoding="utf-8").split("\n"):
            if not l.lstrip().startswith("|"):
                continue
            cel = [c.strip() for c in l.strip().strip("|").split("|")]
            nomes = [norm(c) for c in cel]
            if "resultado" in nomes and "heading" in nomes:
                col = {n: i for i, n in enumerate(nomes)}
                continue
            i_res = (col or {}).get("resultado", 6)
            if len(cel) <= i_res or cel[i_res].lower() not in rv.RESULTADOS_AULA:
                continue
            if not re.search(r"\[\[([^\]#|]+)#([^\]|]+)", cel[(col or {}).get("heading", 1)]):
                continue

            def cell(nome):
                j = (col or {}).get(nome, -1)
                return cel[j] if 0 <= j < len(cel) else ""
            extra.append({"caderno": cell("caderno"), "nivel": cell("nivel"), "causa_log": cell("causa")})
    if len(extra) == len(linhas):
        for r, x in zip(linhas, extra):
            r.update(x)
    for c in af.agrupar(linhas):
        af.avaliar(c, hoje)
        for r in c["hist"]:
            r["_conceito"] = c
    return linhas


def casar(e, linhas_dia):
    """Linha errada do log que gerou esta entrada: mesmo dia, mesmo caderno, mesmo heading; desempata
    pelo texto do conceito mais parecido com o tema."""
    alvo_arq = norm(e["arq"])
    heads = {(norm(n), norm(h)) for n, h in e["links"]}
    cands = [r for r in linhas_dia
             if r["res"] != "certa" and alvo_arq in norm(r.get("caderno", ""))
             and (r["nota"], r["head"]) in heads]
    if not cands:
        return None
    tn = norm(e["tema"])
    return max(cands, key=lambda r: af.SequenceMatcher(None, norm(r["conceito"]), tn).ratio())


def situacao(e, r, linhas):
    if r is not None:
        c = r["_conceito"]
        if c["dominado"]:
            return "dominado", c["venc"]
        if c["streak"] >= 1:
            return "acertou depois", c["venc"]
        return "ainda errando", c["venc"]
    heads = {(norm(n), norm(h)) for n, h in e["links"]}
    depois = [x for x in linhas if (x["nota"], x["head"]) in heads and x["res"] == "certa"
              and af.data_do_arquivo(x["arq"], e["data"]) > e["data"]]
    return ("acertou o heading depois" if depois else "sem retreino"), None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(RAIZ / "Erradas"))
    ap.add_argument("--out", default=str(RAIZ / "Erradas/Banco"))
    ap.add_argument("--hoje", default=None)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.hoje) if a.hoje else date.today()
    src, out = Path(a.src), Path(a.out)

    entradas = ler_cadernos(src)
    linhas = indexar_log(hoje)
    por_dia = {}
    for r in linhas:
        por_dia.setdefault(r["arq"][:10], []).append(r)
    por_heading = Counter((norm(e["links"][0][0]), norm(e["links"][0][1])) for e in entradas if e["links"])

    seq = Counter()
    usados = set()
    escritos = set()
    resumo = Counter()
    mudou = 0
    for e in sorted(entradas, key=lambda x: (x["arq"], x["data"], x["hora"])):
        seq[(e["arq"], e["data"])] += 1
        nome = f"{e['data'].isoformat()} {e['arq'][5:]} {seq[(e['arq'], e['data'])]:02d}"
        cand = [r for r in por_dia.get(e["data"].isoformat(), []) if id(r) not in usados]
        r = casar(e, cand)
        if r is not None:
            usados.add(id(r))
        sit, volta = situacao(e, r, linhas)
        conf = (r or {}).get("conf", "")
        causa = (CAUSA_TXT.get((r or {}).get("causa_log", ""), "")
                 or {"!": "ilusão de saber", "?": "chute"}.get(conf, ""))
        nota, secao = e["links"][0] if e["links"] else ("", "")
        head = f"[[{nota}#{secao}]]" if nota else ""
        resumo[sit] += 1
        if causa:
            resumo[causa] += 1
        corpo = [
            "---",
            "tipo: erro-banco",
            f"data: {e['data'].isoformat()}",
            f"hora: {yq(e['hora'])}",
            f"materia: {yq(e['materia'])}",
            f"caderno: {yq('[[' + e['arq'] + ']]')}",
            f"origem: {e['origem']}",
            f"banca: {yq(e['banca'])}",
            f"id_tec: {yq(e['id_tec'])}",
            f"tema: {yq(e['tema'])}",
            f"marquei: {yq(e['marquei'])}",
            f"gab: {yq(e['gab'])}",
            f"heading: {yq(head)}",
            f"nota: {yq(nota)}",
            f"secao: {yq(secao)}",
            f"conceito: {yq((r or {}).get('conceito', ''))}",
            f"conf: {yq(conf)}",
            f"causa: {yq(causa)}",
            f"nivel: {yq((r or {}).get('nivel', ''))}",
            f"lote: {yq((r or {}).get('lote', ''))}",
            f"situacao: {sit}",
            f"volta_em: {volta.isoformat() if volta else ''}",
            f"erros_heading: {por_heading.get((norm(nota), norm(secao)), 0) if nota else 0}",
            "---",
            f"# {e['tema'] or nome}",
            "",
            f"Errei em {e['data'].strftime('%d/%m/%Y')}" + (f" às {e['hora']}" if e["hora"] else "")
            + (f" · marquei {e['marquei']}, gabarito {e['gab']}" if e["gab"] else "") + ".",
            "",
            f"Fonte: {e['fonte']}" if e["fonte"] else "",
            "",
            f"Na matéria: {head}" if head else "Sem heading linkado na entrada.",
            "",
            f"Entrada completa (enunciado e explicação): [[{e['arq']}]], bloco de {e['data'].strftime('%d/%m/%Y')}.",
            "",
        ]
        escritos.add(nome + ".md")
        if not a.dry:
            out.mkdir(parents=True, exist_ok=True)
            alvo, novo = out / f"{nome}.md", "\n".join(corpo)
            # só regrava o que mudou: o Obsidian não reindexa 1.600 notas a cada lote
            if not alvo.exists() or alvo.read_text(encoding="utf-8") != novo:
                alvo.write_text(novo, encoding="utf-8")
                mudou += 1

    sobras = sorted(p.name for p in out.glob("*.md") if p.name not in escritos) if out.exists() else []
    acao = "faria" if a.dry else "gravou"
    print(f"{acao} {len(escritos)} erros de {len({e['arq'] for e in entradas})} cadernos em {out}"
          + ("" if a.dry else f" ({mudou} nota(s) nova(s) ou mudada(s))"))
    print(f"  casados com o log da /aula: {len(usados)}")
    print("  " + " · ".join(f"{k}: {v}" for k, v in resumo.most_common()))
    if sobras:
        print(f"{len(sobras)} nota(s) no Banco sem entrada na fonte (não apaguei):")
        for s in sobras:
            print("  ", s)


if __name__ == "__main__":
    sys.exit(main())
