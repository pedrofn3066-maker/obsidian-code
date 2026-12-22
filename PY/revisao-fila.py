#!/usr/bin/env python3
"""
revisao-fila.py — a fila de revisão por tópico (heading) e por conceito, de todas as matérias de uma vez.

    python3 PY/revisao-fila.py            # grava Painel/Fila de revisão por tópico.md
    python3 PY/revisao-fila.py --texto    # só imprime, não grava
    python3 PY/revisao-fila.py --max 40   # linhas por seção (padrão 25)
    python3 PY/revisao-fila.py --hoje 2026-10-30

Não inventa critério: junta o que já existe.
  - PY/plano-dia.py: por heading, o gatilho de *Revisar* (erro recente < 70%, agenda vencida, esquecimento pelo
    `dom`) e o remédio do `erro_tipo` (reler antes, refazer sem reler, bateria curta).
  - PY/aula-fila.py: por conceito do log da /aula, o que volta hoje, as ilusões de saber (🎯 certeza e errou),
    os dominados que vencem e os reincidentes do caderno ainda sem treino.
  - PY/destravar.py: os tópicos travados (3 erros nas últimas 6 respostas), que saem de reler/refazer. O registro de
    cada lote atualiza só essa seção.
A skill /revisao lê este painel no Passo 2. O painel só lista headings e conceitos; não escreve em MATERIAS/.
"""
import argparse
import importlib.util
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "Painel" / "Fila de revisão por tópico.md"
LTE_RS = "P2 - Legislação Tributária Estadual (RS)"
VAZIA = {"P2 - Legislação Tributária Estadual (BA)"}  # sobra vazia da nota arquivada


def carregar_modulo(nome, arquivo):
    spec = importlib.util.spec_from_file_location(nome, RAIZ / "PY" / arquivo)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[nome] = mod
    spec.loader.exec_module(mod)
    return mod


pd = carregar_modulo("plano_dia", "plano-dia.py")
af = carregar_modulo("aula_fila", "aula-fila.py")
dv = carregar_modulo("destravar", "destravar.py")


def pares_do_rs():
    """Cada nota de MATERIAS/ uma vez. A LTE do RS saiu em 05/12/2026 (arquivada em Detalhes/SEFAZ RS/)."""
    return [s for s in pd.stems_materias() if s not in VAZIA and not s.endswith("(BA)") and not s.endswith("(RS)")]


def headings_de_revisar(hoje):
    """[(acao, score, nota, heading_txt, linha, razoes, peso, dom)] dos headings que o plano manda revisar/reler."""
    cadernos = pd.ler_cadernos()
    saida, avisos = [], []
    pd.adiantar_blame(pares_do_rs())  # git blame das notas em paralelo (mesmo resultado, mais rápido)
    for stem in pares_do_rs():
        try:
            unidades = pd.analisar([(stem, None)], cadernos, hoje)
        except Exception as e:  # nota sem checklist nem trackers, ou vazia
            avisos.append(f"{stem}: {type(e).__name__}")
            continue
        for u in unidades:
            r = pd.classificar(u, hoje)
            if not r or not u.heading:
                continue
            acao, score, razoes = r
            if acao not in ("revisar", "ler"):
                continue
            if acao == "ler" and not any("errou" in x for x in razoes):
                continue  # "ler" sem erro é leitura nova, não revisão
            n, i, nivel, txt = u.heading
            saida.append((acao, score, n.stem, txt.strip(), i + 1, razoes, u.peso, u.dom))
    return saida, avisos


