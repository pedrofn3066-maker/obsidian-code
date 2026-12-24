---
materia: P2 - Tecnologia da Informação
tipo: gemini-resumos
tags:
---

# 🤖 Resumos Claude: [[P2 - Tecnologia da Informação]]

## 💭 Dúvidas respondidas

### 24/12

> [!question]- 24/12/2026 · P2 - Tecnologia da Informação · restaurar pelo diferencial exige o completo e o último diferencial (análise enxuta do lote P2 da /slot S5)
> **Explicação do Tutor:**
> O diferencial copia tudo o que mudou ==desde o último completo==, e só isso.
> Restaurar com diferencial: ==completo + último diferencial==.
> Restaurar com incremental: ==completo + todos os incrementais==.
> Nenhum dos dois dispensa o completo.
>
> > [!example]- 📊 Quadro de Confronto
> > | Tipo | Para restaurar |
> > | --- | --- |
> > | Diferencial | completo + último diferencial |
> > | Incremental | completo + todos os incrementais, em ordem |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#BACKUP]] — `MATERIAS/P2 - Tecnologia da Informação.md:479`

> [!question]- 24/12/2026 · P2 - Tecnologia da Informação · projeto influencia a estratégia e é influenciado por ela; não é operação (análise enxuta do lote P2 da /slot S5)
> **Explicação do Tutor:**
> Projeto é ==temporário== e gera resultado ==único==; operação é contínua.
> Os dois podem integrar o mesmo sistema de entrega de valor.
> A relação com a estratégia tem ==mão dupla== e dura o projeto inteiro.
> Desconfie de projeto conduzido como operação ou isolado da organização.
>
> > [!example]- 📊 Quadro de Confronto
> > | | Projeto | Operação |
> > | --- | --- | --- |
> > | Duração | temporário | contínua |
> > | Resultado | único | repetido |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#O que mudou no PMBOK 7]] — `MATERIAS/P2 - Tecnologia da Informação.md:1329` e `:1333` · Questoes/Pontos (2026-11-15 TECNOLOGIA DA INFORMAÇÃO, Q14)

> [!question]- 24/12/2026 · P2 - Tecnologia da Informação · abordagem, cadência e fases são do domínio abordagem de desenvolvimento e ciclo de vida (análise enxuta do lote P2 da /slot S5)
> **Explicação do Tutor:**
> Abordagem e ciclo de vida = ==abordagem, cadência e fases==.
> Abordagem: preditiva, adaptativa ou híbrida.
> Cadência: entrega única, múltiplas, periódicas ou contínua.
> Planejamento = ==estimativas, cronograma, orçamento==, comunicação e aquisições.
>
> > [!example]- 📊 Quadro de Confronto
> > | Domínio | Pergunta |
> > | --- | --- |
> > | Abordagem e ciclo de vida | de que jeito, em quantas entregas e fases? |
> > | Planejamento | quanto custa, quanto dura, com que recursos? |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] — `MATERIAS/P2 - Tecnologia da Informação.md:1381-1382` · PDF (TI para SEFAZ-RS, aula 12, p. 90-109)

### 07/12

> [!question]- 07/12/2026 · P2 - Tecnologia da Informação · AC-Raiz é o ITI; A1 dura 1 ano e é gerado em software (análise enxuta do lote P5 da /slot S5)
> **Explicação do Tutor:**
> ICP-Brasil: ==AC-Raiz = ITI==, certificado autoassinado, certifica as ACs de 1º nível; AC emite para o usuário; ==AR não emite==. Tipos: A1 software 1 ano; A2 software 2; A3 hardware 5; A4 hardware 6.
>
> > [!example]- 📊 Quadro de Confronto
> > | Tipo | Geração | Validade máxima |
> > | --- | --- | --- |
> > | A1 | software | 1 ano |
> > | A2 | software | 2 anos |
> > | A3 | hardware | 5 anos |
> > | A4 | hardware | 6 anos |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Hash, certificado digital e ICP-Brasil: complementos]] — `MATERIAS/P2 - Tecnologia da Informação.md:505` e `:511-514`

### 04/12

> [!question]- 04/12/2026 · P2 - Tecnologia da Informação · cold site é inativo e tem pequeno intervalo de indisponibilidade (análise enxuta do lote P5 da /slot S5)
> **Explicação do Tutor:**
> ==Hot site== tem os dois lados ligados, então a falha não para nada. ==Cold site== fica pronto, mas desligado, e há um pequeno intervalo de indisponibilidade até ligar.
>
> > [!example]- 📊 Quadro de Confronto
> > | Site | Estado | Na falha |
> > | --- | --- | --- |
> > | Hot | os dois ativos, compartilhando recursos | sem perda de dados nem de disponibilidade |
> > | Cold | preparado, mas inativo | pequeno intervalo de indisponibilidade |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Gestão de Continuidade de Negócio (PCN)]] — `MATERIAS/P2 - Tecnologia da Informação.md:534-535` · Estratégia, PCN, p. 4-5

