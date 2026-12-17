#!/usr/bin/env python3
"""
leitura-dia.py — nota temporária de leitura do dia.

Junta, numa única nota, o texto dos headings que o plano do dia manda LER e REVISAR. Desde 17/12/2026
cada trecho é uma linha fechada (título, minutos, quantas vezes errou); abrir mostra só o texto
(embed ![[Nota#Heading]]) e, no fim, "Sem olhar", com os pontos errados recolhidos. Motivos, contagem
de palavras, causas e avisos do script não vão para a nota (os avisos saem no terminal).
Regerar no mesmo dia mantém as caixinhas marcadas e o que foi escrito em Anotações.
Usa o matcher do PY/plano-dia.py (tópico do checklist -> heading), importando o próprio módulo.

    python3 PY/leitura-dia.py                    # hoje
    python3 PY/leitura-dia.py --data 2026-12-10
    python3 PY/leitura-dia.py --incluir-questoes # também embute os headings de "Fazer questões"
    python3 PY/leitura-dia.py --sem-completar    # sem a seção "Completar o slot"
    python3 PY/leitura-dia.py --saida <pasta> --abrir

Padrão de saída: Painel/Dia/Leitura AAAA-MM-DD.md (nota temporária, gitignorada; apague no fim do dia).
Atenção: chamar plano() de hoje sem foto grava a foto do dia, como o próprio plano-dia.py faz.
"""
import argparse
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import quote

PPM = 200  # palavras por minuto de leitura técnica (ajuste a gosto)
MIN_PALAVRAS = 25  # heading com menos que isto só tem o título: vai para "Ainda sem texto"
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


def carregar_plano_dia(vault, dia):
    """importa PY/plano-dia.py (matcher oficial topico -> heading) e devolve o plano do dia."""
    import importlib.util
    py = vault / "PY"
    sys.path.insert(0, str(py))
    spec = importlib.util.spec_from_file_location("plano_dia", py / "plano-dia.py")
    pd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pd)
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


def resolver(item, pd):
    """(nota_stem, topico, titulo_heading, palavras) ou None."""
    nome, obj, razoes = item
    if nome == "completar":
        n = obj["nota"]
        i, nivel, txt = obj["heading"]
        titulo = pd.limpar_titulo(txt)
        topico = titulo
        cru = txt
    else:
        if not obj.heading:
            return None
        n, i, nivel, txt = obj.heading
        titulo, topico = obj.heading_txt(), obj.topico
        cru = txt
    palavras = sum(len(re.findall(r"\w+", n.linhas[j])) for j in n.escopo(i, nivel))
    cru = re.sub(r"[|\[\]]", " ", re.sub(r"^#+\s*", "", cru)).strip()  # texto exato do heading, como o _wikilink do plano
    return n.stem, topico, titulo, cru, palavras


def main():
    ap = argparse.ArgumentParser(description="Nota temporaria de leitura do dia")
    ap.add_argument("--data")
    ap.add_argument("--vault", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--saida", help="pasta de saida (padrao: <vault>/Painel/Dia)")
    ap.add_argument("--incluir-questoes", action="store_true")
    ap.add_argument("--sem-completar", action="store_true")
    ap.add_argument("--abrir", action="store_true", help="abre a nota no Obsidian")
    a = ap.parse_args()
    vault = Path(a.vault).expanduser().resolve()
    dia = date.fromisoformat(a.data) if a.data else date.today()
    pd, plano = carregar_plano_dia(vault, dia)
    por_heading, por_nota = carregar_erros(vault)
    secoes_ok = SECOES_LEITURA + (("questoes",) if a.incluir_questoes else ())

    saida = Path(a.saida).expanduser() if a.saida else vault / "Painel" / "Dia"
    saida.mkdir(parents=True, exist_ok=True)
    alvo = saida / f"Leitura {dia.isoformat()}.md"
    feitos, anotacoes = ja_escrito(alvo)

    L, total_min, n_itens, avisos, vistos, vazios = [], 0, 0, [], set(), []
    for slot in plano["slots"]:
        corpo, min_slot = [], 0
        for item in itens_do_slot(slot, secoes_ok, not a.sem_completar):
            nome, obj, _razoes = item
            r = resolver(item, pd)
            if r is None:
                vazios.append(getattr(obj, "topico", "?"))
                continue
            stem, top, titulo, cru, palavras = r
            if (stem, norm(titulo)) in vistos:
                continue
            vistos.add((stem, norm(titulo)))
            if palavras < MIN_PALAVRAS:  # só o título: não há o que ler
                vazios.append(f"[[{stem}#{cru}|{curto(titulo)}]]")
                continue
            n_itens += 1
            minutos = max(1, round(palavras / PPM))
            min_slot += minutos
            if re.search(r"[#^]", cru):
                avisos.append(f"{slot['slot']}: heading com caractere que pode quebrar o embed: {titulo}")
            es = next((por_heading[(stem, norm(x))] for x in (cru, titulo, top) if por_heading.get((stem, norm(x)))), [])
            pend = [e for e in es if e.get("situacao") in ("ainda errando", "sem retreino")]
            pontos = sem_olhar(pend or es)
            chave = f"{stem}#{cru}"
            extra = f" · errei {len(es)}×" if es else ""
            corpo += [f"> [!trecho{'|errei' if pend else ''}]- {curto(titulo)} *{minutos} min{extra}*",
                      f"> ![[{chave}]]", ">"]
            if pontos:
                corpo += ["> > [!semolhar]- Sem olhar: que ponto eu errei aqui?" if len(pontos) == 1 else
                          f"> > [!semolhar]- Sem olhar: quais {len(pontos)} pontos eu errei aqui?"]
                corpo += [f"> > - {p}" for p in pontos] + [">"]
            corpo += [f"> - [{'x' if chave in feitos else ' '}] Li este trecho %%{chave}%%", ""]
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