def conceitos_da_aula(hoje):
    """Conceitos do log da /aula: (voltam, dominados_vencem, ilusoes, reincidentes)."""
    linhas = af.rv.indexar_aula()
    linhas = [r for r in linhas if not af.oculta(r["nota"])]
    conceitos = [af.avaliar(c, hoje) for c in af.agrupar(linhas)]
    venc = [c for c in conceitos if not c["dominado"] and c["venc"] <= hoje]
    voltam = [c for c in venc if c["errou_antes"]]
    dom_vencem = [c for c in conceitos if c["dominado"] and c["venc"] <= hoje]
    ilusoes = [c for c in conceitos if not c["dominado"] and any(
        r.get("conf") == "!" and r["res"] != "certa" for r in c["hist"])]
    com_aula = {(c["nota"], c["head"]) for c in conceitos}
    reinc = []
    for chave, g in af.erros_do_caderno(hoje).items():
        if af.oculta(chave[0]) or chave in com_aula or len(g["erros"]) < 2:
            continue
        reinc.append((len(g["erros"]), max(e["data"] for e in g["erros"]), g))
    reinc.sort(key=lambda x: (-x[0], -x[1].toordinal()))
    return voltam, dom_vencem, ilusoes, reinc


def link(nota, heading):
    return f"[[{nota}#{heading}]]"


def pct(p):
    return f"{p:.1f}%"


def tabela(titulo, itens, maximo):
    out = [f"## {titulo}", ""]
    if not itens:
        return out + ["Nada neste grupo hoje.", ""]
    out += ["| Tópico | Por quê | Peso | dom |", "| --- | --- | --- | --- |"]
    for acao, score, nota, head, linha, razoes, peso, dom in itens[:maximo]:
        motivo = " · ".join(razoes).replace("|", "/")
        out.append(f"| {link(nota, head)} | {motivo} | {pct(peso)} | {dom if dom is not None else '—'} |")
    if len(itens) > maximo:
        out.append(f"| _(+{len(itens) - maximo} tópico(s); rode com `--max N`)_ | | | |")
    return out + [""]


