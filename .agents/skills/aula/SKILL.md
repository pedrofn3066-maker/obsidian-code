---
name: aula
description: 'Aula interativa sobre um heading ou trecho: explica, treina em lotes curtos no chat, corrige e registra todos os itens (certos e errados) no log e no caderno de erros, cobrindo os sub-headings do trecho. Use quando o Pedro pedir "aula de X" ou "me treina em X", ou indicar um trecho para dominar.'
metadata:
  copilot-enabled-agents: claude,codex,opencode
---

# Aula (explicar simples, treinar, corrigir, registrar)

Paths relativos à raiz do cofre (`nexus/`). O Pedro indica um **heading** ou **trecho** (nota anexada, trecho selecionado, ou só o nome do tema) e quer dominar o conteúdo, não só ler. Aqui a conversa é o treino: questões em lote curto, uma resposta dele, correção, próximo lote.

Diferença para os vizinhos: `/tutor` ensina um tópico e arquiva em `Claude/`; `/treino` gera um lote grande em Artifact a partir dos erros do TEC; `/tirar-duvida` responde uma pergunta. A `/aula` ensina **e** treina em ciclos, ao vivo, no trecho que ele escolheu.

As três palavras do cofre valem aqui: **lastro** (fato, número, artigo, prazo só do que você leu agora), **ponte** (liga ao que o cofre já tem, sem trazer fato novo), **lupa** (a explicação didática, que não acrescenta regra).

Cinco ideias guiam o treino todo; cada uma tem sua regra no passo indicado:
- **Território, não heading:** o heading pedido é a porta; o treino cobre os sub-headings dele, e cada item é registrado no heading mais específico que testou (Passos 0 e 7).
- **Reincidente primeiro:** o conceito que o Pedro erra de novo vem antes de tudo (Passo 2).
- **Estilo FCC:** o item parece uma questão da FCC, copiada da forma como ela cobra (Passo 4).
- **Nível sobe com o acerto:** iniciante → intermediário → avançado, e o avançado cruza pontos e matérias com os cadernos absorvidos (Passos 1 e 4).
- **Número é endereço, o item cobra o conceito:** ninguém aqui decora artigo, inciso ou alínea sozinhos (Passo 4).

## Passo 0 — escopo e território

- **Trecho selecionado ou nota anexada:** use direto, e ache o heading dele com `python3 PY/achar-heading.py "<nota>" "<termo>"`.
- **Só o nome do tema:** descubra a nota (`python3 PY/diretorio-materias.py <palavra>`) e o heading. Se houver dois candidatos plausíveis, pergunte em uma linha.
- Nunca leia a nota inteira (têm 100 a 1400+ linhas): `Read` com `offset`/`limit` no trecho.

**Território (desde 03/11/2026).** Em 03/11, 9 itens da LC 87/96 foram gravados no heading-pai, e os 22 `###` de "ICMS: institutos", onde aqueles conceitos moram, seguiram como nunca treinados na fila. Por isso, antes de ler, monte o território com `python3 PY/indice-materia.py "<nota>"`:
1. **Filhos:** todo `###`/`####` dentro do heading pedido, com linha e `dom`.
2. **Vizinhos:** headings de outro ponto da nota que tratam dos mesmos institutos (ex.: `## - Lei Complementar nº 87/96` × `## ICMS: institutos (lupas e jurisprudência da LC 87)`). Achou pelo nome dos institutos; na dúvida, não inclua.
3. Mostre o território numa tabela curta (sub-heading, `dom`, já tem item no log?) e proponha a ordem (Passo 2). Território grande (mais de ~80 linhas ou de ~5 sub-headings): a sessão cobre uma parte, dita em uma linha, e o resto fica no relatório geral como "ainda não coberto".

**Concluído** quando a nota e o heading estão definidos e o território (filhos e vizinhos, com `dom` e histórico) foi mostrado.

## Passo 0b — aquecimento: revisitar antes de abrir assunto novo (desde 27/10/2026)

Pedido do Pedro, a partir do cruzamento com *Make It Stick* (Brown, Roediger, McDaniel): em 27/10 só 25 de 484 conceitos do log tinham voltado em mais de um dia, e o espaçamento é o que mais fixa. Por isso a **primeira coisa da sessão** é revisitar, não ler:

