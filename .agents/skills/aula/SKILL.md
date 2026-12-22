---
name: aula
description: 'Aula interativa sobre um heading ou trecho: explica, treina em lotes curtos no chat, corrige e registra todos os itens (certos e errados) no log e no caderno de erros, cobrindo os sub-headings do trecho. Use quando o Pedro pedir "aula de X" ou "me treina em X", ou indicar um trecho para dominar.'
metadata:
  copilot-enabled-agents: claude,codex,opencode
---

# Aula (explicar simples, treinar, corrigir, registrar)

Paths relativos à raiz do cofre (`nexus/`). O Pedro indica um **heading** ou **trecho** e quer dominar o conteúdo, não só ler. A conversa é o treino: lote curto, uma resposta dele, correção, próximo lote. Vizinhos: `/tutor` ensina e arquiva em `Claude/`; `/treino` gera lote grande em Artifact; `/tirar-duvida` responde uma pergunta.

**Lastro** (fato, número, artigo, prazo só do que você leu agora), **ponte** (liga ao que o cofre já tem, sem fato novo), **lupa** (explicação didática, sem regra nova).

Cinco ideias guiam o treino:
- **Território, não heading:** o heading pedido é a porta; o treino cobre os sub-headings, e cada item é registrado no heading mais específico que testou.
- **Reincidente primeiro:** o conceito que o Pedro erra de novo vem antes de tudo.
- **Estilo da banca-alvo:** o item copia a forma como a FGV cobra (`_shared/banca-alvo.md`).
- **Nível sobe com o acerto:** iniciante → intermediário → avançado.
- **Número é endereço, o item cobra o conceito.**

**Economia de leitura (vale para todos os passos).** Nunca leia nota inteira: `Read` com `offset`/`limit` no trecho. Rode cada script de fila uma vez por heading e reaproveite a saída no resto da sessão; só rode de novo depois de registrar um lote, se precisar da fila atualizada. Não releia este arquivo nem o `registro.md` no meio da sessão.

## Passo 0 — escopo e território

- **Trecho selecionado ou nota anexada:** use direto; ache o heading com `python3 PY/achar-heading.py "<nota>" "<termo>"`.
- **Só o nome do tema:** `python3 PY/diretorio-materias.py <palavra>` acha a nota. Dois candidatos plausíveis: pergunte em uma linha.

**Território.** Antes de ler, rode `python3 PY/indice-materia.py "<nota>"` e monte:
1. **Filhos:** todo `###`/`####` dentro do heading pedido, com linha e `dom`.
2. **Vizinhos:** headings de outro ponto da nota que tratam dos mesmos institutos (ex.: `## - Lei Complementar nº 87/96` × `## ICMS: institutos`). Na dúvida, não inclua.
3. Mostre numa tabela curta (sub-heading, `dom`, já tem item no log?) e proponha a ordem (Passo 2). Território grande (mais de ~80 linhas ou ~5 sub-headings): a sessão cobre uma parte, dita em uma linha; o resto fica como "ainda não coberto".

**Concluído** quando nota e heading estão definidos e o território (filhos e vizinhos, com `dom` e histórico) foi mostrado.

## Passo 0b — aquecimento: revisitar antes de abrir assunto novo

O espaçamento é o que mais fixa, então a sessão começa revisitando:

1. `python3 PY/aula-fila.py` **sem filtro** (as listas longas vêm com teto de 10).
2. Até **3 conceitos** de **headings diferentes**, nesta ordem: 🎯certeza (ilusão de saber) → "Voltam hoje" → "Dominados que vencem hoje". Cada um no **ângulo sugerido** pela fila, com redação nova.
3. Eles são o **lote 1**, no padrão do Passo 4, com lastro enxuto (só a linha da nota e o dispositivo). Sem aula antes. Corrige e registra como qualquer lote.
4. Depois, o trecho pedido. Fila vazia: diga em uma linha e siga.

Pule se o Pedro disser "direto no trecho" ou se o log de hoje já começa com lote de outro heading (aquecimento já feito).

## Passo 1 — ler o lastro (nota + fonte) e levantar os pontos

A nota é **resumo**: serve de guia (heading, peso, pegadinhas, grifos), mas o lastro dos itens é a nota **mais** o PDF ou lei que a formou.

