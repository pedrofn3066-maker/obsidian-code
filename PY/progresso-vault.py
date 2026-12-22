#!/usr/bin/env python3
"""
progresso-vault.py — fotografia do que já foi visto no cofre, o que falta e quanto tempo leva.

    python3 PY/progresso-vault.py                 # resumo no terminal
    python3 PY/progresso-vault.py --json SAIDA    # grava os dados (JSON) para o painel gráfico
    python3 PY/progresso-vault.py --data 2026-11-02

Com --json também grava uma linha por dia em Detalhes/Painel/Histórico do progresso.md (rodar de novo no
mesmo dia troca a linha do dia, não duplica). É o registro do painel ao longo do tempo; não edite à mão.

Reaproveita a lógica de PY/plano-dia.py (mesmo checklist, mesmo casamento de heading e de caderno,
mesma classificação), então o número daqui bate com o que o Plano do dia recomenda. Só lê.

Estado de cada tópico (a ação que o plano-dia mandaria):
  nao_visto  — "ler": heading sem conteúdo escrito e sem teste recente
  sem_teste  — "questoes": lido, mas nunca testado (ou conteúdo novo depois do último caderno)
  revisar    — "revisar": errou, revisão agendada vencida ou intervalo por dom estourado
  em_dia     — nenhuma ação pendente

Tempo: usa MIN_ACAO do plano-dia (ler 20, questões 25, revisar 12 min), que o próprio script marca
como ESTIMATIVA. A "volta completa" assume 12 min por tópico (revisão) em tudo que já tem conteúdo e
20 min de leitura nos que não têm.
"""
import argparse
import importlib.util
import json
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
HISTORICO = RAIZ / "Detalhes" / "Painel" / "Histórico do progresso.md"
CAB_HIST = """---
tipo: painel
---
# Histórico do progresso

Uma linha por atualização do painel [Progresso do Nexus](https://claude.ai/artifact/6Gf6nFPVSjm5NCjZu71nfA),
gravada pelo `PY/progresso-vault.py --json` (\"atualiza o painel\"). Não edite à mão: rodar de novo no mesmo dia
troca a linha do dia. *Em dia (peso)* soma a importância dos tópicos em dia (peso do tópico na matéria × peso da
matéria no edital), em % do cofre inteiro. Desde 21/12/2026 o capítulo que tem subtópicos não conta como tópico:
parte da queda de *Tópicos* e de *Sem teste* depois dessa data é só isso.

| Data | Notas | Tópicos | Em dia | A revisar | Sem teste | Não visto | Em dia (%) | Em dia (peso) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
"""
spec = importlib.util.spec_from_file_location("plano_dia", RAIZ / "PY" / "plano-dia.py")
pd = importlib.util.module_from_spec(spec)
sys.modules["plano_dia"] = pd
spec.loader.exec_module(pd)

NOTA_RS = "P2 - Legislação Tributária Estadual (RS)"
ESTADO = {"ler": "nao_visto", "questoes": "sem_teste", "revisar": "revisar", None: "em_dia"}


def palavras_novas(u, vistas):
    """Palavras das linhas do heading do tópico que nenhum tópico anterior da mesma nota já contou."""
    if not u.heading:
        return 0
    n, i, nivel, _ = u.heading
    usadas = vistas.setdefault(n.stem, set())
    total = 0
    for j in n.escopo(i, nivel):
        if j in usadas:
            continue
        usadas.add(j)
        if pd.substantiva(n.linhas[j]):
            total += len(n.linhas[j].split())
    return total


def grupos():
    """Cada matéria do edital; as 4 notas de Fluência de Dados dividem um só checklist e contam uma vez."""
    fluencia = [s for s, _ in pd.FLUENCIA]
    stems = [s for s in pd.stems_materias() if s not in fluencia]
    if pd.existe_nota(NOTA_RS) and NOTA_RS not in stems:
        stems.append(NOTA_RS)
    out = [(s, [(s, None)], s) for s in stems]
    out.append(("P2 - Fluência de Dados", list(pd.FLUENCIA), fluencia[0]))
    return out


