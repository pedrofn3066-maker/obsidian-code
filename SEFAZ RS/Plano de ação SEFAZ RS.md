---
tipo: plano
concurso: SEFAZ-RS
banca: FCC
inicio: 2026-10-19
atualizado: 2026-10-20
---

# Plano de ação — transição para o SEFAZ-RS

Sequência do que fazer a partir de **segunda, 19/10/2026**, com o edital ainda fora. Os números e as razões vêm do [[SEFAZ RS|painel]]; aqui só estão as ações, em ordem. Cada passo tem critério de "pronto" para você saber quando passar ao seguinte.

> [!abstract] Em uma linha
> Primeiro arrumar o motor do cofre (2 dias), depois atacar **Legislação Tributária Estadual (nacional → gaúcha)** e **Contabilidade Avançada**, que são os dois buracos que se repetem nas três provas FCC que você fez; só então ampliar para o que o RS pode trazer e o cofre não cobre.

## Decisões (respondidas em 16/10/2026)

> [!success] Pedro aprovou as três recomendações: (1) pasta `SEFAZ RS/` versionada, (2) Bahia em espera, (3) Constituição do RS, administrativo gaúcho e realidade do estado só com o edital.

As três, com as opções que existiam:

1. **Onde mora o conteúdo gaúcho?**
   - **(a) Pasta `SEFAZ RS/`, versionada, não apagada depois.** *Recomendada:* o RS é alvo de longo prazo, ao contrário do ISS Santos.
   - (b) `MATERIAS/`, ao lado da nota da Bahia.
   - (c) Como Santos: gitignorada e temporária.
2. **E a Bahia?** *Recomendada:* **em espera.** As notas e os cadernos de erros ficam, e a grade e os scripts passam a servir o RS. A parte nacional da LTE (LC 87, 24/160, 192, 123, 105) serve aos dois, então não se perde nada.
3. **Constituição do RS, administrativo gaúcho e "realidade do estado"**: *recomendada:* **só quando o edital confirmar**, porque são 5 a 10 questões e hoje é palpite (vem do GO e do SP). Se preferir adiantar, entram na Fase 3.

> [!info] Regra antiga que mudou
> O cofre registrava que não se absorve legislação local de outros entes, exceto o ISS Santos. O RS é agora a segunda exceção (registrado no `CLAUDE.md` e na memória em 16/10/2026). Vale só para o RS: lei de qualquer outro ente que apareça em questão continua fora.

## Fase 0 — até domingo 18/10: não mexer

Prova do ISS Santos. O modo Santos do `PY/plano-dia.py` vai até 18/10 e **continua intacto**: a troca para o RS é por data (`RS_DESDE`), então o plano de sexta a domingo sai idêntico ao de antes (conferi 16, 17 e 18/10).

## Fase 1 — fundação (19 e 20/10, uns 4 h no total)

Objetivo: no dia 21 o cofre já aponta para o RS e o plano do dia funciona.

