#!/usr/bin/env python3
"""
destravar.py — acha o tópico em que o Pedro travou (erro repetido, ainda não recuperado) e monta a nota
temporária que explica o assunto por outro caminho. Regras de uso nas skills: `.agents/skills/_shared/destravar.md`.

    python3 PY/destravar.py                                  # travas abertas, com o motivo e a saída sugerida
    python3 PY/destravar.py --notas "Aduaneira,Comércio"     # só essas matérias (começo do slot, do caderno, da aula)
    python3 PY/destravar.py --lote P7 [--data AAAA-MM-DD]    # só os tópicos desse lote (o aula-registrar chama sozinho)
    python3 PY/destravar.py --insumos "<Nota#Heading>"       # o que ele errou ali, onde ler e o que já foi tentado
    python3 PY/destravar.py --gravar - [--dry]               # recebe o JSON do conteúdo e monta a nota do dia
    python3 PY/destravar.py --modelo                         # JSON de exemplo

Trava = nas últimas 6 respostas do tópico (heading) em 21 dias, 3 ou mais erros, sem contar desatenção, e as duas
últimas ainda não são certas firmes (certa com `?` não é firme). Contar erro sem olhar a recuperação acusaria uns
50 tópicos; assim sobram perto de 10.
Depois de tratada, só valem as respostas dadas depois: 2 certas firmes seguidas = destravado; 2 erros = a explicação
não resolveu, e a próxima tem de ser por outro caminho.

Grava Painel/dados/destravar.json (o histórico) e Painel/Dia/Destravar AAAA-MM-DD.md (temporária, sai dele).
"""
import argparse
import importlib.util
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import quote

PY = Path(__file__).resolve().parent
RAIZ = PY.parent
DADOS = RAIZ / "Painel" / "dados" / "destravar.json"
DIA = RAIZ / "Painel" / "Dia"
JANELA_DIAS, JANELA_ITENS, MIN_ERROS = 21, 6, 3
FORMATOS = {"logica": "a lógica", "bizu": "o bizu", "confronto": "o confronto", "leitura": "a leitura do trecho"}

MODELO = {
    "heading": "[[P2 - Legislação Aduaneira#Heading exato]]",
    "logica": "O fio que explica a regra, em 4 a 8 linhas: para que ela existe, o que decorre disso, onde entra a exceção.",
    "exemplo": "Caso curto do dia a dia (o script põe o rótulo de exemplo sem lastro).",
    "bizu": ["frase curta que resolve a questão", "outra", "no máximo 5"],
    "confronto": {"colunas": ["", "Isto", "Aquilo"], "linhas": [["prazo", "…", "…"]]},
    "perguntas": [{"p": "Pergunta aberta para responder sem olhar", "r": "Resposta em uma linha"}],
    "fonte": "nota:812 e RA, art. 9º",
}


def _importar(arq, apelido):
    spec = importlib.util.spec_from_file_location(apelido, PY / arq)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[apelido] = mod
    spec.loader.exec_module(mod)
    return mod


af = _importar("aula-fila.py", "aula_fila")
norm, conta = af.norm, af.esp.conta


def falha(msg):
    sys.exit(f"ERRO: {msg}")


def peso(nota):
    """Peso da matéria no edital da RFB (NOTAS_PESO_2 do plano-dia). O prefixo P1/P2 do arquivo não é o peso:
    Auditoria é P1 no nome e peso 2; Finanças Públicas, o contrário."""
    try:
        return 2 if af._pd.peso_dois(nota) else 1
    except AttributeError:
        return 2 if nota.startswith("P2") else 1


def dia_br(iso):
    return f"{iso[8:10]}/{iso[5:7]}"


def ler_dados():
    return json.loads(DADOS.read_text(encoding="utf-8")) if DADOS.exists() else []


def por_topico():
    """{(nota, heading): [respostas em ordem]}, só das notas que estão em MATERIAS/."""
    out = {}
    for r in af.rv.indexar_aula():
        if not af.oculta(r["nota"]):
            out.setdefault((r["nota"], r["head"]), []).append(r)
    return out


def questoes(rs):
    """Item combinado grava uma linha por ponto: linhas vizinhas do mesmo lote, com a mesma marcada e o mesmo gabarito,
    são uma questão só (errada se algum ponto caiu). Sem isto, um erro contaria dois. Ângulo ou confiança diferente = outra questão."""
    out = []
    for r in rs:
        u = out[-1] if out else None
        if u and r.get("marcou") and all(u.get(k) == r.get(k) for k in ("arq", "lote", "marcou", "gab", "angulo", "conf")):
            if u["res"] == "certa" and r["res"] != "certa":
                out[-1] = r
            continue
        out.append(r)
    return out


