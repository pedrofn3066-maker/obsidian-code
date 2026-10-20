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

## Meta 1 do Guruja (20/10 a 27/10)

Captura em `inbox/guruja-meta-20261020-1648.md`: 25 atividades, 544 questões em cadernos do TEC, **18,7 h** de tempo ideal. Tudo pendente em 20/10; a Meta 2 entra em 27/10 (o Guruja tem "Adiar meta"). Os cadernos são FCC, exceto TI, Reforma e LTE ("Geral"). Método do Guruja: marcar todas as respostas e só então resolver o caderno inteiro.

A meta cobre pouco do que mais pesa: **não tem LTE gaúcha** (só o #25, ICMS na CF) e os blocos de Contabilidade parecem ser de Geral. Pelo painel, o buraco nº 1 (Contabilidade Avançada e Custos) e a LTE gaúcha continuam nos slots da grade, sem meta. Os números entre `#` são a ordem da lista do Guruja.

| Dia | Atividades da meta nos slots da grade |
| --- | --- |
| Ter 20 | S2 #25 ICMS na CF (40) · S3 #2 CTBGA A (40) · se der: S4 #19 Civil (45), S5 #8 TI [BD] (55) |
| Qua 21 | S3 #3 e #5 Direito Tributário A e B (80) · S4 #23 AFO e DF (40) · S5 #24 Reforma e #11 DTrib C (80) · S2 é LTE gaúcha, sem meta |
| Qui 22 | S2 #4 e #9 CTBGA B e C (80) · S4 #16 Mat. Financeira (45) · S5 #7 Auditoria A (50) · S3 é LTE gaúcha, sem meta |
| Sex 23 | S4 #1 Português (50) · S5 #17 TI [CD] (45) · S2 é LTE gaúcha |
| Sáb 24 | S2 #21 Custos (40) · S4 #14 Auditoria B (50) · S5 Discursiva |
| Dom 25 | Simulado FCC, como na grade (3 h) |
| Seg 26 | S4 #13 Constitucional (40) · S5 #15 Administrativo e #22 Penal (90) |

- [ ] **Não cabem** (~250 min): #6 e #12 (RL), #10 e #18 (Português) e #20 (Estatística). *Sugestão, decidir até 26/10:* fazer só o #1 de Português (a matéria é a nº 13 de 13 no ganho potencial, 85,8%) e adiar esses cinco para a Meta 2 ou "Adiar meta". 📅 2026-10-26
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