1. **Nota:** leia o heading na linha exata.
2. **Fonte:** a nota cita a origem ("LC 87/96, art. 12"). Procure nesta ordem e pare no primeiro que achar:
   - texto extraído: `ls .vault-meta/pdf-md | grep -i "<palavra>"`, depois `grep -n "Art. 221" "<arquivo>.md"` e leia ~30 linhas (`<!-- p.N -->` dá a página);
   - PDF em `MATERIAL/`: `python3 PY/pdf-md.py "<pdf>"` extrai para `.vault-meta/pdf-md/`;
   - nota sem citação: `grep -rl "<frase característica>" .vault-meta/pdf-md MATERIAL`;
   - escaneado, tabela, gráfico ou fração: renderize a página e **leia a imagem** (ver "Armadilhas técnicas" do `CLAUDE.md`);
   - duas edições do mesmo PDF: use a que a nota cita; se divergirem, avise;
   - nada achado: diga "não achei a fonte original" e rotule o lote "baseado só na nota (resumo)".
3. **Cobertura e cruzamento.** Liste os dispositivos do heading e o intervalo correspondente na fonte (`grep -n "Art\." "<arquivo>.md"`). Para cada um:
   - **cobre:** a nota traz o que a fonte traz;
   - **omitiu ou resumiu:** a fonte tem detalhe que a nota não tem (inciso, exceção, ressalva, número, prazo). Vira ponto, e você avisa que a nota está incompleta ali;
   - **diverge:** número, prazo ou redação diferente. Não vira ponto antes de resolver: mostre os dois trechos e pergunte, ou confira na lei oficial;
   - **truncado ou ilegível:** não vira item literal.

   Nunca altere a nota nem o PDF: omissão e divergência vão no chat; quem escreve na matéria é `/triar-inbox` ou `/absorver-pdf`, com o "sim" do Pedro.
4. **Pontos.** Cada ponto carrega **o conceito em uma frase simples** e o endereço (dispositivo, linha na nota, página na fonte, sub-heading do território). Sem a frase, é número solto. Tipos: conceito (o que é e o que não é), número (prazo, alíquota, quórum, sempre ligado ao que regula), lista (rol, requisitos), sujeito (quem pode, deve, decide), exceção ("salvo", "exceto"), sequência (ordem dos passos), comparação (institutos que a banca embaralha). Texto "redação anterior" ou "revogado" não vira ponto. Cofre ausente ou parcial: diga, e só complete com fonte oficial (`/tirar-duvida`, Passo 3).
5. **Cadernos absorvidos.** `python3 PY/pontos-heading.py "<nota>" "<heading>"` lista os pontos que a `/absorver-caderno` tirou do TEC para o território (detalhe que a banca troca, resultado do Pedro, endereço `Questoes/Cadernos/<nota>.md:<linha> Q<n>`). Entram com o rótulo `caderno` e são a matéria-prima do **intermediário** e do **avançado**: leia só as `### Q<n>` que for usar. O fato continua vindo da nota e da lei; o caderno dá formato, caso e distratores reais. `sem gabarito confiável` não decide item sozinho. Território sem ponto de caderno: diga em uma linha.

**Concluído** quando o trecho foi lido na nota **e** na fonte (ou você disse que não achou), cada dispositivo está como cobre, omitiu, diverge ou ilegível, cada ponto tem conceito, linha nos dois arquivos e sub-heading, e o `pontos-heading.py` rodou.

## Passo 2 — alvo (o que treinar primeiro)

Três levantamentos:

- **Fila:** `python3 PY/aula-fila.py "<nota>" "<heading>"`. Diz o que **volta hoje**, os **reincidentes do caderno sem treino**, o que volta depois, os conceitos com **só acertos** (confirmar com outro ângulo, depois dos errados) e os **dominados** (2 últimas certas, em **dias** e ângulos diferentes: saem do alvo, só voltam na `/vespera`). Conceito que volta usa a **redação exata** do log e o **ângulo sugerido**.
- **Reincidentes:** `python3 PY/erros-recentes.py "<caderno de erros>" --dias 60` (lei seca: leia também `.agents/skills/treino/PERFIL-DE-ERRO.md`). Reincidente = o mesmo conceito em 2 ou mais erros (ou 1 erro mais 1 prova). Anote o que ele troca (os distratores que escolheu) e a direção LITERAL × TROCADO.
- **Provas:** `python3 PY/risco-heading.py "<nota>" "<heading>"`: provas que marcaram o heading (por banca), erros do Pedro ali e tabela por sub-heading. É evidência, não nota: `dom:: 0` é neutro e erro sem wikilink não aparece (o número é piso). Mostre no alvo a **faixa de ano das provas fiscais (FGV e FCC)** que cobraram o heading (`python3 PY/banco-questoes.py --buscar --heading "<heading>" --banca FCC --fonte prova`), para saber se a cobrança é recente.