def nome(heading):
    """Título curto do tópico: sem o parêntese final do dispositivo, o traço e o ponto e vírgula."""
    return re.sub(r"\s*\([^()]*\)\s*$", "", heading).lstrip("- ").rstrip(";")


def firme(rs):
    """As duas últimas respostas são certas e sem chute."""
    return len(rs) >= 2 and all(conta(r) for r in rs[-2:])


def estado(rs, hoje, tentativas):
    """(situação, respostas que contam). Situações: '', 'travou', 'em teste', 'não resolveu', 'destravado'."""
    if tentativas:
        depois = questoes(rs[tentativas[-1]["n"]:])
        fim = next((k for k in range(2, len(depois) + 1) if firme(depois[:k])), None)
        if fim is None:
            erros = [r for r in depois if r["res"] != "certa" and r.get("causa") != "desatencao"]
            return ("não resolveu" if len(erros) >= 2 else "em teste"), depois
        rs = depois[fim - 2:]   # destravou; só volta a travar pela regra comum, com o que veio dali em diante
    corte = (hoje - timedelta(days=JANELA_DIAS)).isoformat()
    jan = [r for r in questoes(rs) if corte <= r["arq"][:10] <= hoje.isoformat() and
           not (r["res"] != "certa" and r.get("causa") == "desatencao")][-JANELA_ITENS:]
    if sum(r["res"] != "certa" for r in jan) >= MIN_ERROS and not firme(jan):
        return "travou", jan
    return ("destravado" if tentativas else ""), jan


def diagnostico(jan, tentativas):
    """(motivo em uma frase, formato que abre a explicação)."""
    ruins = [r for r in jan if r["res"] != "certa"]
    grupos = sorted((sum(x["res"] != "certa" for x in c["hist"]), c["texto"]) for c in af.agrupar(jan))
    n_rep, texto = grupos[-1] if grupos else (0, "")
    ilusao = sum(r.get("conf") == "!" or r.get("causa") == "confianca" for r in ruins)
    numero = sum(bool(re.search(r"\d", r["conceito"])) for r in ruins)
    if ilusao >= 2:
        motivo, fmt = f"você tinha certeza em {ilusao} dos {len(ruins)} erros: há uma regra errada na cabeça", "confronto"
    elif n_rep >= 2:
        motivo, fmt = f"o mesmo ponto caiu {n_rep} vezes ({texto})", "confronto"
    elif ruins and numero * 3 >= len(ruins) * 2:
        motivo, fmt = "os erros são de número, prazo ou limite", "bizu"
    else:
        motivo, fmt = f"{len(ruins)} pontos diferentes do mesmo tópico: falta a base que liga um ao outro", "logica"
    usados = [t["formato"] for t in tentativas]
    if fmt in usados:
        fmt = next((f for f in ("logica", "confronto", "bizu", "leitura") if f not in usados), "leitura")
    return motivo, fmt


def filtro_notas(txt):
    """Termos do --notas. Aceita trecho do nome da nota ou rótulo da Grade ("Português e Inglês")."""
    existentes = [norm(p.stem) for p in (RAIZ / "MATERIAS").glob("P*.md")]
    out = []
    for x in (x.strip() for x in txt.split(",") if x.strip()):
        da_grade = [norm(s) for s in af._pd.notas_do_rotulo(x)]
        if not da_grade and not any(norm(x) in n for n in existentes):
            falha(f"matéria não reconhecida: {x} (use o nome da nota ou o rótulo da Grade)")
        out += da_grade or [norm(x)]
    return out


def travas(hoje, notas=None, chaves=None):
    dados, out = ler_dados(), []
    for ch, rs in por_topico().items():
        if chaves is not None and ch not in chaves:
            continue
        if notas and not any(x in ch[0] for x in notas):
            continue
        tent = [d for d in dados if (norm(d["nota"]), norm(d["heading"])) == ch]
        sit, jan = estado(rs, hoje, tent)
        if not sit:
            continue
        motivo, fmt = diagnostico(jan, tent) if sit in ("travou", "não resolveu") else ("", "")
        out.append(dict(nota=rs[-1]["nota_txt"], heading=rs[-1]["head_txt"], sit=sit, jan=jan, motivo=motivo,
                        formato=fmt, tent=tent, n=len(rs), rs=rs))
    return sorted(out, key=lambda t: (t["sit"] != "não resolveu", -peso(t["nota"]), -sum(r["res"] != "certa" for r in t["jan"]),
                                      [-ord(c) for c in t["jan"][-1]["arq"][:10]] if t["jan"] else []))