def coletar(hoje):
    cadernos = pd.ler_cadernos()
    materias = []
    for nome, pares, ref in grupos():
        try:
            nota = pd.carregar(ref)
            unidades = pd.analisar(pares, cadernos, hoje)
        except Exception as e:  # nota sem checklist legível não derruba o painel
            print(f"aviso: {nome}: {e}", file=sys.stderr)
            continue
        if not unidades:
            continue
        soma = sum(u.peso for u in unidades) or 1
        vistas = {}
        topicos = []
        for u in unidades:
            if u.filhos:
                continue  # capítulo: contam os subtópicos dele (desde 21/12/2026)
            r = pd.classificar(u, hoje)
            acao, score, razoes = r if r else (None, 0.0, [])
            ult = u.ultimo_teste()
            topicos.append({
                "materia": nome,
                "topico": u.topico,
                "peso_pct": round(u.peso / soma * 100, 2),   # % do tópico dentro da matéria (checklist VINTEUM, renormalizado a 100)
                "dom": u.dom,
                "linhas": u.conteudo,
                "palavras": palavras_novas(u, vistas),
                "escrito_ate": u.escrito_ult.isoformat() if u.escrito_ult else None,
                "ultimo_teste": ult.isoformat() if ult else None,
                "testes": len(u.ocorrencias),
                "estado": ESTADO[acao],
                "motivo": razoes[0] if razoes else "",
            })
        materias.append({"nota": nome, "peso_nota": nota.peso, "topicos": topicos})
    return materias


def resumo(materias, hoje):
    """imp = importância do tópico em % do cofre inteiro (peso do tópico na matéria × peso da matéria no edital)."""
    total = sum(t["peso_pct"] * m["peso_nota"] for m in materias for t in m["topicos"]) or 1
    for m in materias:
        for t in m["topicos"]:
            t["imp"] = round(t["peso_pct"] * m["peso_nota"] / total * 100, 3)
    return materias


def gravar_historico(hoje, materias, por):
    """Upsert da linha do dia na tabela do Histórico do progresso (ordem por data, mais nova no fim)."""
    n = sum(por.values()) or 1
    imp = sum(t["imp"] for m in materias for t in m["topicos"] if t["estado"] == "em_dia")
    pct = lambda x: f"{x:.1f}".replace(".", ",") + "%"
    linha = (f"| {hoje.strftime('%d/%m/%Y')} | {len(materias)} | {n} | {por.get('em_dia', 0)} | {por.get('revisar', 0)} | "
             f"{por.get('sem_teste', 0)} | {por.get('nao_visto', 0)} | {pct(por.get('em_dia', 0) / n * 100)} | {pct(imp)} |")
    txt = HISTORICO.read_text(encoding="utf-8") if HISTORICO.exists() else CAB_HIST
    cab, _, corpo = txt.partition("| --- | --- | --- | --- | --- | --- | --- | --- | --- |\n")
    linhas = [l for l in corpo.splitlines() if l.startswith("| ") and not l.startswith(f"| {hoje.strftime('%d/%m/%Y')} ")]
    linhas.append(linha)
    linhas.sort(key=lambda l: date(*map(int, reversed(l[2:12].split("/")))))
    HISTORICO.parent.mkdir(parents=True, exist_ok=True)
    HISTORICO.write_text(cab + "| --- | --- | --- | --- | --- | --- | --- | --- | --- |\n" + "\n".join(linhas) + "\n",
                         encoding="utf-8")
    print(f"histórico: {HISTORICO.relative_to(RAIZ)}")


def main():
    ap = argparse.ArgumentParser(description="Progresso do cofre")
    ap.add_argument("--data")
    ap.add_argument("--json", metavar="SAIDA")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.data) if a.data else date.today()
    materias = resumo(coletar(hoje), hoje)
    n = sum(len(m["topicos"]) for m in materias)
    por = {}
    for m in materias:
        for t in m["topicos"]:
            por[t["estado"]] = por.get(t["estado"], 0) + 1
    print(f"{hoje} · {len(materias)} notas · {n} tópicos · {por}")
    if a.json:
        Path(a.json).write_text(json.dumps({"data": hoje.isoformat(), "materias": materias},
                                           ensure_ascii=False, indent=1), encoding="utf-8")
        # arquivo que o painel "Progresso do Nexus" lê: uma linha por tópico, com situação em texto e peso da matéria
        txt = {"em_dia": "Em dia", "revisar": "A revisar", "sem_teste": "Lido sem teste", "nao_visto": "Não visto"}
        linhas = [dict(t, estado_txt=txt[t["estado"]], peso_materia=m["peso_nota"])
                  for m in materias for t in m["topicos"]]
        Path(a.json).with_name("nexus-topicos.json").write_text(json.dumps(linhas, ensure_ascii=False), encoding="utf-8")
        print(f"gravado: {a.json}")
        gravar_historico(hoje, materias, por)


if __name__ == "__main__":
    main()
