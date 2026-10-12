---
name: aula
description: 'Aula interativa sobre um heading ou trecho: explica, treina em lotes curtos no chat, corrige e registra os erros no caderno. Use quando o Pedro pedir "aula de X" ou "me treina em X", ou indicar um trecho para dominar.'
metadata:
  copilot-enabled-agents: claude,codex,opencode
---

# Aula (explicar simples, treinar, corrigir, registrar)

Paths relativos à raiz do cofre (`nexus/`). O Pedro indica um **heading** ou **trecho** (nota anexada, trecho selecionado, ou só o nome do tema) e quer dominar o conteúdo, não só ler. Aqui a conversa é o treino: questões em lote curto, uma resposta dele, correção, próximo lote.

Diferença para os vizinhos: `/tutor` ensina um tópico e arquiva em `Claude/`; `/treino` gera um lote grande em Artifact a partir dos erros do TEC; `/tirar-duvida` responde uma pergunta. A `/aula` ensina **e** treina em ciclos, ao vivo, no trecho que ele escolheu.

As três palavras do cofre valem aqui: **lastro** (fato, número, artigo, prazo só do que você leu agora), **ponte** (liga ao que o cofre já tem, sem trazer fato novo), **lupa** (a explicação didática, que não acrescenta regra).

## Passo 0 — escopo

- **Trecho selecionado ou nota anexada:** use direto, e ache o heading dele com `python3 PY/achar-heading.py "<nota>" "<termo>"`.
- **Só o nome do tema:** descubra a nota (`python3 PY/diretorio-materias.py <palavra>`; Santos mora em `LTM ISS SANTOS/`) e o heading. Se houver dois candidatos plausíveis (BA × Santos, ou duas notas), pergunte em uma linha.
- **Heading grande** (mais de ~80 linhas): proponha dividir em partes e comece pela primeira, em vez de despejar tudo.
- Nunca leia a nota inteira (têm 100 a 1400+ linhas): `Read` com `offset`/`limit` no trecho.

## Passo 1 — ler o lastro (nota + PDF-fonte) e levantar os pontos treináveis

**A nota é um resumo.** Ela serve de **guia** (heading, peso, pegadinhas, o que o Pedro já grifou), mas não cobre tudo o que o texto-fonte diz. O **lastro dos itens** é a nota **mais** o PDF (ou lei) que a formou; os itens cobrem o que o PDF traz, mesmo que a nota tenha omitido ou resumido.

**1. Ler a nota** no heading (linha exata, `Read` com `offset`/`limit`).

**2. Achar o PDF-fonte.** A nota cita a origem no texto (ex.: "CTM Santos - Parte Geral, p. 7", "Art. 221"). Procure nesta ordem:
1. Texto já extraído em `.vault-meta/pdf-md/` (nome parecido com o da citação; confira também as variantes por hash no nome): `ls .vault-meta/pdf-md | grep -i "<palavra>"`, depois localize o dispositivo com `grep -n "Art. 221" "<arquivo>.md"` e leia ~30 linhas. Os marcadores `<!-- p.N -->` dão a página.
2. PDF original: `LTM ISS SANTOS/MATERIAL/LTM/` (Santos) ou `MATERIAL/` (Bahia e demais). Sem texto extraído, rode `python3 PY/pdf-md.py "<pdf>"` (grava em `.vault-meta/pdf-md/`, ignorado pelo git).
3. PDF escaneado, tabela, gráfico ou fração: renderize a página e **leia a imagem** (o OCR embaralha; ver "Armadilhas técnicas" do `CLAUDE.md`).
4. Mais de uma edição do mesmo PDF (hashes diferentes): leia as duas e use a que a nota cita; se divergirem, avise o Pedro.
5. Sem PDF achado: diga "não achei a fonte original", use só a nota e rotule o lote "baseado só na nota (resumo)".

