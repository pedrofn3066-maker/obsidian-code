#!/usr/bin/env python3
"""
aula-registrar.py — grava de uma vez o registro de um lote da /aula, /revisao, /slot, /vespera ou
/caderno, a partir de um JSON. Substitui as edições à mão do log, do caderno de erros, da nota
Claude/ e do painel de controle, e roda as validações.

    python3 PY/aula-registrar.py "$TMPDIR/lote.json"          # grava
    python3 PY/aula-registrar.py --dry "$TMPDIR/lote.json"    # só mostra o que gravaria
    python3 PY/aula-registrar.py --modelo                     # imprime um JSON de exemplo

O que faz, nesta ordem (nada é gravado se o JSON tiver erro):
  1. Log `Questoes/Aula/AAAA-MM-DD.md`: uma linha por ponto (item combinado = uma linha por ponto).
     Cria o arquivo ou completa as colunas que faltam. Linha repetida (lote + heading + conceito) é pulada.
  2. Cada item com `erro`: entrada no `Erradas/<caderno>.md` (layout do /tirar-duvida), depois
     `erros-dias.py` e a conferência do colchete.
  3. Cada `erro` com `tutor`: entrada enxuta em `Claude/Claude - <Nota>.md` e linha no
     `Claude - Controle de Estudos Diários.md`.
  4. Cada `grifos` do erro: vermelho no trecho exato da linha indicada da nota (só envolve texto que já existe).
  5. `aula-diario.py` (itens contam como questões feitas).
  6. `erros-banco.py` (regera `Erradas/Banco/`; só regrava as notas que mudaram).
  7. `learnkit-erros.py --gravar` (regera os baralhos de erros do LearnKit em `LearnKit/Erros/`, todas as matérias).
  8. Imprime o relato curto.

Campos do JSON (ver --modelo):
  lote      "3", "R1", "P2", "V1", "CD1"…
  origem    texto livre que entra no título da entrada: "/aula", "/revisao S1", "/slot S3"…
  hora      opcional, "hh:mm" (padrão: agora); só entra no título da entrada de erro.
  inicio    "hh:mm" em que o lote foi apresentado (`date +%H:%M` na mesma máquina, ao mostrar as questões).
            O tempo do lote (relógio desta máquina no registro − inicio, até 180 min) é dividido pelos itens e vai na coluna `Seg` do log;
            o aula-diario.py soma isso no `tempo_min` do Diario. Sem `inicio`, o tempo fica em branco.
  itens[].causa  opcional, só em item errado: desconhecimento | desatencao | excecao | confianca
            (ou d | a | e | !). Errado com conf "!" e sem causa vira `confianca` sozinho.

Causa depois do registro (o Pedro responde na mensagem seguinte à correção):
    python3 PY/aula-registrar.py --causa 2026-12-04 R3 "d, a"
  grava a coluna Causa das linhas erradas do lote, na ordem em que estão no log (um valor por linha
  errada: d = não sabia, a = desatenção, e = exceção, ! = tinha certeza); depois roda aula-diario.py,
  erros-banco.py e learnkit-erros.py.
  itens[]   heading, conceito, resultado ("certa" | "errada" | "certa-motivo-errado"), angulo, marcou, gab,
            estilo (padrão: BANCA_ALVO de PY/banca_alvo.py, hoje "FGV"), conf ("!" | "?" | ""), nivel, questao (questão leve de caderno: /caderno e /slot)
            item combinado: em vez de heading/conceito/resultado, "pontos": [{heading, conceito, resultado}, …]
  itens[].erro (obrigatório em errada e certa-motivo-errado):
            caderno ("ERRO DIREITO TRIBUTÁRIO"), materia (rótulo do título), tema, resumo,
            enunciado, alternativas {"A": "...", …} (drill: omita), resposta, fonte,
            opcionais: quadro, pegadinha, macete, literal {titulo, texto}, heading (padrão: o do 1º ponto errado),
            tutor (3 a 4 linhas; sem ele não grava em Claude/), quadro_tutor (padrão: o quadro),
            grifos [{nota, linha, trecho}]
"""
import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parent))
from banca_alvo import BANCA_ALVO, BANCAS_BANCO  # noqa: E402

VAULT = Path(__file__).resolve().parent.parent
PY = Path(__file__).resolve().parent
COLUNAS = ["Lote", "Heading", "Conceito", "Estilo", "Ângulo", "Marcou", "Gab", "Resultado", "Caderno", "Conf",
           "Nível", "Questão", "Seg", "Causa"]