1. Rode `python3 PY/aula-fila.py` **sem filtro** (todas as matérias do RS).
2. Pegue até **3 conceitos**, de **headings diferentes** (intercalação), nesta ordem: histórico com 🎯certeza (ilusão de saber) → "Voltam hoje" → "Dominados que vencem hoje". Cada um volta em **ângulo novo** (o sugerido pela fila) e redação nova.
3. Faça deles o **lote 1 da sessão**, no padrão do Passo 4 (5 alternativas A–E, enunciado curto, regra do endereço, lastro enxuto: só a linha da nota e o dispositivo no PDF). Sem aula antes. Corrige e registra como qualquer lote (Passos 5 e 7).
4. Só depois vá para o trecho que o Pedro pediu. Se a fila não trouxe nada vencido, diga em uma linha e siga. Se ele disser "direto no trecho", respeite e pule.

Exceção: se o Pedro já fez este aquecimento hoje (o log do dia tem lote de outro heading no começo), não repita.

## Passo 1 — ler o lastro (nota + PDF-fonte) e levantar os pontos treináveis

**A nota é um resumo.** Ela serve de **guia** (heading, peso, pegadinhas, o que o Pedro já grifou), mas não cobre tudo o que o texto-fonte diz. O **lastro dos itens** é a nota **mais** o PDF (ou lei) que a formou; os itens cobrem o que o PDF traz, mesmo que a nota tenha omitido ou resumido.

**1. Ler a nota** no heading (linha exata, `Read` com `offset`/`limit`).

**2. Achar o PDF-fonte.** A nota cita a origem no texto (ex.: "LC 87/96, art. 12", "Art. 221"). Procure nesta ordem:
1. Texto já extraído em `.vault-meta/pdf-md/` (nome parecido com o da citação; confira também as variantes por hash no nome): `ls .vault-meta/pdf-md | grep -i "<palavra>"`, depois localize o dispositivo com `grep -n "Art. 221" "<arquivo>.md"` e leia ~30 linhas. Os marcadores `<!-- p.N -->` dão a página.
2. PDF original em `MATERIAL/`. Sem texto extraído, rode `python3 PY/pdf-md.py "<pdf>"` (grava em `.vault-meta/pdf-md/`, ignorado pelo git).
3. **Nota sem citação de fonte:** procure por uma frase característica do trecho em todo o texto interno: `grep -rl "<frase>" .vault-meta/pdf-md MATERIAL`.
4. PDF escaneado, tabela, gráfico ou fração: renderize a página e **leia a imagem** (o OCR embaralha; ver "Armadilhas técnicas" do `CLAUDE.md`).
5. Mais de uma edição do mesmo PDF (hashes diferentes): leia as duas e use a que a nota cita; se divergirem, avise o Pedro.
6. Sem PDF achado em nenhum desses lugares: diga "não achei a fonte original", use só a nota e rotule o lote "baseado só na nota (resumo)".

**3. Cobertura de dispositivos.** Liste os dispositivos que o heading cita ou cobre (ex.: `arts. 194 a 200`, os incisos de um artigo) e o intervalo correspondente no PDF/lei interna (`grep -n "Art\." "<arquivo>.md"` dentro das páginas do trecho). Dispositivo que existe no PDF e **a nota não traz**: leia no PDF e trate como "omitiu" (abaixo); não pule por não estar na nota. Heading sem artigo citado: compare pelo conteúdo (títulos e palavras-chave) com as páginas do PDF.

**4. Cruzar nota × PDF.** Para cada dispositivo do trecho, compare e anote:
- **Cobre:** a nota traz o que o PDF traz.
- **Omitiu ou resumiu:** o PDF tem detalhe que a nota não tem (artigo inteiro, inciso, exceção, "fiscais ou não fiscais", ressalva, número, prazo). Vira ponto, e você avisa o Pedro de que a nota está incompleta ali.
- **Diverge:** número, prazo ou redação diferente entre nota e PDF. **Não vire ponto** antes de resolver: mostre os dois trechos e pergunte, ou confira na lei oficial.
- **Truncado ou ilegível no PDF:** não vire item literal (use só o que está claro) e registre o aviso.

Nunca altere a nota nem o PDF; os achados de omissão e divergência vão no chat, e quem escreve na matéria é `/triar-inbox` ou `/absorver-pdf`, só com o "sim" do Pedro.

**5. Levantar os pontos.** Cada ponto cobrável carrega **o conceito em uma frase** (a ideia, em linguagem simples) e o endereço (dispositivo, linha na nota, página no PDF). Sem a frase do conceito, não é ponto, é número solto. Tipos:

