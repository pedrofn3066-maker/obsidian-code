#!/usr/bin/env python3
"""
leitura-dia.py — nota temporária de leitura do dia.

Junta, numa única nota, o texto dos headings que o plano do dia manda LER e REVISAR. Desde 17/12/2026
cada trecho é uma linha fechada (título, minutos, quantas vezes errou); abrir mostra só o texto
(embed ![[Nota#Heading]]) e, no fim, "Sem olhar", com os pontos errados recolhidos. Motivos, contagem
de palavras, causas e avisos do script não vão para a nota (os avisos saem no terminal).
Desde 21/12/2026: "Sem olhar" vem antes do texto (tentar lembrar, depois ler); heading com mais de TETO_TRECHO minutos
entra só pelos subtópicos errados (ou pelos mais cobrados pela FGV); o slot embute até TETO_SLOT minutos, e o resto
fica em links no "Se sobrar tempo"; erro de desatenção não embute texto (o plano manda não reler).
Desde 23/12/2026, nas matérias de peso 2 o slot com caderno começa por até 2 trechos ainda não lidos do tema dele
(bloco -> headings em Painel/dados/caderno-headings.json, mantido à mão; --conferir-mapa acha título que mudou).
O que foi marcado em "Li este trecho" é guardado em Painel/dados/leituras.json (o edital mostra "lido").
Regerar no mesmo dia mantém as caixinhas marcadas e o que foi escrito em Anotações.
Usa o matcher do PY/plano-dia.py (tópico do checklist -> heading), importando o próprio módulo.

    python3 PY/leitura-dia.py                    # hoje
    python3 PY/leitura-dia.py --data 2026-12-10
    python3 PY/leitura-dia.py --incluir-questoes # também embute os headings de "Fazer questões"
    python3 PY/leitura-dia.py --sem-completar    # sem a seção "Completar o slot"
    python3 PY/leitura-dia.py --colher           # só guarda os trechos marcados (o plano-dia.py roda isto)
    python3 PY/leitura-dia.py --saida <pasta> --abrir

Padrão de saída: Painel/Dia/Leitura AAAA-MM-DD.md (nota temporária, gitignorada; apague no fim do dia).
Atenção: chamar plano() de hoje sem foto grava a foto do dia, como o próprio plano-dia.py faz.
"""
import argparse
import json
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import quote

PPM = 200  # palavras por minuto de leitura técnica (ajuste a gosto)
MIN_PALAVRAS = 25  # heading com menos que isto só tem o título: vai para "Ainda sem texto"
TETO_TRECHO = 12   # minutos por trecho; acima disto entram só os subtópicos que importam (é o tempo de Revisar)
TETO_CADERNO = 12  # minutos do tema do caderno por slot, dentro do TETO_SLOT
MIN_CADERNO = 60   # palavras: abaixo disto o heading só apresenta os subtópicos
MAX_CADERNO = 2    # trechos do tema do caderno por slot
TETO_SLOT = 25     # minutos de leitura embutida por slot; o resto vira link
SECOES_LEITURA = ("ler", "revisar")


def duracao(m):
    return f"{m // 60}h{m % 60:02d}" if m >= 60 else f"{m} min"


def curto(titulo):
    """Título do trecho sem a referência legal entre parênteses do fim, que o próprio texto já traz."""
    t = re.sub(r"\s*\([^()]*\)\s*$", "", titulo).strip() or titulo
    t = re.sub(r"[\[\]|*]", " ", t)
    t = t.capitalize() if t.isupper() and len(t.split()) > 2 else t
    return t if len(t) <= 90 else t[:90].rsplit(" ", 1)[0] + "…"


def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    return re.sub(r"\s+", " ", "".join(c for c in s if not unicodedata.combining(c))).strip().lower()


def fm(texto):
    if not texto.startswith("---"):
        return {}
    fim = texto.find("\n---", 3)
    d = {}
    for ln in texto[3:fim].splitlines():
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", ln)
        if m:
            d[m.group(1)] = m.group(2).strip().strip('"')
    return d


