---
materia: tecnologia da informação
tipo: caderno-de-erros
tags:
---
# 📉 Caderno de Erros: [[P2 - Tecnologia da Informação]]

> [!info] Regra de Ouro
> Copie apenas o estritamente necessário. O objetivo não é reescrever a aula, é registrar a "pegadinha" da banca e a lacuna do seu conhecimento.

---

## 🎯 Mapeamento de Pontos Cegos
- **Criptografia simétrica × assimétrica (14/10/2026, /aula, 3 de 3 errados):** trocou o número de chaves entre os tipos, montou a associação na ordem da lista e atribuiu confidencialidade à assinatura digital. Sempre conferir quantas chaves, e assinatura ≠ sigilo.
- **Controle físico × lógico depende do recurso protegido (13/10/2026, /aula):** tratou a classificação como etiqueta fixa por tecnologia. A mesma biometria é física na porta da sala e lógica para entrar no sistema.

---

## 💭 Dúvidas respondidas

*(Dúvidas tiradas com `/tirar-duvida`, com a questão e o apontamento. Uma por callout, agrupadas por dia: o dia mais novo fica no topo e cada dia é um bloco recolhível.)*

### 24/12

> [!calendar]- 📅 24/12/2026 (3 dúvidas · clique para expandir)
> > [!question]- 24/12 00:34 · Tecnologia da Informação · Treino de backup pela /slot S5 (estilo FGV, item ilustrativo, sem lastro de prova) — restaurar pelo diferencial exige o completo e o último diferencial
> > Um órgão faz backup completo no domingo e outro backup por dia, de segunda a sábado, sempre às 23h. O servidor Alfa usa o diferencial nos dias úteis; o servidor Beta, o incremental. Na quinta-feira, às 10h, os dois perdem todos os dados. Para restaurá-los até o último backup, é **correto** afirmar que serão necessários
> >
> > (A) em Alfa, o completo e os de segunda, terça e quarta; em Beta, o completo e o de quarta.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">em Alfa, apenas o de quarta; em Beta, o completo e os de segunda, terça e quarta.</mark>
> > (C) em Alfa e em Beta, o completo e os de segunda, terça e quarta.
> > (D) <mark style="background:#affad1">em Alfa, o completo e o de quarta; em Beta, o completo e os de segunda, terça e quarta.</mark>
> > (E) em Alfa e em Beta, o completo e o de quarta.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O diferencial guarda só o que mudou ==desde o último completo==. O de quarta reúne as mudanças de segunda a quarta, mas não contém a base de domingo. Por isso a restauração pede <span class="g-cond">o completo e o último diferencial</span>. **(B)** esquece o completo em Alfa; a parte de Beta estava certa.
> >
> > > [!example]- 🧩 Quadro
> > > | Tipo | Para restaurar |
> > > | --- | --- |
> > > | Diferencial | completo + último diferencial |
> > > | Incremental | completo + todos os incrementais, em ordem |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Achar que o último diferencial basta sozinho: ele dispensa os outros diferenciais, nunca o completo.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#BACKUP]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:479`
>
> > [!question]- 24/12 00:34 · Tecnologia da Informação · Treino de PMBOK 7 pela /slot S5 (estilo FGV, item ilustrativo, sem lastro de prova) — projeto influencia a estratégia e é influenciado por ela; não é operação
> > Uma Secretaria de Fazenda conduz projeto de cruzamento de dados sujeito a mudanças de diretriz política e à atuação do controle externo. À luz do **sistema de entrega de valor** do PMBOK 7, é correto afirmar que o projeto
> >
> > (A) se alinha à estratégia na autorização inicial, e depois disso segue o plano aprovado.
> > (B) <mark style="background:#affad1">integra um sistema de criação de valor, influenciando a estratégia e a governança e sendo influenciado por elas.</mark>
> > (C) preserva autonomia técnica diante das mudanças da organização, por ser temporário.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">deve ser conduzido como operação, dada a natureza contínua dos sistemas fiscais.</mark>
> > (E) deve priorizar a estabilidade do método, para neutralizar interferências externas.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O projeto é uma peça do ==sistema de entrega de valor==, ao lado de portfólios, programas, produtos e operações: influencia a estratégia e é influenciado por ela. **(D)** confunde projeto com operação. O sistema fiscal entregue pode ser contínuo, mas o projeto que o cria é <span class="g-cond">temporário</span>, com início e fim.
> >
> > > [!example]- 🧩 Quadro
> > > | | Projeto | Operação |
> > > | --- | --- | --- |
> > > | Duração | temporário | contínua |
> > > | Resultado | único | repetido |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > O produto contínuo não torna contínuo o projeto que o cria.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#O que mudou no PMBOK 7]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:1329` e `:1333` · Questoes/Pontos (2026-11-15 TECNOLOGIA DA INFORMAÇÃO, Q14)
>
> > [!question]- 24/12 00:34 · Tecnologia da Informação · Treino de PMBOK 7 pela /slot S5 (estilo FGV, item ilustrativo, sem lastro de prova) — abordagem, cadência e fases são do domínio abordagem de desenvolvimento e ciclo de vida
> > A equipe de um projeto decide que o escopo dos módulos legais será fixado no início, que os painéis serão construídos em iterações e que haverá entregas múltiplas, distribuídas em quatro fases. Essas decisões pertencem ao **domínio de desempenho**
> >
> > (A) <mark style="background:#affad1">abordagem de desenvolvimento e ciclo de vida.</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">planejamento.</mark>
> > (C) entrega.
> > (D) trabalho do projeto.
> > (E) medição.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O domínio ==abordagem de desenvolvimento e ciclo de vida== define <span class="g-cond">abordagem, cadência e fases</span>. No caso: escopo fixo mais iterações é abordagem híbrida, entregas múltiplas é cadência, quatro fases é ciclo de vida. **(B)** Planejamento cuida de estimativas, cronograma, orçamento, comunicação e aquisições.
> >
> > > [!example]- 🧩 Quadro
> > > | Domínio | Pergunta |
> > > | --- | --- |
> > > | Abordagem e ciclo de vida | de que jeito, em quantas entregas e fases? |
> > > | Planejamento | quanto custa, quanto dura, com que recursos? |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidência: este domínio já foi errado em 10/11, 29/11, 30/11 e 01/12. O verbo decidir no início puxa para Planejamento.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:1381-1382` · PDF (TI para SEFAZ-RS, aula 12, p. 90-109)

### 07/12

> [!calendar]- 📅 07/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 07/12 23:00 · Tecnologia da Informação · Treino de ICP-Brasil pela /slot S5 (estilo FGV, item ilustrativo, sem lastro de prova) — AC-Raiz é o ITI; A1 dura 1 ano e é gerado em software
> > Na ICP-Brasil, é **correto** afirmar que
> >
> > (A) <mark style="background:#affad1">a AC-Raiz é o ITI; o certificado dela é autoassinado, e ela certifica as ACs de nível imediatamente subsequente.</mark>
> > (B) a AC-Raiz emite certificados diretamente aos usuários finais.
> > (C) a AR emite o certificado depois da identificação presencial.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">o certificado A1 tem validade máxima de 5 anos e tem o par de chaves gerado em hardware.</mark>
> > (E) na Web of Trust, a confiança é hierárquica e centralizada numa raiz.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > A cadeia da ICP-Brasil é hierárquica: a ==AC-Raiz (ITI)== tem certificado autoassinado e certifica só as ACs do <span class="g-comp">nível imediatamente subsequente</span>. **(D)** mistura os tipos: o A1 é gerado em <span class="g-cond">software</span> e vale no máximo <span class="g-num">1 ano</span>; 5 anos em hardware é o A3.
> >
> > > [!example]- 🧩 Quadro
> > > | Tipo | Geração | Validade máxima |
> > > | --- | --- | --- |
> > > | A1 | software | 1 ano |
> > > | A2 | software | 2 anos |
> > > | A3 | hardware | 5 anos |
> > > | A4 | hardware | 6 anos |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A1 = 1 ano em software; o 5 anos em hardware é do A3.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Hash, certificado digital e ICP-Brasil: complementos]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:505` e `:511-514`

### 04/12