| Tipo | O que colher |
| --- | --- |
| Conceito | definição, natureza, o que é e o que **não** é |
| Número | prazo, data, alíquota, valor de corte, percentual, quórum (sempre ligado ao que ele regula) |
| Lista | rol fechado, requisitos, incisos, competências |
| Sujeito | quem pode, quem deve, quem decide, quem é responsável |
| Exceção | "salvo", "ressalvado", "exceto", hipóteses de isenção ou dispensa |
| Sequência | ordem dos passos, quem faz o quê antes de quem (a "cinemática") |
| Comparação | institutos vizinhos que a banca embaralha |

Se o trecho tiver "redação anterior"/"revogado" (Reforma Tributária muda com frequência), não vire ponto com o texto revogado. Cofre ausente ou parcial para o trecho: diga, e só complete com fonte oficial (`/tirar-duvida`, "Passo 3 — internet").

**6. Cadernos absorvidos (desde 06/11/2026).** Rode `python3 PY/pontos-heading.py "<nota>" "<heading>"`. Ele lista os pontos que a `/absorver-caderno` tirou dos cadernos do TEC para o território, com o detalhe que a banca troca, o resultado do Pedro e o endereço de cada questão inteira (`Questoes/Cadernos/<nota>.md:<linha> Q<n>`). Esses pontos entram na lista acima com o rótulo `caderno` e são a matéria-prima dos níveis **intermediário** e **avançado** (Passo 4): leia só as `### Q<n>` que for usar. O fato do item continua vindo da nota e da lei lidas agora; o caderno dá o formato, o caso e os distratores reais. Gabarito `sem gabarito confiável` (resolução da `/absorver-caderno`, não do TEC) não decide item sozinho: confirme na nota ou na lei. Território sem ponto de caderno: diga em uma linha.

**Concluído** quando você leu o trecho na nota **e** no PDF-fonte (ou disse que não achou o PDF), cada dispositivo do intervalo está como cobre, omitiu, diverge ou ilegível, a lista de pontos traz o conceito, a linha nos dois arquivos e o **sub-heading do território** onde o conceito está escrito, e o `pontos-heading.py` rodou.

## Passo 2 — alvo (o que treinar primeiro)

Três levantamentos, que se cruzam com a lista do Passo 1:

0. **A fila.** Rode `python3 PY/aula-fila.py "<nota>" "<heading>"`. Ela lê o log (`Questoes/Aula/`) e os cadernos e diz o que **volta hoje** (conceito errado na última vez volta 1 dia depois; 1 certa depois do erro, em 2 dias; o intervalo nunca passa de um terço dos dias que faltam para a prova), os **reincidentes do caderno sem treino** na `/aula`, o que **volta depois**, os conceitos com **só acertos** (bloco à parte, só a contagem: confirmar com outro ângulo, depois dos que você errou) e o que está **dominado**. Dominado = as 2 últimas respostas certas, em lotes diferentes e com ângulos diferentes: **sai do alvo** e só reaparece no modo véspera (`/vespera`). Conceito que volta usa a **redação exata** do log e o **ângulo sugerido** pela fila.
1. **Reincidentes.** Rode `python3 PY/erros-recentes.py "<caderno de erros da matéria>" --dias 60` e, se o tema for LTM ou Direito Financeiro, leia `.agents/skills/treino/PERFIL-DE-ERRO.md`. Ponto **reincidente** = o mesmo conceito aparece em 2 ou mais erros do Pedro (ou em 1 erro mais 1 prova que cobrou o ponto). O wikilink `[[Nota#Heading]]` acha a maioria; para o resto, procure pelo termo do conceito no caderno. Para cada reincidente, anote o que ele troca (os distratores que ele escolheu) e a direção LITERAL × TROCADO.
2. **Provas.** Rode `python3 PY/risco-heading.py "<nota>" "<heading>"`. Ele só imprime **evidência**: as provas que marcaram o heading (por banca, com o tema de cada questão), os erros do Pedro ali (com a direção LITERAL × TROCADO) e, se o heading tem filhos, uma tabela por sub-heading. Limites no docstring: `dom:: 0` é neutro de partida, não avaliação; erro sem o wikilink não aparece (~80% das entradas têm), então o número é piso.