- **Travas:** `python3 PY/destravar.py --notas "<nota>"`. Trava aberta no território muda a aula: comece pela causa comum dos erros (`python3 PY/destravar.py --insumos "<Nota#Heading>"`), não pela explicação padrão do Passo 3.

Ordem do alvo:
1. **Voltam hoje**, 🎯certeza primeiro; dominados fora.
2. **Território:** comece pelo sub-heading com mais provas e erros e, entre iguais, pelo de `dom` mais baixo sem item no log; entre lotes, avance de sub-heading em vez de esgotar um só.
3. **Reincidentes**, depois o ponto com mais provas fiscais (FGV pesa mais), por último o sem evidência (rótulo "sem sinal", na ordem de tipos do Passo 4).
4. **Mostre o alvo:** 3 a 5 pontos, cada um com conceito em uma linha, sub-heading e motivo ("3 provas fiscais; você errou 2x, sempre trocando o sujeito"). Prova de banca que não é a alvo (FCC inclusive) é sinal de conteúdo, não de estilo. Amostra pequena: é sinal, não regra.

**Concluído** quando a fila rodou, cada ponto do alvo cita a evidência (ou "sem sinal") e os reincidentes e o que volta hoje estão marcados.

## Passo 3 — explicar simples

**Simples antes de técnico**, e curto (o ponto é ele conseguir responder):

1. **A ideia em uma frase**, sem jargão; termo técnico traduzido na primeira vez.
2. **A história:** um personagem e um caso do dia a dia, rotulado `exemplo ilustrativo (sem lastro)`.
3. **A cinemática:** o caminho passo a passo (setas, numeração ou bloco de código); bifurcação por valor, prazo ou sujeito mostra os dois ramos.
4. **Os números do trecho** numa tabelinha (valor, o que regula, onde está), com o que a banca costuma trocar.
5. **O erro que quero evitar:** a confusão mais provável; em reincidente, diga que é o que ele já errou.

Sem Palácio da Memória, a menos que ele peça (isso é do `/tutor`).

**Pré-teste.** Heading **nunca treinado** (nenhum conceito no log): **1 pergunta básica** (A–E, enunciado curto) **antes** de explicar, com o aviso "pré-teste: errar aqui é esperado, ainda não expliquei". O gabarito sai junto com a explicação, sem relatório parcial, e o pré-teste **não é registrado** (o lote seguinte cobre o mesmo conceito). Pule se o heading tem histórico, se ele pediu "só me explica" ou se o aquecimento esgotou o tempo.

## Passo 4 — lote de questões no chat

> Resumo destes Passos 4 e 5 para as outras skills: `_shared/questao-nucleo.md`. Mudou regra aqui, mude lá no mesmo dia.

**3 questões** por padrão, **no chat, numeradas, sem gabarito**; a resposta dele é a próxima mensagem. Nada de Artifact nem arquivo.

**O que entra.** Siga o alvo: pelo menos **2 dos 3 itens** são de conceito **reincidente**, quando há. Reincidente que volta usa **outro ângulo** (definição, caso prático, exceção, comparação, sequência) e outra redação; o erro dele vira o distrator mais tentador, e a direção LITERAL × TROCADO decide se o item é cópia fiel ou detalhe trocado. Cada lote cobre pontos diferentes dos anteriores. Alvo esgotado: conceitos, números e prazos, listas e sujeitos, exceções, comparações, sequência. Pelo menos **1 item por lote** sobre algo que a nota omitiu ou resumiu, quando houver. A partir do intermediário, pelo menos 1 item sai de questão real do território (`python3 PY/banco-questoes.py --bateria 5 --headings "<Nota#Heading>"`), com a chave em `questao`, quando o território tem.

