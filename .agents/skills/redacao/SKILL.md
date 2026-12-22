---
name: redacao
description: 'Treina as discursivas do banco Questoes/Discursivas no nível escolhido (iniciante, intermediário ou avançado), corrige pelo espelho item por item e repete os pontos fracos até fixar. Digite /redacao.'
disable-model-invocation: true
---

# Redação (discursiva corrigida pelo espelho)

Paths relativos à raiz do cofre (`nexus/`). O banco é `Questoes/Discursivas/`: cada nota tem enunciado, espelho e questão modelo (índice em `Discursivas.md`, forma das peças em `00 Estrutura das peças (parecer e decisão).md`). O estado do treino mora num arquivo só, `Questoes/Discursivas/Pontos fracos.md`: nível por discursiva, pontos fracos e sessões.

**Palavra-guia: espelho.** Toda pergunta sai de itens do espelho; toda correção é o espelho conferido item por item contra o texto do Pedro; todo ponto fraco é um item do espelho (ou um critério de forma) que não foi atendido. O espelho **nunca** aparece antes da resposta.

## Passo 1 — escolher tema e nível

1. Leia `Pontos fracos.md`: pontos com status `aberto` e o nível de cada discursiva.
2. Pergunte numa só `AskUserQuestion`, com a opção recomendada primeiro:
   - **Tema:** rode `python3 PY/plano-dia.py --texto | grep 'Discursiva de hoje'`. Se houver linha, recomende o primeiro tema ainda não feito da rodada que ela indica (RFB-03, Direito Tributário; RFB-07, Aduaneira), salvo se um tema dessa rodada tiver pontos abertos: aí, ele. Sem linha: a discursiva com mais pontos abertos; sem nenhuma, RFB-03 e RFB-07 em alternância. Ofereça também "outra" (ele digita o número ou a matéria).
   - **Nível:** recomende o da linha do plano (sobe por fase, `NIVEIS_DISCURSIVA`); sem linha, o gravado para aquela discursiva; sem registro, `iniciante`.

**Concluído** quando tema e nível estão escolhidos pelo Pedro.

## Passo 2 — aquecimento: repetir os pontos fracos

Antes da pergunta do tema, refaça até **3 pontos abertos** (os de mais reincidências primeiro; empate, o mais antigo), de qualquer discursiva. Cada um vira uma pergunta curta de **iniciante** (3 a 5 linhas de resposta) sobre exatamente o que faltou, com **outra redação** em relação à vez anterior (outro caso, outro comando: "conceitue", "diferencie", "aplique ao caso"). Sem ponto aberto, pule.

Mande as perguntas do aquecimento e a do Passo 3 **na mesma mensagem**, numeradas (`A1`, `A2`… e depois `Q`), para ele responder tudo de uma vez.

**Concluído** quando todo ponto aberto escolhido tem pergunta nova, diferente da redação registrada na sessão anterior.

## Passo 3 — montar a pergunta pelo nível

Leia a nota da discursiva até `## Correção` e o espelho (só você). Monte:

| Nível | A pergunta | Itens do espelho | Resposta pedida |
| --- | --- | --- | --- |
| **iniciante** | um conceito, comando direto ("conceitue", "indique o fundamento") | 1 | 5 a 7 linhas |
| **intermediário** | mini-caso de 2 ou 3 linhas que obriga a **aplicar e diferenciar** | 2 ou 3, de quesitos diferentes | 10 a 15 linhas |
| **avançado** | o **enunciado inteiro** da nota, copiado sem cortes, tabelas incluídas | todos | o limite do formato: discursiva até 20 linhas, estudo de caso até 45, peça na estrutura de `00 Estrutura das peças` |

- Iniciante e intermediário derivam do espelho e da nota de `MATERIAS/` da ponte; caso inventado leva `exemplo ilustrativo (sem lastro)`. Nada de fato que não esteja no espelho, na questão modelo ou na nota.
- Diga o limite de linhas e os critérios do espelho uma vez (o banco é de simulados FCC; a discursiva da AFRFB 2023 foi jurídica, em itens curtos com "Justifique", ver `_shared/banca-alvo.md`): **domínio técnico, fundamentação, correção gramatical, adequação vocabular, coesão**.
- Termine com: `Responda tudo numa mensagem, A1, A2… e Q. Escreva como na prova: texto corrido, sem tópicos, salvo se o comando pedir itens.`