> [!question]- 04/12/2026 · P2 - Tecnologia da Informação · níveis originais de operação = Recuperação de Desastres (análise enxuta do lote P5 da /slot S5)
> **Explicação do Tutor:**
> "Níveis originais de operação, passada a crise" = ==Recuperação de Desastres==. "Principais ativos de volta, já" = ==Continuidade Operacional==. Pergunte em que momento da crise o plano age.
>
> > [!example]- 📊 Quadro de Confronto
> > | Subplano | Momento | Palavra-chave |
> > | --- | --- | --- |
> > | Contingência | tudo falhou | último caso, ação imediata |
> > | Administração de Crises | antes, durante e depois | funções e responsabilidades |
> > | Continuidade Operacional | durante a queda | principais ativos de volta |
> > | Recuperação de Desastres | passada a crise | níveis originais de operação |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Gestão de Continuidade de Negócio (PCN)]] — `MATERIAS/P2 - Tecnologia da Informação.md:544-547` · Estratégia, PCN, p. 5, 24-26

> [!question]- 04/12/2026 · P2 - Tecnologia da Informação · diferencial copia tudo desde o último completo (análise enxuta do lote P5 da /slot S5)
> **Explicação do Tutor:**
> ==Diferencial = desde o último completo== (cresce dia a dia, não marca flag). ==Incremental = desde o último backup qualquer== (pequeno, marca flag). Na restauração: completo + último diferencial, ou completo + todos os incrementais.
>
> > [!example]- 📊 Quadro de Confronto
> > | Tipo | Copia | Marca a flag? |
> > | --- | --- | --- |
> > | Completo | tudo | sim |
> > | Incremental | o que mudou desde o último backup (qualquer tipo) | sim |
> > | Diferencial | o que mudou desde o último completo | não |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#BACKUP]] — `MATERIAS/P2 - Tecnologia da Informação.md:343`

> [!question]- 04/12/2026 · P2 - Tecnologia da Informação · internet caiu = Continuidade Operacional (reincidente, troca com Recuperação) (análise enxuta do lote P6 da /slot S5)
> **Explicação do Tutor:**
> ==Continuidade Operacional== devolve o ativo principal durante a queda (internet). ==Recuperação de Desastres== devolve o nível original depois da crise.
>
> > [!example]- 📊 Quadro de Confronto
> > | Subplano | Momento | Palavra-chave |
> > | --- | --- | --- |
> > | Continuidade Operacional | durante a queda | principais ativos de volta, já |
> > | Recuperação de Desastres | passada a crise | níveis originais de operação |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Gestão de Continuidade de Negócio (PCN)]] — `MATERIAS/P2 - Tecnologia da Informação.md:546-547` · Estratégia, PCN, p. 5

> [!question]- 04/12/2026 · P2 - Tecnologia da Informação · incremental parte do último backup, não do completo (análise enxuta do lote P6 da /slot S5)
> **Explicação do Tutor:**
> ==Incremental = desde o último backup qualquer== (marca flag, pequeno). ==Diferencial = desde o último completo== (não marca flag, cresce).
>
> > [!example]- 📊 Quadro de Confronto
> > | Tipo | Ponto de partida | Tamanho ao longo da semana |
> > | --- | --- | --- |
> > | Incremental | último backup (qualquer) | pequeno, só o do dia |
> > | Diferencial | último completo | cresce até o próximo completo |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#BACKUP]] — `MATERIAS/P2 - Tecnologia da Informação.md:343`

> [!question]- 04/12/2026 · P2 - Tecnologia da Informação · crise acabou, voltar como antes = Recuperação de Desastres (3º erro do par) (análise enxuta do lote P7 da /slot S5)
> **Explicação do Tutor:**
> Primeiro pergunte ==se a crise já passou==. Passou e quer voltar ao normal: ==Recuperação de Desastres==. Está caindo agora e precisa do ativo principal: ==Continuidade Operacional==
>
> > [!example]- 📊 Quadro de Confronto
> > | Sinal no enunciado | Subplano |
> > | --- | --- |
> > | tudo falhou, ação imediata | Contingência |
> > | quem faz o quê | Administração de Crises |
> > | ativo principal caiu, voltar já | Continuidade Operacional |
> > | crise passou, voltar ao normal | Recuperação de Desastres |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Gestão de Continuidade de Negócio (PCN)]] — `MATERIAS/P2 - Tecnologia da Informação.md:546-547` · Estratégia, PCN, p. 5

### 02/12

> [!question]- 02/12/2026 · P2 - Tecnologia da Informação · chaves: simétrica n(n−1)/2, assimétrica 2n (análise enxuta do lote R3 da /revisao)
> **Explicação do Tutor:**
> ==Simétrica==: uma chave por par de pessoas, n(n−1)/2; é ela que explode com muitos usuários.
> ==Assimétrica==: um par de chaves por pessoa, 2n.
> Para n = 10: 45 contra 20.
>
> > [!example]- 📊 Quadro de Confronto
> > | | Simétrica | Assimétrica |
> > | --- | --- | --- |
> > | Chave pertence a | cada par de pessoas | cada pessoa (par pública + privada) |
> > | Fórmula | n(n−1)/2 | 2n |
> > | n = 10 | 45 | 20 |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Criptografia: algoritmos, garantias e sentido das chaves]] — MATERIAS/P2 - Tecnologia da Informação.md:454 (tabela simétrica × assimétrica)