def linha(t):
    e = sum(r["res"] != "certa" for r in t["jan"])
    desenho = "".join("✓" if conta(r) else "~" if r["res"] == "certa" else "✗" for r in t["jan"])
    rot = "TRAVOU" if t["sit"] == "travou" else "A EXPLICAÇÃO NÃO RESOLVEU"
    return (f"- {rot}: [[{t['nota']}#{t['heading']}]] — {e} erros nas últimas {len(t['jan'])} ({desenho})\n"
            f"    por quê: {t['motivo']}\n    comece por: {FORMATOS[t['formato']]}"
            + (f" · já tentado: {', '.join(FORMATOS[x['formato']] for x in t['tent'])}" if t["tent"] else ""))


def secao_fila(hoje):
    """Seção "🧱 Travados" da Fila de revisão por tópico. O Revisar hoje lê a tabela; o INÍCIO, a contagem."""
    ab = [t for t in travas(hoje) if t["sit"] in ("travou", "não resolveu")]
    L = ["## 🧱 Travados (3 erros nas últimas 6 respostas) — destravar antes de mais questão", ""]
    if ab:
        L += ["| Tópico | Por quê | Peso | Comece por |", "| --- | --- | --- | --- |"]
        L += [f"| [[{t['nota']}#{t['heading']}]] | {t['motivo'].replace('|', '/')} | {peso(t['nota'])} | "
              f"{FORMATOS[t['formato']]} |" for t in ab]
    else:
        L += ["Nenhum."]
    return "\n".join(L + ["", ""]), len(ab), {(norm(t["nota"]), norm(t["heading"])) for t in ab}


def atualizar_fila(hoje):
    """Troca só a seção e a contagem na fila já gravada: ela é regerada uma vez por dia, e a trava muda a cada lote."""
    arq = RAIZ / "Painel" / "Fila de revisão por tópico.md"
    if not arq.exists():
        return
    velho = arq.read_text(encoding="utf-8")
    sec, n, _ = secao_fila(hoje)
    novo = re.sub(r"## 🧱 .*?(?=^## )", lambda m: sec, velho, count=1, flags=re.S | re.M)
    novo = re.sub(r"\d+ tópico\(s\) travado\(s\)", f"{n} tópico(s) travado(s)", novo, count=1)
    if novo != velho:
        arq.write_text(novo, encoding="utf-8")


def achar(alvo, hoje):
    m = re.match(r"^\[*([^\]#|]+)#([^\]|]+)", alvo.strip())
    if not m:
        falha("use [[Nota#Heading]]")
    ch = (norm(m.group(1)), norm(m.group(2)))
    rs = por_topico().get(ch, [])
    tent = [d for d in ler_dados() if (norm(d["nota"]), norm(d["heading"])) == ch]
    return m.group(1).strip(), m.group(2).strip(), rs, tent


def trecho(nota, heading):
    """(endereço do link, linha, minutos) do heading na nota, ou None."""
    ld = _importar("leitura-dia.py", "leitura_dia")
    pd = ld.carregar_modulo(RAIZ)
    n = pd.carregar(nota)
    if n is None:
        return None
    for i, nivel, txt in n.headings:
        if norm(ld.texto_cru(txt)) == norm(heading) or norm(txt) == norm(heading):
            return ld.endereco(n, i, nivel, txt), i + 1, max(1, round(ld.palavras_de(n, i, nivel) / ld.PPM))
    return None