> [!calendar]- 📅 04/12/2026 (6 dúvidas · clique para expandir)
> > [!question]- 04/12 21:50 · Tecnologia da Informação · Treino de PCN, hot × cold site pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — cold site é inativo e tem pequeno intervalo de indisponibilidade
> > Num **cold site**, em comparação com o hot site,
> >
> > (A) <mark style="background:#affad1">há um pequeno intervalo de indisponibilidade: o tempo de "ligar" o ambiente inativo.</mark>
> > (B) os dois datacenters operam ativamente e compartilham recursos.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">não há indisponibilidade alguma na falha.</mark>
> > (D) a manutenção é obrigatória em toda organização.
> > (E) os testes são dispensados, porque o ambiente já está pronto.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O ==cold site== é um ambiente preparado, mas <span class="g-cond">inativo</span>: na falha há um ==pequeno intervalo de indisponibilidade==, o tempo de ligá-lo. Quem não tem indisponibilidade é o **hot site**, em que os dois datacenters operam ativamente. **(C)** descreveu o hot site.
> >
> > > [!example]- 🧩 Quadro
> > > | Site | Estado | Na falha |
> > > | --- | --- | --- |
> > > | Hot | os dois ativos, compartilhando recursos | sem perda de dados nem de disponibilidade |
> > > | Cold | preparado, mas inativo | pequeno intervalo de indisponibilidade |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Cold = frio = desligado: precisa esquentar (ligar) antes de assumir.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Gestão de Continuidade de Negócio (PCN)]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:534-535` · Estratégia, PCN, p. 4-5
>
> > [!question]- 04/12 21:50 · Tecnologia da Informação · Treino de PCN, subplanos pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — níveis originais de operação = Recuperação de Desastres
> > O subplano do PCN que planeja a volta da organização aos níveis originais de operação, depois de controlada a contingência e passada a crise, é o Plano de
> >
> > (A) Contingência.
> > (B) Administração de Crises.
> > (C) <mark style="background:#affad1">Recuperação de Desastres.</mark>
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">Continuidade Operacional.</mark>
> > (E) Gestão de Riscos.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > Os subplanos se separam pelo **momento**. Passada a crise, ==voltar aos níveis originais de operação== é a **Recuperação de Desastres**. A **Continuidade Operacional (D)** age durante a queda: restabelece os <span class="g-cond">principais ativos</span> o quanto antes (exemplo da nota: a internet que caiu), reduzindo o tempo parado.
> >
> > > [!example]- 🧩 Quadro
> > > | Subplano | Momento | Palavra-chave |
> > > | --- | --- | --- |
> > > | Contingência | tudo falhou | último caso, ação imediata |
> > > | Administração de Crises | antes, durante e depois | funções e responsabilidades |
> > > | Continuidade Operacional | durante a queda | principais ativos de volta |
> > > | Recuperação de Desastres | passada a crise | níveis originais de operação |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A FCC (DPE-AM 2017) descreveu os quatro planos e embaralhou os nomes; "níveis originais" era a Recuperação de Desastres.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Gestão de Continuidade de Negócio (PCN)]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:544-547` · Estratégia, PCN, p. 5, 24-26
>
> > [!question]- 04/12 21:50 · Tecnologia da Informação · Treino de backup diferencial pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — diferencial copia tudo desde o último completo
> > Uma Sefaz faz backup completo no domingo e diferencial de segunda a sábado. O diferencial de quarta copia
> >
> > (A) só o que mudou desde o diferencial de terça.
> > (B) todos os dados, alterados ou não.
> > (C) <mark style="background:#affad1">tudo o que mudou desde o backup completo de domingo.</mark>
> > (D) só o que mudou na própria quarta.
> > (E) apenas os arquivos marcados pelo incremental anterior.
> >
> > **Marquei:** 🟥  · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > O diferencial ==não marca as flags== dos arquivos copiados, então não reconhece os diferenciais anteriores e copia ==tudo o que mudou desde o último backup completo== (segunda, terça e quarta). **(A)** e **(D)** descrevem o incremental, que parte do backup anterior de qualquer tipo; **(B)** é o completo. Questão deixada em branco.
> >
> > > [!example]- 🧩 Quadro
> > > | Tipo | Copia | Marca a flag? |
> > > | --- | --- | --- |
> > > | Completo | tudo | sim |
> > > | Incremental | o que mudou desde o último backup (qualquer tipo) | sim |
> > > | Diferencial | o que mudou desde o último completo | não |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidente: o mesmo conceito já caiu em 3 lotes antes (1 erro). O diferencial cresce a cada dia até o próximo completo.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#BACKUP]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:343`
>
> > [!question]- 04/12 22:20 · Tecnologia da Informação · Treino de PCN, subplanos pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — internet caiu = Continuidade Operacional (reincidente, troca com Recuperação)
> > A conexão de internet de uma Sefaz caiu. O subplano do PCN que restabelece o quanto antes esse ativo principal, reduzindo o tempo de queda, é o Plano de
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">Recuperação de Desastres.</mark>
> > (B) Administração de Crises.
> > (C) Contingência.
> > (D) <mark style="background:#affad1">Continuidade Operacional.</mark>
> > (E) Gestão de Riscos.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Restabelecer os ==principais ativos== (o exemplo da própria nota é a internet que caiu), <span class="g-cond">reduzindo o tempo de queda</span>, é a **Continuidade Operacional**. A **Recuperação de Desastres (A)** age só **passada a crise**, para voltar aos níveis originais de operação. Na P5 você marcou Continuidade onde era Recuperação; agora fez o inverso: o par está trocado na memória.
> >
> > > [!example]- 🧩 Quadro
> > > | Subplano | Momento | Palavra-chave |
> > > | --- | --- | --- |
> > > | Continuidade Operacional | durante a queda | principais ativos de volta, já |
> > > | Recuperação de Desastres | passada a crise | níveis originais de operação |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidente (P5 e P6 de 04/12): Recuperação × Continuidade Operacional.
> >
> > > [!tip] 💡 Macete
> > > Continuidade = continuar agora (ativo principal). Recuperação = recuperar tudo depois (nível original).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Gestão de Continuidade de Negócio (PCN)]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:546-547` · Estratégia, PCN, p. 5
>
> > [!question]- 04/12 22:20 · Tecnologia da Informação · Treino de backup incremental × diferencial pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — incremental parte do último backup, não do completo
> > Completo no domingo e **incremental** de segunda a sábado. O incremental de quarta copia
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">tudo o que mudou desde o completo de domingo.</mark>
> > (B) todos os dados, alterados ou não.
> > (C) <mark style="background:#affad1">só o que mudou desde o incremental de terça.</mark>
> > (D) o mesmo que um diferencial de quarta.
> > (E) nada, porque o incremental só roda depois de um diferencial.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > O **incremental** marca as flags e ==acrescenta só o que mudou desde o backup anterior==, completo ou incremental: o de quarta leva só a mudança de quarta (desde o incremental de terça). **(A)** é a definição do **diferencial**, que não marca flag e copia tudo desde o <span class="g-cond">último completo</span>. Na P5 você deixou o diferencial em branco; agora deu ao incremental a regra do diferencial.
> >
> > > [!example]- 🧩 Quadro
> > > | Tipo | Ponto de partida | Tamanho ao longo da semana |
> > > | --- | --- | --- |
> > > | Incremental | último backup (qualquer) | pequeno, só o do dia |
> > > | Diferencial | último completo | cresce até o próximo completo |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidente (P5 e P6 de 04/12): incremental × diferencial trocados.
> >
> > > [!tip] 💡 Macete
> > > InCREMENTAL = incremento do dia anterior. DIFerencial = diferença desde o completo.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#BACKUP]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:343`
>
> > [!question]- 04/12 22:35 · Tecnologia da Informação · Treino de PCN, subplanos pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — crise acabou, voltar como antes = Recuperação de Desastres (3º erro do par)
> > O incêndio no datacenter foi controlado e a crise acabou. Agora a Sefaz planeja voltar a operar exatamente como antes. O subplano em uso é o Plano de
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">Continuidade Operacional.</mark>
> > (B) Contingência.
> > (C) <mark style="background:#affad1">Recuperação de Desastres.</mark>
> > (D) Administração de Crises.
> > (E) Gestão de Riscos.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > Os sinais "crise acabou" e "voltar como antes" são a definição literal da ==Recuperação de Desastres==: volta aos <span class="g-cond">níveis originais de operação</span>, depois de controlada a contingência e passada a crise. A **Continuidade Operacional (A)** age **durante** a queda, devolvendo um ativo principal. Na mesma bateria você acertou a associação dos quatro (item 3): o erro aparece quando a definição vem disfarçada de caso.
> >
> > > [!example]- 🧩 Quadro
> > > | Sinal no enunciado | Subplano |
> > > | --- | --- |
> > > | tudo falhou, ação imediata | Contingência |
> > > | quem faz o quê | Administração de Crises |
> > > | ativo principal caiu, voltar já | Continuidade Operacional |
> > > | crise passou, voltar ao normal | Recuperação de Desastres |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidente: 3º erro do par Recuperação × Continuidade Operacional em 04/12 (P5, P6, P7).
> >
> > > [!tip] 💡 Macete
> > > Pergunte: a crise já passou? Sim → Recuperação. Não, está caindo agora → Continuidade.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Gestão de Continuidade de Negócio (PCN)]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:546-547` · Estratégia, PCN, p. 5

### 02/12

> [!calendar]- 📅 02/12/2026 (2 dúvidas · clique para expandir)
> > [!question]- 02/12 05:18 · Tecnologia da Informação · Treino de criptografia pela /revisao (estilo FCC, item ilustrativo, sem lastro de prova) — chaves: simétrica n(n−1)/2, assimétrica 2n
> > Dez pessoas querem trocar mensagens sigilosas entre si, duas a duas. O número de chaves necessárias é
> >
> > (A) 10 na criptografia simétrica e 45 na assimétrica.
> > (B) 90 na simétrica e 20 na assimétrica.
> > (C) 45 na simétrica e 10 na assimétrica.
> > (D) <mark style="background:#affad1">45 na simétrica e 20 na assimétrica.</mark>
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">20 na simétrica e 45 na assimétrica.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Na ==simétrica== cada **par** de pessoas divide uma chave secreta própria: <span class="g-num">n(n−1)/2</span> = 10×9/2 = 45. Na ==assimétrica== cada **pessoa** tem um par (pública + privada): <span class="g-num">2n</span> = 20. A E inverteu as duas fórmulas: a explosão de chaves é problema da simétrica, não da assimétrica.
> >
> > > [!example]- 🧩 Quadro
> > > | | Simétrica | Assimétrica |
> > > | --- | --- | --- |
> > > | Chave pertence a | cada par de pessoas | cada pessoa (par pública + privada) |
> > > | Fórmula | n(n−1)/2 | 2n |
> > > | n = 10 | 45 | 20 |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A FCC dá os dois números certos em lados trocados. Reincidência: errou o mesmo ponto em 27/11.
> >
> > > [!tip] 💡 Macete
> > > Simétrica = segredo de casal (uma chave por par); assimétrica = cada um com o seu chaveiro de duas chaves.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Criptografia: algoritmos, garantias e sentido das chaves]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:454 (tabela simétrica × assimétrica)
>
> > [!question]- 02/12 05:27 · Tecnologia da Informação · Treino de criptografia pela /revisao (estilo FCC, item ilustrativo, sem lastro de prova) — assimétrica: par de chaves por pessoa, 2n
> > Na criptografia assimétrica,
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">uma única chave secreta, dividida por cada par de usuários, serve para cifrar e decifrar.</mark>
> > (B) <mark style="background:#affad1">cada usuário tem um par de chaves, uma pública e uma privada, e um grupo de n usuários precisa de 2n chaves.</mark>
> > (C) um grupo de n usuários precisa de n(n−1)/2 chaves.
> > (D) o principal problema é distribuir as chaves, porque a chave pública exige um canal seguro.
> > (E) a cifragem é mais rápida que na simétrica e as chaves são menores.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > Na ==assimétrica== cada usuário tem o seu **par** de chaves (pública + privada), daí <span class="g-num">2n</span> chaves no grupo. A A descreve a ==simétrica==: uma chave secreta única por par de usuários, que dá n(n−1)/2. É a mesma inversão da rodada anterior (R3): o que pertence ao par de pessoas é a simétrica; o que pertence a cada pessoa é a assimétrica.
> >
> > > [!example]- 🧩 Quadro
> > > | | Simétrica | Assimétrica |
> > > | --- | --- | --- |
> > > | Chaves | uma só, para cifrar e decifrar | par pública + privada |
> > > | Dona da chave | cada par de pessoas | cada pessoa |
> > > | Grupo de n | n(n−1)/2 | 2n |
> > > | Velocidade | mais rápida | mais lenta, chaves maiores |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidência no mesmo dia (R3 e R4) e em 27/11: a confusão é sempre de quem é a chave, se do par ou da pessoa.
> >
> > > [!tip] 💡 Macete
> > > Simétrica = segredo de casal (uma chave por par); assimétrica = cada um com seu chaveiro de duas chaves.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Criptografia: algoritmos, garantias e sentido das chaves]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:451-454 (tabela simétrica × assimétrica)

### 01/12

> [!calendar]- 📅 01/12/2026 (1 dúvida · clique para expandir)
> > [!question]- 01/12 05:17 · Tecnologia da Informação · Treino de Gestão de Projetos (PMBOK 7) pela /revisao S1 (estilo FCC, item ilustrativo, sem lastro de prova) — domínio abordagem de desenvolvimento e ciclo de vida
> > A respeito do domínio de desempenho **abordagem de desenvolvimento e ciclo de vida** do PMBOK 7, assinale a alternativa **incorreta**.
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">Define a abordagem do projeto, que pode ser preditiva, adaptativa ou híbrida.</mark>
> > (B) Define a cadência de entrega, que pode ser única, múltipla, periódica ou contínua.
> > (C) Organiza o projeto em fases, que podem ser sequenciais ou superpostas.
> > (D) <mark style="background:#affad1">Define as métricas e as linhas de base usadas para avaliar o desempenho do projeto.</mark>
> > (E) Relaciona a escolha da abordagem ao grau de incerteza e de volatilidade dos requisitos.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O domínio trata da ==abordagem== (preditiva, adaptativa, híbrida), da ==cadência== de entrega e das ==fases== do ciclo de vida. Métricas e linhas de base são do domínio ==Medição== — a **(D)** é a afirmação **incorreta**. Você marcou **(A)**, que é uma afirmação correta: o comando pedia a incorreta.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Trocar os domínios: medição (métricas, linha de base) × abordagem (cadência, fases).
> >
> > > [!tip] 💡 Macete
> > > A PEPA: abordagem, cadência e fases no 4º domínio; métricas e linha de base na Medição.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:1168` (Medição: `:1172`)

### 30/11

