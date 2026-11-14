---
name: slot
description: 'Cumpre um slot do Plano do dia no chat: as questões e as revisões que o plano indicou, item por item, até o ✓. Digite /slot.'
disable-model-invocation: true
---

# Slot (cumprir o Plano do dia no chat)

Paths relativos à raiz do cofre (`nexus/`). O `PY/plano-dia.py` já escolheu, para cada slot, o que **fazer em questões** e o que **revisar**. A `/slot` executa essa lista: não escolhe tópico, não ensina ponto novo e só termina um item quando ele ganha o ✓ do plano.

Vizinhos: a `/aula` treina o trecho que o Pedro escolhe; a `/revisao` puxa das filas o que ficou devendo, misturando matérias; a `/slot` segue o roteiro do slot, na ordem e no tempo do plano.

Reaproveita em vez de repetir. Antes do primeiro item, e só uma vez na sessão: `grep -n '^## Passo' .agents/skills/aula/SKILL.md .agents/skills/revisao/SKILL.md` e leia com `offset`/`limit` só os Passos 0 (território), 2, 4 e 5 da `/aula` e o Passo 2 da `/revisao`. **Registro** é o `.agents/skills/aula/registro.md` (um comando por lote, `PY/aula-registrar.py`), com `Lote` = `P1`, `P2`… numerados pelo dia todo (o `S` já é nome de slot) e `origem` = `/slot <slot>`.

**Economia de leitura.** A saída do `plano-dia.py --texto` do Passo 0 vale para o slot inteiro: só rode de novo para conferir o ✓ ao fechar cada item. Fila e `risco-heading.py`: uma vez por item.

## Passo 0 — escolher o slot

1. Rode `python3 PY/plano-dia.py --texto`. Ele lê a foto do dia (`.vault-meta/plano/AAAA-MM-DD.json`), então mostra os mesmos tópicos que o Pedro viu de manhã. Nunca use `--refazer`.
2. Pergunte numa linha, com opção clicável, **qual slot**. A recomendação é o primeiro slot com item sem ✓ em *Fazer questões* ou *Revisar*.

**Concluído** quando o slot está escolhido.

## Passo 1 — a lista do slot

Monte uma tabela curta: ação, tópico `→` heading, motivo, faixa `⏱` e ✓. Regras:
- Item já ✓ sai da lista.
- **Ler** (heading sem texto) fica fora: diga em uma linha que é leitura de material (`/absorver-pdf`), não item de chat.
- **Completar o slot** entra na lista, depois de *Fazer questões* e *Revisar*: são os headings da matéria com conceito vencido na fila da `/aula` e os headings com texto que nunca foram treinados, que o plano põe no tempo que sobra.
- **Meta Guruja** não existe mais no plano; os cadernos dela em `Questoes/Cadernos/` são da `/caderno`.
- Item "se sobrar tempo" vai para o fim.

**Concluído** quando a lista tem todo item pendente de *Fazer questões* e *Revisar* do slot, com o heading que o plano casou.

## Passo 2 — um item por vez

Para cada item, na ordem do plano, monte o **território** (Passo 0 da `/aula`) a partir do heading do item. É ele que evita gastar o item inteiro no primeiro sub-heading.

**Onde parou.** O plano copia, no item ou no topo do slot, o "Próxima sessão" da `Agenda.md` que cita aquele heading. Quando houver, o item **começa por ali**: os pontos que a Agenda manda abrir primeiro entram no 1º lote, e os "ainda sem treino" dela entram no alvo antes dos sem sinal. Linha marcada "confira" (mais de 14 dias): use só o que a fila ainda confirma.

**Fazer questões** (lido e nunca testado, ou reescrito depois do último teste). É o teste do que foi escrito, sem aula antes:
- Alvo pelo Passo 2 da `/aula`, espalhado pelos sub-headings do território: cada lote vai a um sub-heading diferente, de `dom` mais baixo e sem item no log primeiro.
- Lotes de 3 no padrão do Passo 4 da `/aula`, subindo os **níveis** de lá (iniciante → intermediário → avançado, um nível por lote certo). Rode `python3 PY/pontos-heading.py "<nota>" "<heading do item>"` antes do 2º lote: o intermediário e o avançado saem dos cadernos absorvidos, quando o território tem. Orçamento: a faixa `⏱` do item, uns 2 min por item; 25 min dão uns 4 lotes.
- Sem explicação longa (Passo 3 da `/aula`): só o pré-teste, se o território nunca teve item, e a correção. Ponto que ele não entende: 3 linhas na correção e o heading anotado para `/aula`.