def insumos(alvo, hoje):
    nota, heading, rs, tent = achar(alvo, hoje)
    if not rs:
        falha("esse tópico não tem resposta no log")
    t = trecho(nota, heading)
    print(f"[[{nota}#{heading}]]")
    print(f"ler: MATERIAS/{nota}.md:{t[1]} (~{t[2]} min)" if t else "ATENÇÃO: heading não achado na nota")
    sit, jan = estado(rs, hoje, tent)
    print(f"situação: {sit or 'sem trava pela regra'} · {len(rs)} respostas no histórico")
    if jan:
        motivo, fmt = diagnostico(jan, tent)
        print(f"por quê: {motivo}\ncomece por: {FORMATOS[fmt]} (formato: {fmt})")
    print("erros, do mais novo ao mais antigo:")
    for r in [r for r in reversed(rs) if r["res"] != "certa"][:8]:
        print(f"- {dia_br(r['arq'])} {r['lote']} · {r['conceito']} · marcou {r.get('marcou') or '?'}, gab {r.get('gab') or '?'}"
              f"{' · tinha certeza' if r['conf'] == '!' else ''}{' · ' + r['causa'] if r.get('causa') else ''}")
    certos = [r["conceito"] for r in reversed(rs) if conta(r)][:4]
    if certos:
        print("já sabe (use como apoio): " + " · ".join(certos))
    for d in tent:
        print(f"já tentado em {dia_br(d['dia'])}: {FORMATOS[d['formato']]}; não repita o mesmo caminho nem o mesmo exemplo")
    print(f"enunciados: grep em Erradas/Banco pelo heading · questões reais: "
          f"python3 PY/pontos-heading.py \"MATERIAS/{nota}.md\" \"{heading}\"")


def citar(txt, pre="> "):
    return [pre + l if l else pre.rstrip() for l in str(txt).strip().split("\n")]


def montar(hoje):
    dados = ler_dados()
    top = por_topico()
    hoje_d, antes = [], []
    for d in dados:
        rs = top.get((norm(d["nota"]), norm(d["heading"])), [])
        mais_novo = d is [x for x in dados if (x["nota"], x["heading"]) == (d["nota"], d["heading"])][-1]
        if d["dia"] == hoje.isoformat() and mais_novo:
            hoje_d.append(d)
        elif mais_novo and (hoje - date.fromisoformat(d["dia"])).days <= 7 and estado(rs, hoje, [d])[0] in ("em teste", "não resolveu"):
            antes.append(d)
    L = ["---", "tipo: destravar", f"data: {hoje.isoformat()}", "temporaria: true", "cssclasses:", "  - leitura", "---", ""]
    for d in hoje_d:
        c = d["conteudo"]
        L += [f"## {nome(d['heading'])}", "", f"**Onde trava:** {d['motivo']}.", ""]
        blocos = {"logica": [], "bizu": [], "confronto": []}
        if c.get("logica"):
            blocos["logica"] = ["### A lógica", "", str(c["logica"]).strip(), ""]
            if c.get("exemplo"):
                blocos["logica"] += ["> [!example]- Exemplo ilustrativo (sem lastro)"] + citar(c["exemplo"]) + [""]
        if c.get("bizu"):
            blocos["bizu"] = ["### Bizu", ""] + [f"- {x}" for x in c["bizu"]] + [""]
        if c.get("confronto"):
            cf = c["confronto"]
            blocos["confronto"] = ["### Não confunda", "", "| " + " | ".join(cf["colunas"]) + " |",
                                   "|" + " --- |" * len(cf["colunas"])] + \
                                  ["| " + " | ".join(str(x) for x in l) + " |" for l in cf["linhas"]] + [""]
        for f in sorted(blocos, key=lambda f: f != d["formato"]):   # abre pelo formato sugerido
            L += blocos[f]
        L += ["### Sem olhar", ""]
        for q in c["perguntas"]:
            L += [f"> [!question]- {q['p']}"] + citar(q["r"]) + [""]
        L += [f"> [!trecho]- Texto da nota *{d['min']} min*", f"> ![[{d['nota']}#{d['endereco']}]]", "",
              f"Fonte: {c['fonte']}", ""]
    if antes:
        L += ["## Ainda em teste", ""] + [f"- [[Destravar {d['dia']}#{nome(d['heading'])}|{nome(d['heading'])[:70]}]] · {dia_br(d['dia'])}"
                                          for d in antes] + [""]
    return "\n".join(L)


def validar(j):
    for campo in ("heading", "fonte", "perguntas"):
        if not j.get(campo):
            falha(f"falta '{campo}'")
    if not (j.get("logica") or j.get("bizu") or j.get("confronto")):
        falha("mande ao menos um: logica, bizu ou confronto")
    if not all(isinstance(q, dict) and q.get("p") and q.get("r") for q in j["perguntas"]):
        falha("cada pergunta precisa de p e r")
    if len(j.get("bizu") or []) > 5:
        falha("bizu com mais de 5 frases deixa de ser bizu")
    cf = j.get("confronto")
    if cf and any(len(l) != len(cf["colunas"]) for l in cf["linhas"]):
        falha("confronto: toda linha precisa do mesmo número de colunas")


