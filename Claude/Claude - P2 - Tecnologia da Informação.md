---
materia: P2 - Tecnologia da Informação
tipo: gemini-resumos
tags:
---

# 🤖 Resumos Claude: [[P2 - Tecnologia da Informação]]

## 💭 Dúvidas respondidas

### 27/11

> [!question]- 27/11/2026 · P2 - Tecnologia da Informação · assimétrica: 2n chaves, um par por pessoa (análise enxuta do lote R3 da /revisao)
> **Explicação do Tutor:**
> Simétrica: uma chave por ==dupla== → n(n−1)/2.
> Assimétrica: um ==par por pessoa== (pública + privada) → 2n.
> 10 pessoas: 45 e 20.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Tecnologia da Informação#Criptografia: algoritmos, garantias e sentido das chaves]] — MATERIAS/P2 - Tecnologia da Informação.md:454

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


