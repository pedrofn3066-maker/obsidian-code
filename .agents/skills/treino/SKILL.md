---
name: treino
description: Treino a partir dos erros do TEC — gera questões (Artifact) e
  flashcards (Anki) com base no que o Pedro erra, lendo MATERIAS/, Erradas/ e
  LTM ISS SANTOS/. Aciona com /treino ou quando ele pedir "treinar", "praticar",
  "reforçar [matéria]", "flashcards de X", "revisar rápido Y", ou falar dos
  gargalos (LTM, Direito Financeiro).
metadata:
  copilot-enabled-agents: claude,codex,opencode
---

# Treino (do erro ao item)

Paths relativos à raiz do cofre (`nexus/`). Um lote tem duas camadas: **erro** — variação do que o Pedro errou no TEC — e **base** — os vizinhos do mesmo dispositivo que ele ainda não errou (conceito, prazo, data, lista). Pelo menos metade do lote é **erro**.

**Regra de saída (Pedro, 28/09/2026):** flashcards vão sempre pro Anki ([ANKI.md](ANKI.md)); só "sem Anki", "só me mostra" publica o HTML de flashcards. **Questões** saem sempre em Artifact, sem escrever no cofre. Nada aqui substitui o TEC, conta pro `dom` ou entra no Diario.

## Passo 0 — escopo: tema e tipo de saída

**Tema:**
- **Explícito** ("flashcards de Split Payment", "questões de taxas de Santos"): usa direto.
- **Gargalos**, ou "pontos fracos" sem matéria: **LTM** e **Direito Financeiro** (gargalos declarados pelo Pedro em 03/10/2026). Divida o lote entre as duas, ou use a que ele nomear.
- **Sem tema:** `python3 PY/plano-dia.py --texto`; use **Fazer questões** / **Ler** / **Revisar** do slot atual (ou do dia).
- **"Reforça meus pontos fracos" de outra matéria:** [[Ganho potencial]] / [[Fila de reforço]]; se vazios ou desatualizados, avise e caia no plano do dia.

**Tipo:** "questões" → só quiz; "flashcards"/"cards" → só cards; "treino" genérico → decida pelo contexto (revisão antes de dormir tende a flashcard; "praticar"/"testar" tende a questão) ou pergunte em uma linha.

## Passo 1 — ler o erro

| Matéria | Caderno de erros | Nota de estudo |
| --- | --- | --- |
| LTM Santos | `LTM ISS SANTOS/ERRO LEGISLAÇÃO MUNICIPAL DE SANTOS.md` | `LTM ISS SANTOS/P2 - Legislação Tributária Municipal de Santos.md` (Constitucional: `LTM ISS SANTOS/Direito Constitucional de Santos.md`) |
| Direito Financeiro | `Erradas/ERRO DIREITO FINANCEIRO.md` | `MATERIAS/P1 - Direito Financeiro.md` |
| outras | `Erradas/ERRO <MATÉRIA>.md` | `MATERIAS/<nota>.md` |

Rode `python3 PY/erros-recentes.py "<caderno de erros>" [--dias N]`: devolve os Pontos Cegos, uma linha por erro e a contagem **LITERAL × TROCADO** (marcou Errado em item que era cópia da lei × marcou Certo em item com detalhe trocado). Para LTM e Direito Financeiro, leia também [PERFIL-DE-ERRO.md](PERFIL-DE-ERRO.md): o que a banca troca e como cada tipo de troca vira item.

Ordem dos erros: o que **repete** ou está em Pontos Cegos primeiro, depois o mais recente. Cada erro vira item pelo **dispositivo**, não pela questão: ache o artigo na nota de estudo e gere a partir do texto dele. **Não repita a questão original** (já existe no caderno). Os blocos `Lupa de prova → A armadilha` e `Prova anterior` da nota de estudo mostram as trocas que a banca realmente fez; use-os como fonte de distrator. Sem caderno de erros para a matéria, só a camada **base**.

## Passo 2 — ancorar

```bash
python3 PY/achar-heading.py "<nota>" "<termo>"     # linha exata do heading
python3 PY/indice-materia.py "<nota>"              # árvore do bloco/matéria
```

Leia o trecho com `Read` (offset/limit); nunca a nota inteira. Cada item carrega no fim **Fonte:** `arquivo.md:linha`; se você não consegue apontar a linha, não escreva o item. Nunca invente artigo, número, prazo ou exceção que não esteja no texto lido; tema sem conteúdo na nota → diga, e ofereça `/absorver-pdf` ou `/tirar-duvida`. Para a camada **base** de um heading, colha todos os números, prazos e datas de uma vez (comando em PERFIL-DE-ERRO.md, "Cartas-base").