> [!calendar]- 📅 30/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 30/11 19:14 · Tecnologia da Informação · Treino de PMBOK 7 — 8 domínios de desempenho pela /revisao (estilo FCC, item ilustrativo, sem lastro de prova) — abordagem de desenvolvimento define abordagem, cadência e fases; medição trata de métricas
> > No PMBOK 7ª edição, assinale a alternativa que define **corretamente** o objeto do domínio de desempenho **Abordagem de desenvolvimento e ciclo de vida**.
> >
> > (A) Organização e coordenação iniciais e contínuas, abrangendo estimativas, cronograma, orçamento com reservas e mudanças.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Avaliação do desempenho do projeto e adoção de ações corretivas com base em métricas, linhas de base e painéis de controle.</mark>
> > (C) Processos, gerenciamento de recursos físicos, aquisições, lições aprendidas e balanceamento das restrições do projeto.
> > (D) <mark style="background:#affad1">Definição da abordagem (preditiva, adaptativa ou híbrida), da cadência de entregas e das fases do projeto.</mark>
> > (E) Escopo e qualidade esperados, envolvendo requisitos, estrutura analítica do projeto (EAP) e definição de pronto.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O domínio **Abordagem de desenvolvimento e ciclo de vida** trata de ==abordagem (preditiva, adaptativa ou híbrida), cadência de entregas e fases== do projeto. **(B)** descreve o domínio da **Medição** (métricas, linhas de base e painéis de controle). (A) é Planejamento; (C) é Trabalho do projeto; (E) é Entrega.
> >
> > > [!example]- 🧩 Quadro
> > > | Domínio (PMBOK 7) | Objeto |
> > > | --- | --- |
> > > | **Abordagem de desenvolvimento e ciclo de vida** | Abordagem (preditiva/adaptativa/híbrida), cadência e fases |
> > > | **Medição** | Métricas, linha de base, dashboard e ações para manter desempenho |
> > > | **Planejamento** | Estimativas, cronograma, orçamento e reservas |
> > > | **Trabalho do projeto** | Processos, recursos físicos, aquisições, lições aprendidas |
> > > | **Entrega** | Escopo, qualidade, requisitos, EAP e DoD |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidência (errou em 29/11): trocar o domínio Abordagem de desenvolvimento e ciclo de vida pelo domínio da Medição (métricas e linha de base).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:1168-1172`

### 29/11

> [!calendar]- 📅 29/11/2026 (2 dúvidas · clique para expandir)
> > [!question]- 29/11 18:28 · Tecnologia da Informação · Treino de criptografia pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — simétrica n(n−1)/2; assimétrica 2n
> > Dez pessoas querem se comunicar aos pares, com sigilo. O número de chaves necessárias é:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">45 na assimétrica e 20 na simétrica.</mark>
> > (B) 20 nas duas.
> > (C) 10 na assimétrica e 45 na simétrica.
> > (D) <mark style="background:#affad1">45 na simétrica e 20 na assimétrica.</mark>
> > (E) 90 na simétrica e 10 na assimétrica.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Na ==simétrica== cada **par** de pessoas precisa de uma chave secreta própria: <span class="g-num">n(n−1)/2</span> = 10×9/2 = 45. Na ==assimétrica== cada **pessoa** tem um par (pública + privada): <span class="g-num">2n</span> = 20. A marcada inverteu as duas fórmulas: a conta que cresce rápido (quadrática) é a da simétrica, por isso ela é difícil com muitos usuários.
> >
> > > [!example]- 🧩 Quadro
> > > | Tipo | Chave por | Fórmula | n = 10 |
> > > | --- | --- | --- | --- |
> > > | Simétrica | par de pessoas | n(n−1)/2 | 45 |
> > > | Assimétrica | pessoa (pública + privada) | 2n | 20 |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidência: o erro de 7 dias atrás também foi nesta contagem; desta vez as fórmulas saíram trocadas.
> >
> > > [!tip] 💡 Macete
> > > Simétrica conta PARES (aperto de mão); assimétrica conta PESSOAS (cada uma com 2 chaves).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Criptografia: algoritmos, garantias e sentido das chaves]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:454
>
> > [!question]- 29/11 19:14 · Tecnologia da Informação · Treino de PMBOK 7, domínios de desempenho pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — preditivo/adaptativo/híbrido e cadência de entrega são do domínio Abordagem e ciclo de vida
> > O domínio que trata de escolher entre o modelo preditivo, o adaptativo ou o híbrido, e de definir se haverá entrega única, múltiplas entregas ou entrega contínua, é o domínio de:
> >
> > (A) Planejamento.
> > (B) Entrega.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">Trabalho do projeto.</mark>
> > (D) Medição.
> > (E) <mark style="background:#affad1">Abordagem de desenvolvimento e ciclo de vida.</mark>
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > O domínio ==Abordagem de desenvolvimento e ciclo de vida== cuida de <span class="g-comp">abordagem, cadência e fases</span>: escolhe entre preditiva, adaptativa ou híbrida e define a cadência (<span class="g-cond">entrega única, múltiplas, periódicas ou contínua</span>). O Trabalho do projeto, marcado, trata de processos, recursos físicos, aquisições e aprendizado (lean, retrospectivas, lições aprendidas).
> >
> > > [!example]- 🧩 Quadro
> > > | Domínio | Palavra-chave |
> > > | --- | --- |
> > > | Abordagem e ciclo de vida | preditiva/adaptativa/híbrida; cadência de entrega; fases |
> > > | Trabalho do projeto | processos, recursos físicos, aquisições, lições aprendidas |
> > > | Entrega | escopo, qualidade, DoD |
> > > | Medição | métrica, linha de base |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Entrega única ou contínua" puxa para Entrega ou Trabalho do projeto, mas é cadência, do domínio Abordagem.
> >
> > > [!tip] 💡 Macete
> > > Abordagem = COMO e QUANDO entregar (modelo + cadência + fases).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:1168

### 27/11

> [!calendar]- 📅 27/11/2026 (11 dúvidas · clique para expandir)
> > [!question]- 27/11 05:35 · Tecnologia da Informação · Treino de criptografia (número de chaves) pela /revisao (estilo FCC, item ilustrativo, sem lastro de prova) — assimétrica: 2n chaves, um par por pessoa
> > Num grupo de 10 pessoas, cada par precisa se comunicar com sigilo. O número de chaves necessário com criptografia simétrica e com assimétrica é, respectivamente:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">45 e 10</mark>
> > (B) <mark style="background:#affad1">45 e 20</mark>
> > (C) 90 e 20
> > (D) 100 e 20
> > (E) 20 e 45
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > Na ==assimétrica cada pessoa tem um par== (pública + privada): são <span class="g-num">2n</span> chaves, 20 para 10 pessoas. A A contou uma chave por pessoa, esquecendo que o par tem duas. Na simétrica cada dupla divide uma chave: <span class="g-num">n(n−1)/2</span> = 45.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca oferece n (uma chave por pessoa) para a assimétrica; o par conta duas.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Criptografia: algoritmos, garantias e sentido das chaves]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:454
>
> > [!question]- 27/11 14:58 · Tecnologia da Informação · Treino de papéis em governança de TI e segurança da informação pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — gestor da informação define as autorizações; administrador de sistemas implementa
> > Na Secretaria da Fazenda, uma nova equipe de analistas passará a usar o sistema de cobrança. O chefe da equipe pediu permissões de leitura e escrita, o setor de infraestrutura espera instruções para configurar os perfis e a auditoria vai conferir a conformidade depois. Segundo os papéis que costumam aparecer em frameworks de governança de TI e segurança da informação, quem deve definir e gerenciar essas autorizações de acesso lógico é o
> >
> > (A) gestor do usuário, que supervisiona a equipe e decide as permissões que ela vai receber.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">administrador de sistemas, que configura os sistemas e decide os perfis de acesso de cada usuário.</mark>
> > (C) custodiante do recurso, que protege servidores e bancos de dados e gerencia o acesso lógico a eles.
> > (D) <mark style="background:#affad1">gestor da informação, que define e gerencia as autorizações de acesso, alinhadas à política de segurança.</mark>
> > (E) auditor de segurança, que verifica a conformidade das autorizações e as define quando ainda não existem.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Quem **define e gerencia** as autorizações de acesso lógico é o ==gestor da informação==, alinhado à política de segurança. O ==administrador de sistemas== só **implementa** o que o gestor definiu. A alternativa B troca "implementar" por "decidir".
> > > Os outros papéis ficam assim: gestor do usuário supervisiona e pede mudanças, custodiante protege fisicamente os recursos, e auditor verifica a conformidade.
> >
> > > [!example]- 🧩 Quadro
> > > | Ator | O que faz com o acesso |
> > > | --- | --- |
> > > | Gestor da Informação | define e gerencia |
> > > | Administrador de Sistemas | implementa o que foi definido |
> > > | Gestor do Usuário | pode pedir alteração, não decide |
> > > | Auditor de Segurança | verifica a conformidade |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca põe o administrador como quem "decide os perfis". Quem decide é o gestor da informação, e o administrador executa.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Conceitos de Governança de TI]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:1043; MATERIAS/P2 - Tecnologia da Informação.md:1048
>
> > [!question]- 27/11 14:58 · Tecnologia da Informação · Treino de ISO/IEC 27002:2022, organização dos controles pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — 4 temas de controles: organizacionais, pessoal, físicos e tecnológicos
> > Ao montar o plano de controles do SGSI de um órgão fazendário com base na ISO/IEC 27002:2022, a equipe precisa agrupar os controles segundo os temas que a própria norma adota. Os controles da norma estão organizados em
> >
> > (A) quatro temas: controles organizacionais, de pessoal, físicos e de continuidade.
> > (B) <mark style="background:#affad1">quatro temas: controles organizacionais, de pessoal, físicos e tecnológicos.</mark>
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">três temas: controles preventivos, detectivos e corretivos.</mark>
> > (D) três temas: controles de confidencialidade, de integridade e de disponibilidade.
> > (E) quatro temas: controles de identificar, proteger, detectar e responder.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > A ISO 27002:2022 agrupa os controles em ==4 temas==: **organizacionais, de pessoal, físicos e tecnológicos**. Preventivo, detectivo e corretivo descrevem o **efeito** do controle sobre a ameaça (tipos), e não os temas. A alternativa C troca temas por tipos e ainda diz 3 em vez de 4.
> >
> > > [!example]- 🧩 Quadro
> > > | Classificação | Itens |
> > > | --- | --- |
> > > | Temas (4) | organizacionais, pessoal, físicos, tecnológicos |
> > > | Tipos | preventivo, detectivo, corretivo |
> > > | Propriedades | confidencialidade, integridade, disponibilidade |
> > > | Segurança cibernética | identificar, proteger, detectar, responder |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A nota traz 4 listas seguidas no mesmo bloco, e a banca troca o rótulo de uma pela lista de outra.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:1058
>
> > [!question]- 27/11 14:58 · Tecnologia da Informação · Treino de ISO/IEC 27002:2022, propriedades de segurança da informação pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — propriedades são confidencialidade, integridade e disponibilidade
> > Na ISO/IEC 27002:2022, os controles se relacionam, entre outras classificações, com as propriedades de segurança da informação e com os conceitos de segurança cibernética. São propriedades de segurança da informação:
> >
> > (A) identificar, proteger, detectar e responder.
> > (B) organização, pessoal, ambiente físico e tecnologia.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">preventividade, detecção e correção.</mark>
> > (D) confidencialidade, integridade e proteção.
> > (E) <mark style="background:#affad1">confidencialidade, integridade e disponibilidade.</mark>
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > As ==propriedades== de segurança da informação são **confidencialidade, integridade e disponibilidade**. A alternativa C lista os ==tipos de controle== (preventivo, detectivo, corretivo), que é outra classificação. As alternativas A e B também são de outras listas: A é segurança cibernética e B são os temas.
> >
> > > [!example]- 🧩 Quadro
> > > | Lista | Itens |
> > > | --- | --- |
> > > | Propriedades | confidencialidade, integridade, disponibilidade |
> > > | Tipos | preventivo, detectivo, corretivo |
> > > | Temas | organizacional, pessoal, físico, tecnológico |
> > > | Cibernética | identificar, proteger, detectar, responder |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Reincidência: no item 3 você também marcou C, que era a lista dos tipos de controle.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:1066
>
> > [!question]- 27/11 14:58 · Tecnologia da Informação · Treino de ISO 27001 × 27002 pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — controles da 27002 ficam no Anexo da 27001
> > Um órgão estadual que implementa um Sistema de Gestão de Segurança da Informação (SGSI) segundo a ISO/IEC 27001 passou a consultar também a ISO/IEC 27002. A relação entre as duas normas está **corretamente** descrita em:
> >
> > (A) A ISO/IEC 27002 substitui a ISO/IEC 27001 como norma que estabelece o SGSI, no apoio à implementação do órgão.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Os controles da ISO/IEC 27001 são referenciados no Anexo da ISO/IEC 27002, para apoio à implementação do SGSI.</mark>
> > (C) <mark style="background:#affad1">Os controles da ISO/IEC 27002 são referenciados no Anexo da ISO/IEC 27001, para apoio à implementação do SGSI.</mark>
> > (D) Os controles da ISO/IEC 27002 limitam-se aos corretivos, aplicados ao SGSI somente depois da ocorrência do incidente.
> > (E) A ISO/IEC 27002 trata apenas dos controles tecnológicos, deixando os demais controles do SGSI para a ISO/IEC 27001.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > A ==27001== é a norma que estabelece o SGSI. A ==27002== é o guia de controles, e esses controles são referenciados no ==Anexo da 27001==. A alternativa B troca o sentido da relação. A 27002 não substitui a 27001, e ela não trata só de controles tecnológicos: são 4 grupos (organizacionais, pessoas, físicos e tecnológicos).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca inverte quem referencia quem.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:1059
>
> > [!question]- 27/11 14:58 · Tecnologia da Informação · Treino de OWASP: Injection × Broken Access Control pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — dado do usuário sem validação é Injection
> > Num teste de segurança do portal do contribuinte, verificou-se que o campo de busca por inscrição estadual enviava o texto digitado direto para a consulta ao banco de dados, sem nenhuma validação. Com isso, o testador conseguiu alterar o comando executado no banco. Na classificação de riscos da OWASP, essa falha corresponde a
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">Broken Access Control, caracterizada por permitir ações que exigem login sem que o login tenha sido feito.</mark>
> > (B) Identification and Authentication Failures, caracterizada por permitir ataques de força bruta.
> > (C) Cryptographic Failures, caracterizada por transmitir dados sensíveis, como senhas, em claro.
> > (D) <mark style="background:#affad1">Injection, caracterizada por usar dados inseridos pelo usuário sem validação, como no SQL Injection.</mark>
> > (E) Broken Access Control, caracterizada por usar dados inseridos pelo usuário sem validação.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Na lista da OWASP do cofre, cada categoria tem uma marca. ==Injection== é usar dados inseridos pelo usuário sem validação (SQL e Command Injection). ==Broken Access Control== é permitir ações que exigem login sem login. O caso traz um texto digitado indo direto ao banco, então é Injection. A alternativa A descreve certo o Broken Access Control, mas ele não é o que o caso mostra.
> >
> > > [!example]- 🧩 Quadro
> > > | Categoria | Marca |
> > > | --- | --- |
> > > | Injection | dado sem validação |
> > > | Broken Access Control | ação sem login |
> > > | Cryptographic Failures | senha em claro |
> > > | Identification and Authentication Failures | força bruta |
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:1082
>
> > [!question]- 27/11 14:58 · Tecnologia da Informação · Treino de ITIL 4: utilidade × garantia pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — utilidade = o que faz; garantia = como funciona
> > Uma Secretaria da Fazenda contrata um serviço de emissão de nota fiscal eletrônica com três requisitos: (1) calcular automaticamente o imposto destacado na nota; (2) ficar disponível 99,9% do mês; (3) suportar os picos de acesso dos últimos dias do mês sem lentidão. À luz dos conceitos de utilidade e garantia da ITIL 4, está **correto** afirmar:
> >
> > (A) O cálculo automático do imposto é garantia, porque expressa a adequação do serviço ao uso pelo consumidor.
> > (B) <mark style="background:#affad1">O cálculo automático do imposto é utilidade, e o suporte aos picos de acesso é garantia, ligada à adequação ao uso.</mark>
> > (C) A disponibilidade de 99,9% é utilidade, porque descreve o que o serviço faz pelo consumidor.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">O suporte aos picos de acesso é utilidade, porque representa a adequação do serviço ao seu propósito.</mark>
> > (E) Disponibilidade e capacidade são utilidade, e a garantia se limita aos requisitos de segurança e continuidade.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > ==Utilidade== é o que o serviço faz e se adequa ao propósito. ==Garantia== é como o serviço funciona e se adequa ao uso: disponibilidade, capacidade, segurança e continuidade. Calcular o imposto é função do serviço, então é utilidade. 99,9% de disponibilidade e suporte a picos (capacidade) são garantia. A alternativa D põe capacidade na utilidade.
> >
> > > [!example]- 🧩 Quadro
> > > | | Utilidade | Garantia |
> > > | --- | --- | --- |
> > > | Frase | o que faz | como funciona |
> > > | Adequação | propósito | uso |
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Conceitos-chave de gerenciamento de serviços]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:1259
>
> > [!question]- 27/11 14:58 · Tecnologia da Informação · Treino de ITIL 4: Sistema de Valor de Serviço pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — SVS contém a CVS e as práticas, não o inverso
> > Considere as afirmações sobre o Sistema de Valor de Serviço (SVS) da ITIL 4:
> > I. O SVS tem entre seus componentes a cadeia de valor de serviço e as práticas de gerenciamento.
> > II. A cadeia de valor de serviço é composta pelas práticas de gerenciamento e pelo próprio SVS.
> > III. As entradas do SVS são a oportunidade e a demanda, e a sua saída é o valor.
> > Está **correto** o que se afirma em
> >
> > (A) <mark style="background:#affad1">I e III, apenas.</mark>
> > (B) I, apenas.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">II e III, apenas.</mark>
> > (D) I e II, apenas.
> > (E) I, II e III.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O ==SVS== é o sistema inteiro. Dentro dele ficam princípios orientadores, governança, ==cadeia de valor de serviço==, práticas e melhoria contínua.
> > > A CVS tem 6 atividades (engajar, planejar, projeto e transição, obter/construir, entregar e suportar, melhorar). Ela não é "composta pelas práticas e pelo SVS".
> > > A intuição de que a cadeia de valor é a mais abrangente estava invertida. Quem abrange tudo é o SVS, que tem entradas (oportunidade e demanda) e saída (valor).
> > > A alternativa C erra ao tornar o item II verdadeiro.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca inverte a relação de continência: a CVS fica como "composta por" práticas e SVS.
> >
> > > [!tip] 💡 Macete
> > > Caixas uma dentro da outra: SVS > CVS e práticas.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Sistema de Valor de Serviço (SVS)]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:1338
>
> > [!question]- 27/11 15:34 · Tecnologia da Informação · Treino de Atores de governança de TI e acesso lógico pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — Gestor da informação decide o acesso; gestor do usuário só solicita
> > Um auditor fiscal recém-lotado na fiscalização do ICMS precisa acessar o sistema de escrituração da Secretaria da Fazenda. O chefe imediato dele encaminha o pedido. A equipe de infraestrutura configura o perfil no sistema. Meses depois, a área de segurança examina as permissões concedidas. Considerando os papéis citados em frameworks de governança de TI e segurança da informação, como o COBIT e a ISO/IEC 27001, a decisão de conceder ou não esse acesso lógico cabe ao
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">gestor do usuário, que supervisiona as atividades do auditor e decide sobre as permissões de acesso concedidas a ele.</mark>
> > (B) auditor de segurança, que verifica a conformidade das permissões e define as autorizações de acesso lógico do sistema.
> > (C) administrador de sistemas, que configura o perfil no sistema e define as autorizações de acesso lógico aplicáveis.
> > (D) custodiante do recurso, que responde pela proteção de servidores e bancos de dados e gerencia o acesso lógico a eles.
> > (E) <mark style="background:#affad1">gestor da informação, que define e gerencia as autorizações de acesso lógico de acordo com as políticas de segurança.</mark>
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > Quem ==define e gerencia as autorizações de acesso lógico== é o gestor da informação. O gestor do usuário supervisiona e pode pedir mudanças, mas não decide. O administrador de sistemas só implementa o que foi definido, o auditor só verifica, e o custodiante cuida da proteção física e não gerencia acesso lógico.
> >
> > > [!example]- 🧩 Quadro
> > > | Ator | Papel no acesso |
> > > |---|---|
> > > | Gestor da informação | decide |
> > > | Gestor do usuário | solicita |
> > > | Administrador de sistemas | implementa |
> > > | Auditor de segurança | verifica |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > O chefe imediato parece quem autoriza, mas quem autoriza é o dono da informação.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Conceitos de Governança de TI]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:1043
>
> > [!question]- 27/11 15:34 · Tecnologia da Informação · Treino de Listas associadas aos controles da ISO/IEC 27002 pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — Tipos de controle × propriedades × conceitos cibernéticos
> > Num treinamento sobre a ISO/IEC 27002:2022, um auditor fiscal anotou três afirmações sobre as listas que a norma associa aos controles:
> > I. As propriedades de segurança da informação são a confidencialidade, a integridade e a disponibilidade.
> > II. Preventivo, detectivo e corretivo são as propriedades de segurança da informação às quais cada controle se vincula.
> > III. Identificar, proteger, detectar e responder são conceitos de segurança cibernética, que formam uma lista à parte das propriedades de segurança da informação.
> > Está **correto** o que se afirma em
> >
> > (A) I, apenas.
> > (B) I e II, apenas.
> > (C) <mark style="background:#affad1">I e III, apenas.</mark>
> > (D) II e III, apenas.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">I, II e III.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > A norma traz três listas separadas. Tipos de controle: preventivo, detectivo e corretivo. Propriedades de segurança: confidencialidade, integridade e disponibilidade. Conceitos de segurança cibernética: identificar, proteger, detectar e responder. A afirmação II põe a lista de tipos no lugar das propriedades, por isso está errada.
> >
> > > [!example]- 🧩 Quadro
> > > | Lista | Itens |
> > > |---|---|
> > > | Tipos de controle | preventivo, detectivo, corretivo |
> > > | Propriedades | confidencialidade, integridade, disponibilidade |
> > > | Cibernética | identificar, proteger, detectar, responder |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca embaralha o rótulo de uma lista com os itens de outra.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:1061
>
> > [!question]- 27/11 15:34 · Tecnologia da Informação · Treino de Relação entre ISO/IEC 27001 e 27002 pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — Controles da 27002 no Anexo da 27001; 4 grupos, não só tecnológicos
> > A Receita Estadual decidiu implantar um Sistema de Gestão de Segurança da Informação (SGSI) com base na ISO/IEC 27001 e, para escolher os controles que vai adotar, consultará também a ISO/IEC 27002. Sobre a relação entre essas normas, assinale a alternativa **correta**.
> >
> > (A) <mark style="background:#affad1">Os controles da ISO/IEC 27002 são referenciados no Anexo da ISO/IEC 27001 para apoiar a implementação do SGSI.</mark>
> > (B) Os controles da ISO/IEC 27001 são referenciados no Anexo da ISO/IEC 27002 para apoiar a implementação do SGSI.
> > (C) Os controles da ISO/IEC 27002 são referenciados no Anexo da ISO/IEC 27005, que substitui a 27001 como modelo de SGSI.
> > (D) Os controles da ISO/IEC 27002 substituem a ISO/IEC 27001 na implementação do SGSI e dispensam o Anexo desta.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">Os controles da ISO/IEC 27002 são referenciados no Anexo da ISO/IEC 27001, mas abrangem só controles tecnológicos.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Os controles da ISO 27002 são ==referenciados no Anexo da ISO 27001== para apoiar o SGSI. A 27002 tem quatro grupos: organizacionais, de pessoal, físicos e tecnológicos. A alternativa E começa certa, mas "só controles tecnológicos" é falso.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Alternativa com a primeira metade certa e a segunda restringindo o conteúdo ("só"). Leia até o fim.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:1059

### 26/11

> [!calendar]- 📅 26/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 26/11 10:29 · Tecnologia da Informação · Treino de custo da qualidade no PMBOK 7 pela /revisao (estilo FCC, item ilustrativo, sem lastro de prova) — verificação e auditoria da qualidade são avaliação, custo da conformidade
> > O gerente de um projeto contabiliza os gastos com auditorias da qualidade e com a verificação das entregas antes de enviá-las ao cliente. No PMBOK 7, esses gastos são custos da qualidade de:
> >
> > (A) prevenção, classificados como custo da não conformidade.
> > (B) falha interna, classificados como custo da não conformidade.
> > (C) falha externa, classificados como custo da conformidade.
> > (D) <mark style="background:#affad1">avaliação, classificados como custo da conformidade.</mark>
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">prevenção, classificados como custo da conformidade, porque evitam defeitos.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O custo da qualidade tem dois lados: **conformidade** (gastar para dar certo) e **não conformidade** (pagar porque deu errado). Na conformidade, ==prevenção== **evita** o defeito (requisitos, planejamento, treinamento) e ==avaliação== **mede e monitora** (<span class="g-cond">verificação, auditorias da qualidade</span>, avaliação de fornecedores). **(E)** acertou o lado (conformidade), mas trocou a categoria: auditar e verificar não evita defeito, **detecta**.
> >
> > > [!example]- 🧩 Quadro
> > > | Categoria | Lado | Verbo |
> > > | --- | --- | --- |
> > > | prevenção | conformidade | evitar (treinar, planejar) |
> > > | avaliação | conformidade | medir (verificar, auditar) |
> > > | falha interna | não conformidade | antes do cliente (retrabalho, sucata) |
> > > | falha externa | não conformidade | depois da entrega (devolução, reputação) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A FCC (CGM-SP 2025) também deu a avaliação como gabarito, trocando prevenção e falhas nos distratores.
> >
> > > [!tip] 💡 Macete
> > > Auditor não conserta nem previne: auditor **avalia**.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:1194-1195` · PMBOK 7 (aula 12, p. 118-121)

