#!/usr/bin/env python3
"""Normaliza materia, origem e banca no frontmatter de Questoes/Diario/*.md.

Uso:
  python3 PY/normalizar-diario.py              # dry-run: lista mudancas por arquivo
  python3 PY/normalizar-diario.py --aplicar    # grava
  python3 PY/normalizar-diario.py --canonicos  # mostra o vocabulario canonico e o mapa

So toca as chaves materia, origem e banca (linhas simples `chave: valor` dentro do
frontmatter). O resto do arquivo fica byte a byte igual. Valor sem casamento
confiavel NAO e alterado: aparece em "sem casamento" para decisao humana.
"""
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIARIO = RAIZ / "Questoes" / "Diario"

# ---------- materia ----------
# Canonico = nome EXATO da nota em MATERIAS/ sem "P1 - "/"P2 - " (mantem "(RS)"), que e o que os
# scripts do cofre (plano-dia.py, simulado-banco.py, banco-questoes.py) usam. Aliases apontam PARA eles.
# A nota da LTE do RS mora em SEFAZ RS/, entao entra como fixo.
CANONICOS_FIXOS = [
    "Legislação Tributária Estadual (RS)",
    "Estatuto dos Servidores do RS (LC 10.098)",  # nota em SEFAZ RS/, igual ao materia: do Diario
]

# chave normalizada (sem acento, minuscula, espacos unicos) -> canonico
ALIASES_MATERIA = {
    "mat financeira": "Matemática Financeira",
    "macroeconomia": "Macro Economia",
    "contabilidade avancada": "Contabilidade Avançada e de Custos",
    "contab avancada": "Contabilidade Avançada e de Custos",
    "contabilidade avancada e casp": "Contabilidade Avançada e de Custos",
    "contabilidade de custos": "Contabilidade Avançada e de Custos",
    "contabilidade publica": "CASP",
    "ciencias de dados": "Fluência de Dados CD",
    "lte": "Legislação Tributária Estadual (RS)",
    "lte rs": "Legislação Tributária Estadual (RS)",
    "lte (rs)": "Legislação Tributária Estadual (RS)",
    "legislacao tributaria estadual": "Legislação Tributária Estadual (RS)",
    "legislacao tributaria estadual rs": "Legislação Tributária Estadual (RS)",
    "legislacao tributaria dos estados e do distrito federal": "Legislação Tributária Estadual (RS)",
    "legislacao tributaria do estado do rio grande do sul": "Legislação Tributária Estadual (RS)",
    "auditoria privada": "Auditoria",
    # TI avulsa do TEC (set/2026): so existe a nota "Tecnologia da Informação" (bloco Fluência de Dados); aprovar antes do --aplicar
    "ti - desenvolvimento de sistemas": "Tecnologia da Informação",
    "ti - engenharia de software": "Tecnologia da Informação",
}

# ---------- origem ----------
ORIGENS = ["TEC", "aula", "prova", "manual", "caderno", "simulado"]


def norm_origem(v):
    k = chave(v)
    if k.startswith("tec"):
        return "TEC"
    if k.startswith("aula"):
        return "aula"
    if k.startswith("prova"):
        return "prova"
    if k.startswith("manual"):
        return "manual"
    if k.startswith("caderno"):
        return "caderno"
    if k.startswith("simulado"):
        return "simulado"
    return None


# ---------- banca ----------
BANCAS = ["FCC", "CESPE", "VUNESP", "FGV", "IBAM", "LEGADO"]
BANCA_ALIAS = {
    "fcc": "FCC",
    "cespe": "CESPE",
    "cebraspe": "CESPE",
    "cespe cebraspe": "CESPE",
    "cespe/cebraspe": "CESPE",
    "vunesp": "VUNESP",
    "fgv": "FGV",
    "ibam": "IBAM",
    "legado": "LEGADO",
    "mista": "LEGADO",  # decisão do Pedro 01/12: banca mista vira LEGADO
}
BANCA_VAZIA = {"", "-", "--", "?", "n/a", "na", "null", "none", "~", "nenhuma", "indefinida"}


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def chave(s):
    s = sem_acento(s).lower().strip()
    return re.sub(r"\s+", " ", s)