- [x] Responder as 3 decisões acima ✅ 2026-10-16
- [x] Criar a nota [[P2 - Legislação Tributária Estadual (RS)]] com o esqueleto da lista de 2018 ([[RS 2018 - AFRE (Cebraspe) - estrutura e Bloco III]]): ICMS, ITCD, IPVA, Taxas, PAT/TARF. Só estrutura, sem nenhum fato de lei ✅ 2026-10-16
- [x] Reapontar o motor: `PY/plano-dia.py` ganhou `RS_DESDE` (ciclo, fases e grade trocam sozinhos em 19/10; Santos intacto até 18/10), `PY/fechamento-semana.py` passou a usar `inicio_ciclo()`, e a tabela "SEFAZ-RS" entrou em `Questoes/Slots (Grade Semanal).md` ✅ 2026-10-16
- [ ] Criar o "Checklist RS por bloco" no molde do de Santos: **só quando o edital sair**, porque sem edital não há blocos oficiais; até lá o plano roda no modo normal 📅 2026-12-31
- [x] Atualizar o `CLAUDE.md` (Objetivo e Mapa de pastas) e a memória do projeto: foco RS/FCC, Bahia em espera ✅ 2026-10-16
- [ ] Rodar `python3 PY/aula-fila.py` e `python3 PY/risco-heading.py` para listar reincidentes e headings de maior risco; eles alimentam a Fase 2 ✅ 2026-10-19
- [x] Absorver **SP 2025** (P1, P2, P3) em `Questoes/Provas/` com `/absorver-provas` ✅ 2026-10-19 (223 questões, sem a legislação específica de SP; ver as três notas `FCC 2025 - SEFAZ-SP - ...`)
- [ ] Absorver **MT 2025** em `Questoes/Provas/` com `/absorver-provas` (precisa do PDF da prova e do gabarito; a FCC publica em [concursosfcc.com.br](https://www.concursosfcc.com.br/)) 📅 2026-10-20
- [ ] Juntar os textos consolidados das leis gaúchas em `inbox/` (você coloca os PDFs ou me autoriza a baixar; ver fontes no painel, seção 4)

**Pronto quando:** `python3 PY/plano-dia.py --texto --data 2026-10-19` devolve tópicos de LTE e Contabilidade Avançada, e não de Santos. *(Conferido em 16/10: as sete datas de 19 a 25/10 geram plano sem rótulo sem mapeamento. Ressalva: os itens da LTE gaúcha ainda são os títulos do esqueleto, sem texto de lei, então o plano pede "Ler" e, para o PAT, até "Fazer questões" antes de a lei ser absorvida.)*

## Fase 2 — núcleo (semanas 1 a 3: 19/10 a 08/11)

Ordem de ataque. Cada bloco tem o método e o critério para sair dele.

| # | Bloco | Por quê | Método | Pronto quando |
| --- | --- | --- | --- | --- |
| 1 | **LTE: parte nacional** (Lei Kandir, Simples, CONFAZ/LC 24 e 160, LC 192, sigilo) | Peso do checklist VINTEUM: LC 87 22%, LC 123 18%, ICMS e ITCMD 15,5% cada. Já está no cofre, falta **fixar** | `/aula` por heading + 2 cadernos de 20 questões FCC por semana (CE e GO já absorvidas) | 80% em dois cadernos, em dias diferentes |
| 2 | **LTE: parte gaúcha**, nesta ordem: (i) ICMS (Lei 8.820/89 e RICMS), (ii) ITCD, (iii) PAT e TARF (Lei 6.537/73), (iv) IPVA, (v) Taxas | ICMS e ITCMD são os de maior peso; o PAT é lei seca de cobrança literal e cabe no edital novo. Ordem por peso, não por número da lei | `/absorver-pdf` de **uma lei por vez**, com proposta antes de escrever; depois `/aula`. O texto literal entra recolhido, com `PY/lei-literal.py` | cada lei com nota completa e 1 caderno de 20 q em 70% |
| 3 | **Contabilidade Avançada e Custos** | 55% (CE) e 50% (SP); o SP provou que Geral está em 100%, então o buraco é só a Avançada | Exercício, não leitura: 10 problemas por sessão, com as armadilhas da FCC (taxa efetiva × contratual, VJORA, dividendo proposto, equivalência, mais-valia e goodwill) | 75% em dois cadernos de 20 q |
| 4 | **Direito Tributário + Reforma** | 60–73% é um teto que não sobe sozinho; são os dois maiores cadernos de erro | `/aula` nos reincidentes de `Erradas/`, e jurisprudência dos resumos VINTEUM em `MATERIAL/JURISPRUDENCIAS/` | reincidentes do caderno zerados |
| 5 | **Fluência de Dados / TI** | Volátil (80%, 84%, 40%) e 10 a 12 questões de peso 2 | Questões de TI do GO e CE; conferir lacunas contra a [[Régua FCC - SEFAZ-SP 2025 - Anexo III]] | sem tema da régua sem nota |

**Regras do núcleo:**
- Não abrir bloco novo antes de o anterior bater o critério **ou** de estourar 2 semanas (aí ele vira manutenção e o motivo vai para o caderno de erros).
- Contabilidade Geral, Auditoria, Português e Administração (80–100%) ficam só em manutenção: S1 e o simulado de domingo.
- Toda lei gaúcha nova sai com ponte para o que o cofre já tem (CTN, LC 87, LC 24) e **sem fato de lei inventado**: número de artigo, prazo e alíquota só da norma.

## Fase 3 — amplitude (semanas 4 a 6: 09/11 a 29/11)

O que o SP e o GO cobraram e o cofre não tem. Cada item é um bloco curto de 2 a 3 sessões, **na ordem do ganho esperado**:

- [ ] **Direito Empresarial**: nota nova em `MATERIAS/P1 - Direito Empresarial.md` (empresário, sociedades, SA/Lei 6.404, desconsideração, recuperação e falência); o RS de 2018 já cobrava
- [ ] **Economia da tributação**: Ramsey, Laffer, peso morto, incidência, Tiebout, Coase, Pigou (hoje zero no cofre); reforça [[P2 - Finanças Públicas]]
- [ ] **Estatística de nível SP**: inferência, regressão, séries temporais e aprendizado de máquina; conferir contra a régua antes de decidir a profundidade
- [ ] **Direito Penal**: Lei 8.137/90 (conferir o que já há) e Lei 13.869/19 (abuso de autoridade, sem ocorrência no cofre)
- [ ] **Raciocínio Crítico**: questões FCC do SP; exige treino, não nota
- [ ] **Administração**: ISO 31000, Teoria da Mudança, avaliação de políticas públicas
- [ ] **Inglês**: só questões FCC, 20 minutos por dia em S1; sem nota
- [ ] **Constituição do RS, administrativo gaúcho e realidade do estado**: **só se a decisão 3 mandar adiantar**; senão esperar o edital

## Fase 4 — discursiva (desde a semana 2, contínua)

A proposta da banca inclui discursiva de 3 questões, e no CE você não chegou a ser corrigido nela. Formato de referência (CE 2026): 1 dissertativa (mín. 15 linhas, 30 pts) e 2 estudos de caso (mín. 20 linhas, 35 pts cada), mínimo de 50 pontos.

- [ ] Sábado, S5: **1 estudo de caso por semana**, alternando legislação tributária (LTE/Direito Tributário) e contabilidade, escrito à mão ou digitado em ≥ 20 linhas, depois corrigido contra a norma
- [ ] A cada 2 semanas, 1 dissertativa de 15 linhas sobre um tema do bloco específico
- [ ] Gerar os casos com `/treino`, rotulados `exemplo ilustrativo (sem lastro)`; a correção cita a norma, não a minha opinião
- [ ] Quando a FCC publicar enunciados e espelhos da discursiva do CE 2026, passar a usá-los no lugar dos inventados
- [ ] **Banco pronto (19/11/2026):** [[Discursivas]], com 26 discursivas de simulados FCC da 7 Fontes (ISS Manaus e SEFAZ-CE 2026), com espelho e questão modelo. Use antes dos casos inventados, começando pelas ⭐ de Direito Tributário. No simulado do CE, o limite é de **no máximo** 20 linhas (discursiva) e 45 linhas (estudo de caso)

## Grade semanal

**Aplicada** em `Questoes/Slots (Grade Semanal).md` (tabela "SEFAZ-RS", vale a partir de 19/10/2026). Mantém os slots de hoje (S1 30 min de revisão ativa; S2, S3 e S5 de 90 min; S4 de 60 min). A LTE leva 6 dos 24 blocos porque é a maior perda ponderada.

| Dia | S2 · 90 | S3 · 90 | S4 · 60 | S5 · 90 |
| --- | --- | --- | --- | --- |
| Seg | LTE gaúcha | Cont. Avançada | Constitucional/Administrativo | Direito Tributário |
| Ter | LTE nacional | Custos + Cont. Avançada | Rodízio: Empresarial, Civil, Penal | Fluência de Dados |
| Qua | LTE gaúcha | Direito Tributário | Economia / Finanças Públicas | Reforma Tributária |
| Qui | Cont. Avançada | LTE (ITCD, IPVA, PAT) | Mat. Financeira / Estatística / RL | Auditoria fiscal (EFD/NF-e) |
| Sex | LTE gaúcha | Direito Tributário | Português / Inglês / Administração | Fluência de Dados / TI |
| Sáb | Custos | LTE (questões FCC) | Direito Financeiro / CASP | **Discursiva** |
| Dom | **Simulado FCC** (80 q, alternando específico e geral) | Simulado | Correção com o caderno de erros (2 h) | Fechamento da semana (1 h) |

Os simulados rodam nas provas FCC já absorvidas: CE (gerais e específicos), GO (básicos e específicos) e, quando entrarem, SP e MT. O fechamento alimenta o [[Ganho potencial]] e o [[Fechamento da semana]]; a cada domingo, olhe o ganho potencial e ajuste a semana seguinte em favor do bloco que estiver no topo.

## Meta 4 do Guruja (10/11 a 16/11)

Captura em `inbox/guruja-meta-20261110-1009.md` (10/11, 10:09), convertida do JSON do favorito 🗓️ Guruja Meta por `PY/guruja-meta-json.py`: **25 atividades, 1.110 min (~18,5 h)** de tempo ideal, mais **16 reforços**. Desta vez a captura veio completa (caderno, link, questões e tempo de todas, menos a #22, que é revisão por cartões de fixação sem caderno). A janela vai de 10/11 a 16/11 (segunda 16/11 conta como dia de estudo). A agenda está em [[Meta Guruja]].

- **Encaixe:** cada atividade foi para o slot da mesma matéria. Ficam protegidos a LTE gaúcha (S2 de quarta, sexta e segunda; S3 de quinta e sábado), o S1, o domingo de simulado e, desta vez, a **Discursiva** de sábado, que tinha saído três semanas seguidas. Trocas: TI dobra hoje no S5 (sai Fluência do cofre), Mat. Financeira entra no S2 de quinta (sai Contabilidade Avançada), Auditoria dobra na quinta (sai EFD/NF-e), RLM fica com 50 min do S3 de D. Tributário na sexta, Micro com 50 min do S3 de Contabilidade Avançada na segunda, e o S5 de segunda vira Estatística e Administrativo.
- **Primeiro corte:** #14 Civil (Família e Sucessões, relevância 2 de 5) fica fora da agenda. Se a semana escorregar, os próximos cortes são #8 Micro e #22 Auditoria (revisão por cartões), ambos com relevância 3 de 5.
- **LTE:** a meta tem a #12 (LC 160/17 e LC 192/22), LTE nacional, no S2 de hoje. A LC 192 é a mesma que falhou na `/revisao` de hoje (Estado do consumo e não incidência interestadual). LTE gaúcha de novo não aparece na meta: fica nos slots protegidos.
- **Reforços:** cadernos de blocos já feitos, para refazer as erradas. Ficam fora dos slots, no S1 ou nas sobras; a tabela está em [[Meta Guruja#Reforços (fora da distribuição)]]. Por onde começar: R8 (Passivo e PL), R13 (Jurisprudência tributária) e R9 (ICMS na CF).
- **Sobras da Meta 3:** o `feitas` parou em "7, 8, 19, 21" (4 de 25). Como nas metas anteriores, as pendentes não voltam para a agenda.

## Meta 3 do Guruja (03/11 a 09/11)

Captura em `inbox/guruja-meta-20261103-1338.md` (03/11, 13:38): 25 atividades de 17 disciplinas. A Meta 4 foi liberada em 10/11, então a janela vai de 03/11 a 09/11 (segunda 09/11 conta como dia de estudo). A agenda está em [[Meta Guruja]].

- **A captura veio incompleta:** os painéis das atividades não abriram, então não há caderno, link, questões nem tempo. O plano do dia mostra "sem caderno na captura" e assume 40 min por atividade. Os tempos da agenda são estimados pelas metas 1 e 2 (uns **1.215 min, ~20 h**). Recapture com o favorito 🗓️ Guruja Meta para trazer os tempos reais e refazer os encaixes.
- **Encaixe:** a meta cabe só ocupando todos os slots fora da LTE. Ficam protegidos a LTE gaúcha (S2 de quarta, sexta e segunda; S3 de quinta e sábado), o S1 de revisão e o domingo de simulado. Trocas: Auditoria dobra na quinta (sai EFD/NF-e), Estatística toma o S3 de D. Tributário na sexta, a Discursiva sai no sábado pela **3ª semana seguida**, e a segunda vira quase toda Guruja.
- **Custo:** cerca de 10 h vão para blocos de 12 pontos ou menos (Constitucional, Administrativo, Civil e Penal; Auditoria; Português; Estatística e RL), e a meta de novo **não tem LTE gaúcha**. **Ordem de corte** se a semana escorregar: #22, #23, #20 e #3 (o Guruja deixa ignorar atividade).
- **S1 (30 min) com os erros que se repetem:** quarta, `/aula` de Balanço de Pagamentos; quinta, prescrição × decadência; sexta, intervenção estadual; sábado, FNBC × 3FN; nos outros dias, `/revisao` da fila (148 conceitos vencidos em 03/11). O #12 Penal (extinção da punibilidade) puxa a *abolitio criminis*, e o #19 Reforma cobre Ressarcimento e Regimes de apuração, que estão no topo da fila.
- **Sobras da Meta 2:** o `feitas` parou em "2, 21". Pelos cadernos de 27/10 a 03/11 parte foi feita, sem confirmação de quais. Como na Meta 1, não voltam para a agenda.

## Meta 2 do Guruja (27/10 a 02/11)

Captura em `inbox/guruja-meta-20261026-2244.md` (26/10, 22:44): 25 atividades, **1205 min (~20 h)** de tempo ideal. O Guruja marca início em 26/10 e a Meta 3 em 02/11; a janela no cofre vai de 27/10 a 02/11 (segunda 02/11 é folga, como foi 26/10 na Meta 1). A agenda está em [[Meta Guruja]] e o [[Plano do dia]] põe cada caderno no topo do slot.

- Encaixe pela grade: cada atividade foi para o slot da mesma matéria. Não couberam sem troca ~460 min; as trocas estão na coluna **Troca** da agenda (Empresarial #9 toma o S5 de terça, Auditoria e TI dobram na quinta e sexta, Discursiva sai no sábado pela 2ª semana, segunda 02/11 S4 e S5 viram Guruja).
- Slots sem meta ficam com o cofre: LTE gaúcha (S2 de quarta e sexta, S3 de quinta e sábado) e o domingo de simulado.
- A meta de novo **não tem LTE gaúcha** (só o #21, LC 24/75, nacional). Empresarial #9 (140 min) é a maior atividade e não tem nota no cofre.
- Sobras da Meta 1: em 25/10 faltavam #9, #20, #21, #22, #23, #24, #25 (os de 26/10 não foram marcados). Não voltam para a agenda.

## Meta 1 do Guruja (20/10 a 27/10)

Captura em `inbox/guruja-meta-20261020-1648.md`: 25 atividades, 544 questões em cadernos do TEC, **18,7 h** de tempo ideal. Tudo pendente em 20/10; a Meta 2 entra em 27/10 (o Guruja tem "Adiar meta"). Os cadernos são FCC, exceto TI, Reforma e LTE ("Geral"). Método do Guruja: marcar todas as respostas e só então resolver o caderno inteiro.

A meta cobre pouco do que mais pesa: **não tem LTE gaúcha** (só o #25, ICMS na CF) e os blocos de Contabilidade parecem ser de Geral. Pelo painel, o buraco nº 1 (Contabilidade Avançada e Custos) e a LTE gaúcha continuam nos slots da grade, sem meta. Os números entre `#` são a ordem da lista do Guruja.

**Situação em 24/10** (print do Guruja): 17 de 25 feitas. Faltam 8 (#9, #19, #20, #21, #22, #23, #24, #25): 158 questões, 345 min de tempo ideal. A semana fecha em **26/10**; a Meta 2 entra em 27/10. Para caber, sábado S5 troca a Discursiva por Penal e Civil, e segunda S4 troca Constitucional/Administrativo (já fechados no Guruja, #13 e #15) por Estatística. Em cada slot, primeiro o caderno do Guruja, depois o que o cofre pede (peso VINTEUM e seus resultados).

| Dia | Slot | Meta Guruja (primeiro) | Cofre (depois) |
| --- | --- | --- | --- |
| Sáb 24 | S1 · 30 | — | Lote 1 da `/aula` de Controle (TCU, reincidente) + [[S1 - Revisão de ontem]] |
| Sáb 24 | S2 · 90 Custos | #21 [caderno 93014](https://www.tecconcursos.com.br/s/Q6NtkT) · 20 q · 40 min | Ler Ponto de equilíbrio (peso 20,1%, heading vazio); Custos é o nº 1 no ganho potencial |
| Sáb 24 | S3 · 90 LTE | #25 ICMS na CF [caderno 99529](https://www.tecconcursos.com.br/s/Q6grT4) · 20 q · 40 min · banca Geral | `/aula` ICMS RS (Lei 8.820 e RICMS): 61% em 21/10 |
| Sáb 24 | S4 · 60 DFin/CASP | #23 AFO [caderno 91557](https://www.tecconcursos.com.br/s/Q6VDu0) · 25 q · 40 min | Revisar Estágios da despesa (0% em 01/10) |
| Sáb 24 | S5 · 90 | #22 Penal [caderno 91644](https://www.tecconcursos.com.br/s/Q6Kv7s) · 18 q · 50 min + #19 Civil [caderno 92249](https://www.tecconcursos.com.br/s/Q6QGxL) · 25 q · 45 min | Discursiva vai para a semana seguinte |
| Dom 25 | — | Simulado FCC (80 q), correção e fechamento, como na grade | — |
| Seg 26 | S2 · 90 LTE gaúcha | — | Questões de ITCD e ICMS RS (o plano do dia já manda) |
| Seg 26 | S3 · 90 Cont. Avançada | #9 CTBGA C (Passivo e PL) [caderno 91607](https://www.tecconcursos.com.br/s/Q6JwEH) · 18 q · 40 min | Provisões CPC 25 (passivo; conteúdo novo de 23/10) |
| Seg 26 | S4 · 60 | #20 Estatística [caderno 90919](https://www.tecconcursos.com.br/s/Q6IIUI) · 15 q · 50 min | — |
| Seg 26 | S5 · 90 D. Tributário | #24 Reforma (EC 132) [caderno 91663](https://www.tecconcursos.com.br/s/Q6KvC3) · 22 q · 40 min · banca Geral | Legislação Tributária do CTN (conteúdo novo de 23/10) |

Desde 24/10 o [[Plano do dia]] lê esta agenda de [[Meta Guruja]] e mostra cada caderno no topo do slot; ao fechar uma atividade, acrescente o número em `feitas` lá. Se o sábado não couber, o que sobrar vai para o S1 de segunda ou toma a parte "cofre" de um slot, nunca o simulado de domingo. Cadernos de banca Geral (#24, #25) contam para a meta, mas não servem de amostra de estilo FCC.

- [x] **Não cabem** (~250 min, decidido em 24/10): RL (#6, #12) e Português (#10, #18) foram feitos; Estatística (#20) entrou na segunda, S4. ✅ 2026-10-24
- [x] Bizus de RL (#6 e #12) absorvidos em [[P1 - Raciocínio Lógico]] ✅ 2026-10-20. Falta a soma da PA, que veio como imagem: gerar o PDF do bizu #12 (favorito 📄).
- [x] Bizus de Estatística (#20) e Matemática Financeira (#16) absorvidos em [[P1 - Estatística]] e [[P2 - Matemática Financeira]] ✅ 2026-10-20. Falta transcrever do PDF do bizu #20 as fórmulas em imagem (médias, Czuber, King).
- [x] Bizus de Português (#1, #10, #18) absorvidos em [[P1 - Língua Portuguesa]] ✅ 2026-10-20. Os outros 18 bizus já têm cobertura de 80% ou mais no cofre (estimativa por palavras, otimista).

Os cadernos entram no `Diario` pelo `/importar-tec` no fechamento do dia, como sempre.

## Cuidados de fonte

- **RICMS-RS muda com frequência** (um decreto de abril/2026 já o alterou). Registrar a data do texto consolidado usado em cada nota.
- **Versões citadas pela FCC contam**: o edital de SP nomeia o Guia Prático da EFD v3.1.7 e o Manual da NF-e v7.0. Conferir a versão vigente na data do edital do RS.
- **Edital manda na data de corte da lei.** A FCC costuma fixar "legislação vigente até a data de publicação do edital"; ao sair o do RS, rever o que mudou desde então (LC 214/2025 e NBC TSP 07 → 37 são os candidatos óbvios).
- **Dado de vagas e salário não é oficial.** Não planejar nada sobre esses números.

## Rotina semanal fixa

1. **Domingo:** simulado, correção, fechamento; atualizar a coluna "Seu histórico" do [[SEFAZ RS|painel]] só se mudar de faixa.
2. **Diário:** S1 de 30 min (revisão ativa), registro das erradas no mesmo dia, `/importar-tec` só no fechamento (regra do cofre).
3. **Fim de cada fase:** revisar este plano. Se algum bloco travar por 2 semanas, trocar de método antes de aumentar horas.
