# Layout da entrada no caderno de erros (`## 💭 Dúvidas respondidas`)

Fonte única do layout das entradas de `Erradas/ERRO <MATÉRIA>.md`. Usam: `/tirar-duvida` (ao mover uma dúvida respondida) e `/tec-erros`. O `PY/aula-registrar.py` gera o mesmo layout sozinho para os itens da `/aula`.

## Onde entra

- **Caderno:** `Erradas/ERRO <MATÉRIA>.md` (LGPD vai em `ERRO DIREITO ADMINISTRATIVO.md`). Arquivo não existe: pergunte antes de criar. Existe sem `## 💭 Dúvidas respondidas`: crie o heading no fim da nota (`---`, linha em branco, heading, linha em branco), sem perguntar.
- **Dia:** escreva no **formato plano**: `### dd/mm` (sem hora) antes da primeira entrada do dia; se o dia já tem heading, só acrescente a entrada depois do bloco dele. Não escreva o callout `[!calendar]` à mão.
- **Depois de gravar, uma vez por caderno:** `python3 PY/erros-dias.py "Erradas/ERRO <MATÉRIA>.md"`. Ele envolve cada dia num bloco recolhível, ordena do mais novo para o mais antigo e confere que nenhuma linha se perdeu. Se avisar "consertei N callout(s)", a entrada que você gravou estava errada: confira.
- **Link em `Questoes/Duvidas.md`:** caderno usado pela primeira vez ganha uma linha `- [[ERRO <MATÉRIA>#💭 Dúvidas respondidas|<Matéria>]]` na lista do topo.
- Edite por índice de linha em Python (o cofre tem NBSP; `old_string` exato falha).

## A entrada

Um callout recolhível por dúvida, **sem sub-headings**. Dentro dele, blocos **irmãos** de 2º nível, separados por uma linha `>`, nesta ordem. Só `Resposta` e `Fonte` são obrigatórios.

```
> [!question]- 20/09 15:52 · Direito Tributário · FCC (SEFAZ-SP, 2013) — Responsabilidade tributária
> Enunciado limpo (sem número de página solto, quebra no meio da frase ou "Ill" no lugar de "III").
>
> I. …
> (A) <mark style="background:#affad1">alternativa do gabarito</mark>
> (B) <mark style="background:rgba(163, 67, 31, 0.2)">alternativa que marquei</mark>
>
> **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> **Obs.:** anotação do Pedro, intacta.
>
> > [!success] ✅ Resposta — A
> > Uma frase com o <mark style="background:#fff88f">núcleo da regra</mark> e o artigo ou súmula em **negrito**.
> >
> > Explicação curta (2 a 5 linhas); por que as outras erram, uma por linha: **(B)** troca X por Y.
>
> > [!example]- 🧩 Quadro
> > | | Regra | Exceção |
> > | --- | --- | --- |
>
> > [!warning] ⚠️ Pegadinha da banca
> > O que a banca trocou e como costuma trocar.
>
> > [!tip] 💡 Macete
> > Gancho de memória em uma linha.
>
> > [!quote]- 📜 Texto literal — art. X, CTN
> > Lei seca do dispositivo, com os grifos semânticos.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Heading exato]] — grifado agora / já estava grifado / não está no cofre
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:759` · internet <url> · (sem fonte confirmada)
```

| Uso | Marcação |
| --- | --- |
| alternativa do gabarito | `<mark style="background:#affad1">` e 🟩 |
| alternativa marcada errada | `<mark style="background:rgba(163, 67, 31, 0.2)">` e 🟥 |
| núcleo da regra, uma vez por resposta | `<mark style="background:#fff88f">` |
| prazo · condição ou ressalva · competência · número | `<span class="g-prazo">` · `g-cond` · `g-comp` · `g-num` (regras em `.agents/skills/triar-inbox-plus/SKILL.md`, "Grifos semânticos") |

Não invente outras cores.

**Quando usar cada bloco:**
- **🧩 Quadro:** comparação ou tema que a banca embaralha (dois institutos parecidos, vários incisos, momentos de uma operação). Tabela de 2 a 4 colunas. Pergunta simples não leva quadro.
- **⚠️ Pegadinha:** só se der para dizer o que foi trocado.
- **💡 Macete:** só se for um gancho real e curto.
- **📜 Texto literal:** quando a banca cobra literalidade. Norma pode ir literal; site e doutrina, não.
- **🔗 Na matéria:** sempre que houver heading em `MATERIAS/` ou `Detalhes/SEFAZ RS/` (confira com `PY/achar-heading.py`).

**Grifos:** expressão mínima, nunca atravessando linha, nunca grifo dentro de grifo (dentro de `<mark>` pode). Se metade da resposta ficou colorida, corte.

**Título:** `dd/mm hh:mm · matéria · banca (prova) — tema em poucas palavras`.

**Conteúdo do Pedro:** corrija só OCR e quebra de linha óbvia. Não reescreva o enunciado nem apague a anotação dele: ela vira a linha **Marquei/Gabarito** ou **Obs.:**. Texto colado por ele (resposta do professor, ementa) fica em `> **Resposta do professor (colada):**` antes do `[!success]`; a resposta resume e aponta o dispositivo. Dúvida sem enunciado: callout só com a pergunta e a resposta.

## Dois erros de sintaxe que já vazaram

- **Colchete sobrando:** callout é `[!tipo]` ou `[!tipo]-` (traço colado no `]`). `[!example]-]` aparece cru na tela.
- **Callout irmão dentro do anterior:** a linha antes de cada bloco tem **um `>` a menos** que ele (`>` antes de `> > [!example]-`). Com o mesmo número de `>`, o bloco cai dentro da Resposta e a tabela sai crua.

**Sempre, em todo caderno tocado, antes de encerrar:**

```bash
grep -n '\[!.*\]-\]' "Erradas/ERRO <MATÉRIA>.md"
```

Tem de sair vazio.

## Grifar o dispositivo na matéria

Se a resposta se apoiou num dispositivo literal que **já está na nota** e a banca cobrou justamente o dado que ela troca, grife o trecho na nota:

- Só a linha citada na **Fonte**, só texto literal ou lastro: nunca lupa, ponte, heading, tracker, frontmatter, wikilink ou bloco de código.
- Classes `g-*` e amarelo no núcleo testado. Trecho que já tem grifo fica como está.
- Envolver sem reescrever. Valide:
  ```bash
  python3 PY/grifos.py "MATERIAS/<nota>.md"
  git show HEAD:"MATERIAS/<nota>.md" | python3 PY/grifos.py --limpo - > "$TMPDIR/antes.md"
  python3 PY/grifos.py --limpo "MATERIAS/<nota>.md" > "$TMPDIR/depois.md"
  diff "$TMPDIR/antes.md" "$TMPDIR/depois.md" | grep -v '<mark' | head   # só pode mudar <mark>
  ```
- Registre no bloco 🔗 ("grifado agora: art. 79, I, b") e no resumo do chat.
- Dispositivo que **não está** na nota: não acrescente (isso é `/triar-inbox`); diga "não está no cofre".