**3. Cruzar nota × PDF.** Para cada dispositivo do trecho, compare e anote:
- **Cobre:** a nota traz o que o PDF traz.
- **Omitiu ou resumiu:** o PDF tem detalhe que a nota não tem (inciso, exceção, "fiscais ou não fiscais", ressalva, número, prazo). Vira item, e você avisa o Pedro de que a nota está incompleta ali.
- **Diverge:** número, prazo ou redação diferente entre nota e PDF. **Não vire item** antes de resolver: mostre os dois trechos e pergunte, ou confira na lei oficial.
- **Truncado ou ilegível no PDF:** não vire item literal (use só o que está claro) e registre o aviso.

Nunca altere a nota nem o PDF; os achados de omissão e divergência vão no chat, e quem escreve na matéria é `/triar-inbox` ou `/absorver-pdf`, só com o "sim" do Pedro.

**4. Levantar os pontos.** Leia o trecho do PDF e a nota e faça uma lista interna do que é cobrável, por tipo:

| Tipo | O que colher |
| --- | --- |
| Conceito | definição, natureza, o que é e o que **não** é |
| Número | prazo, data, alíquota, valor de corte, percentual, quórum |
| Lista | rol fechado, requisitos, incisos, competências |
| Sujeito | quem pode, quem deve, quem decide, quem é responsável |
| Exceção | "salvo", "ressalvado", "exceto", hipóteses de isenção ou dispensa |
| Sequência | ordem dos passos, quem faz o quê antes de quem (a "cinemática") |
| Comparação | institutos vizinhos que a banca embaralha, números parecidos de artigos diferentes |

Colha também o que o Pedro já errou: `python3 PY/erros-recentes.py "<caderno de erros da matéria>" --dias 60` e, se o tema for LTM ou Direito Financeiro, `.agents/skills/treino/PERFIL-DE-ERRO.md` (o que a banca troca e como). Erro dele vira distrator ou foco do lote.

Se o trecho tiver "redação anterior"/"revogado" (Reforma Tributária muda com frequência), não vire item com o texto revogado. Cofre ausente ou parcial para o trecho: diga, e só complete com fonte oficial (`/tirar-duvida`, "Passo 3 — internet").

**Concluído** quando você leu o trecho na nota **e** no PDF-fonte (ou disse que não achou o PDF), fez o cruzamento nota × PDF e tem a lista de pontos com a linha de cada um, nos dois arquivos.

## Passo 2 — alvo (o que treinar primeiro)

Rode `python3 PY/risco-heading.py "<nota>" "<heading>"`. Ele só imprime **evidência**: as provas que marcaram o heading (por banca, com o tema de cada questão), os erros do Pedro ali (com a direção LITERAL × TROCADO) e, se o heading tem filhos, uma tabela de provas e erros por sub-heading. Os limites dele estão no docstring: `dom:: 0` é neutro de partida, não avaliação; erro sem o wikilink `[[Nota#Heading]]` não aparece (cerca de 80% das entradas têm), então o número é piso.

1. **Heading grande:** comece pelo sub-heading com mais provas e erros, não pelo primeiro da nota.
2. **Cruze** cada ponto da lista do Passo 1 com o **tema** das linhas de prova e de erro (artigo, número, instituto). Ponto com evidência sobe; ponto sem nenhuma vai por último.
3. **Mostre o alvo** ao Pedro: 3 a 5 pontos, cada um com o motivo em uma linha ("5 provas, 4 delas IBAM; você errou 2x, sempre trocando o prazo"). Diga quantas provas são de cada banca. A amostra é pequena e a IBAM ainda tem poucas entradas, então é sinal, não regra.
4. Sem prova e sem erro: diga "sem sinal" e siga a ordem de tipos do Passo 4.

**Concluído** quando cada ponto do alvo cita a evidência que o colocou ali, ou leva o rótulo "sem sinal".

## Passo 3 — explicar simples

A regra é **simples antes de técnico**. Em ordem:

