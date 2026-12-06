---
name: ancora
description: Cria 1 mnemônica curta ou regra de bolso para listas chatas e prazos (ex. Estatuto RS LC 10.098, CTN, LC 87/96), sem textão.
metadata:
  copilot-enabled-agents: opencode,gemini,claude,codex
---

# Âncora (decoreba de prazo / lista)

Paths relativos à raiz do cofre (`nexus/`). Somente leitura. Use quando o Pedro pedir `/ancora` para fixar uma lista chata, sequência de prazos ou rol taxativo sem perder tempo com explicação longa.

## Passo 1 — conferir os itens/prazos exatos

1. Se o Pedro não colou a lista/prazos no chat, busque no cofre (`MATERIAS/`, `Detalhes/SEFAZ RS/`, `wiki/`):
   ```bash
   grep -rniE --include='*.md' 'termo.{1,2}chave' MATERIAS "SEFAZ RS" wiki | cut -c1-160
   ```
2. Leia apenas o trecho exato (~25 linhas com `offset`/`limit`) para não inventar nem omitir item ou prazo.

## Formato da resposta (sem textão)

1. **Âncora:** 1 mnemônica curta, sigla, rima, imagem mental ou regra de bolso (ex.: escadinha de prazos).
2. **Mapa:** correspondência direta da âncora para cada item/prazo (lista enxuta em 1–5 linhas).
3. **Exceção (só se houver):** 1 linha avisando o único item que foge da regra.