CAUSAS = {"d": "desconhecimento", "a": "desatencao", "e": "excecao", "!": "confianca",
          "desconhecimento": "desconhecimento", "desatencao": "desatencao", "desatenção": "desatencao",
          "excecao": "excecao", "exceção": "excecao", "confianca": "confianca", "confiança": "confianca"}
RESULTADOS = ("certa", "errada", "certa-motivo-errado")
SECAO = "## 💭 Dúvidas respondidas"
VERDE = '<mark style="background:#affad1">'
VERM_ALT = '<mark style="background:rgba(163, 67, 31, 0.2)">'
VERM_NOTA = '<mark style="background:rgba(255,0,0,0.25)">'
MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro",
         "Novembro", "Dezembro"]
RE_LINK = re.compile(r"^\[\[([^\]#|]+)#([^\]|]+)\]\]$")

MODELO = {
    "lote": "R1",
    "origem": "/revisao S1",
    "itens": [
        {"heading": "[[P2 - Direito Tributário#Lançamento]]", "conceito": "lançamento por homologação: paga antes, o Fisco confere depois",
         "angulo": "definição", "marcou": "D", "gab": "D", "resultado": "certa", "conf": "!", "nivel": "intermediário"},
        {"heading": "[[P2 - Direito Tributário#Decadência]]", "conceito": "decadência conta do 1º dia do exercício seguinte",
         "angulo": "caso prático", "marcou": "B", "gab": "D", "resultado": "errada", "conf": "?", "nivel": "intermediário",
         "erro": {
             "caderno": "ERRO DIREITO TRIBUTÁRIO", "materia": "Direito Tributário", "tema": "decadência",
             "resumo": "prazo conta do 1º dia do exercício seguinte",
             "enunciado": "Sobre a decadência do direito de lançar, é **correto** afirmar:",
             "alternativas": {"A": "…", "B": "…", "C": "…", "D": "…", "E": "…"},
             "resposta": "O prazo de <span class=\"g-prazo\">5 anos</span> conta do ==1º dia do exercício seguinte==. **(B)** troca o marco pelo fato gerador.",
             "quadro": "| Regra | Marco |\n| --- | --- |\n| geral | 1º dia do exercício seguinte |",
             "pegadinha": "Trocar o marco inicial.",
             "literal": {"titulo": "art. 173, I, CTN", "texto": "…"},
             "fonte": "`MATERIAS/P2 - Direito Tributário.md:812` · PDF (CTN, p. 40)",
             "tutor": "3 a 4 linhas com ==termo== e grifos.",
             "grifos": [{"nota": "MATERIAS/P2 - Direito Tributário.md", "linha": 812, "trecho": "exercício seguinte"}]}},
    ],
}


def falha(msg):
    sys.exit(f"ERRO: {msg}")


def celula(s):
    s = str(s or "").replace("\n", " ").strip()
    if "|" in s:
        falha(f"célula com '|' (use outro separador): {s[:80]}")
    return s


def link(h):
    h = (h or "").strip()
    if not h.startswith("[["):
        h = f"[[{h}]]"
    m = RE_LINK.match(h)
    if not m:
        falha(f"heading tem de ser [[Nota#Heading exato]], sem alias: {h}")
    return h, m.group(1).strip(), m.group(2).strip()


def achar_nota(nome):
    for pasta in ("MATERIAS", "Detalhes/SEFAZ RS"):
        p = VAULT / pasta / f"{nome}.md"
        if p.exists():
            return p
    return None


def conferir_heading(nome, heading):
    p = achar_nota(nome)
    if not p:
        falha(f"nota '{nome}.md' não existe em MATERIAS/ nem em SEFAZ RS/")
    alvo = heading.strip()
    for l in p.read_text(encoding="utf-8").split("\n"):
        if l.startswith("#") and l.lstrip("#").strip().replace(" ", " ") == alvo.replace(" ", " "):
            return p
    falha(f"heading não achado em {p.name}: '{heading}' (confira com PY/achar-heading.py)")


def pontos_de(item):
    if "pontos" in item:
        pts = item["pontos"]
    else:
        pts = [{k: item.get(k) for k in ("heading", "conceito", "resultado")}]
    if not pts:
        falha("item sem ponto")
    for p in pts:
        if p.get("resultado") not in RESULTADOS:
            falha(f"resultado inválido ({p.get('resultado')}); use {', '.join(RESULTADOS)}")
        if not (p.get("conceito") or "").strip():
            falha("ponto sem conceito")
    return pts


