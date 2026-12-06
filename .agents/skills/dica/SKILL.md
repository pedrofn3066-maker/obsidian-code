---
name: dica
description: Dá 1 pista cirúrgica (instituto + exceção + heading no cofre) sem entregar o gabarito, antes de responder uma questão, para destravar entre 2 alternativas em dúvida (recuperação ativa).
metadata:
  copilot-enabled-agents: opencode,gemini,claude,codex
---

# Dica (antes de responder — recuperação ativa)

Paths relativos à raiz do cofre (`nexus/`). Somente leitura. Use quando o Pedro travar em uma questão (especialmente entre 2 alternativas) e pedir `/dica` **antes** de responder.

## Regra de ouro

**Nunca entregue o gabarito**, nunca diga "a certa é X" nem elimine diretamente uma das duas alternativas em disputa. O objetivo é ativar a memória do Pedro com 1 pista cirúrgica.

## Passo 1 — localizar o ponto no cofre

1. Identifique o instituto/artigo central pelo enunciado (ou pelas 2 alternativas que o Pedro trouxe).
2. Busque rápido no cofre (`MATERIAS/`, `Detalhes/SEFAZ RS/`, `wiki/`):
   ```bash
   grep -rniE --include='*.md' 'termo.{1,2}chave' MATERIAS "SEFAZ RS" wiki | cut -c1-160
   ```
   (Use `.{1,2}` entre palavras para tolerar NBSP.)
3. Leia só o trecho necessário (~20–30 linhas com `offset`/`limit`) para confirmar a regra e o heading exato. Se não estiver no cofre, diga `(não achei no cofre)` e dê a pista pela regra geral sem inventar artigo.

## Formato da resposta (máximo 4 linhas)

- **Instituto / Regra-chave:** qual é o conceito central que a questão está cobrando.
- **Exceção / Detalhe decisivo:** o critério (prazo, verbo, competência, ressalva) que separa as alternativas em dúvida — sem apontar qual letra vence.
- **Cofre:** `MATERIAS/<arquivo>.md → <heading>` (ou `Detalhes/SEFAZ RS/...`).