def gravar(j, hoje, dry):
    validar(j)
    nota, heading, rs, tent = achar(j["heading"], hoje)
    t = trecho(nota, heading)
    if not t:
        falha(f"heading não existe em MATERIAS/{nota}.md: {heading}")
    tent = [d for d in tent if d["n"] != len(rs)]           # mesma trava, sem resposta nova: regrava
    _, jan = estado(rs, hoje, tent)
    motivo, fmt = diagnostico(jan, tent) if any(r["res"] != "certa" for r in jan) else ("você pediu outro caminho", "logica")
    if j.get("formato") in FORMATOS:
        fmt = j["formato"]
    elif fmt != "leitura" and not j.get(fmt):
        fmt = next(f for f in ("logica", "confronto", "bizu") if j.get(f))
    novo = dict(nota=nota, heading=heading, dia=hoje.isoformat(), n=len(rs), formato=fmt, motivo=motivo, endereco=t[0],
                min=t[2], conteudo={k: j[k] for k in ("logica", "exemplo", "bizu", "confronto", "perguntas", "fonte") if j.get(k)})
    dados = [d for d in ler_dados() if not ((norm(d["nota"]), norm(d["heading"])) == (norm(nota), norm(heading)) and d["n"] == len(rs))]
    alvo = DIA / f"Destravar {hoje.isoformat()}.md"
    if dry:
        print(json.dumps(novo, ensure_ascii=False, indent=1))
        return
    DADOS.write_text(json.dumps(dados + [novo], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    DIA.mkdir(parents=True, exist_ok=True)
    alvo.write_text(montar(hoje), encoding="utf-8")
    atualizar_fila(hoje)
    rel = alvo.relative_to(RAIZ).with_suffix("").as_posix()
    print(f"Gravado: {alvo.relative_to(RAIZ)}")
    print(f"Abrir: obsidian://open?vault={quote(RAIZ.name)}&file={quote(rel, safe='')}")
    print("Agora: 2 questões deste tópico no próximo lote, não coladas e em ângulos novos. 2 certas firmes destravam.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--notas")
    ap.add_argument("--lote")
    ap.add_argument("--data", help="dia do lote ou de hoje (AAAA-MM-DD)")
    ap.add_argument("--insumos", metavar="NOTA#HEADING")
    ap.add_argument("--gravar", metavar="JSON")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--modelo", action="store_true")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.data) if a.data else date.today()
    if a.modelo:
        print(json.dumps(MODELO, ensure_ascii=False, indent=1))
        return
    if a.insumos:
        return insumos(a.insumos, hoje)
    if a.gravar:
        return gravar(json.loads(sys.stdin.read() if a.gravar == "-" else Path(a.gravar).read_text(encoding="utf-8")), hoje, a.dry)
    chaves = None
    if a.lote:
        chaves = {ch for ch, rs in por_topico().items() if any(r["arq"][:10] == hoje.isoformat() and r["lote"] == a.lote for r in rs)}
    ts = travas(hoje, filtro_notas(a.notas) if a.notas else None, chaves)
    abertas = [t for t in ts if t["sit"] in ("travou", "não resolveu")]
    teste = [t for t in ts if t["sit"] == "em teste"]
    if a.lote:                                     # chamado pelo registro: só fala se houver o que dizer
        atualizar_fila(date.today())
        for t in abertas:
            print(linha(t))
        for t in ts:
            if t["sit"] == "destravado" and any(r["lote"] == a.lote and r["arq"][:10] == hoje.isoformat() for r in t["rs"][-2:]) \
                    and len(t["rs"]) - t["tent"][-1]["n"] <= 4:
                print(f"- DESTRAVOU: [[{t['nota']}#{t['heading']}]] — 2 certas firmes depois da explicação")
        return
    print(f"TRAVAS ABERTAS — {hoje:%d/%m/%Y}: {len(abertas)}")
    for t in abertas:
        print(linha(t))
    if teste:
        print(f"\nEM TESTE (explicadas, faltam 2 certas firmes): {len(teste)}")
        for t in teste:
            print(f"- [[{t['nota']}#{t['heading']}]] — explicada em {dia_br(t['tent'][-1]['dia'])}")


if __name__ == "__main__":
    main()
