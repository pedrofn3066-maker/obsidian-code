#!/usr/bin/env python3
"""
tec-log.py — leva um turno do TEC (caderno absorvido) para o log por heading, `Questoes/Aula/AAAA-MM-DD.md`
(desde 25/12/2026). Sem isso o turno só conta no total do dia (Diario): o heading fica como nunca treinado e o
conceito errado não volta na fila.

    python3 PY/tec-log.py <tec-caderno-*.json> "Q3 ?, Q7 d" --questoes 1-15 --data AAAA-MM-DD [--mapa mapa.json] [--gravar]

  - Heading e conceito de cada questão saem da nota de `Questoes/Pontos/` do caderno (Ref. TEC `#id`).
    Certa que está em dois pontos vira duas linhas (como o item combinado da /aula).
  - `--mapa`: {"3": ["Nota#Heading", "conceito"], …}, para a questão que não está em ponto nenhum e para a errada que
    está em mais de um (só o ponto em que ele errou); `null` deixa de fora a que não tem heading na RFB. Vale sobre a nota. Faltando alguma, nada é gravado.
  - Exceções iguais às do PY/qf-diario.py. Questão ⛔/❔ (PY/vigencia.py) e sem resposta ficam de fora.
  - Lote `TEC1`, `TEC2`… do dia. O PY/aula-diario.py ignora esses lotes: a nota do Diario é a do PY/qf-diario.py,
    e a questão não soma duas vezes.
  - Rodar de novo não repete: a questão (`<idCaderno>:Q<n>`) já no log do dia é pulada.
Sem --gravar, só mostra.
"""
import argparse
import importlib.util
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
PONTOS = VAULT / "Questoes" / "Pontos"
AULA = VAULT / "Questoes" / "Aula"


def modulo(nome, arq):
    spec = importlib.util.spec_from_file_location(nome, Path(__file__).with_name(arq))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


AR = modulo("aula_registrar", "aula-registrar.py")
QM = modulo("qf_marcas", "qf-marcas.py")
QD = modulo("qf_diario", "qf-diario.py")


def nota_de_pontos(id_cad):
    for f in sorted(PONTOS.glob("*.md")):
        t = f.read_text(encoding="utf-8")
        if re.search(rf"^idCaderno:\s*[\"']?{id_cad}\b", t, re.M):
            return t
    return ""