> [!question]- 02/12/2026 · P2 - Tecnologia da Informação · assimétrica: par de chaves por pessoa, 2n (análise enxuta do lote R4 da /revisao)
> **Explicação do Tutor:**
> Pergunte: a chave é de quem? Do ==par de pessoas== → simétrica, n(n−1)/2. De ==cada pessoa==, em par pública/privada → assimétrica, 2n.
> A simétrica é rápida, mas a distribuição da chave é o problema; a assimétrica é lenta e resolve a distribuição.
>
> > [!example]- 📊 Quadro de Confronto
> > | | Simétrica | Assimétrica |
> > | --- | --- | --- |
> > | Chaves | uma só, para cifrar e decifrar | par pública + privada |
> > | Dona da chave | cada par de pessoas | cada pessoa |
> > | Grupo de n | n(n−1)/2 | 2n |
> > | Velocidade | mais rápida | mais lenta, chaves maiores |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Criptografia: algoritmos, garantias e sentido das chaves]] — MATERIAS/P2 - Tecnologia da Informação.md:451-454 (tabela simétrica × assimétrica)

### 01/12

> [!question]- 01/12/2026 · P2 - Tecnologia da Informação · domínio abordagem de desenvolvimento e ciclo de vida (análise enxuta do lote R1 da /revisao S1)
> **Explicação do Tutor:**
> Os 8 domínios do PMBOK 7 têm fronteiras: cada um cobra o seu par de palavras. Ler o comando (correta × incorreta) antes de decidir.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] — `MATERIAS/P2 - Tecnologia da Informação.md:1168` (Medição: `:1172`)

### 30/11

> [!question]- 30/11/2026 · P2 - Tecnologia da Informação · abordagem de desenvolvimento define abordagem, cadência e fases; medição trata de métricas (análise enxuta do lote R3 da /revisao)
> **Explicação do Tutor:**
> No PMBOK 7, **Abordagem de desenvolvimento e ciclo de vida** decide ==como e quando entregar== (preditiva/adaptativa/híbrida, cadência e fases). Já **Medição** trata de ==métricas, linhas de base e dashboards== para avaliar e corrigir o desempenho.
>
> > [!example]- 📊 Quadro de Confronto
> > | Domínio (PMBOK 7) | Objeto |
> > | --- | --- |
> > | **Abordagem de desenvolvimento e ciclo de vida** | Abordagem (preditiva/adaptativa/híbrida), cadência e fases |
> > | **Medição** | Métricas, linha de base, dashboard e ações para manter desempenho |
> > | **Planejamento** | Estimativas, cronograma, orçamento e reservas |
> > | **Trabalho do projeto** | Processos, recursos físicos, aquisições, lições aprendidas |
> > | **Entrega** | Escopo, qualidade, requisitos, EAP e DoD |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] — `MATERIAS/P2 - Tecnologia da Informação.md:1168-1172`

### 29/11

> [!question]- 29/11/2026 · P2 - Tecnologia da Informação · simétrica n(n−1)/2; assimétrica 2n (análise enxuta do lote P2 da /slot S4)
> **Explicação do Tutor:**
> Simétrica: uma chave por ==par de pessoas==, n(n−1)/2 (10 pessoas = 45).
> Assimétrica: um par por ==pessoa==, 2n (10 pessoas = 20).
> A quadrática é a simétrica: por isso ela escala mal.
>
> > [!example]- 📊 Quadro de Confronto
> > | Tipo | Chave por | Fórmula | n = 10 |
> > | --- | --- | --- | --- |
> > | Simétrica | par de pessoas | n(n−1)/2 | 45 |
> > | Assimétrica | pessoa (pública + privada) | 2n | 20 |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Criptografia: algoritmos, garantias e sentido das chaves]] — MATERIAS/P2 - Tecnologia da Informação.md:454

> [!question]- 29/11/2026 · P2 - Tecnologia da Informação · preditivo/adaptativo/híbrido e cadência de entrega são do domínio Abordagem e ciclo de vida (análise enxuta do lote P3 da /slot S4)
> **Explicação do Tutor:**
> Preditivo × adaptativo × híbrido e a ==cadência== (única, múltiplas, periódicas, contínua) são do domínio ==Abordagem de desenvolvimento e ciclo de vida==.
> Trabalho do projeto = processos, recursos físicos, aquisições, lições aprendidas.
>
> > [!example]- 📊 Quadro de Confronto
> > | Domínio | Palavra-chave |
> > | --- | --- |
> > | Abordagem e ciclo de vida | preditiva/adaptativa/híbrida; cadência de entrega; fases |
> > | Trabalho do projeto | processos, recursos físicos, aquisições, lições aprendidas |
> > | Entrega | escopo, qualidade, DoD |
> > | Medição | métrica, linha de base |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] — MATERIAS/P2 - Tecnologia da Informação.md:1168