def carregar_erros(vault):
    por_heading, por_nota = defaultdict(list), defaultdict(list)
    for p in (vault / "Erradas" / "Banco").glob("*.md"):
        d = fm(p.read_text(encoding="utf-8"))
        if d.get("tipo") != "erro-banco":
            continue
        d["_arq"] = p.stem
        por_heading[(d.get("nota", ""), norm(d.get("secao", "")))].append(d)
        por_nota[d.get("nota", "")].append(d)
    return por_heading, por_nota


def sem_olhar(es):
    """Os pontos errados no heading, do mais novo para o mais antigo, sem repetir o tema (máx. 4)."""
    vistos, out = [], []
    for e in sorted(es, key=lambda d: d.get("data", ""), reverse=True):
        tema = re.sub(r"\s*\([^()]*(?:certeza|reincid|\dª vez)[^()]*\)\s*$", "", (e.get("tema") or "").strip())
        tema = re.sub(r"^reincidente:\s*", "", tema)
        pal = {w for w in re.findall(r"\w+", norm(tema)) if len(w) > 3}
        if not tema or any(len(pal & v) >= 0.6 * max(1, min(len(pal), len(v))) for v in vistos):
            continue  # o mesmo ponto com outra redação
        vistos.append(pal)
        tema = re.sub(r"[|\[\]]", " ", tema[:1].upper() + tema[1:])
        out.append(f"[[{e['_arq']}|{tema}]]")
    return out[:4]


def ja_escrito(alvo):
    """(headings marcados, anotações) da versão anterior da nota, para regerar sem perder."""
    if not alvo.exists():
        return set(), ""
    txt = alvo.read_text(encoding="utf-8")
    feitos = set(re.findall(r"^> - \[[xX]\] Li .*?%%(.+?)%%", txt, re.M))
    notas = [x.strip() for x in re.findall(r"^## (?:Anotações|Fora do escopo[^\n]*|Dúvidas e apontamentos)\n(.*?)(?=^## |\Z)", txt, re.M | re.S)]
    return feitos, "\n".join(x for x in notas if x.strip("- \n"))