**Concluído** quando a pergunta tem nível, limite de linhas e lista (só sua) dos itens do espelho que ela cobra.

## Passo 4 — corrigir pelo espelho (a vez depois da resposta)

**Ordem fixa:** grave o registro do Passo 5 **antes** de escrever a correção e termine a vez com **uma mensagem de texto puro**, sem ferramenta depois e sem `AskUserQuestion` (no Claudian, texto seguido de ferramenta não aparece).

A correção tem, nesta ordem:

1. **Aquecimento:** cada `A` com `fixou` ou `de novo`, e uma linha do porquê.
2. **Espelho × resposta:** tabela com uma linha por item do espelho cobrado: `Item | Veredito (atendido / parcial / ausente / errado) | O que você escreveu (trecho curto) | O que faltou`. Ausente conta como errado para nota e para ponto fraco.
3. **Forma:** estrutura (respondeu na ordem do comando, abriu e fechou o texto), fundamentação (citou o dispositivo que o espelho pede), linguagem (erro gramatical, frase longa, repetição, coloquialismo, cada um com o trecho e a correção), linhas (dentro do limite?).
4. **Nota estimada:** 0 a 100, proporcional aos itens atendidos (parcial vale metade), menos até 10 pela forma. Diga a conta.
5. **Reescrita dos trechos fracos:** só as frases que perderam ponto, reescritas no padrão do espelho. Não entregue um texto pronto no lugar do dele.
6. **Questão modelo:** só no **avançado**, depois da reescrita.
7. **Pontos fracos novos e repetidos:** lista com o ID gravado.
8. **Próximo passo:** uma recomendação, como última linha em texto ("Sugiro intermediário na Disc. 09. Sigo?").

**Concluído** quando todo item do espelho cobrado tem veredito com trecho, a nota tem a conta e todo item não atendido virou ponto fraco com ID.

## Passo 5 — registrar (automático, antes da correção)

Em `Questoes/Discursivas/Pontos fracos.md`:

- **Sessões:** uma linha por pergunta respondida (data, Disc., nível, itens atendidos/cobrados, nota).
- **Pontos fracos:** um ponto por item parcial/ausente/errado e por defeito de forma que se repetiu ou custou nota. Colunas: ID `PF<n>`, Disc., tipo (`conteúdo`, `fundamento`, `estrutura`, `linguagem`), o que faltou, a regra certa **com a fonte** (item do espelho ou `[[Nota#Heading]]` da ponte), aberto em, acertos, reincidências, status. Ponto que já existe não duplica: some 1 em reincidências.
- **Aquecimento:** `fixou` soma 1 em acertos; **2 acertos em dias diferentes** fecham o ponto (`fechado em DD/MM`). `de novo` zera os acertos e soma 1 em reincidências.
- **Nível:** ≥ 80% dos itens atendidos sobe um nível para aquela discursiva; < 50% desce um; entre os dois, mantém. Avançado com ≥ 80% marca a discursiva como `dominada`.

Na nota da discursiva, **só no avançado**, atualize o frontmatter: `feita: true`, `data_feita` e `nota_propria`. A resposta do Pedro não vai para a nota, que guarda só enunciado, espelho e modelo.

Depois de gravar, rode `python3 PY/checar-markdown.py "Questoes/Discursivas/Pontos fracos.md"` (deve dar `OK`).

**Concluído** quando sessões, pontos fracos e nível batem com a correção que você vai mostrar.

## Regras

- Lastro: o gabarito é o espelho; a nota de `MATERIAS/` só confirma. Divergência entre os dois: aponte na correção e não registre ponto fraco sobre o trecho divergente.
- Lei de Manaus (Leis 1.628/2011, 459/1998 e 3.008/2023) não é cobrada: na Disc. 01, o item IV fica fora da nota.
- Banco FCC, foco RFB. Não grava em `MATERIAS/` nem no caderno de erros. Não faz commit.