### 27/11

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · assimétrica: 2n chaves, um par por pessoa (análise enxuta do lote R3 da /revisao)
> **Explicação do Tutor:**
> Simétrica: uma chave por ==dupla== → n(n−1)/2.
> Assimétrica: um ==par por pessoa== (pública + privada) → 2n.
> 10 pessoas: 45 e 20.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Criptografia: algoritmos, garantias e sentido das chaves]] — MATERIAS/P2 - Tecnologia da Informação.md:454

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · gestor da informação define as autorizações; administrador de sistemas implementa (análise enxuta do lote P7 da /slot S5)
> **Explicação do Tutor:**
> O ==gestor da informação== **define** as autorizações de acesso lógico. O ==administrador de sistemas== **implementa** o que foi definido. O ==gestor do usuário== só pede mudanças, o ==custodiante== cuida da proteção física e o ==auditor== só confere. Na prova, pergunte se o papel decide, executa ou verifica.
>
> > [!example]- 📊 Quadro de Confronto
> > | Ator | O que faz com o acesso |
> > | --- | --- |
> > | Gestor da Informação | define e gerencia |
> > | Administrador de Sistemas | implementa o que foi definido |
> > | Gestor do Usuário | pode pedir alteração, não decide |
> > | Auditor de Segurança | verifica a conformidade |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Conceitos de Governança de TI]] — MATERIAS/P2 - Tecnologia da Informação.md:1043; MATERIAS/P2 - Tecnologia da Informação.md:1048

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · 4 temas de controles: organizacionais, pessoal, físicos e tecnológicos (análise enxuta do lote P7 da /slot S5)
> **Explicação do Tutor:**
> A ISO 27002:2022 tem ==4 temas==: organizacionais, pessoal, físicos e tecnológicos. ==Preventivo/detectivo/corretivo== são tipos, ==CID== são propriedades, e ==identificar/proteger/detectar/responder== são conceitos de segurança cibernética. Antes de marcar, diga a qual das 4 listas a pergunta se refere.
>
> > [!example]- 📊 Quadro de Confronto
> > | Classificação | Itens |
> > | --- | --- |
> > | Temas (4) | organizacionais, pessoal, físicos, tecnológicos |
> > | Tipos | preventivo, detectivo, corretivo |
> > | Propriedades | confidencialidade, integridade, disponibilidade |
> > | Segurança cibernética | identificar, proteger, detectar, responder |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]] — MATERIAS/P2 - Tecnologia da Informação.md:1058

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · propriedades são confidencialidade, integridade e disponibilidade (análise enxuta do lote P7 da /slot S5)
> **Explicação do Tutor:**
> ==Propriedades== = ==CID== (confidencialidade, integridade, disponibilidade). Preventivo, detectivo e corretivo são o ==tipo== de controle, e não propriedade. Associe cada lista ao seu rótulo: propriedades = CID, tipos = efeito sobre a ameaça, temas = 4 grupos da norma.
>
> > [!example]- 📊 Quadro de Confronto
> > | Lista | Itens |
> > | --- | --- |
> > | Propriedades | confidencialidade, integridade, disponibilidade |
> > | Tipos | preventivo, detectivo, corretivo |
> > | Temas | organizacional, pessoal, físico, tecnológico |
> > | Cibernética | identificar, proteger, detectar, responder |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]] — MATERIAS/P2 - Tecnologia da Informação.md:1066

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · controles da 27002 ficam no Anexo da 27001 (análise enxuta do lote P7 da /slot S5)
> **Explicação do Tutor:**
> A ==27001== pede o SGSI e traz o Anexo. A ==27002== detalha os controles, em 4 grupos, entre eles preventivos, detectivos e corretivos. Anexo da 27001 → controles da 27002, nunca o contrário.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]] — MATERIAS/P2 - Tecnologia da Informação.md:1059

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · dado do usuário sem validação é Injection (análise enxuta do lote P7 da /slot S5)
> **Explicação do Tutor:**
> Memorize as 4 marcas: ==Injection== = dado sem validação, ==Broken Access Control== = ação sem login, ==Cryptographic Failures== = senha em claro, ==Identification and Authentication Failures== = força bruta.
>
> > [!example]- 📊 Quadro de Confronto
> > | Categoria | Marca |
> > | --- | --- |
> > | Injection | dado sem validação |
> > | Broken Access Control | ação sem login |
> > | Cryptographic Failures | senha em claro |
> > | Identification and Authentication Failures | força bruta |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]] — MATERIAS/P2 - Tecnologia da Informação.md:1082

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · utilidade = o que faz; garantia = como funciona (análise enxuta do lote P7 da /slot S5)
> **Explicação do Tutor:**
> Pergunte se o requisito é função (==utilidade==) ou desempenho e qualidade (==garantia==). Disponibilidade, capacidade, segurança e continuidade são sempre garantia.
>
> > [!example]- 📊 Quadro de Confronto
> > | | Utilidade | Garantia |
> > | --- | --- | --- |
> > | Frase | o que faz | como funciona |
> > | Adequação | propósito | uso |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Conceitos-chave de gerenciamento de serviços]] — MATERIAS/P2 - Tecnologia da Informação.md:1259

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · SVS contém a CVS e as práticas, não o inverso (análise enxuta do lote P7 da /slot S5)
> **Explicação do Tutor:**
> O ==SVS== é a caixa grande e contém a ==CVS== (6 atividades) e as ==práticas== (34). Entradas: ==oportunidade e demanda==. Saída: ==valor==. Se o item disser que a CVS é composta pelo SVS ou pelas práticas, está invertido.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Sistema de Valor de Serviço (SVS)]] — MATERIAS/P2 - Tecnologia da Informação.md:1338

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · Gestor da informação decide o acesso; gestor do usuário só solicita (análise enxuta do lote P8 da /slot S5)
> **Explicação do Tutor:**
> ==Gestor da informação== decide o acesso lógico. ==Gestor do usuário== solicita, ==administrador== implementa e ==auditor== verifica. Na prova, procure o verbo: decidir, solicitar, implementar ou verificar.
>
> > [!example]- 📊 Quadro de Confronto
> > | Ator | Papel no acesso |
> > |---|---|
> > | Gestor da informação | decide |
> > | Gestor do usuário | solicita |
> > | Administrador de sistemas | implementa |
> > | Auditor de segurança | verifica |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Conceitos de Governança de TI]] — MATERIAS/P2 - Tecnologia da Informação.md:1043

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · Tipos de controle × propriedades × conceitos cibernéticos (análise enxuta do lote P8 da /slot S5)
> **Explicação do Tutor:**
> São ==três listas== diferentes. ==Tipos== de controle: preventivo, detectivo e corretivo. ==Propriedades==: CID (confidencialidade, integridade, disponibilidade). ==Cibernética==: identificar, proteger, detectar e responder. Na prova, confira se o rótulo bate com os itens.
>
> > [!example]- 📊 Quadro de Confronto
> > | Lista | Itens |
> > |---|---|
> > | Tipos de controle | preventivo, detectivo, corretivo |
> > | Propriedades | confidencialidade, integridade, disponibilidade |
> > | Cibernética | identificar, proteger, detectar, responder |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]] — MATERIAS/P2 - Tecnologia da Informação.md:1061

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · Controles da 27002 no Anexo da 27001; 4 grupos, não só tecnológicos (análise enxuta do lote P8 da /slot S5)
> **Explicação do Tutor:**
> ==27001== é a norma do SGSI e traz o Anexo. ==27002== detalha os controles, em ==4 grupos==. Desconfie de "só" e "apenas" em alternativa que começa certa.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]] — MATERIAS/P2 - Tecnologia da Informação.md:1059

