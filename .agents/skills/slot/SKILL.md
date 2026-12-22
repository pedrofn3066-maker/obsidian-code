---
name: slot
description: 'Cumpre um slot do Plano do dia no chat em baterias de 15 a 25 questões misturando as matérias do slot, completadas com os cadernos absorvidos; o que travar vai para a /aula. Digite /slot.'
disable-model-invocation: true
---

# Slot (o Plano do dia em baterias)

Paths relativos à raiz do cofre (`nexus/`). O `PY/plano-dia.py` já escolheu, para cada slot, o que **fazer em questões**, **revisar**, **corrigir** e **completar**. A `/slot` cumpre essa lista em **baterias**: não escolhe tópico, não ensina ponto novo e só dá o item por feito quando ele ganha o ✓ do plano.

**Palavra-guia: bateria.** 15 a 25 questões de uma vez, matérias **intercaladas**, respondidas em bloco e corrigidas em bloco, como num pedaço de prova. Maior que um lote da `/aula`, menor que o simulado. Uma questão por conceito; volume aqui, profundidade na `/aula`.

Vizinhos: a `/aula` ensina e aprofunda o ponto fraco (é para lá que vai o que a bateria mostrar que ele não entende); a `/revisao` puxa das filas o que ficou devendo, com recuperação ativa; a `/caderno` faz um caderno do TEC até a cobertura. A `/slot` segue o roteiro do slot.

Reaproveita em vez de repetir. Antes da primeira bateria, e só uma vez na sessão: leia `.agents/skills/_shared/questao-nucleo.md` (vale pelos Passos 4 e 5 da `/aula`) e, com `grep -n '^## Passo' .agents/skills/aula/SKILL.md .agents/skills/caderno/SKILL.md` e `offset`/`limit`, só o Passo 0 da `/aula` (território) e o Passo 2 da `/caderno` (layout da questão leve e gabarito). **Registro** é o `.agents/skills/aula/registro.md`: **um comando por bateria**, `PY/aula-registrar.py`, com `Lote` = `P1`, `P2`… numerados pelo dia todo (o `S` já é nome de slot) e `origem` = `/slot <slot>`.

**Economia de leitura.** A saída do `plano-dia.py --texto` do Passo 0 vale para a sessão inteira: só rode de novo para conferir o ✓ ao fechar a bateria. `aula-fila.py` e `pontos-heading.py`: uma vez por heading, na montagem.

## Passo 0 — escolher o slot e o tamanho

1. Rode `python3 PY/plano-dia.py --texto`. Ele lê a foto do dia (`.vault-meta/plano/AAAA-MM-DD.json`), então mostra os mesmos tópicos que o Pedro viu de manhã. Nunca use `--refazer`.
2. Pergunte numa linha, com opção clicável, **qual slot** e o **tamanho da bateria**. Recomendação: o primeiro slot com item sem ✓ em *Fazer questões*, *Revisar*, *Corrigir* ou *Completar o slot*, e o tamanho pela soma das faixas `⏱` pendentes, a ~3 min por questão (respondendo e lendo a correção), entre 15 e 25. Slot com mais tempo que isso: várias baterias seguidas.

**Concluído** quando o slot e o tamanho estão escolhidos.

## Passo 1 — a lista do slot

Tabela curta: ação, tópico `→` heading, faixa `⏱`, quantas questões da bateria ele recebe e ✓. Regras:
- Item já ✓ sai da lista.
- **Ler** (heading sem texto) fica fora: diga em uma linha que é leitura de material (`/absorver-pdf`), não questão.
- *Simulado* e *Fechar o ciclo* não são da `/slot`: diga e ofereça outro slot.
- **Caderno do slot** (bloco do QuestFlow, desde 01/12/2026) se resolve no **TEC**, não na bateria: fica fora das cotas. Diga em uma linha o bloco, o link e o fecho: baixar com o 📚 e mandar no chat o JSON e só as exceções (`Q3 ?, Q7 d, Q12 !`), que vão para `python3 PY/qf-diario.py <json> "<exceções>" --slot <slot>` (prévia; `--gravar` depois do "sim"; regras em `Questoes/LEIA-ME.md`). Os itens de *Fazer questões* que o caderno substituiu não aparecem e não entram na bateria.
- **Cotas:** as questões da bateria se dividem pelos itens na proporção da faixa `⏱`, no mínimo 2 por item. Não cabe tudo numa bateria: o que sobra vai para a próxima, na ordem do plano.

- **Travas:** `python3 PY/destravar.py --notas "<matérias do slot>"`. Item da lista com trava aberta: ofereça destravar **antes** da bateria (`_shared/destravar.md`), numa linha junto da tabela.

**Concluído** quando todo item pendente do slot tem heading e cota (ou ficou para a bateria seguinte, dito na tabela).

## Passo 2 — montar a bateria