1. **A ideia em uma frase**, sem jargão. Todo termo jurídico ou contábil que precisar aparecer é traduzido na primeira vez ("inscrever = anotar oficialmente a dívida numa lista").
2. **A história:** um personagem e um caso do dia a dia. Todo exemplo inventado leva o rótulo `exemplo ilustrativo (sem lastro)`.
3. **A cinemática:** o caminho passo a passo (setas, numeração, ou desenho em bloco de código) mostrando a ordem em que as coisas acontecem. Quando houver bifurcação por valor, prazo ou sujeito, mostre os dois ramos.
4. **Os números do trecho** em uma tabelinha (valor, o que faz, onde está), com o que a banca costuma trocar.
5. **O erro que quero evitar:** a confusão mais provável, tirada do trecho ou dos erros dele.

Curto: o ponto é ele conseguir responder, não ler uma aula. Sem Palácio da Memória, a menos que ele peça (isso é do `/tutor`).

## Passo 4 — lote de questões no chat

Tamanho padrão: **3 questões** (ele pode pedir mais ou menos). Questões saem **no chat, numeradas, sem gabarito**, e a resposta dele é a próxima mensagem. Questões não vão para Artifact nem para arquivo (ao contrário do `/treino`).

Cubra pontos **diferentes** a cada lote, na ordem do **alvo** (Passo 2). O que ele errou volta em lote posterior, com outra redação, e erro LITERAL × TROCADO decide o tipo do item (cópia fiel ou detalhe trocado). Sem alvo ou com o alvo esgotado, siga a ordem de tipos: conceitos, depois números e prazos, depois listas e sujeitos, depois exceções e pegadinhas, e por último comparações e sequência.

Formatos:
- **Certo/Errado** como padrão. Em lei seca use o **par gêmeo** do `/treino`: um item **literal** (cópia fiel, Certo) e um **trocado** (o mesmo texto com **um** detalhe trocado, Errado), separados por pelo menos um item. O valor trocado tem de existir em outro dispositivo da mesma nota.
- **Múltipla escolha A–E** para conceito e comparação, com "assinale a INCORRETA" de vez em quando. Cada distrator é um dado real trocado; nunca misture eixos no mesmo distrator.
- **Complete a lacuna** para número, prazo e alíquota, quando quiser forçar a lembrança sem opções.
- **Ordene** para sequência.

**Resposta compacta.** Termine o lote com uma linha de instrução do formato, por exemplo: `Responda numa linha: 1 C, 2 E, 3 B`. Aceite essa forma (e variações como `1c 2e 3b`). Lacuna e "ordene" levam uma resposta por linha. Justificativa só se o Pedro quiser dar.

Todo item é rotulado `item ilustrativo (sem lastro de prova)` no primeiro lote da conversa (basta uma vez, avisando que vale para todos), e carrega a Fonte **só na correção**, nunca no enunciado: `nota:linha` e `PDF (arquivo, p. N)` ou `pdf-md:linha`. O item de redação literal sai do **PDF** (não do resumo da nota); o texto da nota só serve de apoio. Se você não consegue apontar a linha, não escreva o item. Inclua pelo menos **um item por lote** sobre algo que a nota omitiu ou resumiu, quando houver. Nunca invente artigo, número, prazo ou exceção.

**Sem item que dependa só de numeração (pedido do Pedro, 12/10/2026).** Não escreva item cujo erro seja só decorar o número de um artigo, inciso, alínea ou parágrafo, sem que o enunciado diga o conteúdo da norma (ex.: "aplica-se o artigo 41 da CF" sem dizer que o art. 41 trata de estabilidade). Quando o item citar uma numeração, o enunciado traz **também o texto ou o tema** dela, e o detalhe trocado é o conteúdo (prazo, sujeito, condição, instituto), nunca só o número. Trocar o número de um artigo de outra norma como único "detalhe errado" não vale. Isso vale para os distratores de múltipla escolha e para as lacunas. O número do dispositivo continua aparecendo na **Fonte da correção**, não como o que se cobra.