## Passo 3 — gerar os itens

**Questões.** 6–10 por lote.
- **Lei seca (LTM, LRF, Lei 4.320, CTN, decretos): par gêmeo.** Para cada dispositivo, dois itens Certo/Errado: o **literal** (cópia fiel, gabarito Certo, `natureza: "literal"`) e o **trocado** (o mesmo texto com **um** detalhe trocado, gabarito Errado, `natureza: "trocado"`). O Pedro erra nos dois sentidos, então o par treina a comparação palavra por palavra, não a desconfiança. Separe os gêmeos por pelo menos 2 itens e não deixe todos os literais ou todos os trocados juntos. O valor trocado tem de existir em outro dispositivo da mesma nota (ex.: 15 dias do art. 183 × 30 dias do art. 182). A explicação do trocado diz **o que mudou** (`X → Y`); a do literal diz que era cópia.
- **Conceitual (DF: qual lei, qual eixo):** múltipla escolha A–E, com "assinale a INCORRETA/EXCETO" de vez em quando. Distrator = um dado real trocado; **nunca misture eixos** no mesmo distrator.
- Prefixe o `tema` com `erro ·` ou `base ·` para ele ver de onde o item veio.

**Flashcards.** 10–15 por lote, no tipo **base** primeiro: definição, número/prazo/data (o verso traz **também o valor que a banca troca**), quem/qual lei, lista fechada e contraste A × B (`type: reversed`). Receitas e exemplos em PERFIL-DE-ERRO.md. Cada card nasce de um erro ou de um vizinho do mesmo artigo. No HTML, o Pedro marca 🟢 fácil / 🟡 médio / 🔴 difícil: fácil sai da fila; médio e difícil reinserem mais adiante (difícil mais perto), só durante a sessão.

## Passo 4 — montar o HTML (questões; flashcards só em "sem Anki")

Use os templates em `.claude/skills/treino/assets/` (paleta, IBM Plex sobre parchment, interação em JS validados). Copie para o scratchpad e troque só:
- `template-questoes.html` — o array `QUESTOES` (`tema`, `bloco`, `artigo`, `tipoLabel`, `enunciado`, `gabarito`, `opcoes[]`, `explicacao`, `pegadinha`, `fonte`, e `natureza` nos Certo/Errado) e os textos do topo.
- `template-flashcards.html` — o array `FLASHCARDS` (`tema`, `artigo`, `frente`, `verso`, `fonte`) e os textos do topo.

Preencha **"Puxado de"** com a origem do tema (caderno de erros e datas, plano do dia, Fila de reforço ou pedido explícito). **Nunca remova o disclaimer fixo**: é treino feito por Claude, não conta pro `dom` nem entra no Diario/TEC.

## Passo 5 — publicar

Artifact (ícone `quiz` para questões, `cards` para flashcards). Siga o `artifact-design`: uma olhada visual antes de publicar, sem loop de screenshots. Ao fim do quiz, o resumo mostra o acerto em itens **literais × trocados**; se ele quiser, diga em uma linha para qual lado pendeu.

## Passo 6 — Anki (padrão para flashcards)

Escreva os cards no cofre conforme [ANKI.md](ANKI.md): bloco `` ```flashcard `` na nota de estudo, ao lado do dispositivo; deck pela pasta; **Fonte** fora do bloco; confira "Inline cards" desligado; avise o Pedro de que a sincronização é dentro do Obsidian.

## Regras

- **Só flashcards (Anki) escrevem no cofre.** Isto não é `/triar-inbox` nem `/tec-erros`: não move nada pra `Erradas/`, não mexe no Diario, não grifa `MATERIAS/`. Registrar erro de questão real do TEC é `/tec-erros` / `/importar-tec`.
- **Nunca inventa fato.** Nunca afirme algo sem ter lido o trecho; vale em dobro no Anki, por causa da persistência. Lançamento contábil e classificação programática que **não estão no cofre** não viram item.
- **O disclaimer é obrigatório** em toda página publicada.
- Reforma Tributária muda de redação com frequência (a LC 227/2026 já revogou parágrafos da LC 214/2025 mais de uma vez): confira se o trecho está marcado como redação vigente; se a nota tiver "redação anterior"/"revogado", não vire item com o texto revogado.
