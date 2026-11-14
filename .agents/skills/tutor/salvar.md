# Salvar a resposta do tutor

Só roda depois do "sim" do Pedro. A nota é `Claude/Claude - <Matéria>.md` (o nome da matéria é o de `MATERIAS/`). Se não existir, crie com o frontmatter e o cabeçalho das outras:

```
---
materia: <Matéria>
tipo: gemini-resumos
tags:
---

# 🤖 Resumos Claude: [[<Matéria>]]

## 💭 Dúvidas respondidas
```

## Onde entra e heading de dia

Os dias vão do **mais recente (topo) para o mais antigo (embaixo)**, igual aos `Erradas/ERRO *.md` (pedido do Pedro, 05/11/2026). Compare `DD/MM` com o primeiro `### DD/MM` da nota:

- **Dia novo** (ou nota sem entrada): insira `### DD/MM` (sem ano nem hora) **logo abaixo de `## 💭 Dúvidas respondidas`** (e da linha de descrição, se houver), acima dos dias anteriores, com uma linha em branco antes e outra depois, e então o callout.
- **Mesmo dia:** não repita o heading. A entrada cai depois da última do dia, com uma linha em branco entre elas.
- Nunca grave entrada solta, sem heading de dia: o heading é o que deixa a nota navegável quando as dúvidas se acumulam.

Edite por índice de linha em Python. O vault tem NBSP escondido e `old_string` exato falha.

## Layout da entrada

Callout externo recolhido, blocos irmãos de 2º nível separados por uma linha `>`. Só **Explicação** e **🔗 Na matéria** são obrigatórios; os outros entram quando têm conteúdo de verdade, nunca por preenchimento.

```
> [!question]- DD/MM/AAAA · <Matéria> · <Assunto>
> **Pergunta:** <o que o Pedro perguntou>
>
> **Explicação do Tutor:**
> <Lupa curta, 3 a 6 linhas, com ==termo crucial== e grifos semânticos nos dados que a banca troca>
>
> > [!example]- 📊 Quadro de Confronto
> > <tabela de 2 a 4 colunas>
>
> > [!todo]- 🌿 Mapa Conceitual
> > <bullet map com ➔>
>
> > [!success]- ✅ Palácio da Memória / Mnemônica
> > <cenário bizarro>
>
> > [!warning]- ⚠️ Pegadinha da Banca
> > <o que a banca troca e como>
>
> > [!quote]- 🧠 Dica de Comportamento
> > <padrão de erro lido no cofre, com caderno e data>
>
> > [!quote]- 📜 Texto literal — art. X, <norma>
> > <lei seca do dispositivo, com os grifos semânticos>
>
> > [!info]- 🔗 Na matéria / Diagnóstico
> > **Onde está:** [[<Nota>#<Heading exato>]] (`MATERIAS/<nota>.md:<linha>`) · grifado agora / já estava grifado / não está no cofre
> > **Peso:** <%> VINTEUM · dom <n>
> > **Seus erros:** [[ERRO <MATÉRIA>#💭 Dúvidas respondidas]] · <ponto cego, data>
> > **Provas:** [[<Prova>#Q<n>]] · <N> provas cobraram
> > **Vizinhas:** [[<Nota>#<Heading>]], [[<Nota>#<Heading>]]
> > **Diagnóstico do cofre:** ok / parcial / ausente, com a linha que prova
> > **Recomendação:** <o que falta e onde encaixar; quem escreve é /triar-inbox ou /absorver-pdf>
> > **Fonte:** cofre `<caminho>:<linha>` · internet <url> · (sem fonte confirmada) se for o caso
```

- **📜 Texto literal** entra quando a banca cobra literalidade. Norma pode ir literal; site e doutrina, não: resuma e cite a URL.
- **Grifos:** classes `g-prazo`, `g-cond`, `g-comp`, `g-num` e `<mark style="background:#fff88f">` no núcleo, conforme a tabela de cores de `.agents/skills/tirar-duvida/layout.md`. Expressão mínima, nunca atravessando linha. Se metade da resposta ficou colorida, corte.
- Linha sem pontes verificadas (Passo 4) não entra em **🔗 Na matéria**. Use "não está no cofre" ou omita a linha.
- Wikilink no formato curto (`[[P1 - Direito Financeiro#Heading]]`), sem prefixo de pasta.
- Callout recolhível é `[!tipo]-` (traço colado no `]`). Escrever por concatenação de string é onde nasce o `[!tipo]-]`.

## Diário

Registre também em `Claude/Claude - Controle de Estudos Diários.md`, sob o heading do mês (`### Outubro 2026`; crie se faltar). O dia novo vai acima do anterior (mais novo primeiro). Se o dia já tem callout, acrescente outro item `* **Matéria:**` dentro dele:

```
> [!calendar]- 📅 DD/MM/AAAA (Clique para expandir)
> * **Matéria:** [[Claude - <Matéria>|<Matéria>]]
>   * **Assunto:** <assunto> (<resumo curto>)
>   * **Mnemônica:** <resumo do Palácio criado>
>   * **Ação:** <o que foi salvo e o diagnóstico gerado>
```

## Antes de encerrar

1. `python3 PY/checar-pontes.py "Claude/Claude - <Matéria>.md"` tem que imprimir `pontes ok` (confere nota e heading de cada wikilink e o colchete sobrando). Rode também no arquivo do Diário.
2. `grep -n '^### \|^> \[!question\]-' "Claude/Claude - <Matéria>.md"`: cada grupo de entradas do mesmo dia tem um `### DD/MM` antes.
3. Diga ao Pedro o que foi gravado e onde. Não commite.
