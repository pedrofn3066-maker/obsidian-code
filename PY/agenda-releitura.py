#!/usr/bin/env python3
"""
agenda-releitura.py — grava Painel/Agenda de releitura.md: quando reler cada nota de MATERIAS/ e SEFAZ RS/
e em que ordem (desde 31/10/2026; antes era um bloco dataviewjs na própria nota).

    python3 PY/agenda-releitura.py          # grava a nota
    python3 PY/agenda-releitura.py --seco   # só imprime

Intervalo: a escada única de PY/espacamento.py, pelo acerto suavizado da nota nos últimos 30 dias (o mesmo
número do Fechamento da semana, que no PY/analise-backtest.py previu melhor que as alternativas).
Contagem: a partir de `revisado:` no frontmatter da nota (a última releitura de verdade); sem ele, a
partir do último treino da nota (/aula ou caderno do TEC), marcado como tal.
Ordem: vencidas primeiro, e entre elas o maior ganho potencial do bloco.
"""
import argparse
import importlib.util
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import espacamento as esp  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
NOTA = RAIZ / "Painel" / "Agenda de releitura.md"
PASTAS = [RAIZ / "MATERIAS"]  # RS arquivado em Detalhes/ (05/12/2026)


def _mod(nome, arq):
    spec = importlib.util.spec_from_file_location(nome, RAIZ / "PY" / arq)
    m = importlib.util.module_from_spec(spec)
    sys.modules[nome] = m
    spec.loader.exec_module(m)
    return m


def frontmatter(path):
    m = re.match(r"---\n(.*?)\n---", path.read_text(encoding="utf-8"), re.S)
    fm = {}
    for l in (m.group(1).split("\n") if m else []):
        k, _, v = l.partition(":")
        fm[k.strip()] = v.strip().strip('"')
    return fm


def ultimo_treino(fs, af, hoje):
    """stem -> data do último treino: cadernos do Diario (pelos pares) e itens do log da /aula."""
    ult = {}
    for c in fs.pd.ler_cadernos():
        if c.data and c.data <= hoje:
            for s, _ in c.pares:
                ult[s] = max(ult.get(s, c.data), c.data)
    por_norm = {}
    for r in af.rv.indexar_aula():
        d = af.data_do_arquivo(r["arq"], hoje)
        por_norm[r["nota"]] = max(por_norm.get(r["nota"], d), d)
    return ult, por_norm


def montar(hoje):
    fs = _mod("fechamento_semana", "fechamento-semana.py")
    af = _mod("aula_fila", "aula-fila.py")
    _, _, por_bloco, notas, _, _, _ = fs.calcular(hoje)
    ult, ult_aula = ultimo_treino(fs, af, hoje)

    linhas = []
    for pasta in PASTAS:
        for f in sorted(pasta.glob("*.md")):
            fm = frontmatter(f)
            bloco = fm.get("bloco")
            if not bloco or f.stem.startswith("MOC"):
                continue
            n, b = notas.get(f.stem), por_bloco.get(bloco)
            if n and n["questoes"]:
                acerto, base = n["acerto"], f"{n['questoes']}q da nota"
            elif b and b["questoes"]:
                acerto, base = b["acerto"], "média do bloco"
            else:
                acerto, base = None, "sem dados"
            dias = esp.dias(esp.nivel_por_acerto(acerto))
            try:
                revisado = date.fromisoformat(fm.get("revisado", "")[:10])
            except ValueError:
                revisado = None
            treino = max([d for d in (ult.get(f.stem), ult_aula.get(af.norm(f.stem))) if d], default=None)
            desde, origem = (revisado, "releitura") if revisado else (treino, "treino") if treino else (None, "")
            if desde:
                atraso = (hoje - (desde + timedelta(days=dias))).days
                situacao = (f"vencida há {atraso}d" if atraso > 0 else "vence hoje" if atraso == 0
                            else "vence em breve" if atraso > -3 else "em dia")
            else:
                atraso, situacao = 10 ** 4, "nunca testada nem relida"
            linhas.append({"nota": f.stem, "bloco": bloco, "acerto": acerto, "base": base, "dias": dias,
                           "desde": desde, "origem": origem, "atraso": atraso, "situacao": situacao,
                           "ganho": b["ganho"] if b else 0.0})
    # vencidas (e nunca vistas) primeiro, pelo ganho; depois as em dia, da que vence antes para a que vence depois
    linhas.sort(key=lambda x: (x["atraso"] < 0, -x["ganho"] if x["atraso"] >= 0 else -x["atraso"], -x["atraso"]))
    return linhas


