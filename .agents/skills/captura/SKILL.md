---
name: captura
description: Devolve 1 linha pronta no formato de Questoes/Duvidas.md ou Questoes/Capturas.md (- [Matéria] ponto → regra e pegadinha (fonte: ...)) para copiar e seguir a bateria de questões.
metadata:
  copilot-enabled-agents: opencode,gemini,claude,codex
---

# Captura (levar pro Obsidian depois)

Paths relativos à raiz do cofre (`nexus/`). Por padrão **não edita arquivos** — só entrega a linha pronta para o Pedro copiar no Obsidian e continuar a bateria sem perder o ritmo. Só grave no arquivo se o Pedro pedir explicitamente ("salva", "grava em Duvidas.md" ou "grava em Capturas.md").

## Passo 1 — escolher o formato certo

- **Padrão (apontamento / regra + pegadinha para triar depois — `Questoes/Capturas.md`):**
  ```markdown
  - [<Matéria>] <ponto> → <regra e pegadinha> (fonte: <norma/artigo ou arquivo → heading>)
  ```
- **Se for dúvida em aberto para responder depois (`Questoes/Duvidas.md`, heading `## Dúvida`):**
  ```markdown
  - <DD> de <mmm>. de <AAAA>, <HH:MM> — [<Matéria>] <dúvida ou ponto> → <o que já se sabe / onde travou> (fonte: <...>)
  ```

## Formato da resposta

1. Um bloco de código com **1 linha pronta** para copiar (sem textão antes nem depois).
2. Abaixo, 1 linha curta indicando o destino sugerido (`Questoes/Capturas.md` ou `Questoes/Duvidas.md`).
