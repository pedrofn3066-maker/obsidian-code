#!/usr/bin/env python3
"""
caderno-frontmatter.py — preenche banca, bancas, ano_min, ano_max e fiscal_pct no frontmatter das notas de
Questoes/Cadernos/**/*.md SEM precisar do JSON do TEC (lê os cabeçalhos `### Q.. · #id · <banca cargo (órgão) ano> · status`
com o mesmo parser do PY/banco-questoes.py). Mesmas 5 chaves e mesmo formato do `tec-caderno-nota.py --so-frontmatter`.

    python3 PY/caderno-frontmatter.py                      # dry-run: por nota, as chaves novas e se mudam
    python3 PY/caderno-frontmatter.py --nota "Tributário"  # só as notas cujo caminho contém o trecho
    python3 PY/caderno-frontmatter.py --resumo             # totais (notas, com chaves, sem chaves, sem cabeçalho legível)
    python3 PY/caderno-frontmatter.py --aplicar            # grava SÓ as 5 chaves (logo depois de `questoes:`); corpo intacto

Regras: banca = a mais frequente (TEC e ? fora do cálculo quando houver banca de concurso); bancas = mapa
{"banca": n}; ano_min/ano_max dos cabeçalhos com ano; fiscal_pct = % de questões cujo cargo/órgão casa
RE_FISCAL do banco-questoes (com a exclusão de Juiz/Judiciário/Promotor/Defensor). Idempotente. A gravação usa
arquivo temporário + os.replace e confere que o frontmatter continua abrindo e fechando com `---`.
"""
import argparse
import importlib.util
import os
import re
import sys
import tempfile
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

PY = Path(__file__).resolve().parent
VAULT = PY.parent


def _importar(nome_arquivo, apelido):
    spec = importlib.util.spec_from_file_location(apelido, PY / nome_arquivo)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


BQ = _importar("banco-questoes.py", "banco_questoes")
CADERNOS = BQ.CADERNOS
CHAVES = ("banca", "bancas", "ano_min", "ano_max", "fiscal_pct")
RE_CHAVES = re.compile(rf"(?:{'|'.join(CHAVES)}):")
RE_FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def nfc(s):
    return unicodedata.normalize("NFC", s)


def calcular(qs):
    """qs: questões de BQ.ler_tec() de uma nota. Devolve as linhas do frontmatter."""
    cont = Counter(q["banca"] or "?" for q in qs)
    reais = Counter({k: v for k, v in cont.items() if k not in ("TEC", "?")})
    banca = (reais or cont).most_common(1)[0][0]
    anos = [q["ano"] for q in qs if q["ano"]]
    n_fisc = sum(1 for q in qs
                 if BQ.RE_FISCAL.search(f"{q['cargo']} {q['orgao']}") and not BQ.RE_NAO_FISCAL.search(q["cargo"]))
    pct = round(100 * n_fisc / len(qs))
    mapa = ", ".join(f'"{k}": {v}' for k, v in cont.most_common())
    linhas = [f'banca: "{banca}"', f"bancas: {{{mapa}}}"]
    if anos:
        linhas += [f"ano_min: {min(anos)}", f"ano_max: {max(anos)}"]
    linhas.append(f"fiscal_pct: {pct}")
    return linhas


def novo_texto(txt, novas):
    """Devolve (texto novo, erro). Só o frontmatter muda; o corpo é preservado byte a byte."""
    if "\r\n" in txt:
        return None, "CRLF no arquivo"
    m = RE_FM.match(txt)
    if not m:
        return None, "sem frontmatter"
    linhas = [l for l in m.group(1).split("\n") if not RE_CHAVES.match(l)]
    i = next((k for k, l in enumerate(linhas) if l.startswith("questoes:")), len(linhas) - 1) + 1
    linhas[i:i] = novas
    saida = "---\n" + "\n".join(linhas) + "\n---\n" + txt[m.end():]
    chk = RE_FM.match(saida)
    if not chk or saida[chk.end():] != txt[m.end():]:
        return None, "validação do frontmatter falhou"
    return saida, None


def gravar(path, texto):
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".cf-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(texto)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--aplicar", action="store_true", help="grava as 5 chaves (padrão: dry-run)")
    ap.add_argument("--resumo", action="store_true", help="só os totais")
    ap.add_argument("--nota", help="trecho do caminho/nome da nota")
    a = ap.parse_args()

    por_nota = defaultdict(list)
    for q in BQ.ler_tec():
        por_nota[q["onde"].rsplit(":", 1)[0]].append(q)

    arquivos = sorted(CADERNOS.rglob("*.md"))
    if a.nota:
        alvo = nfc(a.nota).lower()
        arquivos = [f for f in arquivos if alvo in nfc(str(f.relative_to(VAULT))).lower()]

    n_com = n_sem = n_alt = 0
    ilegiveis = []
    for f in arquivos:
        rel = str(f.relative_to(VAULT))
        txt = f.read_text(encoding="utf-8")
        m = RE_FM.match(txt)
        tem = bool(m) and any(l.startswith("banca:") for l in m.group(1).split("\n"))
        n_com += tem
        n_sem += not tem
        qs = por_nota.get(rel)
        if not qs:
            motivo = "sem idCaderno" if not re.search(r"^idCaderno:\s*\d+", txt, re.M) else "sem cabeçalho de questão legível"
            ilegiveis.append((rel, motivo))
            continue
        novas = calcular(qs)
        saida, erro = novo_texto(txt, novas)
        if erro:
            ilegiveis.append((rel, erro))
            continue
        mudou = saida != txt
        if not a.resumo:
            print(f"{'MUDA ' if mudou else 'igual'} {rel}")
            if mudou or a.nota:
                for l in novas:
                    print(f"      {l}")
        if mudou and a.aplicar:
            gravar(f, saida)
            n_alt += 1
        elif mudou:
            n_alt += 1

    print(f"\nNotas: {len(arquivos)} · com chaves antes: {n_com} · sem chaves antes: {n_sem} · "
          f"sem cabeçalho legível/ignoradas: {len(ilegiveis)}")
    print(f"{'Alteradas' if a.aplicar else 'Mudariam (dry-run, use --aplicar)'}: {n_alt}")
    if ilegiveis:
        print("Não foi possível calcular:")
        for rel, motivo in ilegiveis:
            print(f"  - {rel} ({motivo})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