### 26/11

> [!question]- 26/11/2026 · P2 - Tecnologia da Informação · verificação e auditoria da qualidade são avaliação, custo da conformidade (análise enxuta do lote R4 da /revisao)
> **Explicação do Tutor:**
> Custo da qualidade: ==conformidade== = prevenção (evitar) + ==avaliação== (medir: verificação, auditoria). Não conformidade = falha interna (antes do cliente) + falha externa (depois). Auditoria é avaliação, não prevenção.
>
> > [!example]- 📊 Quadro de Confronto
> > | Categoria | Lado | Verbo |
> > | --- | --- | --- |
> > | prevenção | conformidade | evitar (treinar, planejar) |
> > | avaliação | conformidade | medir (verificar, auditar) |
> > | falha interna | não conformidade | antes do cliente (retrabalho, sucata) |
> > | falha externa | não conformidade | depois da entrega (devolução, reputação) |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] — `MATERIAS/P2 - Tecnologia da Informação.md:1194-1195` · PMBOK 7 (aula 12, p. 118-121)

### 20/11

> [!question]- 20/11/2026 · P2 - Tecnologia da Informação · probabilidade × impacto de cenários = perfil de risco (análise enxuta do lote P5 da /slot S5)
> **Explicação do Tutor:**
> COBIT 2019: ==perfil de risco== = categorias de cenários de risco, por ==probabilidade × impacto==; ==cenário de ameaças== = só ==normal × alto==. Reincidente (10/11 e 20/11).
>
> > [!example]- 📊 Quadro de Confronto
> > | Fator | O que mede | Opções |
> > | --- | --- | --- |
> > | Perfil de risco | categorias de cenários de risco | probabilidade × impacto |
> > | Cenário de ameaças | ambiente de ameaças | normal × alto |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Componentes, áreas de foco e fatores de projeto]] — `MATERIAS/P2 - Tecnologia da Informação.md:1489-1491`

> [!question]- 20/11/2026 · P2 - Tecnologia da Informação · automática, sem humano, duas engrenagens = tarefa de serviço (análise enxuta do lote P5 da /slot S5)
> **Explicação do Tutor:**
> BPMN: ==serviço = sistema sozinho (duas engrenagens)==; ==usuário = pessoa + sistema==; ==manual = só pessoa==; ==script = roteiro==.
>
> > [!example]- 📊 Quadro de Confronto
> > | Tarefa | Quem executa |
> > | --- | --- |
> > | De serviço | sistema, sem humano (duas engrenagens) |
> > | De usuário | pessoa com auxílio de sistema |
> > | Manual | pessoa sem sistema |
> > | De script | roteiro a seguir (checklist) |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#2. Elementos do BPMN: eventos, atividades e gateways]] — `MATERIAS/P2 - Tecnologia da Informação.md:961-967`