### 20/11

> [!calendar]- 📅 20/11/2026 (3 dúvidas · clique para expandir)
> > [!question]- 20/11 17:58 · Tecnologia da Informação · Treino de COBIT 2019, fatores de projeto pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — probabilidade × impacto de cenários = perfil de risco
> > Ao desenhar o sistema de governança pelo COBIT 2019, a equipe avalia a probabilidade e o impacto de categorias de cenários de risco de I&T. Esse fator de projeto é o:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">cenário de ameaças.</mark>
> > (B) problemas relacionados à I&T.
> > (C) requisitos de conformidade.
> > (D) <mark style="background:#affad1">perfil de risco.</mark>
> > (E) papel da TI.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Os dois fatores falam de risco, mas medem coisas diferentes. O ==perfil de risco== reúne as <span class="g-cond">categorias de cenários de risco</span>, avaliadas por <span class="g-cond">probabilidade × impacto</span>. O ==cenário de ameaças== é só uma régua de duas posições: <span class="g-num">normal × alto</span>. **(A)** caiu no nome parecido: viu "cenários" e escolheu "cenário de ameaças".
> >
> > > [!example]- 🧩 Quadro
> > > | Fator | O que mede | Opções |
> > > | --- | --- | --- |
> > > | Perfil de risco | categorias de cenários de risco | probabilidade × impacto |
> > > | Cenário de ameaças | ambiente de ameaças | normal × alto |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A palavra "cenários" no enunciado puxa para "cenário de ameaças". Reincidência: o mesmo par errado em 10/11.
> >
> > > [!tip] 💡 Macete
> > > Probabilidade × impacto = risco = perfil. Ameaça só tem dois níveis.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Componentes, áreas de foco e fatores de projeto]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:1489-1491`
>
> > [!question]- 20/11 17:58 · Tecnologia da Informação · Treino de BPMN, tipos de tarefa pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — automática, sem humano, duas engrenagens = tarefa de serviço
> > No BPMN, a tarefa executada automaticamente, sem intervenção humana, representada por duas engrenagens sobrepostas, é a tarefa:
> >
> > (A) de usuário.
> > (B) manual.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">de execução de script.</mark>
> > (D) de regra de negócio.
> > (E) <mark style="background:#affad1">de serviço.</mark>
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 E
> >
> > > [!success] ✅ Resposta — E
> > > O critério é ==quem executa==. A tarefa ==de serviço== roda <span class="g-cond">sem intervenção humana</span>, e o ícone são duas engrenagens. A ==de execução de script== segue um roteiro (*checklist*), e a ==de usuário== é feita por uma pessoa com apoio de sistema. **(C)** associou "automático" a script.
> >
> > > [!example]- 🧩 Quadro
> > > | Tarefa | Quem executa |
> > > | --- | --- |
> > > | De serviço | sistema, sem humano (duas engrenagens) |
> > > | De usuário | pessoa com auxílio de sistema |
> > > | Manual | pessoa sem sistema |
> > > | De script | roteiro a seguir (checklist) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Automático" puxa para script; no BPMN, o automático sem humano é a tarefa de serviço (FCC, Infraero 2011).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#2. Elementos do BPMN: eventos, atividades e gateways]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:961-967`
>
> > [!question]- 20/11 18:06 · Tecnologia da Informação · Treino de tecnologias de BPM pela /slot S5 (estilo FCC, item ilustrativo, sem lastro de prova) — monitorar em tempo real e alertar = BAM; BPA é modelagem
> > A tecnologia de BPM que monitora o desempenho em tempo real e emite alertas de não conformidade é o:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">BPA.</mark>
> > (B) <mark style="background:#affad1">BAM.</mark>
> > (C) BRMS.
> > (D) EA.
> > (E) Repository.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O ==BAM== (*Business Activity Monitoring*) <span class="g-cond">monitora o desempenho em tempo real e emite alertas</span>; o "M" é de monitoramento. O ==BPA== (*Business Process Analysis*) é ferramenta de <span class="g-cond">modelagem</span>, junto com o EA e o repository. **(A)** trocou monitorar por modelar.
> >
> > > [!example]- 🧩 Quadro
> > > | Sigla | Faz |
> > > | --- | --- |
> > > | BPA, EA, Repository | modelagem |
> > > | BRMS | regras de negócio |
> > > | BPMS | um pouco de tudo, inclusive simulação |
> > > | BAM | monitoramento em tempo real e alertas |
> >
> > > [!tip] 💡 Macete
> > > BAM = Monitoring: o M é de monitorar; BPA = Analysis: desenha e analisa o modelo.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#7. Organização e Tecnologias de BPM]]
> > > **Fonte:** `MATERIAS/P2 - Tecnologia da Informação.md:831-839`