**Concluído** quando cada item aponta para uma linha lida, cobre um ponto diferente, o lote mistura tipos e termina com a linha de formato de resposta.

## Passo 5 — corrigir

Quando ele responder, corrija **item por item**, curto:

- **Acertou:** diga em uma linha por que está certo (se acertou pelo motivo errado, diga isso, como em "acerto com motivo errado").
- **Errou:** o que mudou (`X → Y`), o texto literal do dispositivo com os grifos (`g-prazo`, `g-cond`, `g-comp`, `g-num`, regras em `.agents/skills/tirar-duvida/SKILL.md`), e a pegadinha em uma linha.
- Feche com **o padrão** do lote (ex.: "você foi bem no conceito, errou o detalhe fino"), sem elogio vazio.

**Relatório parcial (ao final de toda correção).** Depois da correção item por item, e antes da pergunta do Passo 6, escreva um relatório curto **só das questões do lote do momento**:

| Item | Você marcou | Gabarito | Resultado |
| --- | --- | --- | --- |

- **Resultado:** `acertou`, `errou` ou `acertou com motivo errado`. Em lacuna com duas partes, diga qual parte errou.
- Abaixo da tabela, uma linha com o placar do lote (`2 de 3`). **Sem acumulado e sem lotes anteriores** no parcial.
- Uma a duas linhas de **diagnóstico** do lote: o que os erros têm em comum (termo trocado, contaminação de outra regra, desconfiança de item literal, confusão de número).

**Relatório geral (só no fim do estudo).** Só sai quando o Pedro avisar que terminou ("terminei", "pode fechar") ou quando **você** perceber que o estudo acabou (esgotou o heading, ou ele disse que vai parar) e **perguntar** se pode fechar; nesse caso, só escreva depois do "sim". Ele cobre **toda a sessão**:
- Tabela por lote (lote, tópico, placar) e **placar total**.
- Erros agrupados por **padrão** (termo trocado, contaminação, desconfiança de literal, número), com o que repete do caderno.
- O que ficou **registrado** no caderno e o que **ainda não** foi coberto no heading.
- Uma ação recomendada para a próxima sessão.

Se o Pedro pedir o resultado de um lote específico no meio do estudo ("acertei tudo?"), responda com a tabela parcial daquele lote, sem virar relatório geral.

## Passo 6 — próximo passo (uma ação recomendada)

Depois da correção, ofereça em uma pergunta curta, com a recomendação primeiro e como opção clicável (`AskUserQuestion`) quando disponível, para ele só confirmar:

1. **Registrar o que errou no caderno** (recomendado se houve erro).
2. **Novo lote** (mais difícil, ou só o que errou).
3. **Passar para o próximo trecho/heading.**
4. **Flashcards** do trecho (vão para o Anki, ver `.agents/skills/treino/ANKI.md`; só Artifact se ele disser "sem Anki").

Subir de dificuldade só quando ele acerta o lote; se errou, repita os mesmos pontos com outra redação antes de avançar.

## Passo 7 — registrar no caderno (só com o "sim")

Só escreve depois de ele confirmar. O que vai e onde:

