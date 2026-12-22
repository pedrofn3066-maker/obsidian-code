---
name: radar
description: Varre os cadernos de erros (Erradas/ERRO *.md) e avisa em 2 linhas se você já errou aquele ponto ou confundiu com outra matéria.
metadata:
  copilot-enabled-agents: opencode,gemini,claude,codex
---

# Radar (checar ilusão de saber)

Paths relativos à raiz do cofre (`nexus/`). Somente leitura. Use durante questões para checar rapidamente se o ponto já apareceu nos erros do Pedro ou gerou confusão com outra matéria.

## Passo 1 — varrer os registros de erro

Busque o termo-chave (com `.{1,2}` entre palavras para tolerar NBSP, e também variação sem acento ou sinônimo curto) em `Erradas/ERRO *.md`. `Erradas/Banco/` fica fora: é derivado e contaria o mesmo erro duas vezes.

```bash
grep -niE 'termo.{1,2}chave' Erradas/ERRO*.md 2>/dev/null | cut -c1-160
```

Se houver matches, leia apenas ~15 linhas ao redor de cada ocorrência relevante (`offset`/`limit`) para capturar o motivo do erro, a data/fonte e eventual confusão com outra matéria. Nunca leia um arquivo `ERRO *.md` inteiro.

## Formato da resposta (2 a 3 linhas no máximo)

- **Se encontrou:**
  - **Radar:** `Já errou` (`<N>x` / arquivo `Erradas/ERRO <MATÉRIA>.md`) — diga em 1 frase **o que você trocou** na época.
  - **Cuidado / Contaminação:** se confundiu com outra matéria/instituto ou caiu em ilusão de saber, aponte em 1 linha.
- **Se não encontrou:**
  - **Radar:** nenhum erro anterior encontrado para `<termo>` em `Erradas/`.