def quote(texto, nivel):
    """Texto de várias linhas com o prefixo de callout do nível dado (1 = '> ', 2 = '> > ')."""
    pre = " ".join([">"] * nivel)
    return [(pre + " " + l) if l.strip() else pre for l in str(texto).strip("\n").split("\n")]


def bloco(tipo_titulo, texto):
    return [">", f"> > {tipo_titulo}"] + quote(texto, 2)


def entrada_erro(item, e, pts, dia, hora, origem):
    marcou, gab = str(item.get("marcou", "")).strip(), str(item.get("gab", "")).strip()
    estilo = item.get("estilo", BANCA_ALVO)
    rot = "drill" if estilo == "drill" else f"estilo {estilo}"
    titulo = (f"> [!question]- {dia} {hora} · {e['materia']} · Treino de {e['tema']} pela {origem} "
              f"({rot}, item ilustrativo, sem lastro de prova) — {e['resumo']}")
    out = [titulo.replace("\n", " ")] + quote(e["enunciado"], 1)
    alts = e.get("alternativas") or {}
    if alts:
        out.append(">")
        for letra, txt in alts.items():
            txt = str(txt).strip()
            if letra.upper() == gab.upper():
                txt = f"{VERDE}{txt}</mark>"
            elif letra.upper() == marcou.upper():
                txt = f"{VERM_ALT}{txt}</mark>"
            out.append(f"> ({letra.upper()}) {txt}")
    out += [">", f"> **Marquei:** 🟥 {marcou} · **Gabarito:** 🟩 {gab}"]
    if marcou.upper() == gab.upper():
        out[-1] = f"> **Marquei:** 🟩 {marcou} (acerto com motivo errado) · **Gabarito:** 🟩 {gab}"
    out += bloco(f"[!success] ✅ Resposta — {gab}", e["resposta"])
    if e.get("quadro"):
        out += bloco("[!example]- 🧩 Quadro", e["quadro"])
    if e.get("pegadinha"):
        out += bloco("[!warning] ⚠️ Pegadinha da banca", e["pegadinha"])
    if e.get("macete"):
        out += bloco("[!tip] 💡 Macete", e["macete"])
    lit = e.get("literal")
    if lit and lit.get("texto"):
        out += bloco(f"[!quote]- 📜 Texto literal — {lit.get('titulo', '').strip()}", lit["texto"])
    out += bloco("[!info] 🔗 Na matéria", f"{e['_link']}\n**Fonte:** {e['fonte']}")
    return out


def inserir_caderno(linhas, entradas, dia):
    """Acrescenta entradas (formato plano) no dia de hoje da seção; o erros-dias.py reagrupa depois."""
    ini = next((k for k, l in enumerate(linhas) if l.strip() == SECAO), None)
    if ini is None:
        falha(f"caderno sem a seção '{SECAO}'")
    fim = next((k for k in range(ini + 1, len(linhas)) if linhas[k].startswith("## ")), len(linhas))
    novas = []
    for ent in entradas:
        novas += [""] + ent
    novas.append("")
    hd = next((k for k in range(ini + 1, fim) if linhas[k].strip() == f"### {dia}"), None)
    if hd is None:
        pos = ini + 1
        while pos < fim and (not linhas[pos].strip() or linhas[pos].startswith("*(")):
            pos += 1
        return linhas[:pos] + [f"### {dia}"] + novas + linhas[pos:]
    pos = hd + 1
    while pos < fim and not linhas[pos].startswith("### "):
        pos += 1
    while pos > hd + 1 and not linhas[pos - 1].strip():
        pos -= 1
    return linhas[:pos] + novas + linhas[pos:]


def entrada_claude(e, data_longa, nota, lote, origem):
    out = [f"> [!question]- {data_longa} · {nota} · {e['resumo']} (análise enxuta do lote {lote} da {origem})".replace("\n", " "),
           "> **Explicação do Tutor:**"] + quote(e["tutor"], 1)
    q = e.get("quadro_tutor") or e.get("quadro")
    if q:
        out += bloco("[!example]- 📊 Quadro de Confronto", q)
    out += bloco("[!info]- 🔗 Na matéria", f"{e['_link']} — {e['fonte']}")
    return out


