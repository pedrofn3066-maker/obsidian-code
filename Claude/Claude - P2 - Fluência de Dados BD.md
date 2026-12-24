---
materia: P2 - Fluência de Dados BD
tipo: gemini-resumos
tags:
---

# 🤖 Resumos Claude: [[P2 - Fluência de Dados BD]]

## 💭 Dúvidas respondidas

### 24/12

> [!question]- 24/12/2026 · P2 - Fluência de Dados BD · coluna <> NULL não traz nenhuma linha (análise enxuta do lote R5 da /revisao)
> **Explicação do Tutor:**
> NULL é ==desconhecido==: =, <> ou > com NULL dão UNKNOWN, e o WHERE descarta.
> Para testar nulo, só ==IS NULL== e ==IS NOT NULL==. COUNT(*) conta tudo; COUNT(coluna) pula os nulos.
>
> > [!example]- 📊 Quadro de Confronto
> > | Condição | Linhas trazidas |
> > | --- | --- |
> > | salario <> NULL | 0 |
> > | salario = NULL | 0 |
> > | salario IS NULL | 3 |
> > | salario IS NOT NULL | 7 |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#NULL e lógica de três valores]] — MATERIAS/P2 - Fluência de Dados BD.md:1427, :1457 e :1641 · FGV 2025, SEFAZ-PR (caderno TEC, Q10)

### 20/12

> [!question]- 20/12/2026 · P2 - Fluência de Dados BD · potência é ** no Python (análise enxuta do lote SM2 da /simulado)
> **Explicação do Tutor:**
> Python: ==potência **==, resto %, divisão inteira //, igualdade ==, atribuição =.
> O ^ no Python é XOR; potência com ^ é do R.
>
> > [!example]- 📊 Quadro de Confronto
> > | Operação | Python | R |
> > | --- | --- | --- |
> > | potência | ** | ^ ou ** |
> > | resto | % | %% |
> > | igualdade | == | == |
> > | atribuição | = | <- ou = |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Características, sintaxe e operadores]] — MATERIAS/P2 - Fluência de Dados BD.md:2733 e 2746

### 13/12

> [!question]- 13/12/2026 · P2 - Fluência de Dados BD · cliente instala VM e SO = IaaS, não PaaS (análise enxuta do lote SM2 da /simulado)
> **Explicação do Tutor:**
> Pergunta-chave: ==quem instala o sistema operacional?== Cliente → ==IaaS==. Provedor (cliente só sobe o código) → ==PaaS==. Provedor entrega o programa pronto → ==SaaS==. DaaS e CaaS do jeito da questão são distratores.
>
> > [!example]- 📊 Quadro de Confronto
> > | Modelo | O provedor cuida | O cliente cuida |
> > | --- | --- | --- |
> > | IaaS | hardware, rede, energia, virtualização | VM, SO, middleware, aplicação, dados |
> > | PaaS | tudo do IaaS + SO e runtime | aplicação e dados |
> > | SaaS | tudo | só uso e configuração de usuários |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]] — `MATERIAS/P2 - Fluência de Dados BD.md:1113` · TEC 102392047 Q23 (FGV TCE-PA 2024, adaptada)

### 07/12

> [!question]- 07/12/2026 · P2 - Fluência de Dados BD · no arquivo tradicional a estrutura fica embutida no programa; controle de concorrência é do SGBD (análise enxuta do lote R4 da /revisao)
> **Explicação do Tutor:**
> Pergunta sobre ==processamento de arquivos== pede o defeito: estrutura ==embutida no programa==, campo novo obriga a mudar a aplicação. ==SGBD==, independência de dados, abstração e transações ACID são o outro lado (banco de dados).
>
> > [!example]- 📊 Quadro de Confronto
> > | | Arquivos | Banco de dados (SGBD) |
> > | --- | --- | --- |
> > | Estrutura | embutida no programa | no catálogo (autodescritiva) |
> > | Mudou a estrutura | altera a aplicação | programa não muda (independência) |
> > | Multiusuário | sem controle central | SGBD controla concorrência (ACID) |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] — MATERIAS/P2 - Fluência de Dados BD.md:89-91 e 99

### 04/12

> [!question]- 04/12/2026 · P2 - Fluência de Dados BD · multivalorado = elipse de borda dupla (análise enxuta do lote P6 da /slot S5)
> **Explicação do Tutor:**
> No MER, ==borda dupla na elipse = multivalorado== (telefones); ==pontilhada = derivado== (idade); ==sublinhado = chave== (CPF).
>
> > [!example]- 📊 Quadro de Confronto
> > | Símbolo | Significa |
> > | --- | --- |
> > | elipse de borda dupla | multivalorado |
> > | elipse pontilhada | derivado |
> > | nome sublinhado | atributo-chave |
> > | retângulo duplo | entidade fraca |
> > | losango duplo | relacionamento de identificação |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] — `MATERIAS/P2 - Fluência de Dados BD.md:497-512` · TEC, MER, p. 1-11