Ordem do alvo:
0. **Voltam hoje** (da fila), com o ângulo sugerido; os marcados 🎯certeza (errou com certeza) vêm primeiro; dominados ficam de fora.
1. **Território:** rode a fila e o `risco-heading.py` também nos sub-headings e vizinhos. Comece pelo sub-heading com mais provas e erros e, entre iguais, pelo de `dom` mais baixo sem item no log; não pelo primeiro da nota. Entre lotes, avance de sub-heading em vez de esgotar um só.
2. **Reincidentes** primeiro; depois o ponto com mais provas FCC; por último o ponto sem nenhuma evidência.
3. **Mostre o alvo** ao Pedro: 3 a 5 pontos, cada um com o conceito em uma linha, o sub-heading e o motivo ("3 provas FCC; você errou 2x, sempre trocando o sujeito"). Provas de outra banca contam como sinal de conteúdo, não de estilo. A amostra é pequena: é sinal, não regra.
4. Sem prova e sem erro: diga "sem sinal" e siga a ordem de tipos do Passo 4.

**Concluído** quando você rodou a fila, cada ponto do alvo cita a evidência que o colocou ali (ou leva o rótulo "sem sinal"), e os reincidentes e o que volta hoje estão marcados.

## Passo 3 — explicar simples

A regra é **simples antes de técnico**. Em ordem:

1. **A ideia em uma frase**, sem jargão. Todo termo jurídico ou contábil que precisar aparecer é traduzido na primeira vez ("inscrever = anotar oficialmente a dívida numa lista").
2. **A história:** um personagem e um caso do dia a dia. Todo exemplo inventado leva o rótulo `exemplo ilustrativo (sem lastro)`.
3. **A cinemática:** o caminho passo a passo (setas, numeração, ou desenho em bloco de código) mostrando a ordem em que as coisas acontecem. Quando houver bifurcação por valor, prazo ou sujeito, mostre os dois ramos.
4. **Os números do trecho** em uma tabelinha (valor, o que regula, onde está), com o que a banca costuma trocar.
5. **O erro que quero evitar:** a confusão mais provável, tirada do trecho ou dos erros dele. Em reincidente, diga com todas as letras que é o que ele já errou.

Curto: o ponto é ele conseguir responder, não ler uma aula. Sem Palácio da Memória, a menos que ele peça (isso é do `/tutor`).

**Pré-teste antes da explicação (desde 27/10/2026).** Se o heading **nunca foi treinado** (nenhum conceito dele no log; a fila e o `risco-heading.py` já dizem), faça **1 pergunta básica** (definição, o que é e o que não é, A–E, enunciado curto) **antes** de explicar. Tentar e errar antes da explicação faz a explicação grudar mais, e mostra o que ele já sabe. Regras:
- Avise em uma linha: "pré-teste: errar aqui é esperado, ainda não expliquei".
- Ele responde (com `!`/`?` se quiser), você diz o gabarito **junto** com a explicação do Passo 3, sem relatório parcial.
- **Não entra no log, no caderno nem no Diario** (exceção à regra de registrar todo item, porque o conteúdo ainda não foi ensinado; o lote do Passo 4 que vem logo depois cobre o mesmo conceito e esse sim é registrado).
- Pule o pré-teste se o heading já tem histórico, se ele pediu "só me explica" ou se o aquecimento do Passo 0b já esgotou o tempo dele.

## Passo 4 — lote de questões no chat

Tamanho padrão: **3 questões** (ele pode pedir mais ou menos). Questões saem **no chat, numeradas, sem gabarito**, e a resposta dele é a próxima mensagem. Não vão para Artifact nem para arquivo (ao contrário do `/treino`).

**O que entra no lote.** Siga o **alvo** (Passo 2): pelo menos **2 dos 3 itens** são de conceito **reincidente**, quando há (senão, os pontos de maior evidência). Um reincidente que volta usa **outro ângulo** (definição, caso prático, exceção, comparação, sequência; o sugerido pela fila) e outra redação, nunca o mesmo enunciado; cada item leva o ângulo no registro; o erro dele vira o distrator mais tentador e a direção LITERAL × TROCADO decide se o item é cópia fiel ou detalhe trocado. Cada lote cobre pontos diferentes dos anteriores. Sem alvo ou com o alvo esgotado, siga a ordem de tipos: conceitos, números e prazos, listas e sujeitos, exceções, comparações e sequência. Pelo menos **1 item por lote** sobre algo que a nota omitiu ou resumiu, quando houver. O lote sai no **nível** do heading (abaixo); a partir do intermediário, pelo menos 1 item usa ponto de caderno, quando o território tem.

