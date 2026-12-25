#!/usr/bin/env python3
"""
Bloco do QuestFlow resolvido no TEC -> nota do Diario (desde 01/12/2026). Lê o JSON do favorito 📚,
as exceções coladas no chat (`Q3 ?, Q7 d, Q12 !`, via PY/qf-marcas.py) e o bloco JSON *Dados do QuestFlow*
de Painel/Lacunas.md. Sem --gravar só mostra a nota nova (ou o diff da nota que já existe).

    python3 PY/qf-diario.py <tec-caderno-*.json> "Q3 ?, Q7 d" [--slot S3] [--data AAAA-MM-DD] [--gravar]
    opções para quando o nome do caderno não basta: --disciplina <id|nome> --bloco IV --materia "<materia>"

Disciplina e bloco saem do nome do caderno (`<MATÉRIA> - Bloco <romano> - FGV (Fiscal 4.0)`), no bloco JSON da
BANCA_ALVO (PY/banca_alvo.py; desde 07/12/2026, FGV). A `banca` da nota sai do nome do caderno.
Nota que já existe: a que tem `tec: <idCaderno>` é atualizada (rodar de novo com outras marcas só troca os
números); a do /importar-tec do mesmo dia e matéria (origem TEC, sem `tec`) recebe os campos do QuestFlow se
o total bater; se não bater, o script para e pergunta. Corpo e `obs` de nota existente não são tocados.

Turnos (desde 12/12/2026): bloco resolvido em mais de um dia vira uma nota por turno. `--questoes 16-35`
(ou `16-20,25`) conta só essas questões do JSON e grava `questoes: "16-35"` na nota; a nota de um turno é
achada pelo `tec` e pelo mesmo `questoes`, e a nota sem `questoes` (turno único ou o primeiro) não é tocada.
O plano soma o `total` das notas do mesmo `bloco_qf`, então os turnos se somam sem contar duas vezes.
"""
import argparse
import difflib
import importlib.util
import json
import re
import sys
import unicodedata
from collections import Counter, OrderedDict
from datetime import date
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
DIARIO = VAULT / "Questoes" / "Diario"
LACUNAS = VAULT / "Painel" / "Lacunas.md"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banca_alvo import BANCA_ALVO, questflow_json, RX_BLOCO, discs_do_caderno, do_sprint  # noqa: E402

_spec = importlib.util.spec_from_file_location("qf_marcas", Path(__file__).with_name("qf-marcas.py"))
qm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(qm)

NOME_MARCA = {"?": "chute", "d": "desatenção", "!": "confiança"}


def sem_acento(s):
    s = unicodedata.normalize("NFD", str(s or ""))
    return re.sub(r"\s+", " ", "".join(c for c in s if not unicodedata.combining(c))).lower().strip()


def q(v):
    """Valor YAML sempre entre aspas duplas (regra do /importar-tec)."""
    return json.dumps(str(v), ensure_ascii=False)


def ler_disciplinas():
    """Disciplinas do bloco JSON da BANCA_ALVO (desde 07/12/2026; antes, o primeiro bloco, da FCC)."""
    return questflow_json(LACUNAS.read_text(encoding="utf-8"))["disciplinas"]


def banca_do_caderno(nome):
    """Banca do nome do caderno (`… - Bloco IV - FGV (Fiscal 4.0)`); sem banca no nome, a BANCA_ALVO."""
    m = re.search(r"\b(FGV|FCC|CEBRASPE|CESPE|VUNESP)\b", nome or "", re.I)
    return m.group(1).upper() if m else BANCA_ALVO


def achar_disciplina(discs, alvo, do_nome, caderno=""):
    if alvo:
        d = next((d for d in discs if str(d["id"]) == str(alvo) or sem_acento(d["nome"]) == sem_acento(alvo)), None)
        if not d:
            raise SystemExit(f"erro: disciplina {alvo!r} não está em Painel/Lacunas.md")
        return d
    discs, certo = discs_do_caderno(discs, caderno)
    nota = lambda d: difflib.SequenceMatcher(None, sem_acento(do_nome), sem_acento(d["nome"].replace(" (Sprint)", ""))).ratio()
    melhor = max(discs, key=nota)
    if nota(melhor) < 0.8:
        raise SystemExit(f"erro: não achei a disciplina de {do_nome!r}; use --disciplina <id> "
                         f"(a mais parecida é {melhor['id']} {melhor['nome']})")
    if not certo and not do_sprint(melhor):
        raise SystemExit(f"erro: o nome {caderno!r} não diz se é do Sprint AFRFB ou do Fiscal 4.0; use --disciplina <id> "
                         f"(Fiscal 4.0: {melhor['id']}; os do Sprint têm id 23xx em Painel/Lacunas.md)")
    return melhor