> [!question]- 04/12/2026 · P2 - Fluência de Dados BD · participação total = linha dupla (análise enxuta do lote P6 da /slot S5)
> **Explicação do Tutor:**
> ==Total = linha dupla = obrigatória (mínimo 1)==; parcial = linha simples = opcional (mínimo 0).
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] — `MATERIAS/P2 - Fluência de Dados BD.md:510-511` e `:527` · TEC, MER, p. 5-10

> [!question]- 04/12/2026 · P2 - Fluência de Dados BD · composto não contém mais de um valor (análise enxuta do lote P6 da /slot S5)
> **Explicação do Tutor:**
> ==Composto = partes de um valor só== (endereço). ==Multivalorado = vários valores possíveis== (telefones), sem obrigação de ter mais de um.
>
> > [!example]- 📊 Quadro de Confronto
> > | Atributo | Divide em partes? | Vários valores? |
> > | --- | --- | --- |
> > | Composto | sim | não |
> > | Multivalorado | não | pode (0, 1 ou vários) |
> > | Simples | não | não |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] — `MATERIAS/P2 - Fluência de Dados BD.md:515` · TEC, MER, p. 4

> [!question]- 04/12/2026 · P2 - Fluência de Dados BD · quem recebe a FK é o lado N: Tabela1 1:n Tabela2 (análise enxuta do lote P6 da /slot S5)
> **Explicação do Tutor:**
> Ache a FK: ==a tabela que recebe a FK é o lado N==. Depois leia na ordem que o enunciado der: Tabela1 (dona da PK) 1 : n Tabela2 (com a FK).
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]] — `MATERIAS/P2 - Fluência de Dados BD.md:600` · Questoes/Cadernos 108835908:Q35 (FCC SEFAZ-AP 2022)

> [!question]- 04/12/2026 · P2 - Fluência de Dados BD · mínimo 0 = parcial, opcional; dependência de existência é mínimo 1 (análise enxuta do lote P7 da /slot S5)
> **Explicação do Tutor:**
> ==Mínimo 0 = opcional = parcial (linha simples)==. ==Mínimo 1 = obrigatória = total = dependência de existência (linha dupla)==.
>
> > [!example]- 📊 Quadro de Confronto
> > | Mínimo | Associação | Participação | Linha |
> > | --- | --- | --- | --- |
> > | 0 | opcional | parcial | simples |
> > | 1 | obrigatória | total (dependência de existência) | dupla |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] — `MATERIAS/P2 - Fluência de Dados BD.md:529-530` · TEC, MER, p. 5-10

### 27/11

> [!question]- 27/11/2026 · P2 - Fluência de Dados BD · Sistema de banco de dados = banco + SGBD (análise enxuta do lote P8 da /slot S5)
> **Explicação do Tutor:**
> ==Banco de dados== = os dados. ==SGBD== = software que cria e mantém (Oracle, MySQL, PostgreSQL). ==Sistema de banco de dados== = banco + SGBD. Se a alternativa diz que o sistema é só o software ou só as aplicações, está errada.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] — MATERIAS/P2 - Fluência de Dados BD.md:71

> [!question]- 27/11/2026 · P2 - Fluência de Dados BD · Campo novo sem alterar programas = independência de dados (análise enxuta do lote P8 da /slot S5)
> **Explicação do Tutor:**
> Programa que ==não muda== quando a tabela muda = ==independência de dados==. A ==abstração== é o meio. ==Múltiplas visões== trata de quem enxerga o quê, não de mudança de estrutura.
>
> > [!example]- 📊 Quadro de Confronto
> > | Característica | Ideia |
> > | --- | --- |
> > | Independência de dados | estrutura muda, programa não muda |
> > | Múltiplas visões | cada grupo vê só o seu interesse |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] — MATERIAS/P2 - Fluência de Dados BD.md:84

> [!question]- 27/11/2026 · P2 - Fluência de Dados BD · Em arquivos, campo novo obriga alterar a aplicação (análise enxuta do lote P8 da /slot S5)
> **Explicação do Tutor:**
> Arquivos: ==estrutura dentro do programa==, campo novo = ==mexer na aplicação==. SGBD: ==independência==. Abstração é o ==meio==, independência é o ==resultado==.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] — MATERIAS/P2 - Fluência de Dados BD.md:94

> [!question]- 27/11/2026 · P2 - Fluência de Dados BD · ACID: atomicidade, consistência, isolamento, durabilidade (análise enxuta do lote P8 da /slot S5)
> **Explicação do Tutor:**
> Vários usuários no mesmo dado: ==SGBD controla a concorrência==. ACID tem ==isolamento==, não integridade. Transação é unidade ==lógica==, não física.
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] — MATERIAS/P2 - Fluência de Dados BD.md:86

