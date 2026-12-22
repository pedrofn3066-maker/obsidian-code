---
tipo: painel
---

# Plano do dia

<div class="botoes-painel"><a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=planodia01">📅 Plano do dia</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=s1ontem01">🧠 S1 - Revisão de ontem</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=leitura01">📖 Leitura do dia</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=fechasemana01">📊 Fechamento da semana</a></div>

A [[Slots (Grade Semanal)]] diz **qual matéria** cai em cada slot. Não diz o que fazer dentro dela — e numa matéria de 26 tópicos, abrir a nota e escolher na hora é onde o slot se perde: o olho vai para o que está mais à mão, não para o que vale mais ponto.

Este painel responde, para cada slot do dia, **quais subtópicos ler, quais praticar em questões e quais revisar**, cruzando quatro coisas que o vault já tem mas que nenhum outro painel junta no nível do tópico:

- **peso do edital** — o `[peso::]` do `Checklist por importância (VINTEUM)` da nota;
- **domínio em questões** — o `[dom::]` do mesmo checklist (histórico real do TEC, calculado em 06/09);
- **o que já está escrito** — se o heading do tópico tem conteúdo e **quando** ele entrou (git blame);
- **o que você errou** — as linhas de `## Erros a revisar` dos cadernos de `Questoes/Diario`.

## Como rodar