### 15/11

> [!calendar]- 📅 15/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 15/11 18:15 · Tecnologia da Informação · Treino de Criptografia pela /aula (estilo FCC, item ilustrativo, sem lastro de prova) — segurança depende de força do algoritmo, sigilo e comprimento da chave; algoritmo é público
> > Segundo os fundamentos da criptografia moderna, a segurança de um sistema criptográfico depende
> >
> > (A) do sigilo do algoritmo, já que um algoritmo público pode ser estudado e quebrado pelo atacante.
> > (B) <mark style="background:#affad1">da força do algoritmo, do sigilo da chave e do comprimento da chave, podendo os detalhes do algoritmo ser públicos.</mark>
> > (C) apenas do comprimento da chave, sendo irrelevante a força do algoritmo, desde que ele seja público.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">do sigilo tanto do algoritmo quanto da chave, conforme o princípio de Kerckhoff.</mark>
> > (E) da troca obrigatória da chave a cada período fixo, independentemente do tamanho dela.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O segredo mora só na ==chave==; o algoritmo é ==público== e pode (deve) ser conhecido. A segurança depende de três fatores: a <span class="g-cond">força do algoritmo</span>, o <span class="g-cond">sigilo da chave</span> e o <span class="g-cond">comprimento da chave</span>. A D inverte Kerckhoff: o princípio diz justamente que o algoritmo NÃO precisa ser secreto (a FCC TRT-19 2011 cobrou com o distrator "tanto os algoritmos quanto as chaves devem ser secretos").
> >
> > > [!example]- 🧩 Quadro
> > > | Fator | Pode ser público? |
> > > | --- | --- |
> > > | força do algoritmo | sim (o algoritmo é público) |
> > > | sigilo da chave | não: a chave secreta/privada não pode vazar |
> > > | comprimento da chave | sim (tamanho é conhecido; chave curta é frágil) |
> > > | detalhes de implementação do algoritmo | sim, irrelevantes para a segurança |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Pôr o nome de Kerckhoff numa alternativa que diz o contrário dele (algoritmo secreto).
> >
> > > [!tip] 💡 Macete
> > > Kerckhoff: cadeado de modelo conhecido, só a chave é segredo.
> >
> > > [!quote]- 📜 Texto literal — Estratégia, Segurança da Informação, p. 35
> > > Existem três fatores que influenciam a segurança de um sistema criptográfico: (1) a força computacional de seu algoritmo; (2) o sigilo da chave; (3) e o comprimento da chave. Por outro lado, os detalhes de implementação do algoritmo são irrelevantes, podendo (na verdade, devendo) ser públicos.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Criptografia: algoritmos, garantias e sentido das chaves]]
> > > **Fonte:** MATERIAS/P2 - Tecnologia da Informação.md:376 e :457 · PDF (1. Segurança da Informação, p. 34-36)

### 13/11

> [!calendar]- 📅 13/11/2026 (4 dúvidas · clique para expandir)
> > [!question]- 13/11 17:50 · Tecnologia da Informação · Revisão de PMBOK 7 pela /slot S5 P8 (estilo FCC, item ilustrativo, sem lastro de prova) — princípio vem no imperativo (conduta); Planejamento, Medição e Entrega são domínios (reincidente de 10/11)
> > No Guia PMBOK 7ª edição, contém **apenas princípios** de gerenciamento de projetos:
> >
> > (A) Partes interessadas; Equipe; Incerteza.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Planejamento; Medição; Entrega.</mark>
> > (C) <mark style="background:#affad1">Navegue pela complexidade; Otimize as respostas aos riscos; Demonstre comportamentos de liderança.</mark>
> > (D) Abordagem de desenvolvimento e ciclo de vida; Trabalho do projeto; Medição.
> > (E) Equidade; Responsabilidade; Respeito; Honestidade.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > ==Princípio== é ==conduta==: frase no ==imperativo== ("navegue", "otimize", "demonstre"). ==Domínio== é ==área de foco==: substantivo ("Planejamento", "Medição", "Entrega"). A, B e D só têm domínios (os oito da PEPA que ENTREGOU uma MEDIDA INCERTA); E são os ==quatro valores== (ERRHO), que não são princípios.
> >
> > > [!example]- 🧩 Quadro
> > > | Peça | Forma | Exemplos |
> > > | --- | --- | --- |
> > > | valor (4) | substantivo ético | equidade, responsabilidade, respeito, honestidade |
> > > | princípio (12) | imperativo, conduta | navegue pela complexidade; otimize as respostas aos riscos |
> > > | domínio (8) | área de foco | planejamento, medição, entrega, incerteza |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Partes interessadas, equipe e valor aparecem nos dois lados (princípios 2, 3 e 4; domínios Partes interessadas e Equipe): o que decide é a forma da frase, não o tema.
> >
> > > [!quote]- 📜 Texto literal
> > > Estratégia, PMBOK 7, aula 12: "9. Navegue pela complexidade;" (lista dos 12 princípios) · "A PEPA trabalhou, mas ENTREGOU uma MEDIDA INCERTA" (Partes interessadas, Equipe, Planejamento, Abordagem de desenvolvimento e ciclo de vida, Trabalho do projeto, Entrega, Medição, Incerteza).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Valores e os 12 princípios]] (`MATERIAS/P2 - Tecnologia da Informação.md:1155`)
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1134-1155, 1161` · `.vault-meta/pdf-md/12. PMBOK 7.md:378`
>
> > [!question]- 13/11 15:04 · Tecnologia da Informação · Treino de ITIL 4 pela /slot S5 P3 (estilo FCC, item ilustrativo, sem lastro de prova) — mudança padrão é a pré-autorizada de baixo risco; "agendada" descreve a normal
> > Na prática de controle de mudanças da ITIL 4, a mudança pré-autorizada, de baixo risco e documentada é a mudança
> >
> > (A) <mark style="background:#affad1">padrão.</mark>
> > (B) normal.
> > (C) emergencial.
> > (D) organizacional.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">agendada.</mark>
> >
> > **Marquei:** 🟥 E (dúvida com a A) · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > São ==três tipos== de mudança. A ==padrão== é a ==pré-autorizada==, de ==baixo risco== e documentada: não precisa de autorização adicional. A ==normal== é a que segue o fluxo completo: ==agendada==, avaliada e autorizada. A ==emergencial== fica fora do cronograma e tem a autorização ==acelerada==. "Agendada" não é tipo; é a marca da ==normal==, e por isso não serve para a pré-autorizada.
> >
> > > [!example]- 🧩 Quadro
> > > | Tipo | Como chega | Autorização |
> > > | --- | --- | --- |
> > > | padrão | pré-autorizada, baixo risco, documentada | dispensa autorização adicional |
> > > | normal | agendada | avaliada e autorizada no fluxo completo |
> > > | emergencial | fora do cronograma | acelerada |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A FCC (TRT-18 2022) pôs "Agendada – Não agendada – Pré-autorizada" ao lado de "Normal – Emergencial – Padrão": os adjetivos descrevem os tipos, mas não são os nomes deles.
> >
> > > [!quote]- 📜 Texto literal
> > > Estratégia, ITIL 4, p. 144-145 (FCC TRT-18): "III. [...] É uma mudança que estava pré-autorizada, sendo de baixo risco, documentada e não necessitava de autorização adicional." · "III. Atualizar o sistema operacional [...] - Tipo Padrão (Pré-autorizada)"; "I. [...] - Tipo Normal (Agendada)".
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#As 34 práticas de gerenciamento]] (`MATERIAS/P2 - Tecnologia da Informação.md:1396`)
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1396` · `.vault-meta/pdf-md/13. ITIL 4.md:5529-5546` (Estratégia, "TI para SEFAZ-RS", aula 13, p. 144-145)
>
> > [!question]- 13/11 14:35 · Tecnologia da Informação · Treino de ITIL 4 pela /slot S5 P1 (estilo FCC, item ilustrativo, sem lastro de prova) — utilidade é o que o serviço faz (propósito); garantia, como funciona (uso)
> > Sobre utilidade e garantia na ITIL 4, está correto afirmar:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">Utilidade é a adequação ao uso; garantia, a adequação ao propósito.</mark>
> > (B) <mark style="background:#affad1">Utilidade resume "o que o serviço faz" e indica se ele é adequado ao propósito.</mark>
> > (C) Garantia resume "o que o serviço faz" e consiste em remover restrições do consumidor.
> > (D) Disponibilidade, capacidade e segurança são aspectos da utilidade do serviço.
> > (E) Garantia é a funcionalidade oferecida para atender a uma necessidade em particular.
> >
> > **Marquei:** 🟥 A (chute) · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > ==Utilidade== é a ==funcionalidade==: ==o que o serviço faz==, e por ela se vê se ele é ==adequado ao propósito== (serve para quê). ==Garantia== é ==como o serviço funciona== (disponibilidade, capacidade, segurança, continuidade), e por ela se vê se ele é ==adequado ao uso==. A alternativa A inverte os dois pares.
> >
> > > [!example]- 🧩 Quadro
> > > | | Utilidade | Garantia |
> > > | --- | --- | --- |
> > > | em uma frase | o que o serviço faz | como o serviço funciona |
> > > | adequado ao | propósito | uso |
> > > | conteúdo | suporte ao desempenho ou remoção de restrições | requisitos acordados: disponibilidade, capacidade, segurança, continuidade |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Trocar "adequado ao propósito" e "adequado ao uso" entre utilidade e garantia; é o erro clássico que a lupa da nota já aponta.
> >
> > > [!quote]- 📜 Texto literal
> > > Estratégia, ITIL 4, p. 6: "Utilidade consiste na funcionalidade oferecida por um produto ou serviço para atender a uma necessidade em particular. A utilidade pode ser resumida como 'o que o serviço faz' e pode ser usada para determinar se ele é 'adequado ao propósito'. [...] Já Garantia consiste na confirmação de que um produto ou serviço atenderá aos requisitos acordados. A garantia pode ser resumida como 'o modo como o serviço funciona' e pode ser usada para determinar se ele é 'adequado ao uso'."
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Conceitos-chave de gerenciamento de serviços]] (`MATERIAS/P2 - Tecnologia da Informação.md:1254-1258`)
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1254-1258` · `.vault-meta/pdf-md/13. ITIL 4.md:283-295` (Estratégia, "TI para SEFAZ-RS", aula 13, p. 6)
>
> > [!question]- 13/11 14:35 · Tecnologia da Informação · Treino de ITIL 4 pela /slot S5 P1 (estilo FCC, item ilustrativo, sem lastro de prova) — o SVS contém a CVS e as práticas, não o inverso; entradas oportunidade e demanda, saída valor
> > Sobre o Sistema de Valor de Serviço (SVS) da ITIL 4, está correto:
> >
> > (A) <mark style="background:#affad1">As entradas do SVS são a oportunidade e a demanda, e sua saída é o valor.</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">A cadeia de valor de serviço contém o SVS e as práticas de gerenciamento.</mark>
> > (C) Toda demanda que entra no SVS é necessariamente atendida pela organização.
> > (D) As entradas do SVS são produtos e serviços, e sua saída é a demanda.
> > (E) Os princípios orientadores valem só nas circunstâncias que a governança define.
> >
> > **Marquei:** 🟥 B (chute) · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O ==SVS é a caixa grande==: recebe ==oportunidade e demanda== e entrega ==valor==. Dentro dele ficam os princípios orientadores, a governança, a ==cadeia de valor de serviço (CVS)==, as ==práticas== e a melhoria contínua. A alternativa B põe a caixa pequena (CVS) por fora da grande; é a mesma inversão que o CESPE usou na SEFAZ-CE 2021.
> >
> > > [!example]- 🧩 Quadro
> > > | Peça | Onde fica | O que é |
> > > | --- | --- | --- |
> > > | SVS | o sistema todo | entradas oportunidade e demanda → saída valor |
> > > | CVS | dentro do SVS | 6 atividades: engajar, planejar, projeto e transição, obter/construir, entregar e suportar, melhorar |
> > > | práticas | dentro do SVS | 34 conjuntos de recursos organizacionais |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Inverter a relação de continência (a CVS "composta por práticas e pelo SVS"): CESPE, SEFAZ-CE 2021, item errado.
> >
> > > [!quote]- 📜 Texto literal
> > > Nota (resumo do PDF): "Entradas: oportunidade [...] e demanda [...]. Nem toda oportunidade é explorada e nem toda demanda é atendida. Componentes: princípios orientadores, governança, cadeia de valor de serviço, práticas e melhoria contínua. Saída: valor." · PDF, comentário de questão: "A Cadeia de Valor de Serviço é um componente do Sistema de Valor de Serviço (SVS) da ITIL 4 [...]".
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Sistema de Valor de Serviço (SVS)]] (`MATERIAS/P2 - Tecnologia da Informação.md:1297-1300, 1335`)
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1297-1300, 1335` · `.vault-meta/pdf-md/13. ITIL 4.md:4223` (Estratégia, "TI para SEFAZ-RS", aula 13, p. 13-15, 22)

