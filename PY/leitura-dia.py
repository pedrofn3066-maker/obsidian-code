#!/usr/bin/env python3
"""
leitura-dia.py — nota temporária de leitura do dia.

Junta, numa única nota, o texto dos headings que o plano do dia manda LER e REVISAR
(via embeds ![[Nota#Heading]]), cada um precedido por uma caixa com os SEUS erros naquele
trecho (Erradas/Banco) e seguido da recuperação ativa (pergunta sem a resposta; a resposta
fica recolhida), mais pós-leitura e um bloco "fora do escopo" para não se perder.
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
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import quote

PPM = 200  # palavras por minuto de leitura técnica (ajuste a gosto)
SECOES_LEITURA = ("ler", "revisar")
ROTULO = {"ler": "Ler (texto novo ou ainda sem treino)", "revisar": "Revisar (releia antes de refazer)",
          "questoes": "Fazer questões (releitura opcional)"}


def ddmm(iso):
    """2026-12-08 -> 08/12 (deixa como está se não for data ISO)."""
    m = re.match(r"^\d{4}-(\d{2})-(\d{2})$", iso or "")
    return f"{m.group(2)}/{m.group(1)}" if m else (iso or "")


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


def caixa_erros(nota, es, por_nota):
    out = []
    if not es:
        n = len(por_nota.get(nota, []))
        return [f"> [!success] Sem erros registrados neste heading ({n} na nota inteira)."]
    es = sorted(es, key=lambda d: d.get("data", ""), reverse=True)
    ainda = [e for e in es if e.get("situacao") == "ainda errando"]
    sem = [e for e in es if e.get("situacao") == "sem retreino"]
    causas = Counter(e["causa"] for e in es if e.get("causa"))
    rein = max(int(e.get("erros_heading") or 0) for e in es)
    tipo = "danger" if (ainda or rein >= 3) else "warning"
    out.append(f"> [!{tipo}]- Seus erros neste trecho: {len(es)} ({len(ainda)} ainda errando, {len(sem)} sem retreino)")
    if rein >= 3:
        out.append(f"> Heading reincidente: {rein} erros acumulados. Leia devagar e pare em cada exceção.")
    if causas:
        out.append("> Causas registradas: " + ", ".join(f"{k} ×{v}" for k, v in causas.most_common()))
    else:
        out.append("> Causa ainda não classificada nestes erros (o log da /aula só grava a causa desde 04/12).")
    for e in es[:5]:
        m = f" · marquei {e['marquei']}, gab. {e['gab']}" if e.get("marquei") else ""
        c = f" · {e['causa']}" if e.get("causa") else ""
        out.append(f"> - {ddmm(e.get('data', ''))} · {e.get('tema', '')}{m}{c} · [[{e['_arq']}|nota do erro]]")
    if len(es) > 5:
        out.append(f"> - … e mais {len(es) - 5} no [[Erradas/Banco.base|Banco de erros]]")
    return out


def recuperacao(erros):
    """Até 4 pares (pergunta, resposta), um por tema de erro. A pergunta não traz a regra:
    usa só o que vem antes do ':' do tema (ou do conceito) como pista, se tiver até 6 palavras; senão,
    pergunta pelo erro (data e alternativas). A resposta é o tema, e vai recolhida."""
    pares, vistos = [], set()
    for e in sorted(erros, key=lambda d: d.get("data", "")):
        tema, conc = (e.get("tema") or "").strip(), (e.get("conceito") or "").strip()
        if not tema or tema in vistos:
            continue
        vistos.add(tema)
        pista = next((t.split(":", 1)[0].strip() for t in (tema, conc) if ":" in t), "")
        if len(pista) >= 3 and len(pista.split()) <= 6:  # pista longa já costuma trazer a regra
            q = f"O que vale para **{pista}**? Diga a regra e a pegadinha."
        else:
            alt = f" (marquei {e['marquei']}, gab. {e['gab']})" if e.get("marquei") else ""
            q = f"Erro de {ddmm(e.get('data', ''))}{alt}: qual era a regra e o que a alternativa errada trocou?"
        r = tema
        pares.append((q, r))
        if len(pares) == 4:
            break
    return pares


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

    L = []
    total_min, n_itens, avisos, vistos = 0, 0, [], set()
    for slot in plano["slots"]:
        corpo, ult = [], None
        for item in itens_do_slot(slot, secoes_ok, not a.sem_completar):
            nome, obj, razoes = item
            r = resolver(item, pd)
            if r is None:
                avisos.append(f"{slot['slot']}: '{getattr(obj, 'topico', '?')}' ainda sem heading com texto (nada a ler)")
                continue
            stem, top, titulo, cru, palavras = r
            if (stem, norm(titulo)) in vistos:
                continue
            vistos.add((stem, norm(titulo)))
            n_itens += 1
            if nome != ult:
                rot = ROTULO.get(nome, "Completar o slot (texto sem treino ou conceitos vencidos)")
                corpo += [f"### {rot}", ""]
                ult = nome
            minutos = max(1, round(palavras / PPM)) if palavras else None
            total_min += minutos or 0
            if re.search(r"[#^]", cru):
                avisos.append(f"{slot['slot']}: heading com caractere que pode quebrar o embed: {titulo}")
            es = next((por_heading[(stem, norm(x))] for x in (cru, titulo, top) if por_heading.get((stem, norm(x)))), [])
            tempo = f" · ~{minutos} min ({palavras} palavras)" if minutos else ""
            motivo = "; ".join(str(x) for x in razoes if x)
            corpo += [f"- [ ] **{titulo}** · {stem}{tempo}" + (f" · motivo: {motivo}" if motivo else ""), ""]
            corpo += caixa_erros(stem, es, por_nota) + [""]
            corpo += [f"![[{stem}#{cru}]]", ""]
            pares = recuperacao(es)
            if pares:
                corpo += ["> [!question]- Recuperação ativa (responda sem voltar ao texto)"]
                corpo += [f"> {i}. {q}" for i, (q, _r) in enumerate(pares, 1)]
                corpo += [">", "> > [!check]- Respostas"]
                corpo += [f"> > {i}. {r}" for i, (_q, r) in enumerate(pares, 1)] + [""]
            corpo += ["---", ""]
        if corpo:
            L += [f"## {slot['slot']} - {slot.get('rotulo', '')}", ""] + corpo
    plano_html = f"obsidian://shell-commands/?vault={quote(vault.name)}&execute=planodia01"
    L = ["---", "tipo: leitura-dia", f"data: {dia.isoformat()}", "temporaria: true", "---",
         f"**{dia.strftime('%d/%m/%Y')}** · ~{total_min} min de leitura em {n_itens} heading(s) · "
         f"[plano do dia]({plano_html}) · [[Painel/Plano do dia#Leitura do dia (desde 11/12/2026)|como funciona]]", "",
         "> [!important] Regra do dia",
         "> Leia só o que está nesta nota, na ordem. Se surgir vontade de abrir outra coisa, anote em "
         "**Fora do escopo** no fim e siga. Esta nota é temporária: apague ao fechar o dia.", ""] + L
    L += ["## Pós-leitura", "",
          "- [ ] Marquei no plano o que li e anotei dúvida ou erro novo no caderno ERRO da matéria",
          "- [ ] Reli os headings de caixa vermelha antes das questões", "",
          "## Fora do escopo (não ler hoje)", "", "- ", "",
          "## Dúvidas e apontamentos", "", "- ", ""]
    if avisos:
        L += ["## Avisos do script", ""] + [f"- {x}" for x in avisos] + [""]
    saida = Path(a.saida).expanduser() if a.saida else vault / "Painel" / "Dia"
    saida.mkdir(parents=True, exist_ok=True)
    alvo = saida / f"Leitura {dia.isoformat()}.md"
    alvo.write_text("\n".join(L), encoding="utf-8")
    print(f"Gravado: {alvo} (~{total_min} min, {len(avisos)} aviso(s))")
    if a.abrir:
        import webbrowser
        rel = alvo.relative_to(vault).with_suffix("").as_posix()
        webbrowser.open(f"obsidian://open?vault={quote(vault.name)}&file={quote(rel, safe='')}")


if __name__ == "__main__":
    main()
