#!/usr/bin/env python3
"""
Conferência final da /absorver-caderno (desde 25/12/2026): cruza os cinco registros de cada turno do TEC (caderno,
Diario, log por heading, pontos e vigência, cadernos de erros). Só lê; não precisa do JSON.

    python3 PY/absorver-conferir.py 111743703     # os turnos de um caderno (idCaderno)
    python3 PY/absorver-conferir.py               # todos os turnos do Diario que têm `tec: <idCaderno>`

✗ = registro errado ou faltando (corrija). · = pendência que pode ser legítima (sem heading na RFB, sem tempo,
vigência antiga, ponto sem conteúdo na matéria). Sai com código 1 se houver ✗.
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
Q = VAULT / "Questoes"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from vigencia import faixa, fora  # noqa: E402

ler = lambda p: p.read_text(encoding="utf-8")


def fm(texto):
    cab = texto.split("\n---", 1)[0]
    return {k: v.strip().strip("\"'") for k, v in re.findall(r"^(\w+):[ \t]*(.*)$", cab, re.M)}


def num(v):
    return int(v) if str(v or "").isdigit() else 0


def qs(ns):
    return ", ".join(f"Q{n}" for n in sorted(ns))


def carregar():
    cad, pts, log, turnos, erro = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list), set()
    for p in sorted((Q / "Cadernos").rglob("*.md")):
        t = ler(p)
        i = fm(t).get("idCaderno")
        if i:
            cad[i].append((p, {int(n): (q, st.strip()) for n, q, st in
                               re.findall(r"^### Q(\d+) · #(\d+) · (?:.* · )?([^·\n]+)$", t, re.M)}))
    for p in sorted((Q / "Pontos").glob("*.md")):
        t = ler(p)
        if fm(t).get("idCaderno"):
            pts[fm(t)["idCaderno"]].append((p, t))
    for p in sorted((Q / "Aula").glob("2*.md")):
        cab = None
        for l in ler(p).split("\n"):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if l.startswith("| Lote"):
                cab = c
            elif cab and re.match(r"\| TEC\d+ \|", l):
                d = dict(zip(cab, c))
                log[d.get("Questão", "")].append({**d, "dia": p.stem})
    for p in (VAULT / "Erradas").glob("ERRO *.md"):
        for l in ler(p).split("\n"):
            if "[!question]" in l:
                erro.update(re.findall(r"#(\d{5,})", l))
    for p in sorted((Q / "Diario").glob("*.md")):
        f = fm(ler(p))
        if f.get("tec", "").isdigit():
            turnos[f["tec"]].append((p, f))
    return cad, pts, log, turnos, erro


def conferir(i, cad, pts, log, turnos, erro):
    ruim, pend = [], []
    if not turnos.get(i):
        ruim.append("nenhuma nota do Diario com este caderno")
    if not cad.get(i):
        return ruim, pend + ["caderno sem nota em Questoes/Cadernos (nada a cruzar)"]
    if len(cad[i]) > 1:
        ruim.append("caderno com mais de uma nota: " + "; ".join(p.name for p, _ in cad[i]))
    qst = max((x for _, x in cad[i]), key=lambda x: sum(st in ("acertou", "errou") for _, st in x.values()))
    marcadas = [faixa(f.get("questoes")) for _, f in turnos.get(i, []) if f.get("questoes")]
    ditas = set().union(*marcadas) if marcadas else set()
    if sum(map(len, marcadas)) != len(ditas):
        ruim.append("a mesma questão está em dois turnos do Diario")
    cobertas, superadas = set(), fora()
    for p, f in turnos.get(i, []):
        turno = faixa(f.get("questoes")) or set(qst) - ditas
        resp = {n for n in turno if n in qst and qst[n][1] in ("acertou", "errou")}
        cobertas |= resp
        erradas = {n for n in resp if qst[n][1] == "errou"}
        nome = p.stem
        if (num(f.get("total")), num(f.get("acertos"))) != (len(resp), len(resp - erradas)):
            ruim.append(f"{nome}: Diario {f.get('acertos')}/{f.get('total')}, caderno {len(resp - erradas)}/{len(resp)}")
        causas = [num(f.get(k)) for k in ("erros_desconhecimento", "erros_desatencao", "erros_confianca")]
        if num(f.get("acertos_seguros")) + num(f.get("acertos_duvida")) != num(f.get("acertos")) \
                or sum(causas) != num(f.get("total")) - num(f.get("acertos")):
            ruim.append(f"{nome}: contadores não somam o placar")
        valem = {n for n in resp if qst[n][0] not in superadas}
        linhas = {n: log.get(f"{i}:Q{n}", []) for n in valem}
        sem_log = {n for n, l in linhas.items() if not l}
        if sem_log == valem and valem:
            ruim.append(f"{nome}: turno fora do log por heading (PY/tec-log.py)")
        elif sem_log & erradas:
            ruim.append(f"{nome}: errada fora do log: {qs(sem_log & erradas)}")
        if sem_log - erradas and sem_log != valem:
            pend.append(f"{nome}: certa fora do log: {qs(sem_log - erradas)} (só vale se não tem heading na RFB)")
        for n, l in linhas.items():
            if len({x["dia"] for x in l}) > 1:
                ruim.append(f"{nome}: Q{n} no log de dois dias")
            elif l and l[0]["dia"] != f.get("data"):
                ruim.append(f"{nome}: Q{n} no log de {l[0]['dia']}")
            if l and any((x["Resultado"] == "errada") != (n in erradas) for x in l):
                ruim.append(f"{nome}: Q{n} com resultado diferente no log")
            if l and n in erradas and l[0].get("Caderno") in ("", "—"):
                ruim.append(f"{nome}: Q{n} errada sem link do caderno de erros no log")
        if not sem_log & erradas and not erradas - valem:
            c = Counter(l[0].get("Causa") for n, l in linhas.items() if n in erradas and l)
            if [c["desconhecimento"], c["desatencao"], c["confianca"]] != causas:
                ruim.append(f"{nome}: causas do erro diferentes no Diario {causas} e no log {dict(c)}")
        sem_erro = {n for n in erradas & valem if qst[n][0] not in erro}
        if sem_erro:
            ruim.append(f"{nome}: errada sem entrada própria em Erradas/: "
                        + ", ".join(f"Q{n} #{qst[n][0]}" for n in sorted(sem_erro)))
        if not num(f.get("tempo_min")):
            pend.append(f"{nome}: sem tempo")
    sobra = {n for n, (_, st) in qst.items() if st in ("acertou", "errou")} - cobertas
    if sobra and turnos.get(i):
        ruim.append(f"respondidas no caderno e fora do Diario: {qs(sobra)}")
    if not pts.get(i):
        pend.append("sem nota de pontos")
    for p, t in pts.get(i, []):
        if "\n## Vigência" not in t:
            pend.append("vigência nunca conferida")
        lac = [l.split("|")[1].strip() for l in t.split("\n") if l.startswith("|") and "não está no cofre" in l]
        if lac:
            pend.append(f"ponto sem conteúdo na matéria: {', '.join('P' + x for x in lac)}")
        alvo = re.search(r'^nota_caderno: "?\[\[([^\]|]+)', t, re.M)
        if alvo and not (VAULT / f"{alvo.group(1)}.md").exists():
            ruim.append(f"{p.name}: nota_caderno aponta para nota que não existe")
    return ruim, pend


def main():
    dados = carregar()
    ids = sys.argv[1:] or sorted(dados[3])
    n = 0
    for i in ids:
        ruim, pend = conferir(i, *dados)
        n += len(ruim)
        nome = dados[0][i][-1][0].stem if dados[0].get(i) else "?"
        print(f"{'✗' if ruim else '✓'} {i} · {nome}")
        for x in ruim:
            print(f"   ✗ {x}")
        for x in pend:
            print(f"   · {x}")
    print(f"\n{len(ids)} caderno(s), {n} falha(s)")
    sys.exit(1 if n else 0)


if __name__ == "__main__":
    main()