**Níveis (desde 06/11/2026; substituem a escada "básico ao avançado curto" de 16/10).** Todo item tem um **nível**, e é ele que diz o tamanho, a fonte e quantos pontos o item junta. Esta tabela é a fonte única dos níveis: `/revisao`, `/slot`, `/vespera` e `/absorver-caderno` apontam para cá.

| Nível | O item | Tamanho | Fonte |
| --- | --- | --- | --- |
| **iniciante** | um conceito: definição, o que é e o que não é | enunciado de 1 a 3 linhas, alternativas de uma linha | nota e lei |
| **intermediário** | um conceito com exceção, número, sujeito ou comparação; ou **combinado** de 2 pontos do mesmo heading (cada alternativa de um ponto) | enunciado de até 3 linhas, alternativas de uma linha | nota e lei; distratores = alternativas erradas reais do caderno (Passo 1, item 6), encurtadas |
| **avançado** | **combinado** de 2 ou 3 pontos de headings **ou matérias diferentes** que a prova cruza (CTN + LC 87, LIA + Lei 8.112, CPC 32 + LALUR), ou **caso** curto adaptado de uma questão do caderno, destrinchada até sobrar o que testa os pontos | enunciado de até ~6 linhas (como o simulado da `/revisao`), alternativas completas | nota e lei de cada ponto, mais a `### Q<n>` do caderno |

- **Subir e descer:** heading sem item no log começa no **iniciante**; lote todo certo sobe um nível no próximo lote daquele heading; erro desce um nível, com outra redação, no mesmo ponto. Conceito **dominado** (fila) volta direto no **avançado**. Sem ponto de caderno no território, o avançado é combinado de dois pontos de nota vizinhos.
- **Combinado:** cada alternativa vem de um ponto e cobra só ele; o enunciado diz o tema comum em uma linha ("Sobre a responsabilidade do sócio, está correto:"). Embaixo do item, na correção, diga de onde veio cada alternativa (`A ← Responsabilidade Tributária; C ← Sociedade limitada`). Caso adaptado nunca reproduz a questão do TEC: troca nomes, valores e a ordem, e corta o que não testa ponto.
- **Regra do endereço e um distrator por eixo** valem em todos os níveis. O nível vai no registro (coluna `Nível`, registro.md), não no enunciado.
- Prova inteira (texto-base longo, cálculo em cadeia, tabela grande) continua fora: é do TEC e dos simulados.

**Estilo FCC (só FCC desde 21/10/2026).** O formato vem das provas FCC do cofre, não da memória: leia 1 ou 2 questões de `Questoes/Provas/` que caíram neste heading (`grep -l "Nota#Heading" Questoes/Provas/*.md`; o `risco-heading.py` já diz quais) ou da nota do caderno, e copie **o comando**; o tamanho segue o **nível** (tabela acima), não o da prova. FCC: 5 alternativas (A–E), cada uma uma afirmação completa; a errada costuma trocar a abrangência, a exceção ou a periodicidade (ex.: "anual" onde é mensal). Rotule cada item `(estilo FCC)`; conceito e ângulo entram no registro (Passo 7), não no enunciado. Se notar um jeito novo de a FCC cobrar, registre (regra 8 do `CLAUDE.md`).

**Layout no chat (pedido do Pedro, 01/11/2026).** O Markdown junta linhas sem linha em branco entre elas, e aí o "A)" cola no fim do enunciado. Por isso: cabeçalho `**1.** *(estilo FCC)*` e enunciado; **linha em branco**; alternativas numa lista, uma por item (`- **A)** texto`); termo-chave do comando em negrito (**correta**, **incorreta**, **exceto**); `---` entre itens.

**Formatos.**
- **Múltipla escolha FCC (A–E)** é o padrão. Mistura "assinale a correta", "a incorreta" e, às vezes, "I, II, III: quais estão corretos". Cada distrator é um dado real trocado (idealmente um erro que o Pedro já cometeu); nunca misture eixos no mesmo distrator.
- **Drill** (rotule `drill`, no máximo 1 por lote): Certo/Errado em **par gêmeo** do `/treino` (um item literal, Certo, e um trocado, Errado, separados por pelo menos um item; o valor trocado existe em outro dispositivo da mesma nota), ou **complete a lacuna** para número e prazo. Serve para fixar literalidade, não é o formato da prova.
- **Ordene** para sequência.