### 10/11

> [!calendar]- 📅 10/11/2026 (8 dúvidas · clique para expandir)
> > [!question]- 10/11 13:13 · Tecnologia da Informação · Treino de COBIT 2019 pela /caderno CD5 (estilo FCC, item ilustrativo, sem lastro de prova) — perfil de risco reúne os cenários de risco; cenário de ameaças é só normal × alto
> > No COBIT 2019, o fator de projeto que reúne as categorias de cenários de risco ligados à I&T a que a empresa está exposta, avaliadas por probabilidade e impacto, é o
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">cenário de ameaças.</mark>
> > (B) requisitos de conformidade.
> > (C) <mark style="background:#affad1">perfil de risco.</mark>
> > (D) problemas relacionados à I&T.
> > (E) papel da TI.
> >
> > **Marquei:** 🟥 A (chute) · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > O ==perfil de risco== é o fator que olha para ==dentro==: quais ==categorias de cenários de risco== de I&T a empresa enfrenta, medidas por ==probabilidade × impacto==. O ==cenário de ameaças== olha o ==ambiente== em que ela opera e tem só duas opções: ==normal== ou ==alto==. A palavra "ameaça" puxa para a A, mas o enunciado descreve o perfil de risco.
> >
> > > [!example]- 🧩 Quadro
> > > | Fator de projeto | Opções |
> > > | --- | --- |
> > > | perfil de risco | categorias de cenários de risco (probabilidade × impacto) |
> > > | cenário de ameaças | normal × alto |
> > > | requisitos de conformidade | baixo, normal, alto |
> > > | problemas relacionados à I&T | pontos de dor (severidade 1 a 3) |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Descrever o perfil de risco e chamar de cenário de ameaças (a FCC já usou Risk Profile e Threat Landscape como distratores um do outro no TRT-18 2022).
> >
> > > [!quote]- 📜 Texto literal
> > > Nota (resumo do PDF): "Perfil de risco | categorias de cenários de risco (probabilidade × impacto)"; "Cenário de ameaças | normal × alto".
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Componentes, áreas de foco e fatores de projeto]] (`MATERIAS/P2 - Tecnologia da Informação.md:1483-1485`) · caderno C02 TINFO SGE do Guruja
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1483-1485` (Estratégia, "TI para SEFAZ-RS", aula 14, COBIT 2019, p. 15-27; sem texto oficial da ISACA no cofre)
>
> > [!question]- 10/11 13:13 · Tecnologia da Informação · Treino de COBIT 2019 pela /caderno CD5 (estilo FCC, item ilustrativo, sem lastro de prova) — áreas de foco não são os domínios: nuvem, privacidade e DevOps, em número ilimitado
> > Sobre as áreas de foco do COBIT 2019, é correto afirmar:
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">São exatamente cinco e coincidem com os domínios EDM, APO, BAI, DSS e MEA.</mark>
> > (B) Restringem-se a temas de segurança cibernética.
> > (C) Seu número é fixado em 40, um para cada objetivo de governança e gestão.
> > (D) <mark style="background:#affad1">Computação em nuvem, privacidade e DevOps são exemplos, e cada uma pode ser tratada por um conjunto de objetivos de governança e gestão e seus componentes.</mark>
> > (E) Substituem os fatores de projeto na personalização do sistema de governança.
> >
> > **Marquei:** 🟥 A (chute) · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > ==Área de foco== é um ==tema== de governança (PMEs, segurança cibernética, transformação digital, ==nuvem, privacidade, DevOps==) que se trata com ==um conjunto de objetivos e componentes==. Não é domínio: os ==domínios são 5 e fixos== (EDM, APO, BAI, DSS, MEA); as áreas de foco são em número ==virtualmente ilimitado==, e é isso que torna o COBIT aberto.
> >
> > > [!example]- 🧩 Quadro
> > > | | Domínios | Áreas de foco |
> > > | --- | --- | --- |
> > > | quantos | 5, fixos | virtualmente ilimitadas |
> > > | o que são | agrupam os 40 objetivos | temas (nuvem, privacidade, DevOps) |
> > > | como se usam | modelo de referência | tratadas por conjunto de objetivos e componentes |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Confundir a lista fixa (5 domínios, 40 objetivos) com a lista aberta (áreas de foco).
> >
> > > [!quote]- 📜 Texto literal
> > > Nota (resumo do PDF): "Áreas de foco: temas de governança tratáveis por um conjunto de objetivos e componentes. Exemplos: [...] computação em nuvem, privacidade e DevOps. O número é virtualmente ilimitado, o que torna o COBIT aberto (CESPE, SEFAZ-AL 2021)."
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Componentes, áreas de foco e fatores de projeto]] (`MATERIAS/P2 - Tecnologia da Informação.md:1475`) · caderno C02 TINFO SGE do Guruja
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1475` (Estratégia, "TI para SEFAZ-RS", aula 14, COBIT 2019, p. 15-27; sem texto oficial da ISACA no cofre)
>
> > [!question]- 10/11 13:19 · Tecnologia da Informação · Treino de COBIT 2019 pela /caderno CD6 (estilo FCC, item ilustrativo, sem lastro de prova) — objetivos de governança só no EDM; BAI é gestão
> > No COBIT 2019, os objetivos de governança estão agrupados no domínio
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">Construir, Adquirir e Implementar (BAI).</mark>
> > (B) Alinhar, Planejar e Organizar (APO).
> > (C) Entregar, Servir e Suportar (DSS).
> > (D) <mark style="background:#affad1">Avaliar, Dirigir e Monitorar (EDM).</mark>
> > (E) Monitorar, Avaliar e Analisar (MEA).
> >
> > **Marquei:** 🟥 A (chute) · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > Dos 5 domínios, ==só o EDM (Avaliar, Dirigir e Monitorar) é de governança==, a cargo da diretoria: avalia, ==define a direção== e monitora. Os outros quatro são ==gestão==: APO planeja, ==BAI constrói e adquire==, DSS entrega e suporta, MEA monitora o desempenho. O BAI (A) é justamente a troca da questão original (CEBRASPE, CNPq 2024).
> >
> > > [!example]- 🧩 Quadro
> > > | Domínio | Lado | Objetivos |
> > > | --- | --- | --- |
> > > | EDM | governança | 5 |
> > > | APO | gestão | 14 |
> > > | BAI | gestão | 11 |
> > > | DSS | gestão | 6 |
> > > | MEA | gestão | 4 |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Pôr os objetivos de governança num domínio de gestão (BAI) ou chamar o MEA de governança porque ele "monitora".
> >
> > > [!quote]- 📜 Texto literal
> > > Nota (resumo do PDF): "São 40 objetivos de governança e gestão em 5 domínios [...] Só o EDM é de governança, a cargo da diretoria; os outros quatro são de gestão."
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Os 5 domínios e os 40 objetivos]] (`MATERIAS/P2 - Tecnologia da Informação.md:1518-1522`) · caderno C02 TINFO SGE do Guruja, Q19
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1518-1526` (Estratégia, "TI para SEFAZ-RS", aula 14, COBIT 2019, p. 31-43; sem texto oficial da ISACA no cofre)
>
> > [!question]- 10/11 13:35 · Tecnologia da Informação · Treino de COBIT 2019 pela /caderno CD9 (estilo FCC, item ilustrativo, sem lastro de prova) — "alinhado a grandes padrões" é princípio da estrutura, não do sistema
> > Entre os princípios do sistema de governança do COBIT 2019, está o de
> >
> > (A) manter um sistema de governança estático e estável.
> > (B) concentrar-se nas funções do departamento de TI.
> > (C) <mark style="background:#affad1">distinguir governança de gestão.</mark>
> > (D) unificar governança e gestão num modelo único.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">estar alinhado a grandes padrões do mercado.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > O COBIT 2019 tem ==dois grupos de princípios==. Os ==3 da estrutura (framework)== falam do próprio modelo: ==baseado em modelo conceitual, aberto e flexível, alinhado a grandes padrões==. Os ==6 do sistema== falam da empresa: valor às partes interessadas, abordagem holística, sistema dinâmico, ==distinção entre governança e gestão==, adaptado às necessidades e ponta a ponta. A E é verdadeira sobre o COBIT, mas é princípio da ==estrutura==, não do sistema. A, B e D são antônimos de princípios do sistema.
> >
> > > [!example]- 🧩 Quadro
> > > | Estrutura (3) | Sistema (6) |
> > > | --- | --- |
> > > | modelo conceitual | valor às partes interessadas |
> > > | aberto e flexível | abordagem holística |
> > > | alinhado a grandes padrões | dinâmico |
> > > | | distinção governança × gestão |
> > > | | adaptado às necessidades |
> > > | | ponta a ponta |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Oferecer um princípio verdadeiro do outro grupo (estrutura no lugar de sistema) junto com antônimos óbvios.
> >
> > > [!quote]- 📜 Texto literal
> > > Nota (resumo do PDF): "Princípios da estrutura (framework) de governança, 3: baseado em um modelo conceitual; aberto e flexível; alinhado a grandes padrões. Princípios do sistema de governança, 6: fornecer valor para as partes interessadas; abordagem holística; sistema de governança dinâmico; distinção entre governança e gestão; adaptado às necessidades da empresa; sistema de governança de ponta a ponta."
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Princípios: estrutura × sistema de governança]] (`MATERIAS/P2 - Tecnologia da Informação.md:1436-1445`) · caderno C02 TINFO SGE do Guruja, Q15 (volta)
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1434-1452` (Estratégia, "TI para SEFAZ-RS", aula 14, COBIT 2019, p. 8-12; sem texto oficial da ISACA no cofre)
>
> > [!question]- 10/11 16:42 · Tecnologia da Informação · Treino de PMBOK 7 pela /caderno CD10 (estilo FCC, item ilustrativo, sem lastro de prova) — sistema de entrega de valor: portfólios, programas, projetos, produtos e operações
> > Segundo o PMBOK 7ª edição, podem fazer parte do sistema de entrega de valor:
> >
> > (A) supervisão, controle e avaliação de valor.
> > (B) <mark style="background:#affad1">portfólios, programas, projetos, produtos e operações.</mark>
> > (C) iniciação, planejamento, execução, monitoramento e encerramento.
> > (D) as dez áreas de conhecimento da edição anterior.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">os doze princípios do gerenciamento de projetos.</mark>
> >
> > **Marquei:** 🟥 E (chute) · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O ==sistema de entrega de valor== é o conjunto de ==atividades estratégicas para construir, sustentar ou promover a organização==, e o que entra nele são as ==iniciativas que geram valor==: ==portfólios, programas, projetos, produtos e operações==. Os doze princípios (E) orientam o ==comportamento== de quem gerencia, não são componentes. Supervisão e controle (A) são funções da ==governança==; os grupos de processos (C) e as dez áreas (D) são da ==edição anterior==.
> >
> > > [!example]- 🧩 Quadro
> > > | Conceito do PMBOK 7 | O que é |
> > > | --- | --- |
> > > | sistema de entrega de valor | portfólios, programas, projetos, produtos, operações |
> > > | princípios (12) | como se comportar |
> > > | domínios (8) | onde se concentra o trabalho |
> > > | governança | supervisão, controle, decisão |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Trocar os componentes (iniciativas) por funções de governança ou por outros blocos do PMBOK (princípios, áreas, grupos de processos).
> >
> > > [!quote]- 📜 Texto literal
> > > Nota (resumo do PDF): "Sistema de entrega de valor | atividades estratégicas para construir, sustentar ou promover a organização; portfólios, programas, projetos, produtos e operações podem fazer parte dele".
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#O que mudou no PMBOK 7]] (`MATERIAS/P2 - Tecnologia da Informação.md:1120`) · caderno C02 TINFO SGE do Guruja, Q6
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1113-1122` (Estratégia, "TI para SEFAZ-RS", aula 12, PMBOK 7, p. 155-156; sem texto oficial do PMI no cofre)
>
> > [!question]- 10/11 16:58 · Tecnologia da Informação · Treino de PMBOK 7 pela /caderno CD12 (estilo FCC, item ilustrativo, sem lastro de prova) — abordagem de desenvolvimento e ciclo de vida trata de abordagem, cadência e fases (não de métricas)
> > O domínio de desempenho da abordagem de desenvolvimento e do ciclo de vida trata de
> >
> > (A) estimativas, orçamento e reservas de contingência.
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">métricas, linhas de base e indicadores de desempenho.</mark>
> > (C) cultura e ambiente para uma equipe de alto desempenho.
> > (D) <mark style="background:#affad1">abordagem (preditiva, adaptativa ou híbrida), cadência das entregas e fases do projeto.</mark>
> > (E) escopo, requisitos e custo da qualidade.
> >
> > **Marquei:** 🟥 B (chute) · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O domínio diz ==como o projeto vai ser tocado==: a ==abordagem== (preditiva, adaptativa ou híbrida), a ==cadência== das entregas (única, múltiplas, periódicas, contínua) e as ==fases==. ==Métricas e linhas de base== (B) são do domínio da ==medição==; estimativas e reservas (A), do planejamento; cultura (C), da equipe; escopo e qualidade (E), da entrega.
> >
> > > [!example]- 🧩 Quadro
> > > | Domínio | Do que trata |
> > > | --- | --- |
> > > | abordagem de desenvolvimento e ciclo de vida | abordagem (preditiva, adaptativa, híbrida), cadência, fases |
> > > | medição | métricas, linha de base, dashboard, KPIs |
> > > | planejamento | estimativas, cronograma, orçamento e reservas |
> > > | entrega | escopo, requisitos, qualidade |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Trocar as atribuições entre domínios vizinhos: aqui, ciclo de vida recebeu as de medição (e, no item seguinte do mesmo lote, o inverso).
> >
> > > [!quote]- 📜 Texto literal
> > > Nota (resumo do PDF): "Abordagem de desenvolvimento e ciclo de vida | abordagem, cadência e fases | preditiva [...], adaptativa [...], híbrida; cadência: entrega única, múltiplas, periódicas, contínua".
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] (`MATERIAS/P2 - Tecnologia da Informação.md:1168`) · caderno C02 TINFO SGE do Guruja · par trocado com o item vizinho do mesmo lote (CD12)
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1159-1175` (Estratégia, "TI para SEFAZ-RS", aula 12, PMBOK 7, p. 90-124; sem texto oficial do PMI no cofre)
>
> > [!question]- 10/11 16:58 · Tecnologia da Informação · Treino de PMBOK 7 pela /caderno CD12 (estilo FCC, item ilustrativo, sem lastro de prova) — comparar com a linha de base é do domínio da medição
> > No PMBOK 7ª edição, comparar o desempenho com as linhas de base de escopo, cronograma e custo, para mensurar e controlar a execução, é trabalho do domínio de
> >
> > (A) partes interessadas.
> > (B) equipe.
> > (C) <mark style="background:#affad1">medição.</mark>
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">abordagem de desenvolvimento e ciclo de vida.</mark>
> > (E) trabalho do projeto.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > Quem ==avalia o desempenho e age para mantê-lo== é a ==medição==: ==métricas, linha de base==, painel de controle e KPIs *leading* e *lagging*. A ==linha de base== é a referência contra a qual se compara o realizado. O ciclo de vida (D) escolhe a abordagem e a cadência; não mede.
> >
> > > [!example]- 🧩 Quadro
> > > | Domínio | Do que trata |
> > > | --- | --- |
> > > | abordagem de desenvolvimento e ciclo de vida | abordagem (preditiva, adaptativa, híbrida), cadência, fases |
> > > | medição | métricas, linha de base, dashboard, KPIs |
> > > | planejamento | estimativas, cronograma, orçamento e reservas |
> > > | entrega | escopo, requisitos, qualidade |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Associar "controlar a execução" ao ciclo de vida, porque a execução é uma fase.
> >
> > > [!quote]- 📜 Texto literal
> > > Nota (resumo do PDF): "Medição | avaliar o desempenho e agir para mantê-lo | métrica, linha de base, painel de controle (dashboard); KPIs leading e lagging".
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] (`MATERIAS/P2 - Tecnologia da Informação.md:1172`) · caderno C02 TINFO SGE do Guruja · par trocado com o item vizinho do mesmo lote (CD12)
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1159-1175` (Estratégia, "TI para SEFAZ-RS", aula 12, PMBOK 7, p. 90-124; sem texto oficial do PMI no cofre)
>
> > [!question]- 10/11 17:07 · Tecnologia da Informação · Treino de PMBOK 7 pela /caderno CD13 (estilo FCC, item ilustrativo, sem lastro de prova) — medição e incerteza são domínios; stewardship e liderança são princípios
> > São dois dos doze princípios do gerenciamento de projetos no PMBOK 7ª edição:
> >
> > (A) planejamento e entrega.
> > (B) equipe e ciclo de vida.
> > (C) <mark style="background:#affad1">ser um administrador diligente, respeitoso e atencioso (stewardship) e demonstrar comportamentos de liderança.</mark>
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">medição e incerteza.</mark>
> > (E) trabalho do projeto e medição.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > ==Princípio é conduta==, uma frase no ==imperativo== ("seja um administrador diligente", "demonstre liderança", "navegue pela complexidade"). ==Domínio é área de foco==, um ==substantivo== (medição, incerteza, planejamento, entrega, equipe). Todas as alternativas erradas listam só domínios. O risco tem os dois lados: =="otimize as respostas aos riscos"== é princípio; =="incerteza"== é domínio.
> >
> > > [!example]- 🧩 Quadro
> > > | Tema | Princípio (conduta) | Domínio (área) |
> > > | --- | --- | --- |
> > > | risco | otimize as respostas aos riscos | incerteza |
> > > | partes interessadas | envolva-se de fato com elas | partes interessadas |
> > > | equipe | crie um ambiente colaborativo | equipe |
> > > | gestão | seja um administrador diligente; demonstre liderança | — |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Oferecer pares de domínios como se fossem princípios. Teste da forma: imperativo = princípio; substantivo = domínio.
> >
> > > [!quote]- 📜 Texto literal
> > > Nota (resumo do PDF): princípios "1 Seja um administrador diligente, respeitoso e atencioso [...] 6 Demonstre comportamentos de liderança [...] 10 Otimize as respostas aos riscos"; domínios "Partes interessadas, Equipe, Abordagem de desenvolvimento e ciclo de vida, Planejamento, Trabalho do projeto, Entrega, Medição, Incerteza".
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Valores e os 12 princípios]] (`MATERIAS/P2 - Tecnologia da Informação.md:1136` e `:1141`, mais a lupa princípio × domínio) · [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] · caderno C02 TINFO SGE do Guruja, Q7
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:1131-1175` (Estratégia, "TI para SEFAZ-RS", aula 12, PMBOK 7, p. 34 e 84-128; sem texto oficial do PMI no cofre)