**Banco de questões.** Siga `_shared/busca-questoes.md` (ordem de fontes, filtros, cotas, diversificação, anti-repetição, dificuldade, checklist). Estilo de referência: `_shared/banca-alvo.md` e `Questoes/Provas/FGV*.md`; prova FCC (`Questoes/Provas/FCC*.md`) é fonte de conteúdo, reescrita em estilo FGV; passe os dois checklists antes de enviar. Índice: `python3 PY/banco-questoes.py --buscar --heading "<heading>" --banca FGV --fiscal` (depois `--banca FCC`, reescrita em estilo FGV). Item **gerado** (inédito ou combinado): rode antes `python3 PY/insumos-questao.py --heading "<Nota#Heading>" --n <N>` e siga a seção 10 de `_shared/busca-questoes.md`; cite na ficha o que veio de caderno, prova, nota e externa.

**Níveis.** Fonte única; `/revisao`, `/slot`, `/vespera` e `/caderno` apontam para cá.

| Nível | O item | Tamanho | Fonte |
| --- | --- | --- | --- |
| **iniciante** | um conceito: definição, o que é e o que não é | enunciado de 1 a 3 linhas, alternativas de uma linha | nota e lei |
| **intermediário** | um conceito com exceção, número, sujeito ou comparação; ou **combinado** de 2 pontos do mesmo heading | enunciado de até 3 linhas, alternativas de uma linha | nota e lei; distratores = alternativas erradas reais do caderno, encurtadas |
| **avançado** | **combinado** de 2 ou 3 pontos de headings **ou matérias diferentes** que a prova cruza (CTN + LC 87, LIA + Lei 8.112, CPC 32 + LALUR), ou **caso** curto adaptado de uma questão do caderno | enunciado de até ~6 linhas, alternativas completas | nota e lei de cada ponto, mais a `### Q<n>` do caderno |

- **Subir e descer:** heading sem item no log começa no iniciante; lote todo certo sobe um nível; erro desce um nível, com outra redação, no mesmo ponto. **Dominado** volta direto no avançado. Sem ponto de caderno, o avançado combina dois pontos de nota vizinhos.
- **Combinado:** cada alternativa vem de um ponto e cobra só ele; o enunciado diz o tema comum em uma linha. Na correção, diga a origem (`A ← Responsabilidade Tributária; C ← Sociedade limitada`). Caso adaptado nunca reproduz a questão do TEC: troca nomes, valores e ordem, e corta o que não testa ponto.
- Prova inteira (texto-base longo, cálculo em cadeia, tabela grande) fica fora: é do TEC e dos simulados.

**Estilo da banca-alvo (FGV).** O formato vem de `_shared/banca-alvo.md` e das provas FGV do cofre (`Questoes/Provas/FGV*.md`): caso concreto com personagem ou ente fictício nas matérias jurídicas, comando no fim ("Diante desse cenário, assinale a afirmativa correta"), jurisprudência junto com a lei, afirmativas I/II/III e sequência V/F; em Aduaneira e Comércio Internacional, enunciado curto e direto. O **conteúdo** pode vir de prova FCC do heading (`grep -l "Nota#Heading" Questoes/Provas/FCC*.md`; o `risco-heading.py` diz quais) ou do caderno (`pontos-heading.py`): o ponto e o gabarito ficam, a forma vira FGV. Prova de outra banca (IBAM etc.) só como sinal de conteúdo, nunca como molde; o tamanho segue o nível. 5 alternativas (A–E), cada uma uma afirmação completa; a errada costuma trocar a abrangência, a exceção ou a periodicidade. Misture caso concreto, "é correto afirmar" e "Está correto apenas o que se afirma em"; "incorreta" no máximo 1 por lote. Cada distrator é um dado real trocado (de preferência um erro que o Pedro já cometeu), **um eixo por distrator**. Rotule `(estilo FGV)`. Jeito novo de a FGV cobrar: registre em `Detalhes/RFB/Inteligência FGV.md` (regra 6 do `CLAUDE.md`).

