---
name: tirar-duvida
description: Tira dúvidas sobre matérias e tópicos de estudo (Direito
  Tributário, Reforma Tributária, Auditoria, Contabilidade, Direito
  Administrativo etc.) buscando a explicação primeiro no cofre (MATERIAS, wiki,
  Erradas, Questoes) e, só se o cofre não cobrir, pesquisando na internet em
  fonte oficial. Use quando o Pedro perguntar "o que é X", "explica Y", "qual a
  diferença entre A e B", "como a banca cobra Z", "tira uma dúvida".
metadata:
  copilot-enabled-agents: claude,codex,opencode
---

# Tirar dúvida (cofre primeiro, internet depois)

Paths relativos à raiz do cofre (`nexus/`). Responde a dúvida de estudo e **só lê o cofre**. Escritas permitidas, todas descritas abaixo: guardar a dúvida quando o Pedro pedir, mover a entrada respondida para o caderno de erros da matéria, e grifar na nota o dispositivo que a resposta usou (só envolvendo texto que já existe).

Dois usos:
- **Pergunta no chat** (o mais comum): Passos 1 a 3 e "Formato da resposta". Não precisa do `layout.md`.
- **Esvaziar a caixa** (`/tirar-duvida` sem pergunta, ou "responda o que está em Dúvida"): "Modo caixa", que grava no caderno pelo [layout.md](layout.md).

## Passo 1 — buscar no cofre

Pare quando tiver base suficiente; em tema cobrado por literalidade, confira 2 fontes.

1. **Matéria:** `python3 PY/diretorio-materias.py <palavra>`.
2. **Heading:** `python3 PY/achar-heading.py "MATERIAS/<nota>.md" "<trecho>"` dá a linha exata (tolera NBSP). Árvore da nota: `python3 PY/indice-materia.py "MATERIAS/<nota>.md"`.
3. **Corpo de todas as notas:**
   ```bash
   grep -rniE --include='*.md' 'sujeito.{1,2}passivo' MATERIAS RFB wiki Erradas Questoes | cut -c1-160
   ```
   Aspas em `--include='*.md'` (o zsh quebra sem); `.{1,2}` entre palavras em vez de espaço (o cofre tem NBSP); tente também sem acento e com termos vizinhos.
4. **Ler:** `Read` com `offset`/`limit` na linha achada (~40 linhas). Nunca a nota inteira.
5. **Onde o Pedro erra:** `Erradas/ERRO <MATÉRIA>.md` e `Questoes/Diario/`; cite se ajudar ("você errou isso em 14/09").
6. **Súmulas e pontos de atenção:** `wiki/concepts/`.
7. **Material bruto:** `MATERIAL/` e `.vault-meta/pdf-md/`; extrair PDF novo é do `/absorver-pdf`.

## Passo 2 — o cofre basta?

- **Basta:** responda só com ele.
- **Parcial:** responda com o que tem e complete pela internet, separando as duas origens.
- **Não tem:** internet, avisando "não encontrei no cofre".

## Passo 3 — internet (fallback)

`WebSearch` e `WebFetch` são deferidas: carregue com `ToolSearch` (`select:WebSearch,WebFetch`).

- Fonte oficial primeiro: planalto.gov.br, stf.jus.br, stj.jus.br, normas.receita.fazenda.gov.br, gov.br/fazenda, CGIBS e Receita para IBS/CBS. Doutrina e cursinho só como apoio.
- Confira data e vigência (a Reforma Tributária muda com frequência: EC 132/2023, LC 214/2025, LC 227/2026).
- Site: resuma e cite a URL. Texto de norma pode ir literal.

## Formato da resposta

Direta, do jeito que cai na prova (banca-alvo FGV, `_shared/banca-alvo.md`):

1. **Resposta curta** (1 a 3 linhas).
2. **Explicação:** regra, exceção, prazo ou número, artigo.
3. **Como a banca cobra** (pegadinha comum), se o cofre ou a prova mostram.
4. **Fontes:** `Cofre:` com arquivo e linha (`MATERIAS/P2 - Direito Tributário.md:731`); `Internet:` URL e o que veio dela (omita se nada veio).
5. Cofre **desatualizado ou em conflito** com a fonte oficial: diga, não corrija sozinho, e ofereça guardar a dúvida.

## Guardar a dúvida

Só quando o Pedro pedir ("guarda essa dúvida", "anota isso"):

- **Respondida:** callout em `## 💭 Dúvidas respondidas` do caderno da matéria, pelo [layout.md](layout.md).
- **Sem fonte confirmada:** uma linha no fim de `## Dúvida` de `Questoes/Duvidas.md` (heading que o atalho do Pedro usa: não renomeie), marcada `(sem fonte confirmada)`:
  ```
  - 20 de set. de 2026, 15:41 — [Direito Tributário] pergunta → resposta curta (fonte: …)
  ```

Não use `Capturas.md` (o `/triar-inbox` distribui o que está lá).

## Modo caixa — esvaziar `## Dúvida`

Processa a caixa inteira, sem perguntar. Leia o [layout.md](layout.md) antes de gravar.

1. Leia `## Dúvida` de `Questoes/Duvidas.md` e separe as entradas (cada uma começa com `- <data>, <hh:mm> —`). Entrada que só continua a anterior vira callout próprio, com "continuação de …" no título. Linha solta de registro que repete uma entrada entra no callout dela.
2. Para cada uma: Passo 1; o que **não está no cofre**, Passo 3. Na resposta, deixe claro o que é cofre e o que é novo.
3. **Mova todas** para o caderno da matéria, inclusive as sem fonte confirmada (marcadas na linha **Fonte**). Mover = tirar o bloco da caixa e inserir no caderno; nunca duplicar, nunca apagar dúvida.
4. Ao final, `## Dúvida` fica **vazio** (só o heading). Confira: `grep -c '\[!question\]' Questoes/Duvidas.md` cai em 1 por dúvida movida e o do caderno sobe em 1.
5. No chat, só uma tabela curta: entrada → caderno → o que era novo → o que foi grifado. As respostas estão nos callouts.

Quando o Pedro pergunta no chat sobre uma entrada que **já está** na caixa: responda e mova só ela, do mesmo jeito.

## Regras

- "Está no cofre" só depois de ler o trecho. Nunca invente artigo, número de súmula ou percentual: se não achou, diga.
- Dúvida ambígua (ex.: "Simples Nacional" está em Direito Tributário e na Legislação Tributária Federal): responda pela matéria mais provável e cite a outra em uma linha.
- Editar nota, absorver PDF ou triar capturas não é desta skill: `/absorver-pdf`, `/triar-inbox`.
- Gravou em caderno: rode o `erros-dias.py` e a conferência do colchete do `layout.md` antes de encerrar.
