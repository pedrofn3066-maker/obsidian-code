# Núcleo de questão (resumo dos Passos 4 e 5 da `/aula`)

Para `/simulado`, `/slot`, `/caderno`, `/revisao` e `/vespera`. Onde essas skills dizem "Passo 4" ou "Passo 5 da `/aula`", **vale este arquivo**: não abra a `/aula` inteira. A fonte continua sendo `.agents/skills/aula/SKILL.md` (Passos 4 e 5); mudou lá, mude aqui no mesmo dia. Estilo da banca: `_shared/banca-alvo.md`. Fontes e anti-repetição: `_shared/busca-questoes.md`. Registro: `.agents/skills/aula/registro.md`.

## Ler a questão (economia de tokens)

Questão de banco (sorteio do `simulado-banco.py`, `bloco-banco.py`, `pontos-heading.py`): **não leia o bloco `### Q<n>` na mão**. Rode `python3 PY/questao-compacta.py <saída do sorteio> --itens 1-10` (ou `"<arquivo>:<linha>" --nota "<Nota#Heading>"`). Ele traz enunciado, alternativas, gabarito, 3 linhas do comentário e o **LASTRO** (linha do heading e linha da nota que cita a questão). `indireto` (prova resolvida, linha de `Questoes/Pontos/` ou tabela do caderno do Estratégia) vale como lastro: confira o gabarito no heading. `⚠ sem lastro direto` = confira o heading na nota; se não dá para apontar a linha, troque a questão.

## Banco antes de questão inventada

Antes de escrever item, rode **uma vez** por lote `python3 PY/banco-questoes.py --bateria <N> --headings "<Nota#H1>; <Nota#H2>"` com os tópicos do lote: ele traz as questões reais ainda não vistas do tópico e dos sub-headings dele e diz qual tópico esgotou. Metas: 1 em 3 na `/slot` e na `/caderno`, 1 em 5 na `/revisao`, pelo menos 1 por lote na `/aula` a partir do intermediário. O registro confere pela coluna `questao`, então **mande a chave também na questão reescrita ou encurtada**. Tópico esgotado: diga numa linha e gere o item pelos insumos.

## Níveis

| Nível | Item | Tamanho |
| --- | --- | --- |
| iniciante | um conceito: o que é e o que não é | enunciado de 1–3 linhas, alternativas de uma linha |
| intermediário | conceito com exceção, número, sujeito ou comparação; ou combinado de 2 pontos do mesmo heading | até 3 linhas; distratores = alternativas erradas reais, encurtadas |
| avançado | combinado de 2–3 pontos de headings ou matérias diferentes, ou caso curto adaptado de questão de caderno | até ~6 linhas, alternativas completas |

Sem histórico: iniciante. Lote certo: sobe um. Erro: desce um, com outra redação, no mesmo ponto. Dominado volta no avançado. Combinado: cada alternativa cobra um ponto só; na correção, diga a origem (`A ← heading X`). Caso adaptado nunca reproduz o texto do TEC.

## Estilo FGV

- Caso concreto com personagem ou ente fictício nas jurídicas, comando no fim ("Diante desse cenário, assinale a afirmativa correta"), lei junto com jurisprudência, afirmativas I/II/III e sequência V/F; em Aduaneira e Comércio Internacional, enunciado curto e direto.
- 5 alternativas (A–E), cada uma uma afirmação completa; distrator = um dado real trocado (abrangência, exceção, periodicidade), **um eixo por distrator**, de preferência um erro que o Pedro já cometeu.
- Misture caso concreto, "é correto afirmar" e "Está correto apenas o que se afirma em"; "incorreta" no máximo 1 por lote. Rótulo `(estilo FGV)`.
- Questão FCC vira FGV na forma; o ponto e o gabarito ficam. IBAM nunca é molde.
- **Por matéria:** uma vez por sessão, `sed -n '/^## 7\./,$p' "Detalhes/RFB/Inteligência FGV.md"` dá o que o VINTEUM destaca em cada uma e como a FGV cobra. É opinião de curso: escolhe o ângulo e a forma, nunca é lastro nem muda o ponto pedido.
- Jeito novo de a FGV cobrar: registre em `Detalhes/RFB/Inteligência FGV.md`.

## Gabarito embaralhado

Antes de enviar, liste a letra certa de cada item e redistribua: nunca a mesma letra em 3 itens seguidos; no máximo 2 itens com a mesma letra numa rodada de até 6; não repita a sequência da rodada anterior; a certa não é sempre a mais longa nem a mais completa.

## Regra do endereço

O número do dispositivo é só endereço. Nenhum item se resolve decorando artigo, parágrafo ou inciso; ao citar a numeração, traga o tema junto. Trocar só o número não vale como distrator. **Teste:** sem os números de dispositivo, o item ainda tem resposta defensável? Se não, reescreva. Na correção, o conceito vem primeiro e o número na Fonte.

## Lastro

Cada item aponta para uma linha lida da nota e do dispositivo (`nota:linha`, `PDF p. N` ou `pdf-md:linha`). Sem linha, sem item. Nunca invente artigo, número, prazo ou exceção. A Fonte aparece **só na correção**. Item gerado (inédito ou combinado): antes, `python3 PY/insumos-questao.py --heading "<Nota#Heading>"` e a seção 10 de `_shared/busca-questoes.md`.

## Layout e confiança

Cabeçalho, enunciado, linha em branco, alternativas em lista (`- **A)** texto`), termo-chave do comando em negrito, `---` entre itens. Toda resposta leva marca: `!` = certeza, `?` = dúvida ou chute; sem marca, corrija assim mesmo, com `conf` vazio, e lembre numa linha quais ficaram sem marca. O exemplo da linha de resposta nunca traz letras reais.

## Travou no tópico

O relato do registro trouxe `🧱 DESTRAVAR`? Leia `_shared/destravar.md` (uma vez na sessão) e ofereça a saída no fim da correção. Não mande mais questão do mesmo tópico antes disso.

## Correção (a vez depois da resposta)

1. **Ordem fixa:** primeiro o registro (`PY/aula-registrar.py`, um comando, sem texto antes); depois **uma mensagem de texto puro**, sem ferramenta nem `AskUserQuestion`.
2. **Item por item:** acertou = uma linha com o porquê (`certa-motivo-errado` quando for o caso). Errou = o conceito em uma frase, `X → Y`, o literal do dispositivo com grifo e a pegadinha em uma linha; reincidência, diga.
3. **Certeza e errou = ilusão de saber**, diga com todas as letras. **Chute e acertou = acerto frágil**, volta em outro ângulo.
4. **Tabela** do lote: `| Item | Você marcou | Confiança | Gabarito | Resultado |`, placar e 1–2 linhas de diagnóstico (o que os erros têm em comum, ilusões, chutes certos). Sem elogio vazio.
5. **Causa:** erro sem `!` termina com o pedido "Causa dos erros N e M: d (não sabia), a (desatenção) ou e (exceção)?". Resposta dele: grave antes de tudo com `python3 PY/aula-registrar.py --causa <AAAA-MM-DD> <lote> "d, a"` (com `!`, use `!`). Sem resposta, siga.