Para cada item, monte o **território** (Passo 0 da `/aula`) a partir do heading do item e preencha a cota nesta ordem de fontes. Siga `_shared/busca-questoes.md` (ordem de fontes, filtros, cotas, diversificação, anti-repetição, dificuldade, checklists); índice: `python3 PY/banco-questoes.py --bateria <N> --headings "<Nota#H1>; <Nota#H2>"` com os headings dos itens do slot, e `--materias "<matérias do slot>"` só para completar (o índice, o sorteio e o `bloco-banco.py` só trazem questão com lastro: citada na nota, ligada ao heading por `Questoes/Pontos/` ou pela tabela do caderno do Estratégia (curadoria, ID, página, órgão+ano+p.), ou de prova resolvida; o `pontos-heading.py` marca ⚠ as outras; `--incluir-sem-lastro` traz de volta). Item gerado: rode antes `python3 PY/insumos-questao.py --heading "<Nota#Heading>" --n <N>` (seção 10 de `_shared/busca-questoes.md`) e cite na ficha o que veio de caderno, prova, nota e externa. **Bancos reais entram sempre, em pelo menos 1 de cada 3 questões**, na ordem prova fiscal (FGV, depois FCC reescrita) → TEC fiscal (FGV, depois FCC) → outros:

1. **O que o plano manda**, pelo tipo do item:
   - **Fazer questões** (lido e nunca testado, ou reescrito depois): uma questão por sub-heading do território, de `dom` mais baixo e sem item no log primeiro, lida da nota. Heading nunca treinado começa no iniciante.
   - **Revisar** e **Completar o slot** ("conceitos vencidos"): `python3 PY/aula-fila.py "<nota>" "<heading>"`; os conceitos que voltam hoje, ilusões de saber primeiro, com ângulo novo e a redação exata do conceito.
   - **Corrigir** (erros dos cadernos dos últimos dias): cada erro do `Erradas/ERRO <MATÉRIA>.md` vira uma questão no **mesmo ponto com outro ângulo**, sem repetir o enunciado.
   - **Completar o slot** ("tem texto e nunca foi treinado"): uma questão iniciante lida da nota; conta para os headings novos da meta da semana.
   - **Onde parou:** o "Próxima sessão" da `Agenda.md` que o plano copia no item entra primeiro.
2. **Bancos de questões reais** (provas FGV e FCC de `Questoes/Provas/` e cadernos de `Questoes/Cadernos/`). Entram **sempre**, não só para completar: pelo menos 1 em cada 3 questões da bateria vem daqui, e eles dão o intermediário e o avançado. Busque com `python3 PY/banco-questoes.py --buscar --heading "<heading do item>" --fiscal` (com `--banca FGV` primeiro, depois `--banca FCC`) e, para os pontos cobrados do território, `python3 PY/pontos-heading.py "<nota>" "<heading do item>"` (`… .md:<linha> Q<n> (gab: …)`). Leia a questão nessa linha e faça uma **questão leve** (Passo 2 da `/caderno`). Ordem: prova fiscal FGV → prova fiscal FCC → TEC fiscal → outros TEC (seção 1 de `_shared/busca-questoes.md`); dentro de cada uma, pela prioridade da seção 4 de `_shared/busca-questoes.md` (ano, incidência FCC, ponto que ele **errou**), depois mais `vezes`, sem resposta, acertou. Questão ainda não coberta antes da já coberta; a mesma questão vista há menos de 30 dias não volta (seção 6). Gabarito `sem gabarito confiável`: sai da nota e da lei, lidas agora, ou a questão não entra.
Para ler cada questão de banco, use `python3 PY/questao-compacta.py "<arquivo>:<linha>" --nota "<Nota#Heading>"` (enxuta, com gabarito e lastro) em vez de abrir o bloco `### Q<n>` na mão.

Questão do caderno VINTEUM que é o *Caderno do slot* de hoje (sem ✓) não entra na bateria como questão leve: ele vai encontrá-la no TEC.
3. **Ainda falta** para chegar a 15: pegue itens pendentes de **outro slot do dia** (diga quais) e, por último, pontos dos cadernos da mesma matéria fora do território. Nunca invente questão sem linha lida para fechar número.

**Mistura e nível:**
- Intercale as matérias: duas seguidas da mesma matéria só quando não há outra. Erros e ilusões de saber espalhados, não todos no começo.
- Nível por conceito, pela tabela do Passo 4 da `/aula`: sem histórico, iniciante; certo da última vez, um acima; errado, um abaixo. Questão leve de caderno entra no nível dela. Até 1 em cada 5 pode ser **avançada combinada** (dois pontos de matérias ou headings diferentes do slot).
- **Contrapeso** (pedido de 19/12/2026): quando a bateria é de uma matéria só, ou quase só, e pesada para ele (acerto de 30 dias abaixo do das outras matérias do dia, ou o Pedro dizer que cansa), cerca de **1 em cada 4 ou 5 questões** (no máximo 20% da bateria) vem de uma matéria que ele domina mais. A fonte, nesta ordem: itens pendentes de **outro slot do dia**, depois conceitos vencidos da `aula-fila.py` nessa matéria. Vai **espalhado**, como respiro entre as difíceis, nunca em bloco nem no começo. Nunca tira a vaga de um item do próprio slot, que continua sendo a maior parte da bateria; com slot cheio, o contrapeso entra a mais, dentro do teto de 25. Diga na tabela do Passo 1 quantas questões são de contrapeso e de onde vêm. Elas registram normalmente (dão ✓ no item do outro slot) e entram no placar por matéria. Pedro pediu bateria só do slot: sem contrapeso.

