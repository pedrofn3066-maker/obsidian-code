#!/usr/bin/env python3
"""
erros-dias.py — arruma a seção "## 💭 Dúvidas respondidas" dos cadernos de erros:
cada dia vira um bloco recolhível (`> [!calendar]- 📅 DD/MM/AAAA (…)`, o mesmo estilo do
painel Claude - Controle de Estudos Diários) e os dias ficam do mais novo (topo) para o mais antigo.

    python3 PY/erros-dias.py "Erradas/ERRO DIREITO TRIBUTÁRIO.md"   # uma nota
    python3 PY/erros-dias.py --todas                                 # Erradas/ERRO*.md e LTM ISS SANTOS/ERRO*.md
    python3 PY/erros-dias.py --todas --dry-run                       # só diz o que mudaria

É idempotente: lê a nota tanto no formato plano (`### dd/mm` + callouts `> [!question]-`, que é o que
/tirar-duvida e /tec-erros escrevem) quanto no formato já agrupado, e devolve sempre o formato agrupado.
Rode depois de gravar qualquer entrada nova. Mantém o heading `### dd/mm` (os links `[[ERRO X#27/09]]`
continuam valendo), a ordem das entradas dentro do dia e as linhas `^q…` de bloco (viram `> ^q…`).
Entrada sem heading de dia (as primeiras do caderno de LTM) entra no dia do próprio título.
"""
import argparse
import re
import sys
from datetime import date
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
SECAO = "## 💭 Dúvidas respondidas"
RE_DIA = re.compile(r"^### (\d{2})/(\d{2})\s*$")
RE_ENTRADA = re.compile(r"^> \[!question\]")
RE_TITULO = re.compile(r"^> \[!question\]-?\s+(\d{2})/(\d{2})\b")
RE_CAL = re.compile(r"^> \[!calendar\]")
RE_ID = re.compile(r"^\^[A-Za-z0-9-]+\s*$")
INTRO = ("*(Dúvidas tiradas com `/tirar-duvida`, com a questão e o apontamento. Uma por callout, "
         "agrupadas por dia: o dia mais novo fica no topo e cada dia é um bloco recolhível.)*")


def ano(mes):
    return 2027 if mes <= 6 else 2026  # o cofre começou em ago/2026; jan-jun é 2027


def desembrulhar(bloco):
    """Linhas planas de um bloco calendar (sem a 1ª linha, o título): tira um nível de '>'.
    '> >' é linha em branco DENTRO de uma entrada ('>' no formato plano); '>' sozinho é separador
    entre entradas ('' no plano). Um '>' sozinho no meio de uma entrada (formato antigo, com o
    nível perdido) é reconhecido por não ser seguido de uma nova entrada ou de um '> ^id'."""
    saida = []
    for k, l in enumerate(bloco[1:]):
        seguinte = bloco[k + 2] if k + 2 < len(bloco) else None
        if l == ">":
            fim_entrada = seguinte is None or re.match(r"^> > \[!question\]", seguinte) or seguinte.startswith("> ^")
            saida.append("" if fim_entrada else ">")
        elif l == "> >":
            saida.append(">")
        elif l.startswith("> "):
            saida.append(l[2:])
        else:
            saida.append(l)
    return saida


def entradas_de(linhas):
    """Quebra linhas planas em [('entrada', [linhas]), ('id', linha), ('outro', linha)]."""
    itens, i, n = [], 0, len(linhas)
    while i < n:
        l = linhas[i]
        if RE_ENTRADA.match(l):
            j = i
            while j < n and linhas[j].startswith(">"):
                j += 1
            itens.append(("entrada", linhas[i:j]))
            i = j
        elif RE_ID.match(l):
            itens.append(("id", l.strip()))
            i += 1
        elif l.strip() == "":
            i += 1
        else:
            itens.append(("outro", l))
            i += 1
    return itens