def montar(hoje, maximo):
    revisar, avisos = headings_de_revisar(hoje)
    voltam, dom_vencem, ilusoes, reinc = conceitos_da_aula(hoje)

    def classe(item):
        txt = " ".join(item[5])
        if "não releia" in txt:      # desatenção: contém "releia", mas o remédio é o contrário
            return "refazer"
        if item[0] == "ler" or "releia" in txt:
            return "reler"
        if "desatenção" in txt or "refaça questões" in txt or "bateria" in txt:
            return "refazer"
        return "esquecimento"

    sec_travas, n_travas, travados = dv.secao_fila(hoje)
    # travado sai de reler/refazer: o remédio dele é outro, e na lista dobraria
    revisar = [x for x in revisar if (af.norm(x[2]), af.norm(x[3])) not in travados]
    revisar.sort(key=lambda x: -x[1])
    reler = [x for x in revisar if classe(x) == "reler"]
    refazer = [x for x in revisar if classe(x) == "refazer"]
    esquec = [x for x in revisar if classe(x) == "esquecimento"]

    agora = datetime.now().strftime("%d/%m/%Y %H:%M")
    L = ["---", "tipo: painel", f"gerado: {agora}", "---", "",
         "# Fila de revisão por tópico", "",
         '<div class="botoes-painel">'
         '<a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=filarevisao01">🔁 Regerar a fila</a> '
         '<a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=planodia01">📅 Plano do dia</a> '
         '<a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=s1ontem01">🧠 S1 - Revisão de ontem</a>'
         '</div>', "",
         f"Gerado por `python3 PY/revisao-fila.py` em {agora}. **Não edite à mão**: a skill `/revisao` roda o script "
         "no começo e lê este painel. Cada linha é um heading ou um conceito, não a matéria inteira.", "",
         "Dois olhares juntos: o **plano do dia** (`PY/plano-dia.py`: erro recente, agenda vencida, esquecimento pelo "
         "`dom`, com o remédio do `erro_tipo`) e a **fila da /aula** (`PY/aula-fila.py`: o que volta hoje, ilusão de "
         "saber, dominados que vencem). Só as notas de MATERIAS/; RS, Santos e Bahia ficam de fora.", "",
         f"**Hoje ({hoje.strftime('%d/%m/%Y')}):** {n_travas} tópico(s) travado(s) · {len(ilusoes)} ilusão(ões) de saber · {len(reler)} tópico(s) para "
         f"reler · {len(refazer)} para refazer · {len(esquec)} por esquecimento · {len(voltam)} conceito(s) voltam "
         f"hoje · {len(dom_vencem)} dominado(s) vencem.", ""]

    L += sec_travas.rstrip("\n").split("\n") + [""]
    L += ["## 🎯 Ilusão de saber (errou com certeza) — vão primeiro", ""]
    if ilusoes:
        L += ["| Conceito | Histórico |", "| --- | --- |"]
        for c in sorted(ilusoes, key=lambda c: c["venc"]):
            L.append(f"| {link(c['nota_txt'], c['head_txt'])} — {c['texto'].replace('|', '/')} | "
                     f"{af.historico(c).replace('|', '/')} |")
        L.append("")
    else:
        L += ["Nenhuma hoje.", ""]

    L += tabela("1. Reler antes de refazer (erro de compreensão, acerto abaixo de 60% ou `desconhecimento`)", reler, maximo)
    L += tabela("2. Refazer questões (desatenção, correção já escrita ou bateria curta)", refazer, maximo)
    L += tabela("3. Esquecimento ou agenda vencida", esquec, maximo)

    L += ["## 4. Conceitos que voltam hoje (log da /aula)", ""]
    if voltam:
        por_head = defaultdict(list)
        for c in voltam:
            por_head[(c["nota_txt"], c["head_txt"])].append(c)
        ordem = sorted(por_head.items(), key=lambda kv: (-len(kv[1]), min(c["streak"] for c in kv[1])))
        for (nota, head), cs in ordem[:maximo]:
            L.append(f"### {link(nota, head)} ({len(cs)})")
            for c in sorted(cs, key=lambda c: (c["streak"], c["venc"]))[:4]:
                L.append(f"- {c['texto']} — {af.historico(c)} · ângulo sugerido: **{c['angulo_sug']}**")
            if len(cs) > 4:
                L.append(f"- _(+{len(cs) - 4} conceito(s) neste heading)_")
            L.append("")
        if len(ordem) > maximo:
            L += [f"_(+{len(ordem) - maximo} heading(s); rode com `--max N`)_", ""]
    else:
        L += ["Nenhum.", ""]

    L += ["## 5. Dominados que vencem hoje (manutenção, no máximo 1 item em cada 5)", ""]
    if dom_vencem:
        for c in sorted(dom_vencem, key=lambda c: (c["rodada"], c["venc"]))[:maximo]:
            L.append(f"- {link(c['nota_txt'], c['head_txt'])} — {c['texto']} (rodada {c['rodada'] + 1})")
        L.append("")
    else:
        L += ["Nenhum.", ""]

    L += ["## 6. Reincidentes do caderno sem nenhum treino na /aula", ""]
    if reinc:
        for n, ult, g in reinc[:maximo]:
            nota, head = g["txt"]
            L.append(f"- {link(nota, head)} — {n} erros, o último em {ult.strftime('%d/%m')}")
        L.append("")
    else:
        L += ["Nenhum.", ""]

    if avisos:
        L += ["## Avisos do script", ""] + [f"- {a}" for a in avisos] + [""]
    return "\n".join(L).rstrip("\n") + "\n"


def main():
    ap = argparse.ArgumentParser(description="Fila de revisão por tópico, de todas as matérias do RS.")
    ap.add_argument("--texto", action="store_true", help="só imprime, não grava o painel")
    ap.add_argument("--max", type=int, default=25, help="linhas por seção (padrão 25)")
    ap.add_argument("--hoje", help="AAAA-MM-DD (padrão: hoje)")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.hoje) if a.hoje else date.today()
    texto = montar(hoje, a.max)
    if a.texto:
        print(texto)
        return
    SAIDA.write_text(texto, encoding="utf-8")
    print(f"Gravado: {SAIDA.relative_to(RAIZ)} ({len(texto.splitlines())} linhas)")


if __name__ == "__main__":
    main()
