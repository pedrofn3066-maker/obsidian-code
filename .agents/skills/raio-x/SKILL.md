---
name: raio-x
description: Disseca as alternativas A–E depois de responder uma questão no padrão da banca-alvo (FGV), mostrando exatamente a palavra ou detalhe trocado (prazo, verbo, competência, exceção) + Cofre (arquivo → heading).
metadata:
  copilot-enabled-agents: opencode,gemini,claude,codex
---

# Raio-X (depois de responder — padrão da banca-alvo, FGV)

Paths relativos à raiz do cofre (`nexus/`). Somente leitura. Use **depois** que o Pedro já tiver respondido a questão (ou quando ele colar questão + gabarito pedindo `/raio-x`). Se ele ainda não respondeu e não deu gabarito, pergunte qual letra marcou ou sugira `/dica` antes.

## Passo 1 — conferir o lastro no cofre

1. Busque o dispositivo/conceito cobrado em `MATERIAS/`, `Detalhes/SEFAZ RS/` e `wiki/`:
   ```bash
   grep -rniE --include='*.md' 'termo.{1,2}chave' MATERIAS "SEFAZ RS" wiki | cut -c1-160
   ```
2. Leia apenas o bloco relevante (~30 linhas com `offset`/`limit`) para verificar número, prazo, competência ou texto literal e anotar o `arquivo → heading`.
3. Se faltar algum ponto no cofre, avise em 1 linha (`Cofre parcial` / `Fora do cofre`) sem inventar artigo ou súmula.

## Formato da resposta

Direta e cirúrgica, sem textão:

1. **Gabarito e núcleo:** `Gabarito: <letra>` — regra central em 1 linha (com artigo/norma, se confirmado).
2. **Raio-X A–E:** uma linha por alternativa:
   - **Correta:** por que fecha com a regra/literalidade.
   - **Erradas:** destaque em **negrito** exatamente a palavra ou detalhe que a banca trocou (ex.: **prazo**, **verbo** "poderá/deverá", **competência**, **sujeito**, **exceção/salvo**, **sempre/nunca**).
3. **Cofre:** `<arquivo> → <heading>` (e linha, se lida).