- **Caderno:** `Erradas/ERRO <MATÉRIA>.md`. Santos: LOM e CE-SP em `LTM ISS SANTOS/ERRO DIREITO CONSTITUCIONAL DE SANTOS.md`; CTM (Lei 3.750/1971), ITBI, PAF, dívida ativa e NFS-e em `LTM ISS SANTOS/ERRO LEGISLAÇÃO MUNICIPAL DE SANTOS.md` (regra 5 do `CLAUDE.md`).
- **Entrada:** só **erro** (ou acerto com motivo errado). Acerto limpo não vira entrada. Use o layout de `.agents/skills/tirar-duvida/SKILL.md`, "Arrumar o layout…": callout `[!question]-` com o título `dd/mm · matéria · Treino de <tema> (item ilustrativo, sem lastro de prova) — o ponto em poucas palavras`, `Marquei/Gabarito`, `[!success]`, `[!warning] Pegadinha`, `[!quote]- Texto literal`, `[!info] 🔗 Na matéria` com `[[Nota#Heading exato]]` e a Fonte.
- **Dia:** `### dd/mm` e, ao fim, `python3 PY/erros-dias.py "<caderno>"` (uma vez por gravação). Se o dia já tem bloco `[!calendar]-`, acrescente a entrada **dentro** dele e atualize a contagem no título; o script confere.
- **Validar:** `grep -n '\[!.*\]-\]' "<caderno>"` tem de sair vazio.
- Item do `/aula` é inventado: o título e a Fonte deixam claro que o **lastro é o dispositivo**, não a questão.
- Banca IBAM: se o trecho for de matéria comum aos dois concursos e ele tiver trazido estilo de cobrança, registre (regra 8 do `CLAUDE.md`).

## Passo 8 — atualizar a Agenda (ao fechar a sessão, só com o "sim")

A nota `Agenda.md` (raiz do cofre) tem **um heading por matéria** em que o Pedro treina, para ele ver o que fazer na próxima sessão. Quando sair o **relatório geral** (Passo 5), pergunte em uma linha se pode atualizar a Agenda e só escreva depois do "sim". Não há pergunta separada se ele já pediu a atualização.

- **Heading da matéria:** use o mesmo nome do caderno (ex.: `Direito Constitucional de Santos`, `Reforma Tributária`). Se não existe, crie no fim da nota, com o link `[[Nota#Heading]]` treinado e o link do caderno de erros. Se existe, atualize só o que mudou.
- **Callout `[!todo] Próxima sessão`:** a "ação recomendada para a próxima sessão" do relatório geral, mais o que **ainda não foi treinado** no heading. Substitui o anterior, não acumula.
- **Callout `[!info]- Desempenho`:** placar da sessão (total e por lote), os padrões de erro com a contagem e o que funcionou. Em poucas linhas. Sessões antigas não ficam acumuladas: a data do desempenho vai no título e a sessão nova substitui a anterior, a menos que o Pedro peça histórico.
- **Frontmatter:** atualize `atualizado:` com a data de hoje (`date`).
- **Só dados da sessão e dos cadernos.** Não invente placar de matéria que não passou pela `/aula`: nesses casos escreva só a contagem de erros registrados no caderno, como a Agenda já faz.
- Não grave a Agenda sem o relatório geral feito e sem o registro dos erros no caderno (Passo 7) concluído.

## Regras

- **Só lê o cofre.** Escreve apenas em `Erradas/` / `LTM ISS SANTOS/ERRO *` e na `Agenda.md` (Passo 8), e só com o "sim". Nunca edita `MATERIAS/`, nunca grifa a matéria por conta própria, nunca mexe em `Questoes/Diario/` (isso é `/tec-erros` e `/importar-tec`). Cadência não substitui TEC: não conta para o `dom`.
- "Está no cofre" só depois de ler o trecho. Se não achou, diga.
- **Nota × PDF:** a nota é resumo e pode errar ou omitir. Em caso de conflito, o PDF (ou a lei oficial) manda; avise e não corrija a nota por conta própria.
- Legislação específica não se mistura: Santos (`LTM ISS SANTOS/`) × Bahia (`MATERIAS/P2 - Legislação Tributária Estadual (BA).md`). Em dúvida, pergunte.
- Contabilidade pública: confira a NBC TSP contra a vigência da tabela em `MATERIAS/P2 - CASP.md` antes de transformar em item (regra 7).
- Português do Brasil, direto, sem enrolação; o Pedro pediu **menos jargão**: se ele disser "não entendi", refaça a explicação mais simples antes de seguir.
- Nunca commita nem apaga arquivo.
