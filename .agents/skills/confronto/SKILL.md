---
name: confronto
description: Devolve uma tabela curta (3–5 linhas) separando dois institutos que a banca mistura na hora da dúvida (ex. suspensão × exclusão, isenção × imunidade, NBC TSP 07 × 37).
metadata:
  copilot-enabled-agents: opencode,gemini,claude,codex
---

# Confronto (A × B na hora da dúvida)

Paths relativos à raiz do cofre (`nexus/`). Somente leitura. Use quando o Pedro pedir `/confronto A x B` (ou `A vs B`) durante uma bateria de questões.

## Passo 1 — checar os dois lados no cofre

1. Busque A e B em `MATERIAS/`, `Detalhes/SEFAZ RS/` e `wiki/`:
   ```bash
   grep -rniE --include='*.md' 'termoA|termoB' MATERIAS "SEFAZ RS" wiki | cut -c1-160
   ```
2. Leia os trechos relevantes (~20–30 linhas com `offset`/`limit`) para garantir que prazos, artigos, conceitos e termos batam exatamente com o material do Pedro.

## Formato da resposta

1. **Tabela curta (3 a 5 linhas de dados, no máximo):**

   | Critério | \<Instituto A\> | \<Instituto B\> |
   | --- | --- | --- |
   | ... | ... | ... |

   Foque só nos critérios que a banca usa para confundir os dois (natureza, prazo, competência, efeito, exceção).
2. **Pegadinha da banca (1 linha):** onde a banca-alvo (FGV) costuma trocar A por B, ou a FCC, se o cofre só tiver prova dela no tema.
3. **Cofre (1 linha):** `<arquivo> → <heading>` de A e de B.