> [!question]- 20/11/2026 · P2 - Tecnologia da Informação · monitorar em tempo real e alertar = BAM; BPA é modelagem (análise enxuta do lote P6 da /slot S5)
> **Explicação do Tutor:**
> Tecnologias de BPM: ==BAM monitora em tempo real e alerta==; ==BPA, EA e repository modelam==; ==BRMS cuida das regras==; ==BPMS junta tudo==.
>
> > [!example]- 📊 Quadro de Confronto
> > | Sigla | Faz |
> > | --- | --- |
> > | BPA, EA, Repository | modelagem |
> > | BRMS | regras de negócio |
> > | BPMS | um pouco de tudo, inclusive simulação |
> > | BAM | monitoramento em tempo real e alertas |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#7. Organização e Tecnologias de BPM]] — `MATERIAS/P2 - Tecnologia da Informação.md:831-839`

### 15/11

> [!question]- 15/11/2026 · P2 - Tecnologia da Informação · segurança depende de força do algoritmo, sigilo e comprimento da chave; algoritmo é público (análise enxuta do lote 1 da /aula)
> **Explicação do Tutor:**
> Kerckhoff: o ==algoritmo é público==, o segredo está só na ==chave==.
> Três fatores de segurança: ==força do algoritmo==, ==sigilo da chave== e ==comprimento da chave==.
> Alternativa que exige algoritmo secreto está errada, mesmo citando Kerckhoff.
>
> > [!example]- 📊 Quadro de Confronto
> > | Fator | Pode ser público? |
> > | --- | --- |
> > | força do algoritmo | sim (o algoritmo é público) |
> > | sigilo da chave | não: a chave secreta/privada não pode vazar |
> > | comprimento da chave | sim (tamanho é conhecido; chave curta é frágil) |
> > | detalhes de implementação do algoritmo | sim, irrelevantes para a segurança |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Criptografia: algoritmos, garantias e sentido das chaves]] — MATERIAS/P2 - Tecnologia da Informação.md:376 e :457 · PDF (1. Segurança da Informação, p. 34-36)

### 13/11

> [!question]- 13/11/2026 · Tecnologia da Informação · PMBOK 7: princípio × domínio, reincidente (P8 da /slot S5)
> **Explicação do Tutor:**
> Olhe a ==forma da frase==, não o tema. ==Princípio== é ==conduta== no ==imperativo== (navegue, otimize, demonstre, aceite). ==Domínio== é ==área de foco==, um substantivo (Planejamento, Medição, Entrega, Incerteza). Os ==valores== (ERRHO) são uma terceira peça.
>
> > [!example]- 📊 Quadro de Confronto
> > | Peça | Forma | Exemplo |
> > | --- | --- | --- |
> > | princípio (12) | imperativo | navegue pela complexidade |
> > | domínio (8) | substantivo | medição |
> > | valor (4) | substantivo ético | honestidade |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Valores e os 12 princípios]]


> [!question]- 13/11/2026 · Tecnologia da Informação · ITIL 4: mudança padrão × normal × emergencial (P3 da /slot S5)
> **Explicação do Tutor:**
> Pense em ==quanto de autorização== a mudança precisa. ==Padrão==: nenhuma a mais, já é ==pré-autorizada== e de ==baixo risco==. ==Normal==: o ==fluxo completo==, ==agendada==, avaliada e autorizada. ==Emergencial==: fora do cronograma, autorização ==acelerada==. "Agendada" é adjetivo da normal, não nome de tipo.
>
> > [!example]- 📊 Quadro de Confronto
> > | Tipo | Marca | Autorização |
> > | --- | --- | --- |
> > | padrão | pré-autorizada, baixo risco | dispensa |
> > | normal | agendada | fluxo completo |
> > | emergencial | fora do cronograma | acelerada |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#As 34 práticas de gerenciamento]]


> [!question]- 13/11/2026 · Tecnologia da Informação · ITIL 4: utilidade × garantia, pares invertidos (P1 da /slot S5, chute)
> **Explicação do Tutor:**
> ==Utilidade== responde "==serve para quê?==": é o que o serviço ==faz==, a ==adequação ao propósito==. ==Garantia== responde "==funciona bem?==": disponibilidade, capacidade, segurança e continuidade, a ==adequação ao uso==. Gancho: propósito é ==para quê==, uso é ==no dia a dia==.
>
> > [!example]- 📊 Quadro de Confronto
> > | | Utilidade | Garantia |
> > | --- | --- | --- |
> > | frase | o que o serviço faz | como o serviço funciona |
> > | adequado ao | propósito | uso |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Conceitos-chave de gerenciamento de serviços]]