def bloco_pontuacao(materia):
    """O `bloco` (de pontuação) mais usado pelo Diario para essa matéria."""
    c = Counter()
    for f in DIARIO.glob("*.md"):
        fm = f.read_text(encoding="utf-8")[:1500]
        if re.search(rf"^materia:\s*\"?{re.escape(materia)}\"?\s*$", fm, re.M):
            b = re.search(r"^bloco:\s*(.+)$", fm, re.M)
            if b and b.group(1).strip().strip("\"'"):
                c[b.group(1).strip().strip("\"'")] += 1
    return c.most_common(1)[0][0] if c else None


def frontmatter(texto):
    if not texto.startswith("---\n"):
        return None, None, None
    fim = texto.find("\n---", 4)
    return texto[4:fim].split("\n"), texto[:4], texto[fim:]


def campo(linhas, k):
    for l in linhas:
        m = re.match(rf"^{k}:\s*(.*)$", l)
        if m:
            return m.group(1).strip().strip("\"'")
    return None


def definir(linhas, k, v, antes="tempo_min"):
    """Troca o valor de k; se não existir, insere antes do campo `antes` (ou no fim)."""
    for i, l in enumerate(linhas):
        if re.match(rf"^{k}:", l):
            linhas[i] = f"{k}: {v}"
            return
    pos = next((i for i, l in enumerate(linhas) if re.match(rf"^{antes}:", l)), len(linhas))
    linhas.insert(pos, f"{k}: {v}")


def ler_faixa(txt):
    """'16-35' ou '16-20,25' -> {16, …, 35}; vazio -> None (todas as questões)."""
    if not txt:
        return None
    nums = set()
    for parte in re.split(r"\s*,\s*", txt.strip()):
        m = re.fullmatch(r"(\d+)(?:\s*-\s*(\d+))?", parte)
        if not m:
            raise SystemExit(f"erro: --questoes {txt!r} (use 16-35 ou 16-20,25)")
        ini, fim = int(m.group(1)), int(m.group(2) or m.group(1))
        if fim < ini:
            raise SystemExit(f"erro: --questoes {txt!r}: {ini} > {fim}")
        nums.update(range(ini, fim + 1))
    return nums