**Resposta compacta, com confiança (desde 27/10/2026).** Termine o lote com uma linha de instrução, por exemplo: `Responda numa linha, com ! se tiver certeza e ? se for chute: 1 X!, 2 X, 3 X?`. **O exemplo nunca traz letras reais** (pedido do Pedro, 09/11/2026: ele batia o olho no fim do lote e via o gabarito): use `X`, ou só o formato, nunca as respostas do lote. Aceite essa forma e variações (`1b! 2d 3 errado?`). Sem marca = confiança média. A marca é opcional: se ele responder sem, não cobre. Drill Certo/Errado responde-se `certo`/`errado` (para não confundir com as letras C e E; a marca vai depois: `certo!`). Lacuna e "ordene" levam uma resposta por linha, com a marca no fim. Justificativa só se o Pedro quiser dar.

Por que a marca: *Make It Stick* chama de **ilusão de saber** o erro com certeza, o mais caro da prova (ele "sabe" errado e não revisa). A marca mede isso sem custo extra e vai para a coluna `Conf` do log (registro.md).

**Rótulo e fonte.** Todo item é rotulado `item ilustrativo (sem lastro de prova)` no primeiro lote da conversa (basta uma vez, avisando que vale para todos). A Fonte vem **só na correção**, nunca no enunciado: `nota:linha` e `PDF (arquivo, p. N)` ou `pdf-md:linha`. O item de redação literal sai do **PDF** (não do resumo da nota); a nota só apoia. Se você não consegue apontar a linha, não escreva o item. Nunca invente artigo, número, prazo ou exceção.

**Regra do endereço (pedido do Pedro).** O número de um dispositivo é só o endereço; o item cobra o que mora lá. Vale para enunciado, alternativas, lacunas, correção e registro no caderno:
- Nenhum item se resolve só decorando número de artigo, parágrafo, inciso ou alínea. Se o item citar a numeração, o enunciado traz **também o tema ou o texto** dela (não "aplica-se o art. 41 da CF", e sim "a estabilidade do servidor, prevista no art. 41 da CF, …"), e o detalhe trocado é o **conteúdo** (prazo, sujeito, condição, instituto).
- Trocar só o número de um artigo (inclusive de outra norma) não vale como distrator nem como lacuna. "Complete o artigo ___" não vale.
- Na correção, a resposta abre com o **conceito** em linguagem simples; o número vem depois, na Fonte.
- **Teste antes de enviar o lote:** tire mentalmente todos os números de dispositivo; o item ainda tem resposta defensável pelo conteúdo? Se não, reescreva.

**Concluído** quando cada item tem nível, cada ponto dele aponta para uma linha lida (o combinado, uma por alternativa), os reincidentes estão no lote, copia o estilo FCC, passa no teste do endereço, e o lote termina com a linha de formato de resposta.

## Passo 5 — corrigir (a primeira coisa depois da resposta)

**Correção primeiro, ferramentas depois.** Assim que o Pedro mandar a resposta, a sua **primeira saída é o texto da correção**, antes de qualquer chamada de ferramenta (Read, Bash, Edit, `AskUserQuestion`). Gabarito e Fonte de cada item já estão no lote que você escreveu (Passo 4): corrija com o que tem; se faltar um dado, diga e confira depois. Registro (Passo 7) e pergunta (Passo 6) vêm **depois** da correção e **nunca no lugar dela**; a pergunta clicável não substitui a análise.

Corrija **item por item**, curto:

- **Acertou:** diga em uma linha por que está certo (se acertou pelo motivo errado, diga isso: `acerto com motivo errado`).
- **Errou:** primeiro o **conceito** em uma frase simples; depois o que mudou (`X → Y`), o texto literal do dispositivo com os grifos (`g-prazo`, `g-cond`, `g-comp`, `g-num`, regras em `.agents/skills/tirar-duvida/SKILL.md`), e a pegadinha em uma linha. Se o erro foi o de um reincidente, diga que é reincidência.
- Feche com **o padrão** do lote (ex.: "você foi bem no conceito, errou o detalhe fino"), sem elogio vazio.

**Relatório parcial (ao final de toda correção).** Depois da correção item por item, escreva um relatório curto **só das questões do lote do momento**:

| Item | Você marcou | Confiança | Gabarito | Resultado |
| --- | --- | --- | --- | --- |