### 06/11

> [!calendar]- 📅 06/11/2026 (6 dúvidas · clique para expandir)
> > [!question]- 06/11 21:00 · Tecnologia da Informação · Treino de backup (estilo FCC, item ilustrativo, sem lastro de prova) — diferencial copia tudo desde o último completo
> > Item inventado para treino (não é de prova real): no plano de backup, a cópia do tipo **diferencial** grava
> > - (A) <span style="color:#e03131">apenas os dados alterados desde o último backup de qualquer tipo, marcando-os como já copiados.</span>
> > - (B) todos os dados, tenham sido alterados ou não.
> > - (C) <span style="color:#2f9e44">todos os dados alterados desde o último backup completo, ainda que já tenha sido feito outro diferencial depois dele.</span>
> > - (D) apenas os dados alterados desde o último backup diferencial.
> > - (E) somente os dados que o backup incremental anterior deixou de copiar.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> > **Obs.:** marquei com `?` (chute). Dei ao diferencial a descrição do incremental, que copia só desde o último backup de qualquer tipo e marca o que copiou. Mesma troca do caderno C01 TINFO SGE, Q19 (FCC, TRT-17 2022), em que marquei "completo e parcial" no lugar de "completo e diferencial".
> >
> > > [!success] ✅ Resposta — C
> > > O diferencial <span class="g-cond">não marca</span> o que copiou, então não "enxerga" diferenciais anteriores: copia <span class="g-cond">tudo o que mudou desde o último backup completo</span>, a cada vez maior. O incremental marca e copia só o que mudou desde o último backup, completo ou incremental.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Trocar o ponto de partida: "desde o último backup" (incremental) × "desde o último completo" (diferencial).
> >
> > > [!quote]- 📜 Texto literal
> > > "no backup diferencial, não são marcadas as "flags" de registro dos dados. Dessa maneira, ele não consegue reconhecer outros backups diferenciais e por esse motivo pega todos os dados após o último backup completo, mesmo que tenha sido executado um backup diferencial anterior." (resumo da nota, sem texto de norma)
> >
> > > [!info]- 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#BACKUP]]
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:343` · caderno [[Questoes/Cadernos/Tecnologia da Informação/2026-08-17 C01.TINFO -SGE- (Ninja) - Guruja]] Q19 (#2274851). Sem PDF-fonte achado: baseado na nota. O lastro é a nota, não a questão.
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Tecnologia da Informação · CEBRASPE (INPI, 2024, #2796917) — Malware, ransomware e spyware são ameaças, não vulnerabilidades
> > Julgue o próximo item, relativo a conceitos de ameaça, vulnerabilidade e impacto em sistemas de informação. São exemplos de vulnerabilidade em segurança da informação nas empresas públicas brasileiras: falhas humanas; malware; ransomware e spyware.
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">Certo</mark>
> > (B) <mark style="background:#affad1">Errado</mark>
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > <mark style="background:#fff88f">Vulnerabilidade</mark> é a fraqueza do ativo (falha humana, configuração ruim); **ameaça** é o agente ou evento que a explora. Malware, ransomware e spyware são <span class="g-cond">ameaças</span>. O item misturou as duas listas: errado.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Lista com um item certo (falhas humanas) e três de outra categoria.
> >
> > > [!tip] 💡 Macete
> > > Vulnerabilidade = porta mal trancada; ameaça = quem entra por ela.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Conceitos Fundamentais]] (`MATERIAS/P2 - Tecnologia da Informação.md:105-106`)
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:105-120`; comentário do TEC (ISO 27005)
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Tecnologia da Informação · CEBRASPE (TCE-RS, 2025, #3663449) — Fitas LTO servem a backup corporativo: alta capacidade e longa durabilidade
> > Acerca de tecnologias de armazenamento, julgue o item a seguir. As fitas LTO (linear tape-open) podem ser usadas em soluções de backup corporativo, devido à sua alta capacidade de armazenamento e longa durabilidade, sendo capazes de armazenar dados por décadas quando mantidas em condições adequadas.
> >
> > (A) <mark style="background:#affad1">Certo</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Errado</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Fitas <mark style="background:#fff88f">LTO</mark> são mídia clássica de backup corporativo e arquivamento: alta capacidade, baixo custo por GB e durabilidade de décadas em condições adequadas. Item certo.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#BACKUP]] (`MATERIAS/P2 - Tecnologia da Informação.md:340`) (LTO não está no cofre)
> > > **Fonte:** (sem fonte confirmada no cofre; gabarito do TEC, sem comentário publicado)
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Tecnologia da Informação · CEBRASPE (TCE RJ, 2021, #1510115) — Deduplicação no destino: remove redundância depois de os dados chegarem ao servidor de backup
> > Julgue o item seguinte, a respeito de cloud computing, virtualização, servidores de aplicação e tecnologias e arquiteturas de data center. A realização de becape com deduplicação de destino caracteriza-se pela realização do processamento e da remoção dos dados redundantes após o envio dos dados do ambiente de produção para o sistema servidor de becape.
> >
> > (A) <mark style="background:#affad1">Certo</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Errado</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Na deduplicação <mark style="background:#fff88f">no destino</mark>, os dados vão inteiros da produção ao servidor de backup e lá se processam e removem as repetições. Na deduplicação **na origem**, isso acontece antes do envio (poupa rede). Item certo.
> >
> > > [!tip] 💡 Macete
> > > Destino = deduplica onde chega; origem = deduplica antes de sair.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#BACKUP]] (`MATERIAS/P2 - Tecnologia da Informação.md:340`) (deduplicação em lupa; origem × destino não está no cofre)
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:355-357`; comentário do TEC
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Tecnologia da Informação · CEBRASPE (AEB, 2025, #3367067) — Firewall bridge = transparente: move quadros (camada 2) sem endereço IP
> > O firewall do tipo bridge, também conhecido como
> >
> > (A) NAT firewall, é capaz de inspecionar, filtrar e mover pacotes de rede entre interfaces.
> > (B) <mark style="background:#affad1">firewall transparente, é capaz de inspecionar, filtrar e mover quadros de rede entre interfaces.</mark>
> > (C) IP firewall, é capaz de inspecionar, filtrar e mover pacotes de rede entre interfaces.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">firewall de transporte, é capaz de inspecionar, filtrar e mover pacotes de rede entre interfaces.</mark>
> > (E) firewall de aplicação, é capaz de inspecionar, filtrar e mover dados da aplicação.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O firewall do tipo <mark style="background:#fff88f">bridge</mark> é o **firewall transparente**: fica entre interfaces como uma ponte, sem IP próprio, e inspeciona, filtra e move <span class="g-cond">quadros</span> de rede (enlace).
> > >
> > > **(A)**, **(C)** e **(D)** falam de **pacotes** (camada 3) e dão nomes de outros tipos. **(E)** é o firewall de aplicação.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Quadro (camada 2) × pacote (camada 3): só a B fala em quadros.
> >
> > > [!info] 🔗 Na matéria
> > > não está no cofre (tipos de firewall)
> > > **Fonte:** comentário do TEC
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Tecnologia da Informação · FCC (TRT 12ª, 2023, #2817146) — UTM protege a rede inteira; WAF só aplicações web; DMZ isola interna e externa
> > Em uma reunião relativa a segurança da informação, uma Analista do Tribunal Regional do Trabalho foi solicitada a apresentar as diferenças entre os sistemas de proteção UTM WAF, e explicar como esses só relacionam com uma DMZ. A Analista afirmou, corretamente, que o UTM
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">oferece proteção exclusiva para o tráfego de entrada, enquanto o WAF se concentra no tráfego de saída. A DMZ age como um proxy reverso para inspecionar todo o trafego antes que este alcance a rede interna.</mark>
> > (B) e o WAF agem de forma conjunta e centralizada, oferecendo recursos como antivírus, filtragem de conteúdo, filtragem de e-mail, antispam etc., enquanto a DMZ fornece segregação entre redes internas e externas.
> > (C) é projetado para proteger apenas a camada de aplicação das ameaças da web, enquanto o WAF abrange todas as ameaças de rede. Havendo esses sistemas de segurança implantados, a DMZ ficaria como uma proteção redundante.
> > (D) <mark style="background:#affad1">é voltado para a proteção de toda a rede, incluindo funções de firewall, antivírus e IDS/IPS, enquanto o WAF se concentra exclusivamente em proteger aplicativos web. A DMZ atua como uma camada adicional de isolamento entre a rede interna e a externa.</mark>
> > (E) e o WAF oferecem mecanismos de proteção à rede interna contra ameaças internas, enquanto a DMZ lida principalmente com a filtragem de tráfego externo não autorizado, devendo ser utilizados em conjunto.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O <mark style="background:#fff88f">UTM</mark> reúne firewall, antivírus e IDS/IPS para a **rede toda**; o **WAF** protege <span class="g-cond">exclusivamente</span> aplicações web (camada 7). A **DMZ** é camada extra de isolamento entre rede interna e externa.
> > >
> > > **(A)** inventa entrada × saída e põe a DMZ como proxy reverso. **(B)** junta UTM e WAF numa coisa só. **(C)** inverte os papéis. **(E)** "ameaças internas" não é o foco de nenhum dos dois.
> >
> > > [!tip] 💡 Macete
> > > UTM = Unifica Tudo na Malha; WAF = Web Application Firewall, só web.
> >
> > > [!info] 🔗 Na matéria
> > > não está no cofre (UTM, WAF e DMZ)
> > > **Fonte:** (sem fonte confirmada no cofre; gabarito do TEC, sem comentário publicado)

### 14/10

> [!calendar]- 📅 14/10/2026 (3 dúvidas · clique para expandir)
> > [!question]- 14/10 · Tecnologia da Informação · Treino de criptografia (estilo IBAM, item ilustrativo, sem lastro de prova) — simétrica usa a mesma chave
> > Item inventado para treino (não é de prova real): sobre a criptografia simétrica, assinale a **correta**. (A) Utiliza um par de chaves, pública e privada, e por isso não apresenta problema de distribuição de chave. (B) Utiliza a mesma chave para cifrar e decifrar, é rápida e tem como ponto fraco a distribuição segura da chave entre as partes. (C) Utiliza uma única chave secreta compartilhada, e essa é a característica da criptografia assimétrica. (D) É mais lenta que a assimétrica, e o RSA é um de seus exemplos.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> > **Obs.:** atribuí à simétrica o par de chaves, que é da assimétrica. Troquei os dois tipos.
> >
> > > [!success] ✅ Resposta — B
> > > Simétrica = <span class="g-num">uma chave só</span>, a mesma para cifrar e decifrar. É rápida, mas entregar a chave com segurança é o problema. O par público + privado é da assimétrica, que resolveu esse problema.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Trocar o número de chaves entre simétrica e assimétrica, e dizer que a simétrica é lenta ou que RSA é simétrico.
> >
> > > [!quote]- 📜 Texto literal
> > > Simétrica | Mesma chave para cifrar/decifrar; rápida; problema de distribuição da chave. Exemplos: DES, 3DES, AES, IDEA, RC4 e Blowfish. (resumo da nota, sem texto de lei)
> >
> > > [!info]- 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Certificação digital e assinatura eletrônica]]
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:278-293` · prova IBAM Guarulhos 2026 Q31 (p. 12). Sem PDF-fonte achado: baseado na nota. O lastro é o dispositivo, não a questão.
>
> > [!question]- 14/10 · Tecnologia da Informação · Treino de criptografia (estilo IBAM, item ilustrativo, sem lastro de prova) — simétrica × assimétrica × híbrida
> > Item inventado para treino (não é de prova real): associe os tipos de criptografia às características: ( ) par de chaves, RSA, DSA, ECDSA e ElGamal; ( ) mesma chave nas duas pontas, DES, 3DES, AES e Blowfish; ( ) assimétrica protege a troca da chave de sessão e simétrica protege os dados, como no HTTPS. Tipos: 1 Simétrica, 2 Assimétrica, 3 Híbrida. (A) 1, 2, 3 (B) 3, 1, 2 (C) 2, 1, 3 (D) 2, 3, 1
> >
> > **Marquei:** 🟥 A (1, 2, 3) · **Gabarito:** 🟩 C (2, 1, 3)
> > **Obs.:** montei a sequência na ordem em que os tipos aparecem na lista, sem associar cada característica ao tipo.
> >
> > > [!success] ✅ Resposta — C (2, 1, 3)
> > > A primeira coluna é <span class="g-comp">assimétrica</span> (2), a segunda <span class="g-comp">simétrica</span> (1) e a terceira <span class="g-comp">híbrida</span> (3). A híbrida usa a assimétrica só para trocar a chave de sessão e a simétrica para proteger os dados.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A ordem da lista de tipos (1, 2, 3) induz a resposta na mesma ordem; a associação é por característica.
> >
> > > [!quote]- 📜 Texto literal
> > > Assimétrica: par chave pública + privada (RSA, DSA, ECDSA, ElGamal). Híbrida: assimétrica protege a troca da chave de sessão; simétrica protege os dados (TLS/HTTPS). (resumo da nota, sem texto de lei)
> >
> > > [!info]- 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Certificação digital e assinatura eletrônica]]
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:278-293` · prova IBAM Guarulhos 2026 Q31 (p. 12). Sem PDF-fonte achado: baseado na nota. O lastro é o dispositivo, não a questão.
>
> > [!question]- 14/10 · Tecnologia da Informação · Treino de criptografia (estilo IBAM, item ilustrativo, sem lastro de prova) — assinatura digital não garante confidencialidade
> > Item inventado para treino (não é de prova real): sobre a assinatura digital e a criptografia assimétrica, assinale a **incorreta**. (A) Utiliza hash e criptografia assimétrica: assina com a chave privada e verifica com a pública. (B) Garante integridade, autenticidade e não repúdio. (C) Garante também a confidencialidade do conteúdo assinado. (D) O algoritmo pode ser público e auditável, pois a segurança depende do sigilo da chave.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 C
> > **Obs.:** marquei como incorreta a alternativa do princípio de Kerckhoff, que é verdadeira, e deixei passar a que atribui confidencialidade à assinatura.
> >
> > > [!success] ✅ Resposta — C
> > > A assinatura digital garante integridade, autenticidade e não repúdio, <span class="g-cond">nunca confidencialidade</span>: isso é papel da criptografia. O algoritmo pode ser público, e a segurança está no <span class="g-cond">sigilo da chave</span> (Kerckhoff), então D é verdadeira.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Atribuir confidencialidade à assinatura. Em "assinale a incorreta", julgar todas as alternativas antes de marcar.
> >
> > > [!quote]- 📜 Texto literal
> > > Assinatura Digital: garante integridade, autenticidade e irretratabilidade/não repúdio, nunca confidencialidade. Princípio de Kerckhoff: a segurança deve depender do sigilo da chave, não do segredo do algoritmo. (resumo da nota, sem texto de lei)
> >
> > > [!info]- 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Certificação digital e assinatura eletrônica]]
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:278-293` · prova IBAM Guarulhos 2026 Q31 (p. 12). Sem PDF-fonte achado: baseado na nota. O lastro é o dispositivo, não a questão.