def render(linhas, hoje):
    esc = esp.ESCADA
    L = ["---", "tipo: painel", "gerado-por: PY/agenda-releitura.py", "---", "",
         "# Agenda de releitura", "",
         "Diz **quando** reler cada nota e **em que ordem**. Gerada por `PY/agenda-releitura.py` "
         f"em {datetime.now():%d/%m/%Y %H:%M}; **não edite à mão** (rode o script de novo).", "",
         "- **Intervalo:** pelo acerto da nota nos últimos 30 dias (suavizado para a média do bloco, o mesmo "
         "número do [[Fechamento da semana]]), na escada única de `PY/espacamento.py`, a mesma do "
         "[[Plano do dia]] e da fila da `/aula`.",
         "- **Contagem:** a partir de `revisado:` no frontmatter (a última releitura de verdade). Nota sem "
         "`revisado` conta do **último treino** (/aula ou caderno), e a coluna Desde mostra isso.",
         "- **Ordem:** vencidas primeiro; entre elas, o maior ganho potencial do bloco.", "",
         "| Nota | Bloco | Acerto (30d) | Reler a cada | Desde | Situação | Ganho do bloco |",
         "| --- | --- | --- | --- | --- | --- | --- |"]
    for x in linhas:
        ac = "sem dados" if x["acerto"] is None else f"{x['acerto'] * 100:.0f}% ({x['base']})"
        desde = f"{x['desde']:%d/%m} ({x['origem']})" if x["desde"] else "—"
        ganho = f"{x['ganho']:.1f}".replace(".", ",")
        L.append(f"| [[{x['nota']}]] | {x['bloco']} | {ac} | {x['dias']}d | {desde} | {x['situacao']} | {ganho} |")
    L += ["", "## A escada de intervalos", "",
          "| Acerto da nota | Reler em |", "| --- | --- |",
          f"| abaixo de 50% | {esp.dias(esp.nivel_por_acerto(0.4))} dias |",
          f"| 50% a 64% | {esp.dias(esp.nivel_por_acerto(0.6))} dias |",
          f"| 65% a 74% | {esp.dias(esp.nivel_por_acerto(0.7))} dias |",
          f"| 75% a 84% | {esp.dias(esp.nivel_por_acerto(0.8))} dias |",
          f"| 85% ou mais | {esp.dias(esp.nivel_por_acerto(0.9))} dias |",
          f"| sem dados | {esp.dias(esp.nivel_por_acerto(None))} dias |", "",
          f"Escada única ({' · '.join(f'{d}d' for d in esc)}): os números são convenção, não schedule validado. "
          "O princípio (intervalos que crescem com o domínio) é o do efeito de espaçamento.", "",
          "## Dicas de revisão que mudam o rendimento", "",
          "**Releitura é o gesto mais fraco.** Primeiro tente recuperar de memória o que a nota diz; só depois "
          "abra. Abrir direto é reconhecimento, não recuperação.", "",
          "**Nota sem dados é prioridade escondida.** Material estudado e nunca testado recebe intervalo curto "
          "de propósito: não saber se domina é pior que saber que não domina.", "",
          "**Não atualize `revisado` por edição cosmética.** O campo mede esquecimento. Se virar carimbo de "
          "\"mexi no arquivo\", a agenda passa a mentir.", ""]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="Gera a Agenda de releitura")
    ap.add_argument("--seco", action="store_true", help="só imprime, não grava")
    ap.add_argument("--data", help="AAAA-MM-DD (padrão: hoje)")
    args = ap.parse_args()
    hoje = date.fromisoformat(args.data) if args.data else date.today()
    txt = render(montar(hoje), hoje)
    if args.seco:
        print(txt)
    else:
        NOTA.write_text(txt, encoding="utf-8")
        print(f"Gravado: {NOTA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