- **Resultado:** `acertou`, `errou` ou `acertou com motivo errado`. Em lacuna com duas partes, diga qual parte errou.
- **Confiança:** `certeza` (`!`), `média` (sem marca) ou `chute` (`?`). Dois casos merecem destaque no texto da correção:
  - **Certeza e errou = ilusão de saber.** Diga com todas as letras ("você tinha certeza e a regra é outra"), traga o conceito em uma frase e marque como prioridade de revisão. Esse conceito volta antes dos outros (a fila mostra 🎯certeza).
  - **Chute e acertou = acerto frágil.** Não conta como confirmado: o conceito volta em outro ângulo, mesmo que a fila já o desse como certo.
- Abaixo da tabela, o placar do lote (`2 de 3`). **Sem acumulado e sem lotes anteriores** no parcial.
- Uma a duas linhas de **diagnóstico** do lote: o que os erros têm em comum (termo trocado, contaminação de outra regra, desconfiança de item literal, confusão de número) e, se houve marcas, quantas ilusões de saber e quantos chutes certos.

**Causa e regra de 13/10 (a correção sumiu 3 vezes, mesmo escrita antes das ferramentas):** o texto escrito numa vez que tem chamada de ferramenta ou termina em `AskUserQuestion` não aparece para o Pedro. Só aparece o **texto final da vez, quando a vez termina sem ferramenta**. Por isso, **ordem fixa**: (1) rode o registro do Passo 7 primeiro, sem escrever nada; (2) termine a vez com **uma mensagem de texto puro** (sem ferramenta depois) com a correção item por item, a tabela, o placar, o diagnóstico, o relato de 3 linhas do registro e, no fim, a pergunta do Passo 6 **em texto**, com a opção recomendada primeiro. **Nunca use `AskUserQuestion` na vez da correção.** Se você já chamou uma ferramenta antes de escrever a correção, escreva-a agora, antes de seguir.

**Concluído** quando o texto da correção (item por item, tabela, placar e diagnóstico) foi escrito **antes** de qualquer ferramenta nesta vez. Sem isso, não passe ao Passo 7 nem ao Passo 6: o erro que o Pedro relatou em 13/10 foi justamente ir da resposta dele direto para o registro e para a pergunta de "próximo tópico", sem mostrar o que ele acertou e errou.

Se o Pedro disser que a correção não veio, **repita-a na hora**, completa, em texto, sem chamar ferramenta nem pergunta clicável, e só então siga.

**Relatório geral (só no fim do estudo).** Só sai quando o Pedro avisar que terminou ("terminei", "pode fechar") ou quando **você** perceber que o estudo acabou (esgotou o heading, ou ele disse que vai parar) e **perguntar** se pode fechar; nesse caso, só escreva depois do "sim". Cobre **toda a sessão**:
- Tabela por lote (lote, tópico, placar) e **placar total**.
- Erros agrupados por **padrão** (termo trocado, contaminação, desconfiança de literal, número), com o que repete do caderno, e quais **reincidentes** melhoraram, continuam ou ficaram **dominados** (rode a fila de novo para ver).
- **Calibração:** rode `python3 PY/aula-fila.py --calibracao` e mostre o acerto por nível de confiança (certeza, sem marca, chute) e as ilusões de saber da sessão. Se a certeza acerta bem menos que 90%, diga: ele está confiante demais nesses temas.
- O que ficou **registrado** (log, caderno) e o **território**: tabela dos sub-headings com itens feitos e acerto, e os que **ainda não** tiveram item.
- Uma ação recomendada para a próxima sessão.

Se o Pedro pedir o resultado de um lote específico no meio do estudo ("acertei tudo?"), responda com a tabela parcial daquele lote, sem virar relatório geral.

## Passo 6 — próximo passo (uma ação recomendada)

**Só depois** da correção escrita (Passo 5) e do registro (Passo 7), ofereça em uma pergunta curta, **em texto no fim da mensagem da correção** (não clicável: o `AskUserQuestion` faz a correção sumir), com a recomendação primeiro, para ele só responder "sim" ou o número. O campo `question` abre com o placar do lote (`Lote 3: 2 de 3.`) como lembrete; ele **não** substitui a correção:

1. **Novo lote:** só o que errou com outra redação, um nível abaixo (as ilusões de saber primeiro), se houve erro; um nível acima, se acertou tudo.
2. **Passar para o próximo trecho/heading.**
3. **Fechar a sessão** (relatório geral).

Flashcards só se ele pedir (regra 4 do `CLAUDE.md`).

## Passo 7 — registrar (automático, depois de escrever a correção)