def inserir_claude(caminho, nota, entradas, dia):
    if caminho.exists():
        linhas = caminho.read_text(encoding="utf-8").split("\n")
    else:
        linhas = ["---", f"materia: {nota}", "tipo: gemini-resumos", "tags:", "---", "",
                  f"# 🤖 Resumos Claude: [[{nota}]]", "", SECAO, ""]
    ini = next((k for k, l in enumerate(linhas) if l.strip() == SECAO), None)
    if ini is None:
        linhas += ["", SECAO, ""]
        ini = len(linhas) - 2
    fim = next((k for k in range(ini + 1, len(linhas)) if linhas[k].startswith("## ")), len(linhas))
    novas = []
    for ent in entradas:
        novas += [""] + ent
    novas.append("")
    hd = next((k for k in range(ini + 1, fim) if linhas[k].strip() == f"### {dia}"), None)
    if hd is None:
        pos = ini + 1
        while pos < fim and not linhas[pos].startswith("### ") and not linhas[pos].startswith(">"):
            pos += 1
        while pos > ini + 1 and not linhas[pos - 1].strip():
            pos -= 1
        if pos < len(linhas) and not linhas[pos].strip():
            novas = novas[:-1]
        return linhas[:pos] + ["", f"### {dia}"] + novas + linhas[pos:]
    pos = hd + 1
    while pos < fim and not linhas[pos].startswith("### "):
        pos += 1
    while pos > hd + 1 and not linhas[pos - 1].strip():
        pos -= 1
    if pos < len(linhas) and not linhas[pos].strip():
        novas = novas[:-1]
    return linhas[:pos] + novas + linhas[pos:]


def inserir_controle(linhas, agora, por_nota):
    """por_nota: {nota: [(assunto, acao), …]} — acrescenta no callout do dia, sob o mês."""
    mes_h = f"### {MESES[agora.month - 1]} {agora.year}"
    cal = f"> [!calendar]- 📅 {agora:%d/%m/%Y} (Clique para expandir)"
    im = next((k for k, l in enumerate(linhas) if l.strip() == mes_h), None)
    if im is None:
        base = next((k for k, l in enumerate(linhas) if l.startswith("## ") and "Resumo das Discuss" in l), None)
        if base is None:
            return None
        linhas = linhas[:base + 1] + ["", mes_h, ""] + linhas[base + 1:]
        im = base + 2
    ic = next((k for k in range(im + 1, len(linhas)) if linhas[k].strip() == cal), None)
    prox = next((k for k in range(im + 1, len(linhas)) if linhas[k].startswith("#")), len(linhas))
    if ic is None or ic > prox:
        pos = im + 1
        while pos < len(linhas) and not linhas[pos].strip():
            pos += 1
        linhas = linhas[:pos] + [cal, ""] + linhas[pos:]
        ic = pos
    for nota, pares in por_nota.items():
        fim = ic + 1
        while fim < len(linhas) and linhas[fim].startswith(">"):
            fim += 1
        mat = f"> * **Matéria:** [[Claude - {nota}|{nota}]]"
        sub = []
        for assunto, acao in pares:
            sub += [f">   * **Assunto:** {assunto}", f">   * **Ação:** {acao}"]
        im2 = next((k for k in range(ic + 1, fim) if linhas[k].strip() == mat), None)
        if im2 is None:
            linhas = linhas[:fim] + [mat] + sub + linhas[fim:]
        else:
            pos = im2 + 1
            while pos < fim and linhas[pos].startswith(">   "):
                pos += 1
            linhas = linhas[:pos] + sub + linhas[pos:]
    return linhas


def grifar(g, dry):
    """Envolve em vermelho o trecho exato da linha (1 = primeira). Devolve a frase do relato."""
    p = VAULT / g["nota"]
    trecho, n = g["trecho"], int(g["linha"])
    if not p.exists():
        return f"grifo NÃO feito: nota não existe ({g['nota']})"
    linhas = p.read_text(encoding="utf-8").split("\n")
    cand = [n - 1] + [k for d in (1, 2, 3) for k in (n - 1 - d, n - 1 + d)]
    for k in cand:
        if not 0 <= k < len(linhas) or linhas[k].lstrip().startswith("#"):
            continue
        l = linhas[k]
        pos = l.find(trecho)
        if pos < 0:
            pos = l.replace(" ", " ").find(trecho.replace(" ", " "))
        if pos < 0:
            continue
        antes = l[:pos]
        pilha = []
        for t in re.findall(r"<mark[^>]*>|</mark>", antes):
            if t == "</mark>":
                if pilha:
                    pilha.pop()
            else:
                pilha.append(t)
        if VERM_NOTA in pilha:
            return f"já estava em vermelho: {trecho} ({p.name}:{k + 1})"
        if "[[" in antes and antes.rfind("[[") > antes.rfind("]]"):
            return f"grifo NÃO feito: o trecho está dentro de um wikilink ({p.name}:{k + 1})"
        real = l[pos:pos + len(trecho)]
        if "<" in real or ">" in real:
            return f"grifo NÃO feito: o trecho atravessa uma marcação ({p.name}:{k + 1}); escolha um trecho menor"
        linhas[k] = l[:pos] + VERM_NOTA + real + "</mark>" + l[pos + len(trecho):]
        if not dry:
            p.write_text("\n".join(linhas), encoding="utf-8")
        return f"grifei em vermelho: {trecho} ({p.name}:{k + 1})"
    return f"grifo NÃO feito: não achei '{trecho}' perto da linha {n} de {p.name}"