### 13/10

> [!calendar]- 📅 13/10/2026 (1 dúvida · clique para expandir)
> > [!question]- 13/10 · Tecnologia da Informação · Treino de segurança da informação (estilo IBAM, item ilustrativo, sem lastro de prova) — controle físico × lógico depende do recurso protegido
> > Item inventado para treino (não é de prova real): sobre controles de segurança físicos e lógicos, assinale a **correta**. (A) A biometria é sempre um controle lógico, independentemente de onde é usada. (B) Firewall e criptografia são controles físicos, pois protegem os equipamentos. (C) A classificação é fixa por tecnologia e não depende do recurso protegido. (D) Catraca e vigilante são controles físicos, firewall e antivírus são controles lógicos, e a biometria pode ser física ou lógica conforme o recurso protegido e o uso.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 D
> > **Obs.:** aceitei que a classificação é fixa por tecnologia, quando a nota avisa que depende do recurso protegido e da forma de uso.
> >
> > > [!success] ✅ Resposta — D
> > > O tipo de controle <span class="g-cond">depende do recurso protegido e da forma de uso</span>, não de uma etiqueta fixa por tecnologia. Catraca e vigilante são físicos; firewall e antivírus, lógicos; a biometria pode ser os dois (porta de sala = físico, acesso a sistema = lógico).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Alternativas que fixam a tecnologia numa categoria ("sempre lógico", "é fixa por tecnologia"). A nota avisa com um ⚠️ que a classificação varia.
> >
> > > [!quote]- 📜 Texto literal
> > > "A classificação depende do **recurso protegido** e da **forma de uso** — não é uma etiqueta fixa por tecnologia. Biometria para entrar numa sala atua como controle **físico**; a mesma biometria para acessar um sistema atua como controle **lógico**." (resumo da nota, Guruja aba Bizu; sem texto de lei)
> >
> > > [!info]- 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Segurança da informação; malwares; backup]]
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:168-190`. Sem PDF-fonte achado: baseado na nota. O lastro é o dispositivo, não a questão.