**Gabarito embaralhado** (pedido de 24/11/2026; vale para todas as skills que geram questão A–E: `/aula`, `/revisao`, `/slot`, `/vespera`, `/caderno`, `/treino`). Antes de enviar o lote, liste a letra certa de cada item e redistribua: nunca a mesma letra em 3 itens seguidos, no máximo 2 itens com a mesma letra numa rodada de até 6 e, de uma rodada para a outra, não repita a mesma sequência. A alternativa certa não fica sempre na mais longa nem na mais completa.

**Outros formatos** (no máximo 1 por lote, rotulado `drill`): Certo/Errado em **par gêmeo** (um item literal e um trocado, separados por pelo menos um item; o valor trocado existe em outro dispositivo da mesma nota), **lacuna** para número e prazo, **ordene** para sequência.

**Layout no chat.** Cabeçalho `**1.** *(estilo FGV)*` e enunciado; **linha em branco**; alternativas em lista (`- **A)** texto`); termo-chave do comando em negrito (**correta**, **incorreta**, **exceto**); `---` entre itens.

**Resposta com confiança.** Termine o lote com: `Responda numa linha, com ! se tiver certeza e ? se não tiver: 1 X!, 2 X?, 3 X?`. **O exemplo nunca traz letras reais**, só `X`. Aceite variações (`1b! 2d? 3 errado?`). **Desde 04/12/2026 toda resposta leva marca**: `!` = sei, `?` = não tenho certeza (dúvida ou chute). Resposta sem marca é corrigida normalmente (não trave a correção) e vai com `conf` vazio; na correção, uma linha lembra quais itens ficaram sem marca. O fechamento da semana mostra a calibração (acerto com `!`, com `?` e o quanto ficou sem marca). Drill responde-se `certo`/`errado`. Certeza errada é **ilusão de saber**, o erro mais caro da prova; a marca vai para a coluna `Conf`.

**Rótulo e fonte.** `item ilustrativo (sem lastro de prova)` uma vez, no primeiro lote, valendo para todos. A Fonte vem **só na correção**: `nota:linha` e `PDF (arquivo, p. N)` ou `pdf-md:linha`. Item de redação literal sai da **fonte**, não do resumo. Se não consegue apontar a linha, não escreva o item. Nunca invente artigo, número, prazo ou exceção.

**Regra do endereço.** O número do dispositivo é só o endereço; o item cobra o que mora lá:
- nenhum item se resolve decorando número de artigo, parágrafo, inciso ou alínea. Se citar a numeração, traga **também o tema** ("a estabilidade do servidor, prevista no art. 41 da CF, …"); o detalhe trocado é o **conteúdo**;
- trocar só o número não vale como distrator nem lacuna;
- na correção, o **conceito** abre a resposta; o número vem depois, na Fonte;
- **teste antes de enviar:** tire mentalmente todos os números de dispositivo; o item ainda tem resposta defensável? Se não, reescreva.

**Concluído** quando cada item tem nível, cada ponto aponta para uma linha lida, os reincidentes estão no lote, o estilo é o da banca-alvo (FGV), o teste do endereço passou e o lote termina com a linha de resposta.

## Passo 5 — registrar e corrigir (a vez inteira depois da resposta)

**Ordem fixa.** Texto escrito numa vez que ainda chama ferramenta ou termina em `AskUserQuestion` **não aparece** para o Pedro. Por isso:
1. rode o registro (Passo 7) **sem escrever nada antes**;
2. termine a vez com **uma mensagem de texto puro**, sem ferramenta depois, com: correção item por item, tabela parcial, placar, diagnóstico, relato do registro e a pergunta do Passo 6 em texto.

**Nunca use `AskUserQuestion` na vez da correção**, e a pergunta nunca substitui a análise. Se o Pedro disser que a correção não veio, repita-a completa, em texto, sem ferramenta.

**Item por item**, curto:
- **Acertou:** uma linha com o porquê (acerto pelo motivo errado: diga, é `certa-motivo-errado`).
- **Errou:** o **conceito** em uma frase simples; o que mudou (`X → Y`); o texto literal do dispositivo com grifos (`g-prazo`, `g-cond`, `g-comp`, `g-num`); a pegadinha em uma linha. Reincidência: diga.
- **Certeza e errou = ilusão de saber:** diga com todas as letras ("você tinha certeza e a regra é outra"); é prioridade de revisão.
- **Chute e acertou = acerto frágil:** não conta como confirmado; volta em outro ângulo.