LEARNKIT = [str(PY / "learnkit-erros.py"), "--gravar"]


def rodar(args):
    r = subprocess.run([sys.executable] + args, capture_output=True, text=True, cwd=VAULT)
    return r.returncode, (r.stdout + r.stderr).strip()


def avisar_trava(lote, data):
    """Tópicos do lote com erro repetido e não recuperado (PY/destravar.py); vazio se não há nenhum."""
    rc, out = rodar([str(PY / "destravar.py"), "--lote", lote, "--data", data])
    if rc != 0:
        return f"ATENÇÃO destravar.py falhou: {out[-200:]}"
    return f"🧱 DESTRAVAR (siga .agents/skills/_shared/destravar.md):\n{out}" if out else ""


def uso_do_banco(lote, itens):
    """Quantas questões do lote vieram do banco, contra a meta da skill (1 em 3; na /revisao, 1 em 5)."""
    letra = re.match(r"[A-Z]*", lote).group()
    meta = {"P": 3, "CD": 3, "R": 5}.get(letra)
    if not meta or len(itens) < 5:
        return ""
    n, alvo = sum(bool(str(i.get("questao") or "").strip()) for i in itens), -(-len(itens) // meta)
    return f"Questões reais do banco: {n} de {len(itens)}" + (
        f" · abaixo da meta de {alvo}: no próximo lote, comece pelo banco-questoes.py --headings, ou diga que o banco do tópico esgotou"
        if n < alvo else "")


def causa_item(item, resultado):
    if resultado == "certa":
        return ""
    c = str(item.get("causa") or "").strip().lower()
    if c:
        if c not in CAUSAS:
            falha(f"causa inválida '{c}' (use d, a, e ou !)")
        return CAUSAS[c]
    return "confianca" if str(item.get("conf") or "").strip() == "!" else ""


def gravar_causa(data, lote, causas, dry=False):
    """Preenche a coluna Causa das linhas erradas de um lote já registrado."""
    vals = [c.strip().lower() for c in re.split(r"[,\s]+", causas) if c.strip()]
    ruins = [c for c in vals if c not in CAUSAS]
    if ruins:
        falha(f"causa inválida: {', '.join(ruins)} (use d, a, e ou !)")
    log = VAULT / "Questoes" / "Aula" / f"{data}.md"
    if not log.exists():
        falha(f"não achei Questoes/Aula/{data}.md")
    L = log.read_text(encoding="utf-8").split("\n")
    ih = next((k for k, l in enumerate(L) if l.startswith("| Lote")), None)
    if ih is None:
        falha(f"{log.name} sem o cabeçalho da tabela")
    cab = [c.strip() for c in L[ih].strip().strip("|").split("|")]
    if "Causa" not in cab:                                   # log antigo: acrescenta as colunas que faltam
        faltam = [c for c in COLUNAS if c not in cab]
        for k in range(ih, len(L)):
            if L[k].startswith("|"):
                L[k] = L[k].rstrip() + "".join((" --- |" if k == ih + 1 else f" {c} |" if k == ih else "  |") for c in faltam)
        cab += faltam
    iL, iR, iC = cab.index("Lote"), cab.index("Resultado"), cab.index("Causa")
    alvo = []
    for k in range(ih + 2, len(L)):
        if L[k].startswith("|"):
            c = [x.strip() for x in L[k].strip().strip("|").split("|")]
            if len(c) > max(iL, iR) and c[iL] == lote and c[iR] != "certa":
                alvo.append(k)
    if not alvo:
        falha(f"o lote {lote} não tem linha errada em {log.name}")
    if len(vals) != len(alvo):
        falha(f"o lote {lote} tem {len(alvo)} linha(s) errada(s) e vieram {len(vals)} causa(s)")
    for k, v in zip(alvo, vals):
        c = [x.strip() for x in L[k].strip().strip("|").split("|")]
        c += [""] * (len(cab) - len(c))
        c[iC] = CAUSAS[v]
        L[k] = "| " + " | ".join(c) + " |"
    resumo = ", ".join(CAUSAS[v] for v in vals)
    if dry:
        print(f"(dry) lote {lote} de {data}: {resumo}")
        return
    log.write_text("\n".join(L), encoding="utf-8")
    rc1, out1 = rodar([str(PY / "aula-diario.py"), data])
    rc2, out2 = rodar([str(PY / "erros-banco.py")])
    rc3, out3 = rodar(LEARNKIT) if rc2 == 0 else (1, "")
    print(f"Causa gravada no lote {lote} de {data}: {resumo}"
          + ("" if rc1 == 0 else " · ATENÇÃO aula-diario falhou") + ("" if rc2 == 0 else " · ATENÇÃO erros-banco falhou")
          + ("" if rc3 == 0 else " · ATENÇÃO learnkit-erros falhou"))
    trava = avisar_trava(lote, data)               # a causa pode tirar (desatenção) ou confirmar a trava
    print(trava or "Sem tópico travado neste lote.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("json", nargs="?")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--modelo", action="store_true")
    ap.add_argument("--causa", nargs=3, metavar=("DATA", "LOTE", "CAUSAS"))
    a = ap.parse_args()
    if a.causa:
        return gravar_causa(*a.causa, dry=a.dry)
    if a.modelo:
        print(json.dumps(MODELO, ensure_ascii=False, indent=1))
        return
    if not a.json:
        sys.exit(__doc__)
    dados = json.loads(sys.stdin.read() if a.json == "-" else Path(a.json).read_text(encoding="utf-8"))
    agora = datetime.now()
    hora = dados.get("hora") or f"{agora:%H:%M}"
    dia, data_iso = f"{agora:%d/%m}", f"{agora:%Y-%m-%d}"
    lote, origem = celula(dados.get("lote")), (dados.get("origem") or "/aula").strip()
    # tempo do lote: de `inicio` (quando as questões foram mostradas) até `hora` (o registro)
    seg_lote, aviso_tempo = None, ""
    ini = str(dados.get("inicio") or "").strip()
    if ini:
        try:
            h0, h1 = datetime.strptime(ini, "%H:%M"), datetime.strptime(f"{agora:%H:%M}", "%H:%M")  # relógio desta máquina
            dur = (h1 - h0).total_seconds()
            if 0 < dur <= 180 * 60:
                seg_lote = dur
            else:
                aviso_tempo = f"tempo NÃO registrado: inicio {ini} e fim {agora:%H:%M} dão {dur / 60:.0f} min (aceito: 1 a 180)"
        except ValueError:
            aviso_tempo = f"tempo NÃO registrado: inicio '{ini}' não é hh:mm"
    else:
        aviso_tempo = "sem 'inicio': tempo do lote não registrado"
    if not lote:
        falha("falta 'lote'")
    if not dados.get("itens"):
        falha("falta 'itens'")

    # ---------- 1. valida tudo e monta as linhas do log ----------
    linhas_log, erros = [], []       # erros: (item, e, pts)
    for item in dados["itens"]:
        pts = pontos_de(item)
        ruim = [p for p in pts if p["resultado"] != "certa"]
        e = item.get("erro")
        if ruim and not e:
            falha(f"item errado sem o bloco 'erro': {pts[0]['conceito'][:60]}")
        cad_link = "—"
        if ruim:
            for campo in ("caderno", "materia", "tema", "resumo", "enunciado", "resposta", "fonte"):
                if not str(e.get(campo) or "").strip():
                    falha(f"erro sem '{campo}': {pts[0]['conceito'][:60]}")
            cad = e["caderno"].removesuffix(".md")
            e["_cad"] = VAULT / "Erradas" / f"{cad}.md"
            if not e["_cad"].exists():
                falha(f"caderno não existe: Erradas/{cad}.md (pergunte ao Pedro antes de criar)")
            e["_link"], e["_nota"], _ = link(e.get("heading") or ruim[0]["heading"])
            cad_link = f"[[{cad}#{dia}]]"
            erros.append((item, e, pts))
        for p in pts:
            h, nota, heading = link(p["heading"])
            conferir_heading(nota, heading)
            linhas_log.append([lote, h, celula(p["conceito"]), celula(item.get("estilo", BANCA_ALVO)),
                               celula(item.get("angulo")), celula(item.get("marcou")), celula(item.get("gab")),
                               p["resultado"], cad_link if p["resultado"] != "certa" else "—",
                               celula(item.get("conf")), celula(item.get("nivel")), celula(item.get("questao")), "",
                               causa_item(item, p["resultado"])])
    if seg_lote and linhas_log:
        por_item = max(1, round(seg_lote / len(linhas_log)))
        for ln in linhas_log:
            ln[COLUNAS.index("Seg")] = str(por_item)

    # ---------- 2. log ----------
    log = VAULT / "Questoes" / "Aula" / f"{data_iso}.md"
    if log.exists():
        L = log.read_text(encoding="utf-8").rstrip("\n").split("\n")
    else:
        L = ["---", "tipo: aula-registro", f"data: {data_iso}", "---", f"# Treino /aula — {agora:%d/%m/%Y}", "",
             "| " + " | ".join(COLUNAS) + " |", "| " + " | ".join(["---"] * len(COLUNAS)) + " |"]
    ih = next((k for k, l in enumerate(L) if l.startswith("| Lote")), None)
    if ih is None:
        falha(f"{log.name} sem o cabeçalho da tabela")
    cab = [c.strip() for c in L[ih].strip().strip("|").split("|")]
    faltam = [c for c in COLUNAS if c not in cab]
    if faltam:                                    # completa colunas novas nos logs antigos
        for k in range(ih, len(L)):
            if L[k].startswith("|"):
                L[k] = L[k].rstrip() + "".join((" --- |" if k == ih + 1 else f" {c} |" if k == ih else "  |") for c in faltam)
        cab += faltam
    ja = set()
    for l in L[ih + 2:]:
        if l.startswith("|"):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) >= 3:
                ja.add((c[cab.index("Lote")], c[cab.index("Heading")], c[cab.index("Conceito")]))
    novas, puladas = [], 0
    for ln in linhas_log:
        d = dict(zip(COLUNAS, ln))
        if (d["Lote"], d["Heading"], d["Conceito"]) in ja:
            puladas += 1
            continue
        novas.append("| " + " | ".join(d.get(c, "") for c in cab) + " |")
    ult = max((k for k, l in enumerate(L) if l.startswith("|")), default=ih + 1)
    L = L[:ult + 1] + novas + L[ult + 1:]
    certos = sum(1 for ln in linhas_log if ln[7] == "certa")
    relato = [f"Registrei {len(novas)} linha(s) do lote {lote} ({certos} certa(s), {len(linhas_log) - certos} errada(s)) em "
              f"Questoes/Aula/{log.name}" + (f" · {puladas} já estava(m) no log" if puladas else "")
              + (f" · tempo do lote: {seg_lote / 60:.0f} min" if seg_lote else "")]
    if aviso_tempo:
        relato.append(aviso_tempo)
    # desde 04/12/2026 toda resposta leva ! ou ? (calibração da semana no fechamento); só avisa,
    # para não travar bateria grande da /slot ou da /caderno
    sem_marca = sum(1 for ln in linhas_log if not ln[COLUNAS.index("Conf")].strip())
    if sem_marca:
        relato.append(f"Marca de confiança: {sem_marca} de {len(linhas_log)} item(ns) sem ! ou ?; "
                      "lembre o Pedro numa linha de marcar todas as respostas.")
    if puladas and not novas:
        print(relato[0] + "\nNada novo: o lote já estava registrado (não regravei caderno nem Claude/).")
        return
    if not a.dry:
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text("\n".join(L) + "\n", encoding="utf-8")

    # ---------- 3. caderno de erros ----------
    por_cad = {}
    for item, e, pts in erros:
        por_cad.setdefault(e["_cad"], []).append(entrada_erro(item, e, pts, dia, hora, origem))
    for cad, ents in por_cad.items():
        texto = cad.read_text(encoding="utf-8")
        novo = "\n".join(inserir_caderno(texto.split("\n"), ents, dia))
        if a.dry:
            print(f"--- {cad.name} (prévia) ---\n" + "\n\n".join("\n".join(x) for x in ents))
            relato.append(f"{len(ents)} entrada(s) em {cad.name} (dry)")
            continue
        cad.write_text(novo, encoding="utf-8")
        rc, out = rodar([str(PY / "erros-dias.py"), str(cad)])
        ruim = re.findall(r"\[![^\]]*\]-\]", cad.read_text(encoding="utf-8"))
        aviso = ""
        if rc != 0:
            aviso = f" · ATENÇÃO erros-dias falhou: {out}"
        elif "consertei" in out:
            aviso = " · erros-dias consertou callout: confira a entrada"
        if ruim:
            aviso += f" · ATENÇÃO colchete sobrando: {ruim[:3]}"
        relato.append(f"{len(ents)} entrada(s) em {cad.name}{aviso}")

    # ---------- 4. Claude/ e controle ----------
    por_nota, controle = {}, {}
    for item, e, pts in erros:
        if not str(e.get("tutor") or "").strip():
            continue
        nota = e["_nota"]
        por_nota.setdefault(nota, []).append(entrada_claude(e, f"{agora:%d/%m/%Y}", nota, lote, origem))
        controle.setdefault(nota, []).append((f"{e['resumo']} (lote {lote} da {origem}).".replace("\n", " "),
                                              f"Salvo em Claude - {nota} (análise enxuta" + (", com quadro)." if e.get("quadro_tutor") or e.get("quadro") else ").")))
    pontes_antes = {}
    for nota, ents in por_nota.items():
        c = VAULT / "Claude" / f"Claude - {nota}.md"
        existia = c.exists()
        if existia and not a.dry:      # problema de ponte que já estava na nota não é deste lote
            pontes_antes[nota] = rodar([str(PY / "checar-pontes.py"), f"Claude/Claude - {nota}.md"])[1].count("\n")
        novo = inserir_claude(c, nota, ents, dia)
        if not a.dry:
            c.write_text("\n".join(novo), encoding="utf-8")
        relato.append(f"{len(ents)} análise(s) em {c.name}" + ("" if existia else " (nota criada)"))
    if controle:
        pc = VAULT / "Claude" / "Claude - Controle de Estudos Diários.md"
        nl = inserir_controle(pc.read_text(encoding="utf-8").split("\n"), agora, controle) if pc.exists() else None
        if nl is None:
            relato.append("ATENÇÃO: não achei onde gravar no Controle de Estudos Diários")
        elif not a.dry:
            pc.write_text("\n".join(nl), encoding="utf-8")
    if por_nota and not a.dry:
        for nota in por_nota:
            rc, out = rodar([str(PY / "checar-pontes.py"), f"Claude/Claude - {nota}.md"])
            if "pontes ok" not in out and out.count("\n") != pontes_antes.get(nota, -1):
                relato.append(f"ATENÇÃO checar-pontes (Claude - {nota}): {out[-300:]}")

    # ---------- 5. grifos ----------
    notas_grifadas = set()
    for item, e, pts in erros:
        for g in e.get("grifos") or []:
            relato.append(grifar(g, a.dry))
            notas_grifadas.add(g["nota"])
    if not a.dry:
        for n in notas_grifadas:
            rc, out = rodar([str(PY / "grifos.py"), n])
            if rc != 0:
                relato.append(f"ATENÇÃO grifos.py ({n}): {out[-300:]}")

    # ---------- 6. Diario ----------
    if not a.dry:
        rc, out = rodar([str(PY / "aula-diario.py")])
        relato.append("Diario: " + (out.split("\n")[-1][:200] if out else "atualizado") + ("" if rc == 0 else " · ATENÇÃO: falhou"))
    # ---------- 7. Banco de erros (Erradas/Banco/): a situação de cada erro muda com acerto também ----------
    if not a.dry:
        rc, out = rodar([str(PY / "erros-banco.py")])
        relato.append("Banco de erros: " + (out.split("\n")[0][:200] if out else "atualizado") + ("" if rc == 0 else " · ATENÇÃO: falhou"))
        # ---------- 8. Baralhos do LearnKit (LearnKit/Erros/), derivados do banco ----------
        if rc == 0:
            rc, out = rodar(LEARNKIT)
            tot = next((l for l in out.split("\n") if l.startswith("Total:")), out[:200])
            relato.append("LearnKit: " + tot + ("" if rc == 0 else " · ATENÇÃO: falhou"))
    hs = sorted({ln[1] for ln in linhas_log})
    relato.append("headings: " + ", ".join(hs))
    relato += [x for x in (uso_do_banco(lote, dados["itens"]), "" if a.dry else avisar_trava(lote, data_iso)) if x]
    print(("(dry: nada gravado)\n" if a.dry else "") + "\n".join(relato))


if __name__ == "__main__":
    main()