def nota_existente(id_cad, data_iso, materia, total, faixa_txt=""):
    for f in sorted(DIARIO.glob("*.md")):
        cab = f.read_text(encoding="utf-8")[:3000]
        if re.search(rf"^tec:\s*\"?{id_cad}\"?\s*$", cab, re.M):
            m = re.search(r"^questoes:\s*\"?([^\"\n]*)\"?\s*$", cab, re.M)
            if (m.group(1).strip() if m else "") == faixa_txt:
                return f, "tec"
    for f in sorted(DIARIO.glob(f"{data_iso}*.md")):
        if f.stem.endswith("(aula)"):
            continue
        linhas, _, _ = frontmatter(f.read_text(encoding="utf-8"))
        if not linhas or campo(linhas, "materia") != materia or sem_acento(campo(linhas, "origem")) != "tec":
            continue
        if campo(linhas, "bloco_qf"):
            continue  # outro bloco do QuestFlow no mesmo dia: nota à parte
        if str(campo(linhas, "total")) == str(total):
            return f, "importar-tec"
        raise SystemExit(f"erro: já existe {f.name} (origem TEC, total {campo(linhas, 'total')}) e o caderno tem "
                         f"{total} questões. Pode ser o mesmo caderno junto com outros: decida antes de gravar.")
    return None, None


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("json")
    ap.add_argument("marcas", nargs="?", default="")
    ap.add_argument("--slot")
    ap.add_argument("--data", help="AAAA-MM-DD do dia em que resolveu (padrão: hoje)")
    ap.add_argument("--disciplina")
    ap.add_argument("--bloco")
    ap.add_argument("--materia")
    ap.add_argument("--questoes", help="turno: só estas questões do JSON (16-35 ou 16-20,25)")
    ap.add_argument("--tempo", type=int, help="minutos do turno (o TEC costuma mandar 0 no JSON)")
    ap.add_argument("--gravar", action="store_true")
    a = ap.parse_args()

    faixa = ler_faixa(a.questoes)
    faixa_txt = re.sub(r"\s+", "", a.questoes or "")
    try:
        dados = qm.carregar(a.json)
        marcas = qm.ler_marcas(a.marcas)
        if faixa:
            fora = sorted(n for n in marcas if n not in faixa)
            if fora:
                raise ValueError(f"marca fora de --questoes {faixa_txt}: {', '.join(f'Q{n}' for n in fora)}")
            dados["questoes"] = [x for x in dados["questoes"] if int(x["numero"]) in faixa]
        r = qm.contar(dados["questoes"], marcas)
    except (ValueError, OSError) as e:
        raise SystemExit(f"erro: {e}")
    if not r["total"]:
        raise SystemExit("erro: nenhuma questão respondida no JSON (baixe depois de resolver no TEC)")
    nome, id_cad = dados.get("caderno") or "", dados.get("idCaderno")
    if not id_cad:
        raise SystemExit("erro: JSON sem idCaderno")
    m = re.match(RX_BLOCO, nome, re.I)
    rom = (a.bloco or (m.group(2) if m else "")).upper().replace("BLOCO", "").strip()
    if not rom:
        raise SystemExit(f"erro: não achei o bloco em {nome!r}; use --bloco <romano>")
    d = achar_disciplina(ler_disciplinas(), a.disciplina, m.group(1) if m else nome, nome)
    if a.materia and a.materia not in d["materias"]:
        raise SystemExit(f"erro: {a.materia!r} não é matéria da disciplina {d['nome']}: {d['materias']}")
    materia = a.materia or (d["materias"][0] if len(d["materias"]) == 1 else None)
    if not materia:
        raise SystemExit(f"erro: {d['nome']} tem mais de uma matéria; use --materia com uma de {d['materias']}")
    ref = next((b for b in d["blocos"] if b[0].upper() == rom), None)
    tema, pri = (ref[1], ref[2]) if ref else ("", "")
    bloco = bloco_pontuacao(materia)
    if not bloco:
        raise SystemExit(f"erro: nenhum `bloco` de pontuação no Diario para {materia!r}; pergunte ao Pedro")
    data_iso = a.data or date.today().isoformat()
    date.fromisoformat(data_iso)

    contadores = {k: r[k] for k in qm.CONTADORES}
    avisos = list(r["avisos"]) + ([] if ref else [f"Bloco {rom} não está nos blocos de {d['nome']} (Painel/Lacunas)"])
    destino, como = nota_existente(id_cad, data_iso, materia, r["total"], faixa_txt)

    if destino:
        texto = destino.read_text(encoding="utf-8")
        linhas, ini, resto = frontmatter(texto)
        if como == "importar-tec" and str(campo(linhas, "acertos")) != str(r["acertos"]):
            avisos.append(f"acertos da nota ({campo(linhas, 'acertos')}) ≠ do JSON ({r['acertos']}); mantive o da nota")
        if como == "tec":
            definir(linhas, "total", r["total"]); definir(linhas, "acertos", r["acertos"])
        for k, v in (("disciplina_qf", d["id"]), ("bloco_qf", q(f"Bloco {rom}")), ("prioridade_qf", pri)):
            definir(linhas, k, v, antes="assuntos")
        if not campo(linhas, "banca"):
            definir(linhas, "banca", banca_do_caderno(nome), antes="origem")
        for k, v in contadores.items():
            definir(linhas, k, v)
        if a.tempo:
            definir(linhas, "tempo_min", a.tempo, antes="erro_tipo")
        if not campo(linhas, "tempo_min"):
            avisos.append("sem tempo: o JSON não traz; passe --tempo <minutos>")
        definir(linhas, "tec", id_cad, antes="￿")
        novo = ini + "\n".join(linhas) + resto
        diff = "".join(difflib.unified_diff(texto.splitlines(True), novo.splitlines(True), destino.name, destino.name))
        print(f"# atualiza {destino.relative_to(VAULT)} (achada por {como})")
        print(diff or "(nada muda)")
    else:
        por_assunto = OrderedDict()
        por_num = {int(x["numero"]): x for x in dados["questoes"]}
        for n, x in sorted(por_num.items()):
            if x.get("status") not in ("acertou", "errou"):
                continue
            s = por_assunto.setdefault(x.get("assunto") or "(sem assunto)", {"a": 0, "t": 0, "erros": []})
            s["t"] += 1
            if x["status"] == "acertou":
                s["a"] += 1
            else:
                s["erros"].append(f"Q{n} " + {"d": "desatenção", "!": "confiança", "?": "desconhecimento (chute)"}.get(marcas.get(n), "desconhecimento"))
        tempo = [x.get("tempo_segundos") for x in por_num.values() if x.get("status") in ("acertou", "errou")]
        tempo_min = (round(sum(tempo) / 60) or "") if tempo and all(isinstance(t, (int, float)) for t in tempo) else ""
        tempo_min = a.tempo or tempo_min
        if not tempo_min:
            avisos.append("sem tempo: o JSON não traz; passe --tempo <minutos>")
        excecoes = ", ".join(f"Q{n} {NOME_MARCA[mk]}" for n, mk in sorted(marcas.items()))
        obs = (f"Bloco {rom} do QuestFlow ({tema or 'tema fora do painel'}, {pri or 's/ prioridade'})"
               + (f", turno Q{faixa_txt.replace('-', '–Q')}" if faixa_txt else "") + ": "
               f"{r['acertos']}/{r['total']}. Exceções do chat: {excecoes or 'nenhuma'}."
               + (f" Sem resposta: {', '.join(f'Q{n}' for n in r['sem_resposta'])}." if r["sem_resposta"] else ""))
        fm = ["tipo: caderno", f"data: {data_iso}", f"materia: {materia}", f"bloco: {q(bloco)}",
              f"disciplina_qf: {d['id']}", f"bloco_qf: {q('Bloco ' + rom)}", f"prioridade_qf: {pri}", "assuntos:"]
        fm += [f"  - {q(s)}" for s in por_assunto]
        fm += [f"slot: {a.slot or ''}", f"total: {r['total']}", f"acertos: {r['acertos']}"]
        fm += [f"{k}: {v}" for k, v in contadores.items()]
        fm += [f"tempo_min: {tempo_min}", "erro_tipo:", f"banca: {banca_do_caderno(nome)}", "origem: TEC",
               f"obs: {q(obs)}"] + ([f"questoes: {q(faixa_txt)}"] if faixa_txt else []) + [f"tec: {id_cad}"]
        corpo = ["## Erros a revisar", ""]
        corpo += [f"- {s} — {v['a']}/{v['t']}. {', '.join(v['erros'])}." for s, v in por_assunto.items() if v["erros"]]
        corpo += ["- nenhum"] if not any(v["erros"] for v in por_assunto.values()) else []
        corpo += ["", "### Regras dos erros", "", "| Regra cobrada | Dispositivo | Pegadinha da banca | Questão TEC | Classe |",
                  "| --- | --- | --- | --- | --- |", "|  |  |  |  |  |", ""]
        nome_nota = f"{data_iso} {a.slot + ' ' if a.slot else ''}{materia} - Bloco {rom}.md"
        destino = DIARIO / nome_nota
        novo = "---\n" + "\n".join(fm) + "\n---\n\n" + "\n".join(corpo)
        print(f"# nova {destino.relative_to(VAULT)}")
        print(novo)
    for av in avisos:
        print(f"⚠️ {av}", file=sys.stderr)
    if a.gravar:
        destino.write_text(novo, encoding="utf-8")
        print(f"Gravado: {destino.relative_to(VAULT)}")
    else:
        print("(prévia: nada gravado; repita com --gravar)")


if __name__ == "__main__":
    main()