> [!question]- 13/11/2026 · Tecnologia da Informação · ITIL 4: o SVS contém a CVS, não o inverso (P1 da /slot S5, chute)
> **Explicação do Tutor:**
> Caixas uma dentro da outra: o ==SVS== é o ==sistema inteiro== (entra ==oportunidade e demanda==, sai ==valor==); a ==CVS== (6 atividades) e as ==práticas== (34) são ==peças dentro dele==. Pergunte sempre "é o todo ou uma peça?".
>
> > [!example]- 📊 Quadro de Confronto
> > | Peça | Onde | Conteúdo |
> > | --- | --- | --- |
> > | SVS | o todo | oportunidade e demanda → valor |
> > | CVS | dentro do SVS | 6 atividades |
> > | práticas | dentro do SVS | 34 práticas |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Sistema de Valor de Serviço (SVS)]]


### 10/11

> [!question]- 10/11/2026 · Tecnologia da Informação · PMBOK 7: princípio × domínio (CD13 da /caderno)
> **Explicação do Tutor:**
> Leia a ==forma da frase==. ==Imperativo== ("seja", "demonstre", "otimize", "navegue") é ==princípio==, a conduta. ==Substantivo== (medição, incerteza, entrega) é ==domínio==, a área de trabalho. Medição e incerteza são dois domínios; os princípios da resposta eram ==stewardship== e ==liderança==.
>
> > [!example]- 📊 Quadro de Confronto
> > | Forma | Tipo | Exemplos |
> > | --- | --- | --- |
> > | imperativo | princípio (12) | seja um administrador diligente; demonstre liderança; otimize respostas aos riscos |
> > | substantivo | domínio (8) | medição; incerteza; entrega; planejamento |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Valores e os 12 princípios]]


> [!question]- 10/11/2026 · Tecnologia da Informação · PMBOK 7: ciclo de vida × medição, trocados entre si (CD12 da /caderno)
> **Explicação do Tutor:**
> Pense em ==antes e durante==. O domínio da ==abordagem de desenvolvimento e ciclo de vida== decide antes ==como tocar o projeto== (preditivo, adaptativo, híbrido; cadência; fases). A ==medição== confere durante ==se está indo bem==: métricas, ==linha de base==, dashboard, KPIs.
>
> > [!example]- 📊 Quadro de Confronto
> > | Domínio | Pergunta | Ferramentas |
> > | --- | --- | --- |
> > | ciclo de vida | como vamos tocar? | preditivo, adaptativo, híbrido; cadência; fases |
> > | medição | está indo bem? | métricas, linha de base, KPIs |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]]


> [!question]- 10/11/2026 · Tecnologia da Informação · PMBOK 7: o que compõe o sistema de entrega de valor (CD10 da /caderno, chute)
> **Explicação do Tutor:**
> O sistema de entrega de valor é ==onde o valor nasce==: as iniciativas ==portfólios, programas, projetos, produtos e operações==. Princípios dizem ==como agir==, domínios dizem ==onde trabalhar==, e supervisão e controle são da ==governança==. Nenhum deles é componente do sistema.
>
> > [!example]- 📊 Quadro de Confronto
> > | Bloco | Papel |
> > | --- | --- |
> > | portfólio, programa, projeto, produto, operação | componentes do sistema de entrega de valor |
> > | 12 princípios | conduta |
> > | supervisão, controle | governança |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#O que mudou no PMBOK 7]]


> [!question]- 10/11/2026 · Tecnologia da Informação · COBIT 2019: princípios da estrutura (3) × do sistema (6) (CD9 da /caderno)
> **Explicação do Tutor:**
> A ==estrutura== é o manual, e seus 3 princípios falam do manual: ==modelo conceitual, aberto e flexível, alinhado a padrões==. O ==sistema== é a governança rodando na empresa, e seus 6 falam da empresa: ==valor, holística, dinâmico, governança ≠ gestão, sob medida, ponta a ponta==.
>
> > [!example]- 📊 Quadro de Confronto
> > | Pergunta | Estrutura | Sistema |
> > | --- | --- | --- |
> > | fala de quê | do próprio modelo | da empresa |
> > | quantos | 3 | 6 |
> > | exemplo | alinhado a grandes padrões | distinção governança × gestão |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Princípios: estrutura × sistema de governança]]


> [!question]- 10/11/2026 · Tecnologia da Informação · COBIT 2019: só o EDM é governança; BAI é gestão (CD6 da /caderno, chute)
> **Explicação do Tutor:**
> Governança ==decide e confere==; gestão ==faz==. No COBIT 2019, isso vira domínio: ==EDM é o único de governança== (avaliar, dirigir, monitorar). ==APO, BAI, DSS e MEA são gestão==: planejar, construir, entregar e monitorar o desempenho.
>
> > [!example]- 📊 Quadro de Confronto
> > | Governança | Gestão |
> > | --- | --- |
> > | EDM (5 objetivos) | APO 14, BAI 11, DSS 6, MEA 4 |
> > | avalia, dirige, monitora | planeja, constrói, entrega, monitora desempenho |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Os 5 domínios e os 40 objetivos]]