> [!question]- 27/11/2026 · P2 - Fluência de Dados BD · Princípios de Date × mecanismos que os realizam (análise enxuta do lote P8 da /slot S5)
> **Explicação do Tutor:**
> Na tabela de Date, decore os pares: ==integridade = chaves e restrições de domínio==; ==transações = ACID==; ==padronização = SQL e formatos==; ==segurança = controle de acesso e permissões==. Na hora da prova, ache o princípio e confira se o mecanismo da alternativa é o da mesma linha.
>
> > [!example]- 📊 Quadro de Confronto
> > | Princípio (Date) | Mecanismo |
> > | --- | --- |
> > | Melhoria na segurança | controle de acesso e permissões |
> > | Garantia de integridade | chaves PK/FK e restrições de domínio |
> > | Suporte a transações | ACID |
> > | Padronização | estruturas, formatos e linguagens (SQL) |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] — MATERIAS/P2 - Fluência de Dados BD.md:137

> [!question]- 27/11/2026 · P2 - Fluência de Dados BD · SGBD é o software; banco são os dados; sistema = banco + SGBD (análise enxuta do lote P9 da /slot S5)
> **Explicação do Tutor:**
> ==SGBD== é software que cria e mantém o banco; PostgreSQL, Oracle e MySQL são SGBDs.
> ==Banco de dados== são os dados armazenados.
> ==Sistema de banco de dados== = banco + SGBD. Na prova, pergunte-se: isso é o programa ou o dado?
>
> > [!example]- 📊 Quadro de Confronto
> > | Termo | O que é |
> > | --- | --- |
> > | Banco de dados | os dados |
> > | SGBD | o software (PostgreSQL) |
> > | Sistema de banco de dados | banco + SGBD |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] — MATERIAS/P2 - Fluência de Dados BD.md:71; MATERIAS/P2 - Fluência de Dados BD.md:73

### 20/11

> [!question]- 20/11/2026 · P2 - Fluência de Dados BD · dado incompleto ou de fonte duvidosa = Veracidade, não Valor (análise enxuta do lote P6 da /slot S5)
> **Explicação do Tutor:**
> 5 V's: ==Veracidade = qualidade e confiabilidade== (dado incompleto, de fonte duvidosa); ==Valor = benefício extraído da análise==. Ilusão de saber em 20/11.
>
> > [!example]- 📊 Quadro de Confronto
> > | V | Pergunta |
> > | --- | --- |
> > | Veracidade | posso confiar no dado? |
> > | Valor | o que ganho analisando? |
>
> > [!info]- 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- Big Data]] — `MATERIAS/P2 - Fluência de Dados BD.md:822-823`

### 13/11

> [!question]- 13/11/2026 · Fluência de Dados BD · SQL: o WHERE escolhe linhas, não colunas (P7 da /slot S5, reincidente do P4)
> **Explicação do Tutor:**
> ==SELECT escolhe colunas; WHERE escolhe linhas.== No DELETE não há lista de colunas: ele sempre apaga ==linhas inteiras==, e o WHERE só diz ==quais==. Sem WHERE, ==todas==, e a ==tabela fica vazia==.
>
> > [!example]- 📊 Quadro de Confronto
> > | Peça | Escolhe |
> > | --- | --- |
> > | lista do SELECT | colunas |
> > | WHERE | linhas |
> > | DELETE sem WHERE | todas as linhas, tabela fica |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]]


> [!question]- 13/11/2026 · Fluência de Dados BD · SQL: TRUNCATE × DELETE × DROP (P4 da /slot S5)
> **Explicação do Tutor:**
> Leia as pistas: ==todas as linhas== + ==estrutura fica== + ==mais rápido== = ==TRUNCATE==. O ==DELETE com WHERE== é o bisturi (só as linhas da condição); o ==DROP== é a demolição (some a tabela).
>
> > [!example]- 📊 Quadro de Confronto
> > | Comando | Apaga | Tabela fica? |
> > | --- | --- | --- |
> > | DROP | a tabela | não |
> > | TRUNCATE | todas as linhas, rápido | sim |
> > | DELETE WHERE | só as da condição | sim |
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#Remover, limpar, inserir e atualizar]]


### 01/11

> [!question]- 01/11/2026 · P2 - Fluência de Dados BD · Pivotamento é linhas em colunas; derretimento é o inverso
> **Pergunta:** erro da `/revisao` (rodada 2, com certeza): marquei que o pivotamento transforma colunas em linhas.
>
> **Explicação do Tutor:**
> Pivotar é montar a ==tabela dinâmica==: valores de uma coluna viram colunas novas (==linhas em colunas==). O ==derretimento== desmonta isso (==colunas em linhas==). Se a descrição diz "colunas em linhas", o nome é derretimento.
>
> > [!example]- 📊 Quadro de Confronto
> > | Operação | Sentido | Lembrete |
> > | --- | --- | --- |
> > | Pivotamento | linhas → colunas | pivô = tabela dinâmica |
> > | Derretimento | colunas → linhas | derreter = espalhar de volta |
> > | Junção | une por chave | só junta |
> > | Derivação | calcula valor novo | regra de negócio |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Fluência de Dados BD#Transformação]] (`MATERIAS/P2 - Fluência de Dados BD.md:923` e `:924`) · grifado em vermelho
> > **Seus erros:** [[ERRO Fluência de Dados BD#01/11]]