def canonicos_materias():
    """Canonicos fixos + nomes das notas P1/P2 de MATERIAS/ (sem 'P1 - '/'P2 - '; mantem '(RS)')."""
    nomes = list(CANONICOS_FIXOS)
    mat = RAIZ / "MATERIAS"
    if mat.is_dir():
        for p in mat.glob("*.md"):
            n = p.stem
            if not re.match(r"^P\d+\s*-", n):
                continue
            n = unicodedata.normalize("NFC", re.sub(r"^P\d+\s*-\s*", "", n)).strip()
            if n:
                nomes.append(n)
    vistos, saida = set(), []
    for n in nomes:
        if n not in vistos:
            vistos.add(n)
            saida.append(n)
    return saida


def montar_mapa_materia():
    mapa = {}
    for n in canonicos_materias():
        mapa[chave(n)] = n
        mapa[chave(n.replace(" ", ""))] = n
    for k, v in ALIASES_MATERIA.items():
        mapa[chave(k)] = v
    return mapa


def norm_materia(v, mapa):
    k = chave(v)
    return mapa.get(k) or mapa.get(chave(v.replace(" ", "")))


def norm_banca(v):
    k = chave(v)
    if k in BANCA_VAZIA:
        return ""
    return BANCA_ALIAS.get(k)


# ---------- frontmatter ----------
LINHA = re.compile(r"^(materia|origem|banca):[ \t]*(.*?)[ \t]*$")


def desquota(v):
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def processar(path, mapa):
    """Devolve (novo_texto, mudancas, sem_casamento)."""
    texto = path.read_text(encoding="utf-8")
    linhas = texto.split("\n")
    if not linhas or linhas[0].strip() != "---":
        return texto, [], []
    fim = None
    for i in range(1, len(linhas)):
        if linhas[i].strip() == "---":
            fim = i
            break
    if fim is None:
        return texto, [], []
    mud, sem = [], []
    for i in range(1, fim):
        m = LINHA.match(linhas[i])
        if not m:
            continue
        ch, bruto = m.group(1), m.group(2)
        # ignora comentario YAML final em valor sem aspas
        v = desquota(bruto.split(" #")[0].strip()) if not bruto.startswith(("\"", "'")) else desquota(bruto)
        if ch == "materia":
            novo = norm_materia(v, mapa) if v else None
        elif ch == "origem":
            novo = norm_origem(v) if v else None
        else:
            novo = norm_banca(v)
        if novo is None:
            if v:
                sem.append((ch, v))
            continue
        if novo != v or (bruto.startswith(("\"", "'")) and ch != "materia"):
            nova_linha = f"{ch}: {novo}" if novo else f"{ch}:"
            if nova_linha != linhas[i]:
                marca = ""
                if novo == v:
                    marca = " (aspas)"
                elif unicodedata.normalize("NFC", v) == novo:
                    marca = " (unicode)"
                mud.append((ch, v, novo, marca))
                linhas[i] = nova_linha
    return "\n".join(linhas), mud, sem


def main():
    args = sys.argv[1:]
    aplicar = "--aplicar" in args
    mapa = montar_mapa_materia()
    if "--canonicos" in args:
        print("materia canonica:")
        for n in canonicos_materias():
            print("  ", n)
        print("aliases de materia:")
        for k, v in ALIASES_MATERIA.items():
            print(f"   {k!r} -> {v}")
        print("origem:", ", ".join(ORIGENS), "(qualquer 'TEC ...' vira TEC)")
        print("banca:", ", ".join(BANCAS), "ou vazia")
        return 0
    if not DIARIO.is_dir():
        print(f"Pasta nao encontrada: {DIARIO}")
        return 1
    arquivos = sorted(DIARIO.glob("*.md"))
    tot_arq = tot_mud = 0
    sem_total = {}
    for p in arquivos:
        novo, mud, sem = processar(p, mapa)
        for ch, v in sem:
            sem_total.setdefault((ch, v), []).append(p.name)
        if not mud:
            continue
        tot_arq += 1
        tot_mud += len(mud)
        print(p.name)
        for ch, antes, depois, marca in mud:
            print(f"  {ch}: {antes!r} -> {depois!r}{marca}")
        if aplicar:
            p.write_text(novo, encoding="utf-8")
    print()
    print(f"{len(arquivos)} notas lidas; {tot_mud} mudancas em {tot_arq} arquivos"
          + (" (GRAVADO)" if aplicar else " (dry-run; use --aplicar para gravar)"))
    if sem_total:
        print("\nSem casamento (nao alterados, decidir a mao ou acrescentar alias):")
        for (ch, v), nomes in sorted(sem_total.items()):
            print(f"  {ch}: {v!r} ({len(nomes)}x, ex.: {nomes[0]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
