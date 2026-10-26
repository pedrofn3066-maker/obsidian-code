#!/usr/bin/env python3
"""MODELO de script de gravação de um bloco. Copie para um arquivo temporário (scratchpad), adapte e rode.

Padrão usado em todos os blocos já gravados:
  1. localizar o heading e o próximo heading por TEXTO (não por número de linha fixo) e conferir as bordas com assert;
  2. extrair o texto literal do arquivo da inbox (cp_extrai.art), nunca digitar;
  3. montar a lista `novo` (bullets, quadro, lupa, prova anterior, pendência, ponte, literal);
  4. substituir por índice de linha: out[iH + 2 : iN] = novo  (iH+1 é o tracker, que fica);
  5. gravar e imprimir o tamanho antes/depois.

Roda em segundo plano com `python3 -I` a partir da raiz do cofre. Não use old_string exato em MATERIAS/:
há NBSP (\\xa0) escondido em muitas linhas, por isso `n()` normaliza antes de comparar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cp_extrai import art, carrega, lit  # noqa: E402

ROOT = Path.cwd()
NOTA = ROOT / "MATERIAS/P1 - Penal.md"            # TODO: nota de destino
C = carrega(str(ROOT / "inbox/CP - Decreto-Lei 2.848-1940 (Planalto, compilado).txt"))
L = NOTA.read_text(encoding="utf-8").split("\n")


def n(s):
    return s.replace("\xa0", " ")


# ---------------------------------------------------------------- 1. bordas
HEADING = "### Exemplo (arts. X a Y do CP)"        # TODO: texto exato do heading atual
PROXIMO = "### "                                   # TODO: início do próximo heading (mesmo nível ou acima)
TRACKER = "- [ ] status [dom:: 1] [peso:: 2]"      # TODO: o tracker existente (dom do heading, não invente)

if HEADING.startswith("### Exemplo"):
    raise SystemExit("modelo: adapte HEADING, PROXIMO, TRACKER e o texto antes de rodar")

iH = next(i for i, x in enumerate(L) if n(x) == HEADING)
iN = next(i for i in range(iH + 1, len(L)) if n(L[i]).startswith(PROXIMO))
assert L[iH + 1] == TRACKER, L[iH + 1]

# pontes do heading atual que devem ser mantidas (conferir quantas existem e quais)
pontes = [x for x in L[iH:iN] if x.startswith("> - [[")]
print("pontes existentes:", pontes)

# ---------------------------------------------------------------- 2. texto literal da fonte
a1, t1 = art(C, 316)                                # TODO: artigos do bloco
assert len(t1) == 6, t1                             # contar o esperado evita pegar linha a mais ou a menos

# ---------------------------------------------------------------- 3. texto novo
Q = "[[Nome da prova#Q00]]"                         # TODO: links reais, conferidos com achar-heading.py
novo = [
    "",
    "- **Art. N (nome):** o que o tipo diz, com os verbos e o fim específico em negrito. Doutrina marcada (doutrina, sem lastro em lei).",
    "",
    "| Crime | Verbo | Pena |",
    "| --- | --- | --- |",
    "| ... | ... | ... |",
    "",
    "> [!tip]- Lupa: tema",
    "> **A ideia em uma frase:** ...",
    ">",
    "> **O passo a passo:** (1) ... (2) ...",
    ">",
    "> *Exemplo ilustrativo (sem lastro):* ...",
    ">",
    "> **O erro clássico:** ...",
    "",
    "> [!example]- Prova anterior: FCC 2026 · SEFAZ-XX (AFRE) · Q00 (gab. X · preliminar)",
    "> **Diagnóstico:** em palavras próprias, sem as alternativas.",
    "> **Padrão:** visto em 1 prova; não confirmado como recorrente.",
    f"> **Lastro:** {Q}",
    "",
    "> [!warning]- Pendência: jurisprudência e leis fora do cofre",
    "> - **Súmula/acórdão X:** a versão anterior se apoiava nisso; o texto não está no cofre. Confirmar nos sites oficiais antes de citar.",
    "",
    "> [!info]- Ponte",
    *pontes,                                        # mantém as pontes antigas
    "",
]
novo += lit(f"Art. 316 do CP (Planalto, compilado, inbox L{a1})", t1)

# frases que outras seções citam e que precisam existir no texto novo
FRASES = []                                         # TODO: ex.: ["ato preparatório que a lei pune como crime autônomo"]
for f in FRASES:
    assert any(f in x for x in novo), f"frase ausente: {f}"

# ---------------------------------------------------------------- 4/5. substituir e gravar
out = list(L)
out[iH + 2:iN] = novo
NOTA.write_text("\n".join(out), encoding="utf-8")
print("ok", len(L), "->", len(out))