**[▶ Gerar o plano de hoje](obsidian://shell-commands/?vault=nexus&execute=planodia01)** — ou `Cmd+P` → *Execute: Plano do dia*. Os dois rodam o script pelo plugin Shell commands e abrem a página no navegador; erro do script aparece como notificação no Obsidian. Só funciona no Mac (o iPhone não roda Python).

O Dataview não lê histórico do git, então o cálculo mora em `PY/plano-dia.py` — mesmo arranjo do bloco 3 de [[S1 - Revisão de ontem]]. No Terminal (a aba ao lado da conversa no Claude Code, ou o Terminal.app):

```
python3 "$HOME/Documents/nexus/PY/plano-dia.py"
```

Abre uma página no navegador com o plano de hoje. Cada tópico é um link que abre a nota **direto no heading** (via Advanced URI). Variações:

```
python3 "$HOME/Documents/nexus/PY/plano-dia.py" --data 2026-09-16
python3 "$HOME/Documents/nexus/PY/plano-dia.py" --texto
python3 "$HOME/Documents/nexus/PY/plano-dia.py" --diag Penal
```

`--data` planeja outro dia (útil no domingo, para ver a semana). `--texto` imprime no terminal. `--diag` mostra, para uma matéria, cada tópico com o heading que o script escolheu, o conteúdo contado, os cadernos casados e a ação resultante — é o comando para desconfiar de uma recomendação.

Cada execução lê o estado atual das notas, do Diario e da grade, com duas exceções: o [[Fechamento da semana]] (abaixo) e a **foto do dia**.

**Foto do dia e ✓ automático (desde 30/10/2026).** A 1ª geração do dia grava os tópicos de cada slot em `.vault-meta/plano/AAAA-MM-DD.json` (fora do git). As gerações seguintes do mesmo dia mostram **os mesmos tópicos**, com os motivos da manhã; `--refazer` descarta a foto e escolhe de novo. Um item fica marcado sozinho (✓, com a fonte) quando entra no Diario, com a data de hoje, um caderno do **TEC** ou uma **/aula** naquele heading (*Fazer questões* e *Revisar*), ou quando o heading recebe texto hoje (*Ler*). Questões de outro heading não marcam nada: aparecem no fim, em "Fora do plano hoje". A caixinha manual continua valendo. A /aula casa pelo **heading exato** que treinou (o item conta para o tópico cujo heading é ele ou o contém); o TEC continua casando pelo nome do assunto.

## Como o plano escolhe (mudanças de 21/12/2026)

Onde este texto divergir das seções mais antigas abaixo, vale o que está aqui.

- **Capítulo não é tópico.** Nas notas sem checklist, um heading que contém outros tópicos ("IPI", com 28 dentro) saía sempre como "nunca testado", porque a questão é creditada ao subtópico. Agora só entram os subtópicos; o capítulo aparece apenas se o erro foi nele.
- **Edital desempata.** *Ler* e *Fazer questões* sobem com o número de itens do edital ainda sem questão dentro do heading (1 item ×1,25, 4 ou mais ×2). Vem de `Painel/dados/edital-rfb.json`.
- **Erro recente tem vaga.** Até 2 revisões de erro cabem no slot; se preciso, sai uma bateria de *Fazer questões* (fica ao menos uma). Exceção: slot de 60 min com caderno do QuestFlow, em que o caderno de 45 min ocupa o tempo.
- **Acerto recente no lugar do `dom`.** Tópico já testado no Diario usa o acerto dos últimos 3 dias de teste, suavizado; o `dom` do VINTEUM (06/09) só vale para o nunca testado. No teste retroativo por tópico (559 casos) o erro médio caiu de 0,265 para 0,244.
- **Intervalo com data de prova.** Nenhuma revisão passa de um terço dos dias que faltam. O prazo conta do último teste, não da última edição da nota.
- **"Conteúdo novo"** exige 20% das linhas do heading escritas depois do último teste (grifo e correção de uma linha não contam).

## Tópico travado (desde 21/12/2026)

Item com **🧱 Travado** (3 erros nas últimas 6 respostas do tópico, regra do `PY/destravar.py`) pede explicação por outro caminho, não mais questão: o `/slot` oferece antes da bateria. A lista fica no [[Revisar hoje]].

## Leitura do dia (desde 11/12/2026)

> [!info] Desde 21/12/2026
> "Antes de ler" (os pontos que você errou) vem **antes** do texto. Heading com mais de 12 min entra só pelos subtópicos errados, ou pelos mais cobrados pela FGV. Cada slot embute até 25 min; o resto fica em links em *Se sobrar tempo*. Erro de desatenção não traz texto. O que você marca em "Li este trecho" é guardado em `Painel/dados/leituras.json` e aparece como *lido* no [[Edital verticalizado]].


**[📖 Gerar a leitura de hoje](obsidian://shell-commands/?vault=nexus&execute=leitura01)**, ou `Cmd+P` → *Execute: Leitura do dia*, ou `python3 PY/plano-dia.py --leitura` (que chama `PY/leitura-dia.py --abrir`). Grava `Painel/Dia/Leitura AAAA-MM-DD.md` (fora do git) e abre no Obsidian; o topo traz o tempo total estimado. A nota é **temporária**: apague ao fechar o dia.

O que ela traz, slot a slot e na ordem do plano (os mesmos tópicos da foto do dia):

- cada trecho de *Ler*, *Revisar* e *Completar o slot* é **uma linha fechada**: título, minutos (200 palavras/min) e quantas vezes você errou ali (laranja se ainda há erro pendente); abrir mostra só o texto da nota;
- no fim do trecho, **Sem olhar**: tente lembrar o que errou ali e abra para conferir (até 4 pontos, com link da nota do erro), e a caixinha *Li este trecho*;
- no fim da nota, **Anotações** e a lista do que ainda está sem texto.

Motivos, contagem de palavras, causas e avisos do script saíram da nota em 17/12/2026 (os avisos aparecem no terminal). Gerar de novo no mesmo dia mantém as caixinhas e as anotações. O visual é da classe `leitura` em `.obsidian/snippets/painel.css`.

Variações:

```
python3 "$HOME/Documents/nexus/PY/leitura-dia.py" --data 2026-12-10
python3 "$HOME/Documents/nexus/PY/leitura-dia.py" --incluir-questoes
python3 "$HOME/Documents/nexus/PY/leitura-dia.py" --sem-completar
```

`--data` gera a leitura de outro dia. `--incluir-questoes` embute também os headings de *Fazer questões*. `--sem-completar` deixa de fora a seção *Completar o slot*.

## Incidência FGV e data da prova (desde 18/12/2026)

- A prioridade de cada tópico (*Ler*, *Fazer questões*, *Revisar*) é multiplicada pela incidência da FGV no heading, com regra por peso do edital (`NOTAS_PESO_2` do `PY/plano-dia.py`):
  - **peso 2** (Contabilidade Geral e Avançada, Auditoria, Direito Tributário e Reforma, Previdenciário, LTF, Comércio Internacional, Aduaneira): o edital inteiro entra; sem cobrança ×1, com 1 ×1,5, com 3 ×2, com 7 ×2,5, até ×3. No *Completar o slot*, 2 headings nunca treinados por slot.
  - **peso 1** (as básicas): foco no que a FGV cobrou; sem cobrança ×0,5 (salvo erro recente), com 1 ×1,75, com 3 ×2,5, até ×4. No *Completar o slot*, só entram headings nunca treinados que a FGV já cobrou. Contam as provas resolvidas da FGV (a da RFB vale 3, as outras fiscais 2), os pontos FGV do banco e as questões dos cadernos do Estratégia RFB (1 cada). O motivo aparece no item ("FGV cobrou N×").
- Prova em **21/03/2027**: o cabeçalho mostra quantos dias faltam. Fases: núcleo até 25/12/2026, amplitude até 12/02/2027, consolidação de 13/02 a 12/03 (sem *Ler*: só o que o erro apontar) e reta final de 13/03 até a prova.
- O S6 (60 min, só RFB) é de questões de uma específica de peso 2; na quinta é a **discursiva curta**, com a matéria oposta à do sábado (semana ímpar: sábado DT, quinta LA; par: o contrário).
- Discursiva por fase, nos níveis da `/redacao`: iniciante (1 quesito, 5–7 linhas) até 25/12; intermediário (2–3 quesitos, 10–15 linhas) até 31/01; avançado (caso inteiro) até 12/02; avançado cronometrado (25–30 linhas) até a prova. O slot mostra a matéria e o nível do dia.

## Completar o slot (desde 14/11/2026)

O checklist VINTEUM é grosso: na LTE do RS, "ICMS" é um tópico só, com 2.300 linhas. Por isso o roteiro por tópico deixava o slot com 12 a 36 min de 85, e o resto era ocupado pela meta do Guruja. Sem o Guruja, o tempo que sobra é preenchido por heading da(s) nota(s) do slot, com o que o log da `/aula` já sabe:

| Linha | O que é | Tempo |
| --- | --- | --- |
| **N conceito(s) da /aula vencido(s)** | Conceitos daquele heading que a fila (`PY/aula-fila.py`, a mesma escada) manda voltar hoje; ilusão de saber primeiro, depois o heading com mais vencidos | 2 min por conceito, entre 6 e 20 |
| **tem texto e nunca foi treinado** | Heading com texto próprio que nunca teve item na `/aula`: primeiro treino | 15 min |

Vaga garantida para heading sem treino: 2 no S2 (leitura nova), 1 nos outros slots. Sem isso a fila de vencidos tomaria o slot inteiro e a cobertura da nota não avançaria. No máximo 8 linhas por slot; o que não cabe aparece como "+N heading(s) ficam para o próximo slot desta matéria". A linha ganha ✓ quando o heading tem item no log de hoje. No chat é a `/slot Sx`. Código em `completar` e `folhas_com_texto` do `PY/plano-dia.py`; os tempos são `MIN_CONCEITO` e `MIN_NUNCA`.

Esta seção não entra na foto do dia: é lida da fila na hora, então muda conforme você treina.

## Meta da semana (desde 14/11/2026)

O [[Fechamento da semana]] grava a meta do cofre, que substitui a do Guruja: por bloco, as **questões** (minutos que a grade dá ao bloco × o seu ritmo das últimas 4 semanas, cadernos do TEC e itens da `/aula`) e os **headings de primeiro treino** (2 por slot de 90 min). O feito × meta aparece ao vivo no [[00 INÍCIO]], com o bloco mais atrasado no topo. A tabela do fechamento mostra também a cobertura da `/aula` por bloco (headings com texto já treinados).

## Painéis que o botão do plano mantém em dia (desde 14/11/2026)

Gerar o plano de hoje (botão, `--nota` ou HTML; não o `--texto`) também regera a [[Agenda de releitura]] e a [[Fila de revisão por tópico]] quando elas são de outro dia. A Agenda de releitura tinha ficado parada de 31/10 a 14/11 porque nada a rodava.

## Lacunas do QuestFlow (desde 01/12/2026)

Abaixo do fechamento, o plano mostra até 3 linhas de [[Lacunas]]: os blocos do QuestFlow com maior taxa de lacuna ((desconhecimento + desatenção + confiança + dúvida) / total), com o remédio (mais desconhecimento → reler a teoria; mais desatenção → refazer marcando comando e negativas) e, se sobrar espaço, blocos ALTA ainda sem nota, primeiro das disciplinas que têm slot hoje (marcadas *slot de hoje*), um por disciplina. Só mostra: não muda a escolha dos itens dos slots. Disciplinas, equivalência com o `materia` e blocos são lidos do bloco JSON *Dados do QuestFlow* de [[Lacunas]] (`lacunas()` no script); desde 01/12/2026 valem as 20 disciplinas FCC do QuestFlow.
Bloco que já virou *Caderno do slot* hoje não se repete nessa lista.

## Caderno do slot (desde 01/12/2026)

Cada slot comum ganha **no máximo um bloco do QuestFlow** para resolver no TEC, que **substitui a seção *Fazer questões*** (decisão do Pedro em 01/12/2026): o caderno abre o slot com o tempo que *Fazer questões* teria (só os itens que cabiam; 45 min se o slot não tinha nenhum), a ~3 min por questão e entre 15 e 25 questões por turno. Os itens de *Fazer questões* que saíram aparecem no `como:` do caderno e voltam no próximo plano. Se o slot não comporta 15 questões, fica sem caderno.

Escolha (`caderno_do_slot()` no script), entre as disciplinas do JSON *Dados do QuestFlow* de [[Lacunas]] cujas `notas` estão no slot:

1. o bloco **já aberto** (com nota no Diario e `bloco_qf`) de maior lacuna, que ainda tenha questões por fazer (`qtd` menos as questões já lançadas no Diario); desempate pela prioridade (`alta` > `media` > `baixa`);
2. sem nenhum aberto, o primeiro bloco **ainda não aberto** por prioridade. Blocos de `feitos_questflow` sem nota no Diario contam como completos;
3. o mesmo bloco não entra em dois slots no mesmo dia.

A escolha fica congelada na foto do dia (`.vault-meta/plano/AAAA-MM-DD.json`, chave `caderno`; `--refazer` escolhe de novo) e ganha ✓ quando há nota do Diario de hoje com aquele `bloco_qf`, gravada pelo `PY/qf-diario.py` (ver [[Questoes/LEIA-ME|LEIA-ME]]). O link é o do caderno no TEC quando ele já está em `Questoes/Cadernos/` (nome `<MATÉRIA> - Bloco <romano> - FCC (Fiscal 4.0) VINTEUM`; a versão CEBRASPE fica de fora); senão, o da disciplina no QuestFlow, e aí o caderno também passa pela `/absorver-caderno`.

Ao lado de cada item vai a **skill sugerida**: *Ler* → `/aula` (ou `/absorver-pdf → /aula` se o heading não tem texto); *Revisar* → `/revisao`; *Fazer questões* sem caderno → `/slot`; *Completar o slot* → `/slot` (conceito vencido) ou `/aula` (heading nunca treinado).

## Meta do Guruja (desligada em 14/11/2026)

> [!warning] Desligada
> O Pedro saiu do Guruja em 14/11/2026. `ativa: não` no frontmatter de Meta Guruja faz o plano ignorar a nota; o código continua no script e volta com `ativa: sim`. O texto abaixo descreve como funcionava.


O plano junta a meta semanal do Guruja ao roteiro do cofre, para fechar as duas na mesma semana. O estado fica em Meta Guruja (`SEFAZ RS/`): qual captura vale, a janela (`inicio`/`fim`), os números já feitos (`feitas`, as bolinhas verdes) e a agenda.

- **Topo do plano:** quantas atividades foram feitas, quantas faltam e quantos minutos de tempo ideal restam até o fim da janela. Atividade sem slot na janela aparece em vermelho: adie no Guruja ou troque um slot na agenda.
- **Em cada slot:** bloco **Meta Guruja (primeiro)** com o caderno do TEC (número, link, questões, tempo ideal e máximo, banca), os assuntos e o link da atividade no Guruja (bizu). O roteiro do cofre vem depois, no tempo que sobra (o tempo da meta sai do orçamento do slot).
- **Onde cada atividade cai:** pela agenda da nota; sem agenda, no primeiro slot de hoje até o fim da janela cuja matéria bate com a disciplina e onde o tempo ideal cabe (`DISCIPLINA_GURUJA` no script). Agenda de dia que já passou não vale: a pendente volta para essa distribuição.
- **Troca:** a coluna Troca da agenda tira o roteiro próprio do slot especial (ex.: Discursiva) naquele dia.

## Fechamento de domingo

**[▶ Gerar o fechamento da semana](obsidian://shell-commands/?vault=nexus&execute=fechasemana01)** — ou `Cmd+P` → *Execute: Fechamento da semana*. Mostra uma notificação com a prioridade e os rodízios; se não for domingo, ela avisa.

Rode no slot de fechamento do domingo — pelo botão ou, no terminal, `python3 "$HOME/Documents/nexus/PY/fechamento-semana.py"` (só depois de registrar o simulado e a correção). Ele congela, para a semana que começa na segunda, o que o Ganho potencial, a [[Fila de reforço]] e o edital dizem e grava em [[Fechamento da semana]]. `--dry-run` só imprime; não grava.

A grade continua sendo o piso — a matéria de cada slot não muda. O plano do dia lê o fechamento em três pontos:

- **Rodízio de S5** (Rodízio 4, Cont. Geral/Pública, Micro/Macro): a matéria da semana é a de maior necessidade, com um bônus de 25% por semana sem aparecer (no máximo 4). Sem fechamento, vale o rodízio por número da semana.
- **Ordem dos tópicos** num slot com mais de uma nota: score × (1 + 0,5 × `peso_ordem`), onde `peso_ordem` mistura erro em questões dos últimos 30 dias (70%) e lacuna do edital (30%, a média de (5 − dom)/5 ponderada pelo peso VINTEUM). Nota sem caderno não some do ranking: o edital cobre.
- **Cota:** os 3 primeiros blocos do Ganho potencial ganham +1 item em *Fazer questões* e em *Revisar*.

O acerto de cada bloco é suavizado com 60 questões fantasma na média geral: bloco com 24 questões não sobe nem some por acaso, e bloco sem caderno usa a média (aparece como "sem dado"). O ranking do plano pode divergir do painel Ganho potencial (Dataview, sem suavização) — é de propósito.

A **Fila de reforço** já entrava no plano ao vivo, por tópico (seção *Revisar*, mesmo corte de 70%); o fechamento só registra o mapa da semana. Erro novo de terça continua entrando no dia seguinte.

O plano avisa no topo quando não há fechamento da semana (ou quando ele é de outra semana) e cai no comportamento anterior: grade, rodízio por semana e edital.

## Como ler

Cada item traz o tópico (nome do checklist VINTEUM), `→` o heading da nota onde ele mora quando o nome difere, o peso, o `dom` e **o motivo**. O motivo é a parte que importa — se ele não bate com o que você sabe do tópico, a recomendação está errada e o `--diag` mostra por quê.

**Onde parou e com que skill (desde 03/11/2026).**

| No plano | O que aparece |
| --- | --- |
| Item cujo heading (ou um sub-heading dele) a [[Agenda]] cita num `[[Nota#Heading]]` | Na página, o bloco recolhido **Onde parou** do slot; em `--texto` e `--nota`, a linha **onde parou**, com o "Próxima sessão" daquela seção e a data do Desempenho |
| Seção da Agenda que toca outro tópico do slot (ou a nota inteira, se a seção não tem heading: casa pelo título) | A mesma linha no **topo do slot**, no máximo 2 (as mais recentes), com `→ /aula <heading>` |
| Seção com mais de 14 dias ou sem data | A linha leva **"confira"** e fica apagada: a fila pode ter mudado |
| Fazer questões | `/slot Sx` no chat (ou o caderno do TEC) |
| Revisar | `/slot Sx`; se o erro foi de desconhecimento, `/aula <heading>` antes |
| Ler (heading sem texto) | `/absorver-pdf` com o PDF do chip Material |
| S1 | `/revisao` |

A Agenda só **mostra**: a ordem dos itens continua vindo de peso, erro e esquecimento, porque é texto livre e a matéria com Agenda mais detalhada passaria na frente sem ter mais peso. Seção sem link de nota e sem título reconhecível sai no fim do `--texto` ("Agenda sem [[Nota#Heading]]"). O código está em `ler_agenda`, `agenda_do_item` e `metodo` do `PY/plano-dia.py`.

**Ler** — o heading não tem conteúdo escrito (menos de 3 linhas reais, sem contar tracker, link do TEC e tag), ou nem existe heading correspondente. Ordena por peso × lacuna, onde lacuna = (5 − dom) ÷ 5 e `dom 0` conta como lacuna cheia. Erro recente num tópico sem nada escrito **dobra** a prioridade: é o erro que não virou nota. Fica fora da lista o tópico com `dom ≥ 4` ou testado nos últimos 30 dias sem erro — ali o que falta é transcrição, não leitura (isso é Cobertura VINTEUM).

**Fazer questões** — tem conteúdo escrito e **nenhum caderno desde que foi escrito**: estudado e nunca testado, ou reescrito depois do último teste. Ordena por peso × lacuna × 1,5.

**Revisar** — três gatilhos, nesta ordem:

| Gatilho | Critério | Instrução |
| --- | --- | --- |
| Erro recente | último caderno do tópico, nos últimos 30 dias, com acerto abaixo de 70% | correção escrita depois do erro → refaça questões; `erro_tipo: desatencao` → refaça sem reler; `desconhecimento` ou acerto abaixo de 60% → releia antes; senão, bateria curta |
| Agenda vencida | `[prox::]` com data passada sob o heading | revisão que o `PY/revisoes.py` agendou |
| Esquecimento | dias desde o último contato (último caderno ou última escrita, o mais recente) ≥ intervalo do `dom` | 7 dias para dom 0–2 · 15 para dom 3 · 30 para dom 4 · 60 para dom 5 |

Os cortes de 60% e 70% são os da [[Fila de reforço]] e do protocolo da grade; a escada 7/15/30/60 segue o protocolo de revisão espaçada da mesma nota.

**Quantos itens por slot** segue a função do slot: S2 (leitura nova) mostra 3 de Ler primeiro; S3 (aprofundamento) mostra 3 de Questões primeiro; S4 (60 min) começa por Revisar e mostra menos itens; S5 equilibra. A partir da semana 14 do ciclo (consolidação) a seção Ler some.

## Roteiro, onde achar e como fazer

Além do quê e por quê, cada item traz três coisas que tiram o atrito de começar:

- **Tempo.** Cada slot tem um orçamento (minutos do slot − 5 de registro) e os itens entram nele na ordem das seções, com uma faixa (`0–20 min`). O que não cabe vira **se sobrar tempo** e não conta no progresso. Estimativas por item: Ler 20, Questões 25, Revisar 12 (`MIN_ACAO` no topo do script) — ajuste ao seu ritmo.
- **Assunto no TEC.** Cada item mostra a linha `TEC: <matéria> › <código> <assunto> · <n> questões` e um chip **TEC · <código> <assunto>** que abre a página pública do assunto. Vem de [[TEC - Árvore de assuntos]] (gerada por `PY/tec-arvore.py`), casando o tópico da grade e o heading com o nome do assunto por palavras raras (números só ajustam: CPC 02 não casa com CPC 18). Sem casamento confiável o item não mostra a linha e cai no texto "filtre por". Ao criar o caderno, marque esse nó em Filtros → Assunto.
- **Onde achar.** Chips que abrem direto: o **TEC do assunto** (o 1º link `tecconcursos` sob o heading; sem ele, o texto diz para filtrar pelo nome do tópico), o **Material** de apoio da pasta `MATERIAL/` (mapeamento manual em `MATERIAL_POR_NOTA`), o **Caderno** onde você errou (para ver o `## Erros a revisar` e o `obs`) e, se o tópico não tem heading, **Criar heading** na nota.
- **Como fazer.** Uma linha de método que depende da ação e, na revisão por erro, do `erro_tipo` do caderno: `desatencao` → refaça marcando comando e negativas, sem reler; `desconhecimento` → releia e escreva a regra de memória; `excecao` → liste as exceções e treine só os casos-limite; campo vazio → o item pede que você classifique o erro antes, porque o remédio muda. Esquecimento e agenda vencida pedem **recuperação ativa** (3 min de brain dump antes de abrir).

O slot fecha com **5 min de registro**: anotar o que foi erro de leitura, de lacuna ou de exceção (vira o `erro_tipo` no `/importar-tec`) e mandar o que sobrou pelo Atalho → `/triar-inbox`.

**Slots sem matéria também têm checklist.** Simulado, correção, fechamento e discursiva viram tarefas com cor própria (roxo simulado, vermelho correção, verde-água fechamento, laranja discursiva), tempo e o "como". Na correção, os erros dos últimos 7 dias são agrupados por matéria e o que passa dos 60 min vira *se sobrar tempo*. Os modelos ficam em `TAREFAS_ESPECIAIS` no topo do script. Todo dia tem também uma **Dica do dia** no topo da página.

A página HTML tem **checklist do dia**: cada item tem um checkbox, com progresso por slot e no topo, e **Ocultar feitos** limpa a tela conforme você avança. O estado fica no navegador (por dia).

**Layout da página (desde 17/12/2026).** Só o essencial fica à vista; o resto abre com um clique:

- **Um slot por vez:** abre só o primeiro com item por fazer. Os botões S2 a S5 da barra fixa levam aos outros; *Abrir todos* mostra o dia inteiro.
- **Card da tarefa:** título (link para o heading), tempo, um motivo curto (*nunca testado*, *errou 16/12*, *9 dias sem ver*), botão do TEC. O "como", o motivo completo, o peso e o material ficam em *detalhes*.
- **Onde parou:** um bloco só por slot, recolhido, com o texto da [[Agenda]] uma frase por linha, com os negritos e links dela.
- **Se sobrar tempo** e **Notas e números do slot** (ganho potencial, roteiro, tamanho da fila): recolhidos no fim do slot. As lacunas do QuestFlow ficam em *Contexto do dia*.
- **Comandos** (`/slot S2`, `/revisao`, `/aula …`) são botões azuis que copiam o texto. *filtro do TEC* copia o nome do assunto para colar no filtro.
- **Cor da borda:** laranja = caderno do QuestFlow ou simulado; petróleo = questões; âmbar = revisar; roxo-cinza = ler; oliva = completar o slot.
- **Claro/Escuro:** segue o sistema até você clicar no botão; depois fica o que você escolheu.

## Reta final do ISS Santos, bizu do Guruja e flashcards (05/10/2026)

Até a prova (18/10/2026) o plano ganhou três reforços, todos opcionais e sem armazenar nada:

- **Roteiro por fase.** `ROTEIRO_RETA_FINAL` no topo do script segue a nota [[Claude - Diagnóstico e Plano Reta Final ISS Santos]]: 04–05/10 ISS/ITBI e Lei 6.404; 06–09/10 Taxas de Santos, PAF e Dívida Ativa; 10–13/10 Reforma Tributária e LOM; 14–17/10 LRF, Auditoria governamental e Estatística. O topo da página mostra "dia N de 14 · faltam X dias" e o assunto da fase ganha ×1,5 no score **dentro do slot** (a grade continua mandando na matéria). Assunto da fase que estaria "em dia" entra em *Revisar* com o motivo "roteiro da reta final".
- **Bizu do Guruja.** O `Checklist Santos por bloco` ganhou três tópicos, **ALTA / MÉDIA / BAIXA**, com os headings que o bizu de Reforma Tributária (RETRI.4632) priorizou: foco ×1,6 / ×1,2 / ×0,7. Heading de prioridade **ALTA** que estaria em dia entra em *Revisar* mesmo assim ("revisar sempre, mesmo acertando"). O texto do bizu vai no "como" do item, sem o prefixo "IBAM:".
- **Flashcards por heading.** Cada item com heading mostra o chip **🃏 N cards · heading**, que abre o heading certo em `Anki/<matéria> - cards por heading.md` (lido de `Anki/Cards por heading - índice.md`). Cada slot fecha com a seção **Flashcards** (até 3 headings, 10 min cada, só os de pelo menos 3 cards): primeiro os que já estão em *Revisar* ou *Fazer questões* e cabem no slot, depois os de maior peso com cards. Sem a pasta `Anki/`, o plano roda igual, sem os chips.

Para conferir o que o script leu: `python3 PY/plano-dia.py --diag-santos` (Checklist) e `--texto --data AAAA-MM-DD` (qualquer dia).

## Mapeamentos que o script assume

- **Direito Tributário** inclui `P2 - Reforma Tributária` (a grade não dá slot próprio à Reforma). **Ciências de Dados** são as quatro notas de Fluência de Dados (mesmo checklist). **Segurança da Informação** é `P2 - Tecnologia da Informação` inteira. **Contabilidade de Custos** é só a seção `# CONTABILIDADE DE CUSTOS` da nota de Avançada, com o checklist próprio dela.
- **Rodízios alternam pela semana do ciclo** (semana 1 começou em 07/09): "ímpares/pares" = semana ímpar/par; o "Rodízio 4" gira Constitucional → Administrativo → Civil → Penal, um por semana. **Essa regra foi deduzida do rótulo, não conferida na planilha** (`Cronograma_SEFAZ_BA_2027.xlsx` não está no vault). Se a regra real for outra, ajuste `RODIZIOS` e `INICIO_CICLO` no topo do script.
- Rótulo novo na grade que o script não conhece aparece com aviso em vermelho no slot — acrescente em `GRADE_PARA_NOTAS`.

## O que este painel erra

> [!warning]- Casamento por palavras, não por significado
> O checklist VINTEUM e os headings das notas foram escritos com vocabulários diferentes, e não há ligação explícita entre eles. O script casa por palavras distintivas do tópico (as que não aparecem em nenhum outro tópico do mesmo checklist), trata singular/plural e masculino/feminino como iguais, reconhece siglas (`DFC`, `BP`, `ITCMD`) e normaliza números de lei (`8.137/90` = `8137/1990`). Mesmo assim erra. Casos conhecidos em 14/09: **"Competências da União"** cai em "Competências para Fiscalização e Tribunal de Contas da União"; **"Definições — diferença entre gastos, despesas, custos e perdas"** não acha "Terminologia Aplicada à Contabilidade de Custos", onde o conteúdo de fato está; **"Jurisprudência em Matéria Constitucional"** cai no `# Jurisprudência` do fim da nota, não nos julgados espalhados sob cada tema. A seta `→` existe para você ver o casamento sem precisar do `--diag`.

> [!warning]- Acerto por tópico só existe quando o caderno lista o erro com contagem
> O Diario guarda `total`/`acertos` por **caderno**, não por assunto. O acerto por tópico vem da linha `- <assunto> — a/t` em `## Erros a revisar` (formato do `/importar-tec`). Assunto listado sem linha de erro conta como 100%. Erro em texto livre, dos cadernos de antes do import, entra como erro sem percentual (`?`). E assunto específico do TEC ("Peculato Mediante Erro de Outrem") só cai num tópico VINTEUM genérico ("Crimes Praticados por Funcionário Público…") quando os nomes compartilham termos — quase nunca.

> [!warning]- "Quando foi escrito" é a data do commit
> O git blame dá a data do commit que trouxe a linha, não o momento em que você escreveu. Commit de recuperação atrasa a data (o mesmo furo documentado no [[S1 - Revisão de ontem]]); conteúdo ainda não commitado conta como hoje. Isso só desloca a fronteira entre "Fazer questões" e "Revisar" em um ou dois dias.

> [!note]- Qual `dom` entra, e por que não o do heading
> Entra o `dom` do checklist (desempenho no TEC). O `[dom::]` da linha `status` de cada heading ficou em 0 como valor neutro em quase todo o vault (ver Cobertura VINTEUM) e não diferencia nada; o que o script usa do corpo é a **existência de conteúdo**. Em notas sem checklist VINTEUM — Administração e Governança Pública, Administração Geral, Micro e Finanças Públicas, P2 Finanças Públicas — cada heading com tracker vale o mesmo, e a ordem sai só do estado (erro, escrito, testado).

> [!warning]- Tempo, link do TEC e material são estimativas e mapeamentos manuais
> Os minutos por item são chute razoável, não medição: se você leva 40 min num tópico de Ler, o roteiro vai parecer otimista. O casamento tópico → assunto do TEC é heurístico (às vezes escolhe um filho estreito, como "Transparência da Gestão Fiscal" para um bloco inteiro da LRF); confira o código antes de montar o caderno, e regere a árvore com `python3 PY/tec-arvore.py --gravar` quando o TEC mudar. O chip **TEC · assunto** é o primeiro link `tecconcursos` sob o heading — nas notas atuais é o `Resumo tec:`, a página do assunto, não um filtro de questões pronto. O **Material** depende do `MATERIAL_POR_NOTA` (por exemplo, `P2 - CASP` aponta para a pasta `DIREITO FINANCEIRO` porque o MCASP mora lá); nota fora do mapa não mostra material. E o remédio por `erro_tipo` só existe para caderno em que você preencheu o campo — hoje 28 dos 73 cadernos (mais de um terço) estão com ele vazio.

> [!note]- Tags de revisão antigas
> Quase todas as linhas com `[prox::]` estão vencidas desde o fim de agosto. Enquanto `PY/revisoes.py agendar` não voltar a ser usado, esses tópicos aparecem como "revisão agendada vencida" (ex.: Teoria do Crime em Penal). É dado real, só velho.

## O que ele não substitui

Ele decide **dentro** do slot que a grade já decidiu. Qual bloco merece mais slots continua sendo Ganho potencial; o recall de 24h continua sendo o [[S1 - Revisão de ontem]]; a releitura do resumo inteiro continua sendo a [[Agenda de releitura]].