def colher(vault, chave_heading):
    """Guarda em Painel/dados/leituras.json os trechos marcados nas notas de leitura: {"nota#chave": "AAAA-MM-DD"}."""
    arq = vault / "Painel" / "dados" / "leituras.json"
    try:
        lidos = json.loads(arq.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        lidos = {}
    antes = dict(lidos)
    for f in sorted((vault / "Painel" / "Dia").glob("Leitura *.md")):
        for k in ja_escrito(f)[0]:
            stem, _, head = k.partition("#")
            lidos[f"{stem}#{chave_heading(head.rpartition('#')[2])}"] = f.stem.split()[-1]
    if lidos != antes:
        arq.write_text(json.dumps(lidos, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    return lidos


def carregar_modulo(vault):
    """importa PY/plano-dia.py (matcher oficial topico -> heading)."""
    import importlib.util
    py = vault / "PY"
    sys.path.insert(0, str(py))
    spec = importlib.util.spec_from_file_location("plano_dia", py / "plano-dia.py")
    pd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pd)
    return pd


def carregar_plano_dia(vault, dia):
    """módulo do plano e o plano do dia."""
    pd = carregar_modulo(vault)
    return pd, pd.plano(dia, refazer=False)


def itens_do_slot(slot, secoes_ok, com_completar):
    out = []
    for nome, itens in slot["secoes"]:
        if nome not in secoes_ok:
            continue
        for u, razoes, _extra in itens:
            out.append((nome, u, razoes))
    if com_completar:
        for c in (slot.get("completar") or []):
            if isinstance(c, dict):
                out.append(("completar", c, [c.get("tipo", "")]))
    return out


def texto_cru(txt):
    return re.sub(r"[|\[\]]", " ", re.sub(r"^#+\s*", "", txt)).strip()  # texto exato do heading, como o _wikilink do plano


def endereco(n, i, nivel, txt):
    """Texto do link: o heading; se o título se repete na nota ("Resumo do capítulo"), "pai#heading", senão abre o 1º."""
    cru = texto_cru(txt)
    if sum(texto_cru(t) == cru for _, _, t in n.headings) < 2:
        return cru
    pai = next((t for j, nv, t in reversed(n.headings) if j < i and nv < nivel), None)
    return f"{texto_cru(pai)}#{cru}" if pai else cru


def palavras_de(n, i, nivel):
    return sum(len(re.findall(r"\w+", n.linhas[j])) for j in n.escopo(i, nivel))


def resolver(item, pd):
    """(nota, linha, nível, texto do heading, tópico) ou None."""
    nome, obj, _razoes = item
    if nome == "completar":
        i, nivel, txt = obj["heading"]
        return obj["nota"], i, nivel, txt, pd.limpar_titulo(txt)
    if not obj.heading:
        return None
    n, i, nivel, txt = obj.heading
    return n, i, nivel, txt, obj.topico


def recortar(n, i, nivel, txt, erros_de, incid, pd):
    """[(linha, nível, texto)] a embutir: o heading inteiro se couber em TETO_TRECHO; senão os subtópicos com erro
    pendente (ou, sem nenhum, os que a banca mais cobrou), do mais importante para o menos, até o teto."""
    if palavras_de(n, i, nivel) <= TETO_TRECHO * PPM:
        return [(i, nivel, txt)]
    esc = n.escopo(i, nivel)
    subs = [(j, nv, tx) for j, nv, tx in n.headings if j in esc and palavras_de(n, j, nv) >= MIN_PALAVRAS]
    if not subs:
        return [(i, nivel, txt)]
    def nota_sub(h):
        es = erros_de(n.stem, h[2])
        pend = sum(e.get("situacao") in ("ainda errando", "sem retreino") for e in es)
        return pend, len(es), incid.get((n.stem, pd.chave_heading(h[2])), 0)
    ordem = sorted(subs, key=lambda h: tuple(-x for x in nota_sub(h)))
    if nota_sub(ordem[0])[0]:
        ordem = [h for h in ordem if nota_sub(h)[0]]
    out, usado = [], 0
    for j, nv, tx in ordem:
        w = palavras_de(n, j, nv)
        if any(j in n.escopo(a, b) or a in n.escopo(j, nv) for a, b, _ in out):
            continue  # um já contém o outro
        if usado + w <= TETO_TRECHO * PPM:
            out.append((j, nv, tx))
            usado += w
    return sorted(out) or [min(ordem, key=lambda h: palavras_de(n, h[0], h[1]))]


def mapa_cadernos(vault):
    """{id da disciplina: {bloco: ["Nota#começo do heading"]}}."""
    try:
        return json.loads((vault / "Painel" / "dados" / "caderno-headings.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def headings_do_seletor(sel, pd):
    """Headings da nota iguais ao seletor; sem nenhum igual, os que começam por ele."""
    stem, _, ini = sel.lstrip("!").partition("#")
    if not pd.existe_nota(stem):
        return []
    n, alvo = pd.carregar(stem), norm(ini)
    limpo = lambda t: norm(re.sub(r"^[-\s]+", "", texto_cru(t)))
    hs = [(n, i, nv, t) for i, nv, t in n.headings if nv > 1]
    return ([h for h in hs if limpo(h[3]).rstrip(";. ") == alvo.rstrip(";. ")]
            or [h for h in hs if limpo(h[3]).startswith(alvo)])


def partes(n, i, nivel, txt):
    """O heading, se couber em TETO_CADERNO; senão os filhos dele, do mesmo jeito."""
    if palavras_de(n, i, nivel) <= TETO_CADERNO * PPM:
        return [(n, i, nivel, txt)]
    filhos, fim = [], -1
    esc = n.escopo(i, nivel)
    for j, nv, t in n.headings:
        if j != i and j in esc and j > fim:
            filhos += partes(n, j, nv, t)
            fim = max(n.escopo(j, nv), default=j)
    return filhos or [(n, i, nivel, txt)]


def tema_do_caderno(cad, mapa, lidos, erros_de, incid, pd):
    """Até MAX_CADERNO trechos não lidos do tema do caderno: primeiro o seletor com "!" no mapa (ponto fraco do Pedro),
    depois erro pendente, o que a FGV mais cobrou e a ordem da nota."""
    blocos = {k.upper(): v for k, v in mapa.get(str((cad or {}).get("id")), {}).items()}
    cands, vistos = [], set()
    for sel in blocos.get((cad or {}).get("rom", "").upper(), []):
        for h in headings_do_seletor(sel, pd):
            for n, i, nv, t in partes(*h):
                w = palavras_de(n, i, nv)
                if ((n.stem, i) in vistos or w < MIN_CADERNO or f"{n.stem}#{pd.chave_heading(texto_cru(t))}" in lidos
                        or re.search(r"mapa de cobranca|questoes comentadas|^percentual|^checklist", norm(t))):
                    continue
                vistos.add((n.stem, i))
                pend = sum(e.get("situacao") in ("ainda errando", "sem retreino") for e in erros_de(n.stem, t))
                cands.append(((not sel.startswith("!"), -pend, -incid.get((n.stem, pd.chave_heading(t)), 0), len(cands)), w, (n, i, nv, t)))
    out, usado = [], 0
    for _, w, h in sorted(cands, key=lambda c: c[0]):
        if len(out) < MAX_CADERNO and usado + w <= TETO_CADERNO * PPM:
            out.append(h)
            usado += w
    return out or [h for _, _, h in sorted(cands, key=lambda c: c[1])[:1]]


def conferir_mapa(vault, pd):
    ruins = [f"{d} {b}: {s}" for d, bl in mapa_cadernos(vault).items() for b, ss in bl.items() for s in ss
             if not headings_do_seletor(s, pd)]
    print("\n".join(["sem heading na nota:"] + ruins) if ruins else "mapa ok")


def main():
    ap = argparse.ArgumentParser(description="Nota temporaria de leitura do dia")
    ap.add_argument("--data")
    ap.add_argument("--vault", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--saida", help="pasta de saida (padrao: <vault>/Painel/Dia)")
    ap.add_argument("--incluir-questoes", action="store_true")
    ap.add_argument("--sem-completar", action="store_true")
    ap.add_argument("--colher", action="store_true", help="só guarda os trechos marcados em Painel/dados/leituras.json")
    ap.add_argument("--abrir", action="store_true", help="abre a nota no Obsidian")
    ap.add_argument("--conferir-mapa", action="store_true", help="confere Painel/dados/caderno-headings.json com as notas")
    a = ap.parse_args()
    vault = Path(a.vault).expanduser().resolve()
    dia = date.fromisoformat(a.data) if a.data else date.today()
    if a.colher:
        print(f"{len(colher(vault, carregar_modulo(vault).chave_heading))} trechos lidos guardados")
        return
    if a.conferir_mapa:
        conferir_mapa(vault, carregar_modulo(vault))
        return
    pd, plano = carregar_plano_dia(vault, dia)
    lidos, mapa = colher(vault, pd.chave_heading), mapa_cadernos(vault)
    incid = pd.incidencia_banca()
    por_heading, por_nota = carregar_erros(vault)

    def erros_de(stem, *textos):
        return next((por_heading[(stem, norm(x))] for tx in textos for x in (texto_cru(tx), pd.limpar_titulo(tx), tx)
                     if por_heading.get((stem, norm(x)))), [])
    secoes_ok = SECOES_LEITURA + (("questoes",) if a.incluir_questoes else ())

    saida = Path(a.saida).expanduser() if a.saida else vault / "Painel" / "Dia"
    saida.mkdir(parents=True, exist_ok=True)
    alvo = saida / f"Leitura {dia.isoformat()}.md"
    feitos, anotacoes = ja_escrito(alvo)

    L, total_min, n_itens, avisos, vistos, vazios = [], 0, 0, [], set(), []
    for slot in plano["slots"]:
        trechos, sobra = [], []
        # os marcados hoje continuam na nota ao regerar: só conta como lido o de outro dia
        antes_de_hoje = {k for k, d in lidos.items() if d != dia.isoformat()}
        tema = [("caderno", h, []) for h in tema_do_caderno(slot.get("caderno"), mapa, antes_de_hoje, erros_de, incid, pd)]
        for item in tema + itens_do_slot(slot, secoes_ok, not a.sem_completar):
            do_cad = item[0] == "caderno"
            r = (*item[1], pd.limpar_titulo(item[1][3])) if do_cad else resolver(item, pd)
            if r is None:
                vazios.append(getattr(item[1], "topico", "?"))
                continue
            n, i0, nv0, txt0, topico = r
            nao_reler = any("não releia" in x for x in item[2])
            for i, nivel, txt in ([(i0, nv0, txt0)] if do_cad else recortar(n, i0, nv0, txt0, erros_de, incid, pd)):
                cru, titulo, palavras = endereco(n, i, nivel, txt), pd.limpar_titulo(txt), palavras_de(n, i, nivel)
                if (n.stem, norm(cru)) in vistos:
                    continue
                vistos.add((n.stem, norm(cru)))
                if palavras < MIN_PALAVRAS:  # só o título: não há o que ler
                    vazios.append(f"[[{n.stem}#{cru}|{curto(titulo)}]]")
                    continue
                es = erros_de(n.stem, txt, *([topico] if i == i0 else []))
                pend = [e for e in es if e.get("situacao") in ("ainda errando", "sem retreino")]
                trechos.append((n.stem, cru, titulo, 0 if nao_reler else max(1, round(palavras / PPM)), es, pend, nao_reler, do_cad))
        # cabe no teto do slot: primeiro o tema do caderno, depois o que tem erro pendente, depois o que já errou; a ordem do plano desempata
        min_slot, dentro = 0, set()
        for k in sorted(range(len(trechos)), key=lambda k: (not trechos[k][7], not trechos[k][5], not trechos[k][4])):
            if not dentro or min_slot + trechos[k][3] <= TETO_SLOT:
                dentro.add(k)
                min_slot += trechos[k][3]
        corpo = []
        for k, (stem, cru, titulo, minutos, es, pend, nao_reler, do_cad) in enumerate(trechos):
            chave = f"{stem}#{cru}"
            if k not in dentro:
                sobra.append(f"[[{chave}|{curto(titulo)}]] · {minutos} min")
                continue
            n_itens += 1
            if re.search(r"[#^]", cru.rpartition("#")[2]):
                avisos.append(f"{slot['slot']}: heading com caractere que pode quebrar o embed: {titulo}")
            pontos = sem_olhar(pend or es)
            extra = f" · errei {len(es)}×" if es else ""
            if do_cad:
                extra = " · antes do caderno" + extra
            tempo = "não reler" if nao_reler else f"{minutos} min"
            corpo.append(f"> [!trecho{'|errei' if pend else ''}]- {curto(titulo)} *{tempo}{extra}*")
            if pontos:
                corpo += ["> > [!semolhar]- Antes de ler: que ponto eu errei aqui?" if len(pontos) == 1 else
                          f"> > [!semolhar]- Antes de ler: quais {len(pontos)} pontos eu errei aqui?"]
                corpo += [f"> > - {p}" for p in pontos] + [">"]
            if nao_reler:
                corpo += [f"> Erro de desatenção: refaça as questões sem reler. [[{chave}|Abrir o texto]]", ""]
                continue
            corpo += [f"> ![[{chave}]]", ">",
                      f"> - [{'x' if chave in feitos else ' '}] Li este trecho %%{chave}%%", ""]
        if sobra:
            corpo += [f"> [!semolhar]- Se sobrar tempo ({len(sobra)})"] + [f"> - {x}" for x in sobra] + [""]
        if corpo:
            total_min += min_slot
            L += [f"## {slot['slot']} · {slot.get('rotulo', '')} *{duracao(min_slot)}*", ""] + corpo
    cofre = quote(vault.name)
    dias = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
    L = ["---", "tipo: leitura-dia", f"data: {dia.isoformat()}", "temporaria: true", "cssclasses:", "  - leitura", "---",
         f"**{dias[dia.weekday()]}, {dia:%d/%m}** · {n_itens} trechos · {duracao(total_min)} · "
         f"[plano do dia](obsidian://shell-commands/?vault={cofre}&execute=planodia01)", ""] + L
    L += ["## Anotações", "", anotacoes or "- ", ""]
    if vazios:
        L += ["> [!semolhar]- Ainda sem texto na nota (" + str(len(vazios)) + ")"] + [f"> - {v}" for v in vazios] + [""]
    alvo.write_text("\n".join(L), encoding="utf-8")
    print(f"Gravado: {alvo} (~{total_min} min, {n_itens} trechos, {len(vazios)} sem texto)")
    for x in avisos:
        print("aviso:", x)
    if a.abrir:
        import webbrowser
        rel = alvo.relative_to(vault).with_suffix("").as_posix()
        webbrowser.open(f"obsidian://open?vault={quote(vault.name)}&file={quote(rel, safe='')}")


if __name__ == "__main__":
    main()