**Tabela parcial** (só o lote do momento, sem acumulado):

| Item | Você marcou | Confiança | Gabarito | Resultado |
| --- | --- | --- | --- | --- |

Abaixo, o placar (`2 de 3`) e uma a duas linhas de **diagnóstico**: o que os erros têm em comum (termo trocado, contaminação de outra regra, desconfiança de item literal, confusão de número), quantas ilusões de saber e chutes certos. Sem elogio vazio.

**Causa do erro (desde 04/12/2026):** se houve erro sem `!`, feche a correção com uma linha pedindo a causa, na ordem dos erros: *"Causa dos erros 2 e 4: d (não sabia), a (desatenção) ou e (exceção)? Pode responder junto com o próximo passo, ex.: `sim, d a`."* Erro com `!` já é ilusão de saber e não se pergunta. Quando ele responder, grave **antes de qualquer outra coisa** com `python3 PY/aula-registrar.py --causa <AAAA-MM-DD> <lote> "d, a"` (um valor por linha errada do lote, na ordem do log; com `!` use `!`). Se ele não responder, siga sem insistir: o erro fica sem causa.

**Concluído** quando a mensagem final da vez é texto puro e traz correção, tabela, placar, diagnóstico, relato, o pedido de causa (se houve erro sem `!`) e a pergunta do Passo 6.

"Acertei tudo?" no meio do estudo: responda com a tabela parcial daquele lote. O **relatório geral** só sai no fim (Passo 8).

## Passo 6 — próximo passo (uma ação recomendada)

No fim da mensagem da correção, em texto, abrindo com o placar (`Lote 3: 2 de 3.`), recomendação primeiro, para ele responder "sim" ou o número:

**Travou** (`🧱 DESTRAVAR` no relato): antes das opções abaixo, a oferta de `_shared/destravar.md`. Aqui a explicação já foi dada uma vez, então a saída é **outro caminho**, não a mesma aula mais devagar.

1. **Novo lote:** houve erro, só o que errou, com outra redação, um nível abaixo (ilusões de saber primeiro); tudo certo, um nível acima.
2. **Próximo trecho/heading.**
3. **Fechar a sessão.**

Flashcards só se ele pedir.

## Passo 7 — registrar (automático, sem pedir "sim")

Todo item feito, certo ou errado, é registrado com **um comando**: monte o JSON do lote e rode `python3 PY/aula-registrar.py`, como manda o [registro.md](registro.md) (leia-o uma vez, antes do primeiro lote). O script grava o log do dia, a entrada de cada erro no caderno, a análise enxuta em `Claude/`, o grifo vermelho na nota, o Diario e as validações, e imprime o relato.

Cada linha vai no **heading mais específico do território** onde o conceito está escrito, não no que abriu a sessão.

**Concluído** quando o script terminou sem `ERRO` nem `ATENÇÃO` (ou o aviso foi resolvido) e o relato entrou na mensagem da correção.

## Passo 8 — fechar a sessão (relatório geral e Agenda)

Só quando o Pedro avisar que terminou, ou quando você perceber que o estudo acabou e ele disser "sim" para fechar. Leia então [fechamento.md](fechamento.md): a linha **Ficha da bateria** (seção 9 de `_shared/busca-questoes.md`), relatório geral, calibração e atualização da `Agenda.md` (esta, só com o "sim").

## Regras

- **Escreve só no registro e na Agenda.** O registro vai sem pedir "sim"; a `Agenda.md`, só com o "sim". Em `MATERIAS/`, só o **grifo vermelho de erro** (envolve texto que já existe). Em `Questoes/Diario/`, só as notas `(aula)`, e pelo script (nunca à mão, nunca nas notas do TEC).
- "Está no cofre" só depois de ler o trecho. Se não achou, diga.
- **Nota × fonte:** em conflito, o PDF ou a lei oficial manda; avise e não corrija a nota.
- Só o edital da RFB: legislação estadual, municipal e contabilidade pública saíram do cofre (tag `arquivo-pre-rfb`). Em dúvida, pergunte.
- Português do Brasil, direto, **menos jargão**: se ele disser "não entendi", refaça mais simples antes de seguir.
- Nunca commita nem apaga arquivo.
