#!/usr/bin/env python3
"""
aula-diario.py — leva o log da /aula (Questoes/Aula/AAAA-MM-DD.md) para o Diario, para que os itens
feitos na /aula contem como questões feitas (Plano do dia, Ganho potencial, Fila de reforço etc. leem
o Diario).

    python3 PY/aula-diario.py                    # dia de hoje
    python3 PY/aula-diario.py 2026-10-14         # um dia
    python3 PY/aula-diario.py --todos            # todos os logs de Questoes/Aula/
    python3 PY/aula-diario.py --dry ...          # só mostra o que gravaria

Regras:
  - Uma nota por (dia, matéria): `Questoes/Diario/AAAA-MM-DD <Matéria> (aula).md`. A matéria vem da nota
    do heading (`P2 - Direito Tributário` -> `Direito Tributário`) e o bloco, do frontmatter dela.
  - `total` = itens do dia na matéria; `acertos` = só `certa` (`certa-motivo-errado` e `errada` contam
    como erro, porque o motivo errado é lacuna).
  - `assuntos` = os headings treinados; em `## Erros a revisar`, cada heading com erro vira
    `- Heading — acertos/total`, o formato que o plano-dia.py lê.
  - `origem: aula`; `banca` = IBAM, FCC ou mista (drill não conta como banca).
  - `tempo_min` = soma da coluna `Seg` do log (desde 04/12/2026, o aula-registrar.py grava o tempo de cada
    lote dividido pelos itens quando o lote traz `inicio`). Sem `Seg` no dia, fica o valor que já estava.
  - `erro_tipo` = causa mais frequente da coluna `Causa` do log nos erros da matéria no dia (desde
    04/12/2026; `confianca` conta como `desconhecimento`, empate fica com `desconhecimento`). Sem causa
    no log, fica o valor que já estava. Os contadores do QuestFlow (`erros_*`) não são gravados aqui,
    para as notas da /aula não entrarem no painel Lacunas.
  - Idempotente: regera a nota a partir do log. Preserva `slot`, `tempo_min` (quando o log não tem tempo),
    `erro_tipo` e `tec` se o Pedro já os tiver preenchido. Linhas repetidas (mesmo lote, heading e conceito) contam uma vez.
  - Lote `TEC…` (PY/tec-log.py, turno de caderno do TEC) não entra na soma: conta pela nota do PY/qf-diario.py.
  - Nunca toca em notas do TEC (`origem: TEC (importado)`), só nas que terminam em ` (aula).md`.
"""
import argparse
import re
import sys
import unicodedata
from collections import OrderedDict
from datetime import date
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
AULA = VAULT / "Questoes" / "Aula"
DIARIO = VAULT / "Questoes" / "Diario"
PASTAS_NOTAS = [VAULT / "MATERIAS", VAULT / "LTM ISS SANTOS", VAULT / "Detalhes" / "SEFAZ RS"]
PRESERVAR = ("slot", "tempo_min", "erro_tipo", "tec")
CAUSA_ERRO_TIPO = {"desconhecimento": "desconhecimento", "confianca": "desconhecimento",
                   "desatencao": "desatencao", "excecao": "excecao"}

RE_LINK = re.compile(r"\[\[([^\]#|]+)(?:#([^\]|]+))?(?:\|[^\]]*)?\]\]")


def nfc(s):
    return unicodedata.normalize("NFC", s)


def celulas(l):
    s = l.strip()
    return [c.strip() for c in s.strip("|").split("|")] if s.startswith("|") else None


def ler_log(path):
    """Linhas do log como dicts (chaves = cabeçalho normalizado). Dedup por (lote, heading, conceito)."""
    linhas = nfc(path.read_text(encoding="utf-8")).split("\n")
    cab, rows, vistos = None, [], set()
    for l in linhas:
        c = celulas(l)
        if not c:
            continue
        if cab is None:
            if c and c[0].lower() == "lote":
                cab = [x.lower() for x in c]
            continue
        if set("".join(c)) <= set("-: "):
            continue
        if len(c) < len(cab):
            continue
        r = dict(zip(cab, c))
        chave = (r.get("lote"), r.get("heading"), r.get("conceito"))
        if chave in vistos:
            continue
        vistos.add(chave)
        rows.append(r)
    return rows


def achar_nota(stem):
    for p in PASTAS_NOTAS:
        f = p / f"{stem}.md"
        if f.exists():
            return f
        for g in p.glob("*.md"):  # nomes em NFD no disco
            if nfc(g.stem) == nfc(stem):
                return g
    return None


def bloco_da_nota(stem):
    f = achar_nota(stem)
    if not f:
        return ""
    for l in f.read_text(encoding="utf-8").split("\n")[1:15]:
        if l.strip() == "---":
            break
        m = re.match(r"^bloco:\s*(.*)$", l)
        if m:
            return m.group(1).strip().strip("\"'")
    return ""


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def limpa(s):
    return s.replace(" — ", " - ").strip()