**Completar o slot** (linhas depois de *Revisar*). Cada linha é um heading e tem a própria faixa `⏱`:
- **"N conceito(s) da /aula vencido(s)":** rode `python3 PY/aula-fila.py "<nota>" "<heading>"` e faça rodadas de 5 só com esses conceitos, no ângulo sugerido, ilusões de saber primeiro (Passo 2 da `/revisao`). Uns 2 min por conceito; o que não couber na faixa fica para o próximo slot da matéria.
- **"tem texto e nunca foi treinado":** é o primeiro treino do heading. Pré-teste de 1 pergunta (Passo 3 da `/aula`), 3 linhas do que o trecho diz e um lote iniciante de 3; acertou, mais um intermediário. É o que faz a cobertura da nota avançar e conta para os **headings novos** da meta da semana (`Painel/Fechamento da semana.md`).
- A linha ganha ✓ quando o heading tem item no log de hoje.

**Revisar** (erro recente, agenda vencida ou esquecimento). A linha **como** do plano diz o remédio:
- **Esquecimento e agenda vencida:** primeiro, **recuperação ativa**. Peça ao Pedro, em uma pergunta, que escreva em 3 a 5 linhas o que lembra do heading, sem abrir a nota. Compare com a nota e diga o que faltou. O que faltou vira a rodada.
- **Erro recente:** comece pelos conceitos errados do caderno do dia, com ângulo novo (`python3 PY/aula-fila.py "<nota>" "<heading>"`). `erro_tipo: desconhecimento` ou acerto abaixo de 60%: 3 linhas do conceito antes do item. Campo vazio: pergunte numa linha se foi leitura, lacuna ou exceção, porque o remédio muda.
- Rodada de 5 itens no padrão do Passo 2 da `/revisao` (começa no intermediário), um só heading-pai mas sub-headings diferentes; o avançado combinado cruza dois sub-headings do território. Orçamento: 12 min, uma rodada.

**Concluído** (por item) quando o orçamento do item acabou ou o território foi coberto, cada lote foi corrigido e registrado, e os sub-headings sem item foram ditos em uma linha.

## Passo 3 — corrigir, registrar, conferir o ✓

- **Correção:** Passo 5 da `/aula`, com a ordem fixa (registro primeiro, sem texto; depois uma mensagem de texto puro com a correção, a tabela, o placar e a pergunta do próximo passo em texto). Nunca `AskUserQuestion` na vez da correção.
- **Registro:** `registro.md` (um comando), cada linha no heading mais específico do território.
- **✓:** ao fechar o item, rode de novo `python3 PY/plano-dia.py --texto` e confira o ✓ dele. Se não veio (conceitos gravados num vizinho fora do heading do item), diga e lembre que a caixinha manual do HTML resolve.
- **Próximo passo** em texto, com a recomendação primeiro: outro lote neste item (se sobrou orçamento ou houve erro), o próximo item do slot, ou fechar o slot.

**Concluído** quando o script de registro rodou sem `ERRO` e o ✓ do item foi conferido.

## Passo 4 — fechar o slot

Ficha curta: tabela por item (tópico, itens, placar, ✓), os sub-headings do território que ficaram sem item, as ilusões de saber (`!` errado), o que foi adiado com o motivo e **uma ação**: o próximo slot ou `/aula` num ponto não compreendido. Os 5 min de registro do plano (classificar o erro e mandar o resto pelo `/triar-inbox`) ficam com o Pedro.

## Regras

- Só registra, como a `/aula`: nunca edita `MATERIAS/` além do grifo vermelho de erro, nem `Agenda.md`, nem a foto do plano.
- Sem conteúdo novo e sem item sem lastro (linha lida da nota e do dispositivo). Nunca invente artigo, número, prazo ou exceção.
- Só FCC, só RS. Português do Brasil, direto. Nunca commita nem apaga arquivo.