def pontos_por_id(texto):
    """{idQuestao: [(heading, conceito)]} da tabela de pontos (primeiro heading da célula)."""
    saida, cab = {}, None
    for l in texto.split("\n"):
        if not l.startswith("|"):
            cab = None
            continue
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if cab is None:
            cab = c
            continue
        d = dict(zip(cab, c))
        h = re.search(r"\[\[([^\]#|]+#[^\]|]+)\]\]", d.get("Heading", ""))
        if h and d.get("Ponto cobrado"):
            conceito = re.sub(r"\*\*|</?(?:mark|span)[^>]*>", "", d["Ponto cobrado"]).strip()
            for i in re.findall(r"#(\d+)", d.get("Ref. TEC", "")):
                saida.setdefault(i, []).append((h.group(1), conceito))
    return saida


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("json")
    ap.add_argument("marcas", nargs="?", default="")
    ap.add_argument("--questoes", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--mapa")
    ap.add_argument("--gravar", action="store_true")
    a = ap.parse_args()
    dia = date.fromisoformat(a.data)
    d = json.loads(Path(a.json).expanduser().read_text(encoding="utf-8"))
    idc = str(d["idCaderno"])
    faixa = QD.ler_faixa(a.questoes)
    marcas = QM.ler_marcas(a.marcas)
    mapa = json.loads(Path(a.mapa).read_text(encoding="utf-8")) if a.mapa else {}
    texto = nota_de_pontos(idc)
    pontos = pontos_por_id(texto)
    fora = set(re.findall(r"^- (?:⛔|❔) #(\d+)", texto, re.M))
    log = AULA / f"{dia.isoformat()}.md"
    L = log.read_text(encoding="utf-8").rstrip("\n").split("\n") if log.exists() else [
        "---", "tipo: aula-registro", f"data: {dia.isoformat()}", "---", f"# Treino /aula — {dia:%d/%m/%Y}", "",
        "| " + " | ".join(AR.COLUNAS) + " |", "| " + " | ".join(["---"] * len(AR.COLUNAS)) + " |"]
    ih = next(k for k, l in enumerate(L) if l.startswith("| Lote"))
    cab = [c.strip() for c in L[ih].strip().strip("|").split("|")]
    novas_col = [c for c in AR.COLUNAS if c not in cab]
    if novas_col:  # log antigo: completa as colunas, como o aula-registrar.py
        for k in range(ih, len(L)):
            if L[k].startswith("|"):
                L[k] = L[k].rstrip() + "".join(
                    " --- |" if k == ih + 1 else f" {c} |" if k == ih else "  |" for c in novas_col)
        cab += novas_col
    corpo = "\n".join(L)
    lote = f"TEC{max([int(n) for n in re.findall(r'^\| TEC(\d+) \|', corpo, re.M)] or [0]) + 1}"
    novas, faltam, puladas, excl = [], [], 0, []
    for q in d["questoes"]:
        n, i = int(q["numero"]), str(q["idQuestao"])
        if n not in faixa:
            continue
        if i in fora or q.get("status") not in ("acertou", "errou") or mapa.get(str(n), 1) is None:
            excl.append(f"Q{n}")
            continue
        chave = f"{idc}:Q{n}"
        if re.search(rf"^\| TEC\d+ \|.*\| {re.escape(chave)} \|", corpo, re.M):
            puladas += 1
            continue
        certa = q["status"] == "acertou"
        pts = [tuple(mapa[str(n)])] if str(n) in mapa else pontos.get(i, [])
        if not pts or (not certa and len(pts) > 1):
            faltam.append(f"Q{n} #{i} ({'sem ponto' if not pts else 'errada em mais de um ponto'})")
            continue
        m = marcas.get(n) or str(q.get("anotacao") or "").strip()[:1].lower()
        m = m if m in ("?", "d", "!") else ""
        letra = lambda k: next((x["letra"] for x in q["alternativas"] if x.get(k)), "")
        causa = "" if certa else {"d": "desatencao", "!": "confianca"}.get(m, "desconhecimento")
        for h, conceito in pts:
            hl, nota, heading = AR.link(h)
            AR.conferir_heading(nota, heading)
            materia = re.sub(r"^P\d - ", "", nota)
            linha = {"Lote": lote, "Heading": hl, "Conceito": AR.celula(conceito),
                     "Estilo": re.sub(r"\s*\(.*", "", q["banca"]), "Ângulo": "questão do TEC",
                     "Marcou": letra("marcada"), "Gab": letra("correta"), "Resultado": "certa" if certa else "errada",
                     "Caderno": "—" if certa else caderno(materia, i, dia), "Conf": m if m in ("?", "!") else "",
                     "Questão": chave, "Causa": causa}
            novas.append("| " + " | ".join(linha.get(c, "") for c in cab) + " |")
    if faltam:
        sys.exit("ERRO: ponha no --mapa: " + "; ".join(faltam))
    print("\n".join(novas))
    print(f"{lote} em {log.name}: {len(novas)} linha(s), {puladas} já no log"
          + (f" · fora (sem resposta, vigência ou sem heading na RFB): {', '.join(excl)}" if excl else ""))
    if not a.gravar or not novas:
        print("" if a.gravar else "(prévia: nada gravado)")
        return
    ult = max(k for k, l in enumerate(L) if l.startswith("|"))
    log.write_text("\n".join(L[:ult + 1] + novas + L[ult + 1:]) + "\n", encoding="utf-8")
    subprocess.run([sys.executable, str(Path(__file__).with_name("erros-banco.py"))], check=True, stdout=subprocess.DEVNULL)
    print("Gravado; Erradas/Banco regerado.")


def caderno(materia, i, dia):
    """Link do dia no caderno de erros em que a questão está; '—' se ainda não foi registrada."""
    for f in (VAULT / "Erradas").glob("ERRO *.md"):
        t = f.read_text(encoding="utf-8")
        m = re.search(rf"#{i}\)", t)
        if m:
            dias = re.findall(r"^### (\d{2}/\d{2})\s*$", t[:m.start()], re.M)
            return f"[[{f.stem}#{dias[-1] if dias else format(dia, '%d/%m')}]]"
    return "—"


if __name__ == "__main__":
    main()
