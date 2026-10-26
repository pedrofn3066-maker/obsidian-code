#!/usr/bin/env bash
# Verificação depois de gravar um bloco em MATERIAS/ (rode a partir da raiz do cofre).
#
#   bash .agents/skills/reescrever-fonte-primaria/scripts/verificar.sh "MATERIAS/P1 - Penal.md" [baseline]
#
# 1. diff de conteúdo perdido contra o HEAD (acumula: compare com o número da rodada anterior, `baseline`);
# 2. marcadores que não podem sumir (dom::, prox::, prova::);
# 3. PY/checar-markdown.py e PY/checar-pontes.py.
# Os avisos "nota não existe: [[Pasted image ...png]]" do checar-pontes são embeds de imagem antigos que o
# checador trata como nota; confirme que o arquivo existe em Z IMG/ antes de ignorar.
set -u
NOTA="${1:?informe a nota, ex.: MATERIAS/P1 - Penal.md}"
BASE="${2:-}"
T="${TMPDIR:-/tmp}"

git diff -U0 -- "$NOTA" | grep '^-' | grep -v '^---' | sed 's/^-//' | sort > "$T/r.txt"
git diff -U0 -- "$NOTA" | grep '^+' | grep -v '^+++' | sed 's/^+//' | sort > "$T/a.txt"
N=$(comm -23 "$T/r.txt" "$T/a.txt" | grep -c .)
if [ -n "$BASE" ]; then
  echo "removidas sem equivalente: $N (antes: $BASE; nesta rodada: $((N - BASE)))"
else
  echo "removidas sem equivalente (acumulado contra o HEAD): $N"
fi
echo "--- marcadores que NÃO podem aparecer como perdidos (dom:: / prox:: / prova::):"
comm -23 "$T/r.txt" "$T/a.txt" | grep -E 'dom::|prox::|prova::' | head -5 | cut -c1-120
echo "(fim da lista)"
echo "--- outros marcadores perdidos (conferir se foi de propósito):"
comm -23 "$T/r.txt" "$T/a.txt" | grep -E '\[\[|!\[|Captura|Estratégia ·' | tail -6 | cut -c1-120
echo "--- markdown"
python3 PY/checar-markdown.py "$NOTA" | tail -3
echo "--- pontes (só linhas novas contra o HEAD)"
python3 PY/checar-pontes.py "$NOTA" | tail -5
echo "--- git"
git status --short "$NOTA"