def processar(texto):
    """(novo_texto, resumo) — resumo = lista de (dd/mm, n entradas) na ordem final, ou None se não há seção."""
    linhas = texto.split("\n")
    ini = next((k for k, l in enumerate(linhas) if l.strip() == SECAO), None)
    if ini is None:
        return texto, None
    fim = next((k for k in range(ini + 1, len(linhas)) if linhas[k].startswith("## ")), len(linhas))
    corpo = linhas[ini + 1:fim]

    # 1) separa o corpo em grupos por heading de dia (e o que vem antes do 1º heading)
    grupos, atual, solto = {}, None, []
    k = 0
    while k < len(corpo):
        l = corpo[k]
        m = RE_DIA.match(l)
        if m:
            atual = (int(m.group(2)), int(m.group(1)))  # (mes, dia)
            grupos.setdefault(atual, [])
            k += 1
            continue
        if RE_CAL.match(l):  # bloco calendar já existente: desembrulha
            j = k
            while j < len(corpo) and corpo[j].startswith(">"):
                j += 1
            alvo = grupos.setdefault(atual, []) if atual else solto
            alvo.extend(entradas_de(desembrulhar(corpo[k:j])))
            k = j
            continue
        if RE_ENTRADA.match(l):
            j = k
            while j < len(corpo) and corpo[j].startswith(">"):
                j += 1
            item = ("entrada", corpo[k:j])
            (grupos.setdefault(atual, []) if atual else solto).append(item)
            k = j
            continue
        if RE_ID.match(l):
            (grupos.setdefault(atual, []) if atual else solto).append(("id", l.strip()))
        elif l.strip() and not l.startswith("*(Dúvidas tiradas"):
            (grupos.setdefault(atual, []) if atual else solto).append(("outro", l))
        k += 1

    # 2) entradas sem heading entram, na frente, no dia do próprio título
    soltas = {}
    for it in solto:
        chave = (0, 0)
        if it[0] == "entrada":
            m = RE_TITULO.match(it[1][0])
            chave = (int(m.group(2)), int(m.group(1))) if m else (0, 0)
        soltas.setdefault(chave, []).append(it)
    for chave, its in soltas.items():
        grupos[chave] = its + grupos.get(chave, [])

    # 3) monta a saída: dias do mais novo ao mais antigo
    ordem = sorted((c for c in grupos if c != (0, 0)), key=lambda c: (ano(c[0]), c[0], c[1]), reverse=True)
    saida = ["", INTRO, ""]
    resumo = []
    for mes, dia in ordem:
        its = grupos[(mes, dia)]
        n = sum(1 for t, _ in its if t == "entrada")
        resumo.append((f"{dia:02d}/{mes:02d}", n))
        rotulo = "dúvida" if n == 1 else "dúvidas"
        saida += [f"### {dia:02d}/{mes:02d}", "",
                  f"> [!calendar]- 📅 {dia:02d}/{mes:02d}/{ano(mes)} ({n} {rotulo} · clique para expandir)"]
        primeiro = True
        for t, conteudo in its:
            if t == "entrada":
                # linhas em branco no fim da entrada não são conteúdo: sem isso, cada passada
                # grudava mais uma (o separador seguinte era lido como branco da entrada; 09/11)
                conteudo = list(conteudo)
                while len(conteudo) > 1 and not conteudo[-1].strip(" >"):
                    conteudo.pop()
                if not primeiro:
                    saida.append(">")
                saida += ["> " + x for x in conteudo]  # linha em branco da entrada vira "> >"
                primeiro = False
            elif t == "id":
                saida += [">", f"> {conteudo}"]
            else:
                saida += [">", f"> {conteudo}"]
        saida.append("")
    if (0, 0) in grupos:  # sem data nenhuma: não perde o conteúdo
        for t, conteudo in grupos[(0, 0)]:
            saida += conteudo if t == "entrada" else [conteudo]
        saida.append("")
    novo = linhas[:ini + 1] + saida + linhas[fim:]
    return "\n".join(novo), resumo