Só depois do texto do Passo 5, sem pedir "sim": todo item feito, certo ou errado, entra no **log do dia** (`Questoes/Aula/AAAA-MM-DD.md`), no **heading mais específico do território** onde o conceito está escrito (não no heading que abriu a sessão); os errados (e os acertos com motivo errado) entram no **caderno de erros** no padrão do `/tec-erros`; e o **Diario** é atualizado (`python3 PY/aula-diario.py`), para que os itens contem como questões feitas no Plano do dia, no Ganho potencial e na Fila de reforço. Formato do log, layout da entrada, comandos e validações: [registro.md](registro.md). Relate em três linhas o que gravou.

**Concluído** quando o log tem uma linha por item do lote, cada linha aponta para o heading mais específico do conceito, cada errado tem a entrada no caderno (com o link no log) e as validações do `registro.md` passaram.

**Grifo do erro na nota (pedido do Pedro, 21/10/2026):** todo item errado (e `certa-motivo-errado`) também **grifa em vermelho, na própria nota de `MATERIAS/` (ou `SEFAZ RS/`), o trecho que o item testou**, para a revisão ver o ponto fraco no texto. Regras e validação em [registro.md](registro.md), item 2b. É a única escrita permitida na nota, e só envolve texto que já existe.

## Passo 8 — atualizar a Agenda (ao fechar a sessão, só com o "sim")

A nota `Agenda.md` (raiz do cofre) tem **um heading por matéria** em que o Pedro treina, para ele ver o que fazer na próxima sessão. Quando sair o **relatório geral** (Passo 5), pergunte em uma linha se pode atualizar a Agenda e só escreva depois do "sim". Não há pergunta separada se ele já pediu a atualização.

- **Heading da matéria:** use o mesmo nome do caderno (ex.: `Direito Constitucional`, `Reforma Tributária`). Se não existe, crie no fim da nota, com o link `[[Nota#Heading]]` treinado e o link do caderno de erros. Se existe, atualize só o que mudou.
- **Callout `[!todo] Próxima sessão`:** a "ação recomendada para a próxima sessão" do relatório geral, mais o que **ainda não foi treinado** no heading. Substitui o anterior, não acumula.
- **Callout `[!info]- Desempenho`:** placar da sessão (total e por lote), os padrões de erro com a contagem e o que funcionou. Em poucas linhas. A data do desempenho vai no título e a sessão nova substitui a anterior, a menos que o Pedro peça histórico.
- **Frontmatter:** atualize `atualizado:` com a data de hoje (`date`).
- **Só dados da sessão e dos cadernos.** Não invente placar de matéria que não passou pela `/aula`: nesses casos escreva só a contagem de erros registrados no caderno, como a Agenda já faz.
- Não grave a Agenda sem o relatório geral feito e sem o registro (Passo 7) concluído.

## Regras

- **Escreve só no registro e na Agenda.** O registro (Passo 7) vai, sem pedir "sim", para `Questoes/Aula/` e `Erradas/ERRO *`; a `Agenda.md` (Passo 8) só com o "sim". Nunca edita `MATERIAS/` além do **grifo vermelho de erro** (registro.md, item 2b: só envolve texto existente, sem pedir "sim"); não grifa o resto por conta própria. Em `Questoes/Diario/` só grava as notas `AAAA-MM-DD <Matéria> (aula).md`, e apenas pelo `PY/aula-diario.py` (nunca à mão e nunca nas notas do TEC, que são do `/tec-erros` e do `/importar-tec`). Desde 16/10/2026 os itens da `/aula` **contam como questões feitas** no Diario (pedido do Pedro); `origem: aula` distingue das notas do TEC.
- "Está no cofre" só depois de ler o trecho. Se não achou, diga.
- **Nota × PDF:** a nota é resumo e pode errar ou omitir. Em caso de conflito, o PDF (ou a lei oficial) manda; avise e não corrija a nota por conta própria.
- Legislação estadual é só a do RS (`SEFAZ RS/P2 - Legislação Tributária Estadual (RS).md`, que desde 27/10/2026 guarda também a parte nacional no `# LTE nacional`). Em dúvida, pergunte.
- Contabilidade pública: confira a NBC TSP contra a vigência da tabela em `MATERIAS/P2 - CASP.md` antes de transformar em item (regra 7).
- Português do Brasil, direto, sem enrolação; o Pedro pediu **menos jargão**: se ele disser "não entendi", refaça a explicação mais simples antes de seguir.
- Nunca commita nem apaga arquivo.