> [!question]- 10/11/2026 · Tecnologia da Informação · COBIT 2019: perfil de risco × cenário de ameaças; áreas de foco × domínios (CD5 da /caderno, 2 chutes errados)
> **Explicação do Tutor:**
> Dois pares que a banca embaralha. ==Perfil de risco== lista os ==cenários de risco== (probabilidade × impacto); ==cenário de ameaças== só diz se o ambiente é ==normal ou alto==. E ==domínios são 5 e fixos==, enquanto ==áreas de foco== (nuvem, privacidade, DevOps) são ==ilimitadas== e tratadas por um conjunto de objetivos e componentes.
>
> > [!example]- 📊 Quadro de Confronto
> > | Par | Um | Outro |
> > | --- | --- | --- |
> > | fatores de risco | perfil de risco: cenários (prob. × impacto) | cenário de ameaças: normal × alto |
> > | listas | domínios: 5 fixos | áreas de foco: ilimitadas |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Componentes, áreas de foco e fatores de projeto]]


### 06/11

> [!question]- 06/11/2026 · P2 - Tecnologia da Informação · Backup diferencial × incremental: de onde cada um conta
> **Pergunta:** por que errei o item do backup diferencial (P8 da /slot S5)?
>
> **Explicação do Tutor:**
> Pergunte "desde quando?". O ==incremental== conta desde o **último backup, de qualquer tipo**, e marca o que copiou: cada cópia é pequena. O ==diferencial== <span class="g-cond">não marca</span>, então conta sempre desde o **último completo**: cada cópia cresce até o próximo completo. Para restaurar, o diferencial pede o completo + o último diferencial; o incremental, o completo + todos os incrementais (lupa da tutoria).
>
> > [!example]- 📊 Quadro de Confronto
> > | Tipo | Copia o quê | Marca o arquivo? |
> > | --- | --- | --- |
> > | Completo | tudo, sempre | — |
> > | Incremental | o que mudou desde o último backup (completo ou incremental) | sim |
> > | Diferencial | tudo o que mudou desde o último completo | não |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Tecnologia da Informação#BACKUP]] (`MATERIAS/P2 - Tecnologia da Informação.md:343`)
> > **Seus erros:** [[ERRO TECNOLOGIA DA INFORMAÇÃO#06/11]] · errou 06/11 (P8 da /slot S5) e no caderno C01 TINFO SGE, Q19

### 14/10

> [!question]- 14/10/2026 · P2 - Tecnologia da Informação · Criptografia: simétrica (1 chave) × assimétrica (par) × híbrida
> **Pergunta:** por que errei os três itens de criptografia do lote?
>
> **Explicação do Tutor:**
> Conte as chaves: ==simétrica== = uma só, a mesma nas duas pontas, rápida, mas difícil de entregar; ==assimétrica== = par público + privado, que resolve a entrega; ==híbrida== = assimétrica troca a chave de sessão, simétrica protege os dados (HTTPS). E a ==assinatura digital== (hash + privada) dá integridade, autenticidade e não repúdio, <span class="g-cond">nunca confidencialidade</span>.
>
> > [!example]- 📊 Quadro de Confronto
> > | Tipo | Chaves | Exemplos | Observação |
> > | --- | --- | --- | --- |
> > | Simétrica | 1, a mesma | DES, 3DES, AES, IDEA, RC4, Blowfish | rápida; distribuir a chave é o problema |
> > | Assimétrica | par pública + privada | RSA, DSA, ECDSA, ElGamal | troca segura e assinatura |
> > | Híbrida | as duas | TLS/HTTPS | assimétrica troca a chave; simétrica protege os dados |
> > | Assinatura digital | privada assina, pública verifica | hash + assimétrica | integridade, autenticidade, não repúdio; **sem** sigilo |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Tecnologia da Informação#Certificação digital e assinatura eletrônica]] (`MATERIAS/P2 - Tecnologia da Informação.md:278-293`)
> > **Seus erros:** [[ERRO TECNOLOGIA DA INFORMAÇÃO#14/10]] · errou 14/10 (3 itens da `/aula`)

### 13/10

> [!question]- 13/10/2026 · P2 - Tecnologia da Informação · Controle físico × lógico depende do recurso protegido
> **Pergunta:** por que errei o item sobre controles físicos e lógicos?
>
> **Explicação do Tutor:**
> O que separa físico de lógico é o ==recurso protegido e a forma de uso==, não a tecnologia. Catraca e vigilante são físicos; firewall e antivírus, lógicos. A <span class="g-cond">biometria</span> pode ser os dois: física na porta da sala, lógica para entrar no sistema.
>
> > [!example]- 📊 Quadro de Confronto
> > | Controle | Tipo | Observação |
> > | --- | --- | --- |
> > | Catraca, vigilante, tranca | Físico | protege o ambiente |
> > | Firewall, antivírus, criptografia | Lógico | protege sistemas e dados |
> > | Biometria | **Depende** | sala = físico; sistema = lógico |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Tecnologia da Informação#Segurança da informação; malwares; backup]] (`MATERIAS/P2 - Tecnologia da Informação.md:168-190`)
> > **Seus erros:** [[ERRO TECNOLOGIA DA INFORMAÇÃO#13/10]] · errou 13/10 (lote 34 da `/aula`)