RE_CALLOUT = re.compile(r"^((?:> ?)+)\[!\w+")


def fechar_callouts(texto):
    """(texto, n) — conserta callout irmão escrito DENTRO do anterior (desde 09/11/2026).

    Um callout que começa logo depois de uma linha em branco do MESMO nível ('> > >' antes de
    '> > > [!example]- 🧩 Quadro') fica dentro do callout anterior como texto: o Obsidian não o
    reconhece e a tabela dele sai crua. O certo é a linha de antes ter um '>' a menos ('> >'), que
    fecha o anterior. Nível 1 (o próprio [!calendar]) não é tocado.
    """
    linhas, n = texto.split("\n"), 0
    saida = linhas[:1]
    for i in range(1, len(linhas)):
        m = RE_CALLOUT.match(linhas[i])
        if m:
            d = m.group(1).count(">")
            ant = saida[-1]
            s = ant.strip()
            if d >= 3 and s and set(s) <= {">", " "} and s.count(">") == d:
                saida[-1] = " ".join([">"] * (d - 1))   # branco do mesmo nível → um nível acima
                n += 1
        saida.append(linhas[i])
    return "\n".join(saida), n


def conteudo_util(texto):
    """Linhas de conteúdo sem prefixos '>' e espaços, para provar que nada se perdeu."""
    out = []
    for l in texto.split("\n"):
        s = re.sub(r"^(>\s*)+", "", l).strip()
        if s and not s.startswith("[!calendar]") and not s.startswith("*(Dúvidas tiradas") and not RE_DIA.match(l):
            out.append(s)
    return sorted(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("notas", nargs="*")
    ap.add_argument("--todas", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    caminhos = [Path(n) for n in a.notas]
    if a.todas:
        caminhos += sorted((VAULT / "Erradas").glob("ERRO*.md")) + sorted((VAULT / "LTM ISS SANTOS").glob("ERRO*.md"))
    if not caminhos:
        sys.exit(__doc__)
    erro = False
    for c in caminhos:
        c = c if c.is_absolute() else (VAULT / c if not c.exists() else c.resolve())
        antes = c.read_text(encoding="utf-8")
        depois, resumo = processar(antes)
        if resumo is None:
            print(f"- {c.name}: sem seção '{SECAO}', nada a fazer")
            continue
        depois, n_fix = fechar_callouts(depois)
        n_ant = len(re.findall(r"^>(?: >)* \[!question\]", antes, re.M))
        n_dep = len(re.findall(r"^>(?: >)* \[!question\]", depois, re.M))
        if n_ant != n_dep or conteudo_util(antes) != conteudo_util(depois):
            print(f"! {c.name}: a conferência de conteúdo falhou (entradas {n_ant} → {n_dep}); não gravei")
            erro = True
            continue
        l_ant, l_dep = antes.count("\n"), depois.count("\n")
        if l_dep > l_ant * 1.02 + 5:
            # trava (09/11): o conteúdo bate, mas o arquivo incharia (linhas em branco multiplicadas,
            # como no ERRO DIREITO ADMINISTRATIVO desde 24/10). Não grava: precisa de conserto à mão.
            print(f"! {c.name}: o arquivo cresceria de {l_ant} para {l_dep} linhas sem conteúdo novo; não gravei")
            erro = True
            continue
        mudou = depois != antes
        print(f"- {c.name}: {sum(n for _, n in resumo)} entradas em {len(resumo)} dias "
              f"({', '.join(d for d, _ in resumo)}){'' if mudou else ' — já estava certo'}"
              + (f" · consertei {n_fix} callout(s) que estavam dentro do anterior (Quadro etc.)"
                 if n_fix and mudou else ""))
        if mudou and not a.dry_run:
            c.write_text(depois, encoding="utf-8")
    sys.exit(1 if erro else 0)


if __name__ == "__main__":
    main()