**Layout:** estilo da banca-alvo (FGV), A–E, regra do endereço e confiança do Passo 4 da `/aula`; cabeçalho numa linha `**7** · <matéria abreviada> · <tema>` e, na leve de caderno, `*(<banca> · <prova>)*`. Em bateria acima de 15, mande em duas mensagens seguidas, sem esperar resposta entre elas. A última linha é o molde, só os números, um por linha (o `Tab` do chat preenche):

```text
Responda um por linha (! certeza, ? chute):
1
2
3
```

Aceite também tudo numa linha (`1 A! 2 D 3 B?`). Nunca mostre gabarito no molde.

**Concluído** quando a bateria tem entre 15 e 25 questões, cada uma com heading, nível, fonte (linha da nota ou `<idCaderno>:Q<n>`) e linha lida; as cotas do Passo 1 estão cumpridas ou a falta foi dita; e passa no teste do endereço.

## Passo 3 — corrigir, registrar, triar

- **Ordem fixa** do Passo 5 da `/aula`: primeiro o registro (sem texto); depois uma mensagem só de texto com a correção, a tabela, o placar e o próximo passo. Nunca `AskUserQuestion` na vez da correção.
- **Correção enxuta:** certa sem chute, 1 linha; certa com `?`, errada ou `certa-motivo-errado`, 2 a 4 linhas com o conceito, por que a marcada erra e a fonte. Questão de caderno combinada: `A ← Q3, C ← Q7`.
- **Registro:** `registro.md`, um comando para a bateria inteira, cada linha no heading mais específico do território. Questão leve de caderno leva o campo `questao` (`<idCaderno>:Q<n>`), que conta para a cobertura da `/caderno`.
- **Placar por matéria** na tabela, mais ilusões de saber (`!` errado) e chutes certos (`?` certo).
- **Triagem para a `/aula`:** vai para a lista *→ /aula* o heading com erro por **desconhecimento**, ilusão de saber, 2 erros ou mais na bateria, ou matéria abaixo de 60%. Não há aula longa aqui: o ponto ganha 3 linhas na correção e o heading anotado.
- **Travou (`🧱 DESTRAVAR` no relato):** é o erro que as 3 linhas não resolveram. Siga `_shared/destravar.md`: ofereça a nota com lógica, bizu, confronto e trecho, e continue a bateria seguinte pelos outros itens. O tópico volta com 2 questões depois da explicação.
- **✓:** rode de novo `python3 PY/plano-dia.py --texto` e confira o ✓ de cada item. Se não veio (conceito gravado num vizinho fora do heading do item), diga e lembre que a caixinha manual do HTML resolve.
- **Próximo passo** em texto, recomendação primeiro: outra bateria (os itens que sobraram e os erros desta voltam com ângulo novo, no máximo 1 em cada 4 questões), `/aula` no primeiro heading da lista, ou fechar o slot.

**Concluído** quando o script de registro rodou sem `ERRO`, cada `ATENÇÃO` foi conferida, o ✓ de cada item foi conferido e a lista *→ /aula* saiu (mesmo vazia).

## Passo 4 — fechar o slot

Ficha curta com a linha **Ficha da bateria** (seção 9 do protocolo): tabela por item (tópico, questões, placar, ✓), placar por matéria, questões de cadernos usadas (quantas e de quais), sub-headings do território que ficaram sem questão, ilusões de saber, o que foi adiado com o motivo, os tópicos destravados, em teste e adiados, a lista *→ /aula* e **uma ação**: o próximo slot ou a `/aula` no ponto mais fraco. Os 5 min de registro do plano (classificar o erro e mandar o resto pelo `/triar-inbox`) ficam com o Pedro.

## Regras

- Só registra, como a `/aula`: nunca edita `MATERIAS/` além do grifo vermelho de erro, nem `Agenda.md`, nem a foto do plano, nem as notas de `Questoes/Cadernos/`.
- Texto do TEC não sai da nota do caderno: a questão leve é reescrita, e o lastro é a nota da matéria e a lei, nunca o comentário do TEC. Gabarito do TEC que contradiz o cofre: diga e tire a questão; a lei oficial manda.
- Sem conteúdo novo e sem questão sem lastro (linha lida da nota e do dispositivo). Nunca invente artigo, número, prazo ou exceção.
- Estilo FGV, foco RFB. Português do Brasil, direto. Nunca commita nem apaga arquivo.