def campos_existentes(path):
    out = {}
    if not path.exists():
        return out
    ls = path.read_text(encoding="utf-8").split("\n")
    if ls and ls[0].strip() == "---":
        for l in ls[1:]:
            if l.strip() == "---":
                break
            m = re.match(r"^(\w+):\s*(.*)$", l)
            if m and m.group(1) in PRESERVAR and m.group(2).strip():
                out[m.group(1)] = m.group(2).strip()
    return out


def gerar(dia, rows):
    """Devolve [(caminho, texto)] — uma nota por matéria do dia."""
    por_materia = OrderedDict()
    for r in rows:
        if r.get("lote", "").startswith("TEC"):  # turno do TEC: já tem nota própria do qf-diario.py
            continue
        m = RE_LINK.search(r.get("heading", ""))
        if not m:
            continue
        stem, heading = m.group(1).strip(), (m.group(2) or "").strip()
        materia = re.sub(r"^P\d - ", "", stem)
        por_materia.setdefault((stem, materia), []).append((heading or materia, r))
    saidas = []
    for (stem, materia), itens in por_materia.items():
        total = len(itens)
        acertos = sum(1 for _, r in itens if r.get("resultado", "").strip().lower() == "certa")
        # tempo: soma da coluna Seg do log (tempo do lote dividido pelos itens, gravado pelo aula-registrar.py)
        seg = sum(int(r["seg"]) for _, r in itens if r.get("seg", "").strip().isdigit())
        # causa dominante dos erros (coluna Causa do log); confiança conta como desconhecimento (a regra estava errada)
        causas = [CAUSA_ERRO_TIPO.get(r.get("causa", "").strip(), "") for _, r in itens
                  if r.get("resultado", "").strip().lower() != "certa"]
        causas = [c for c in causas if c]
        por_heading = OrderedDict()
        for h, r in itens:
            a, t = por_heading.get(limpa(h), (0, 0))
            ok = r.get("resultado", "").strip().lower() == "certa"
            por_heading[limpa(h)] = (a + (1 if ok else 0), t + 1)
        bancas = {r.get("estilo", "").strip().upper() for _, r in itens} - {"DRILL", ""}
        banca = next(iter(bancas)) if len(bancas) == 1 else ("mista" if bancas else "")
        nome = f"{dia.isoformat()} {materia} (aula).md"
        caminho = DIARIO / nome
        antigo = campos_existentes(caminho)
        if seg:
            antigo["tempo_min"] = str(max(1, round(seg / 60)))
        if causas:
            cont = {c: causas.count(c) for c in set(causas)}
            antigo["erro_tipo"] = max(cont, key=lambda c: (cont[c], c == "desconhecimento"))
        fm = ["---", "tipo: caderno", f"data: {dia.isoformat()}", f"materia: {q(materia)}",
              f"bloco: {q(bloco_da_nota(stem))}" if bloco_da_nota(stem) else "bloco:", "assuntos:"]
        fm += [f"  - {q(h)}" for h in por_heading]
        fm += [f"slot: {antigo.get('slot', '')}".rstrip(),
               f"total: {total}", f"acertos: {acertos}",
               f"tempo_min: {antigo.get('tempo_min', '')}".rstrip(),
               f"erro_tipo: {antigo.get('erro_tipo', '')}".rstrip(),
               f"banca: {banca}".rstrip(), "origem: aula",
               f"tec: {antigo.get('tec', '')}".rstrip(),
               "obs: " + q(f"Gerado de Questoes/Aula/{dia.isoformat()}.md pela /aula. Itens inéditos curtos, "
                           "sem lastro de prova; contam como questões feitas."), "---", ""]
        corpo = ["## Erros a revisar", ""]
        erros = [(h, a, t) for h, (a, t) in por_heading.items() if a < t]
        corpo += [f"- {h} — {a}/{t}" for h, a, t in erros] or ["- Nenhum."]
        corpo += ["", f"Log completo: [[{dia.isoformat()}]] (`Questoes/Aula/`)."]
        saidas.append((caminho, "\n".join(fm + corpo) + "\n", total, acertos))
    return saidas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("datas", nargs="*")
    ap.add_argument("--todos", action="store_true")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    if a.todos:
        logs = sorted(AULA.glob("????-??-??.md"))
    else:
        ds = a.datas or [date.today().isoformat()]
        logs = [AULA / f"{d}.md" for d in ds]
    tot_n = tot_a = 0
    for log in logs:
        if not log.exists():
            print(f"sem log: {log.name}", file=sys.stderr)
            continue
        dia = date.fromisoformat(log.stem)
        for caminho, texto, total, acertos in gerar(dia, ler_log(log)):
            tot_n += total
            tot_a += acertos
            print(f"{'(dry) ' if a.dry else ''}{caminho.name}: {acertos}/{total}")
            if not a.dry:
                caminho.write_text(texto, encoding="utf-8")
    print(f"total: {tot_a}/{tot_n}")


if __name__ == "__main__":
    main()
