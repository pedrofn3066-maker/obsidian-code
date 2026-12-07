---
disciplina: Fluência de Dados BD
bloco: Fluência de Dados
revisado:
prova: I
peso: 2
pontos: 0
origem: CE 2026 (novidade FCC)
prioridade: importante
pontos_rs: 0
peso_rs: 3
prioridade_rs: importante
prova_rs: II
foco: RFB 2023 (FGV) · desde 2026-12-05
---

# Fluência de Dados

## Percentual de cobrança (VINTEUM Fiscal 4.0)

*Fonte: Guia de Estudo Regular Fiscal 4.0 (VINTEUM) — bancas FCC, FGV e CEBRASPE. Mesma tabela vale para as 4 notas "Fluência de Dados" (BD/CD/SGE/SGE-C) — o guia trata como uma disciplina só.*

| Tópico                                       | %     |
| -------------------------------------------- | ----- |
| Linguagem SQL                                | 14,2% |
| Aprendizado de Máquina (Machine Learning)    | 9,9%  |
| Big Data                                     | 9,6%  |
| Data Warehouse e Data Mart                   | 7,0%  |
| Modelo Relacional                            | 4,8%  |
| Conceitos Iniciais e Gerais de IA            | 4,8%  |
| Governança de Dados                          | 4,5%  |
| Data Mining                                  | 4,5%  |
| LGPD                                         | 4,2%  |
| Processamento de Linguagem Natural (IA)      | 4,0%  |
| Python                                       | 3,5%  |
| Ferramentas de BI e Visualização de Dados    | 3,2%  |
| Fundamentos e Princípios da Ciência de Dados | 3,0%  |

## Checklist por importância (VINTEUM)

- [ ] Linguagem SQL [dom:: 3] [peso:: 14.2]
- [ ] Aprendizado de Máquina (Machine Learning) [dom:: 0] [peso:: 9.9]
- [ ] Big Data [dom:: 3] [peso:: 9.6]
- [ ] Data Warehouse e Data Mart [dom:: 4] [peso:: 7.0]
- [ ] Modelo Relacional [dom:: 4] [peso:: 4.8]
- [ ] Conceitos Iniciais e Gerais de IA [dom:: 0] [peso:: 4.8]
- [ ] Governança de Dados [dom:: 0] [peso:: 4.5]
- [ ] Data Mining [dom:: 0] [peso:: 4.5]
- [ ] LGPD [dom:: 0] [peso:: 4.2]
- [ ] Processamento de Linguagem Natural (IA) [dom:: 4] [peso:: 4.0]
- [ ] Python [dom:: 2] [peso:: 3.5]
- [ ] Ferramentas de BI e Visualização de Dados [dom:: 0] [peso:: 3.2]
- [ ] Fundamentos e Princípios da Ciência de Dados [dom:: 4] [peso:: 3.0]

> **Zero na âncora BA 2019** — disciplina nova, introduzida pela FCC em CE 2026  Prioridade: **importante**

A grande novidade dos editais fiscais recentes. Substitui a antiga "Noções de Informática" por algo bem mais próximo do trabalho real de um auditor: análise de dados aplicada à seleção de contribuintes e ao cruzamento de informações fiscais.

Se aparecer no edital baiano, é bloco de vantagem quase total: material escasso, concorrência sem repertório, e conteúdo que dialoga direto com Estatística e Auditoria.#

---

> [!info]- Como preencher
> Cada `- [ ]` é um tópico. Ajuste `[dom:: N]` de 0 a 5 ao estudar; acrescente `[rev:: AAAA-MM-DD]` para
> o painel te cobrar. Escreva o conteúdo logo abaixo do cabeçalho do tópico, no formato que quiser.



# Bloco A:

## - Conceitos Iniciais de Banco de Dados
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**SGBD e sistema de banco de dados** *(TEC · SGBD, p. 1–2)*

<mark>SGBD</mark> = <mark style="background:rgba(255,0,0,0.25)">conjunto de programas que</mark> **<mark style="background:rgba(255,0,0,0.25)">cria e mantém</mark>** um banco de dados (dá suporte à criação, consulta e manutenção dos dados). Ex.: Oracle, MySQL, PostgreSQL, SQL Server. <mark>Sistema de banco de dados</mark> = banco de dados **+** SGBD.

⚠️ Banco de dados (os dados) ≠ <mark style="background:rgba(255,0,0,0.25)">SGBD (o software)</mark> ≠ sistema de banco de dados (os dois juntos).

Fluxo: os **programas de aplicação** consultam ou manipulam (inserem, atualizam, excluem) os dados; o comando SQL é recebido pelo SGBD, que acessa o banco e devolve o resultado. No exemplo do PDF, o caixa da loja física e o site de compras são duas aplicações que acessam o mesmo banco de produtos e estoque (p. 2).

**Processamento de arquivos × SGBD** *(p. 2–3)*: no processamento tradicional de arquivos, cada usuário tinha o seu arquivo (várias cópias da mesma planilha). Com banco de dados, as informações ficam <mark>reunidas em um único local</mark> e cada usuário ou programa acessa o que lhe interessa, sempre atualizado.

**Características principais** *(p. 3–4; resumo p. 7)*

| Característica | O que significa |
| --- | --- |
| <mark>Natureza autodescritiva</mark> | O SGBD contém a descrição detalhada da própria estrutura (estrutura de cada arquivo, tipos, restrições), guardada no **catálogo de dados**. No processamento tradicional, cada aplicação precisa conhecer a estrutura do arquivo. |
| <mark>Isolamento entre programas e dados + abstração de dados</mark> | Os programas **não precisam ser alterados** quando a estrutura do banco muda: é a **<mark style="background:rgba(255,0,0,0.25)">independência de dados do programa</mark>**. A **abstração de dados** é a característica que a permite: o SGBD dá uma representação abstrata, sem detalhes de implementação. |
| <mark>Múltiplas visões</mark> | Para cada grupo de usuários são exibidas **apenas as informações de seu interesse**. |
| <mark>Compartilhamento de dados e transação multiusuário</mark> | Vários usuários e aplicações acessam os mesmos dados; o SGBD precisa **garantir o controle de concorrência**. As transações são unidades lógicas de trabalho que auxiliam o controle de concorrência e a consistência, com as quatro propriedades <mark style="background:rgba(255,0,0,0.25)">atomicidade, consistência, isolamento e durabilidade</mark>. |

> [!tip]- Lupa: abstração × independência de dados do programa
> **A ideia em uma frase:** a independência de dados do programa é o **resultado** (a aplicação não muda quando a estrutura muda) e a abstração de dados é o **meio** que a viabiliza (a aplicação enxerga o dado sem os detalhes de como ele é guardado).
>
> **O passo a passo:**
> 1. Abstração: o SGBD sabe quantos bytes o campo `data` ocupa e onde ele está no disco, mas só informa à aplicação que o campo devolve uma data no formato dd/mm/aaaa (TEC · SGBD, p. 3–4).
> 2. Independência: se um campo novo é incluído na tabela, <mark style="background:rgba(255,0,0,0.25)">nada muda para os programas</mark> que acessavam os outros dados da mesma tabela (p. 3).
> 3. Contraste: no processamento de arquivos a estrutura está **<mark style="background:rgba(255,0,0,0.25)">embutida nos programas</mark>**; incluir um campo no arquivo obriga a alterar a aplicação (p. 3).
>
> **O erro clássico:** a banca inverte a comparação e diz que, no processamento tradicional de arquivos, as aplicações "não precisam conhecer" a estrutura dos dados (é o contrário), ou troca causa e efeito entre abstração e independência.

**Características adicionais** *(p. 4–5)*

- **Controle de redundância:** <mark class="prova" style="background:rgba(0,170,170,0.28)">redundância é a duplicação desnecessária dos dados</mark> e pode levar à inconsistência; o SGBD deve controlá-la.
- **Restrição de acesso não autorizado:** vale para quem é de fora (nenhum acesso) e para usuários do banco que só podem ver parte das informações.
- **Processamento eficiente de consulta:** acesso eficiente e mecanismos de monitoramento e melhoria de desempenho.
- **Backup e recuperação:** técnicas de recuperação em caso de falha ou erro (ex.: queda de energia no meio de uma compra) e ferramentas de backup contra falha de disco.
- **Relacionamentos complexos:** o SGBD permite especificar relacionamentos entre os dados.
- **Restrições de integridade:** regras que os dados devem obedecer (ex.: produto vencido não pode ser vendido; salário não pode ficar abaixo do mínimo).

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Específicos) · Q2 (gab. C · preliminar)
> **Trecho usado:** "Controle de redundância: redundância é a duplicação desnecessária dos dados e pode levar à inconsistência; o SGBD deve controlá-la."
> **Como cobrou:** conceito — a certa é "(C) redução da redundância dos dados, à coordenação das transações concorrentes e à aplicação consistente de restrições de integridade"
> **Lastro:** PDF p. 2 · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q2]]

**Vantagens** *(p. 5–6)*

- **Potencial para garantir padrões:** repositório único, com nome e formato dos dados padronizados.
- **Tempo reduzido para desenvolver aplicações:** as aplicações podem ser desenvolvidas em paralelo à construção do banco, sem dependência.
- **Flexibilidade:** criar campos ou alterar a estrutura é fácil.
- **Disponibilidade de informações atualizadas:** o dado atualizado por um programa já aparece atualizado para todos.
- **Economias de escala:** o custo médio cai quando novos projetos usam o mesmo banco, ao mesmo custo de manutenção.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Catálogo e Dicionário de Dados|Catálogo e Dicionário de Dados]]: o catálogo é o objeto que materializa a natureza autodescritiva.
> - [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)|Transações (Locks, ACID, etc.)]]: ACID e controle de concorrência estão desenvolvidos lá.
> - [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices|Visão (View), Triggers, Índices]]: "múltiplas visões" liga a esse heading, ainda sem corpo.
> - [[P2 - Fluência de Dados BD#modelagem de um banco de dados|Modelagem de um banco de dados]]: no projeto físico se escolhe o SGBD.
> - [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)|Arquitetura ANSI/SPARC]]: a separação entre aplicação e banco que dá a independência de dados.

**Vantagens da abordagem de banco de dados (C. J. Date)** *(Estratégia, Bancos de Dados, p. 18-21)*

Antes dos SGBDs, cada setor mantinha seus próprios **arquivos esparsos**, com duplicação de dados, inconsistência (um setor corrigia o dado e o outro não) e falta de padronização. Na abordagem de banco de dados, os dados são definidos uma vez e ficam num repositório central. Princípios destacados por Date:

| Princípio | Ideia |
| --- | --- |
| Dados compartilháveis | acessados por diversas aplicações e usuários |
| Redução de redundância | minimiza a duplicação desnecessária |
| Minimização da inconsistência | menos informação conflitante ou desatualizada |
| Melhoria na segurança | controle de acesso e permissões pelo SGBD |
| Garantia de integridade | <mark style="background:rgba(255,0,0,0.25)">chaves primárias e estrangeiras e restrições de domínio</mark> |
| Suporte a transações | propriedades ACID |
| Padronização | <mark style="background:rgba(255,0,0,0.25)">estruturas, formatos e linguagens padronizadas (SQL)</mark> |
| Conciliação de conflitos | harmoniza necessidades de acesso de vários usuários e departamentos |


## - Arquitetura ANSI/SPARC (três esquemas)
- [ ] status [dom:: 2] [peso:: 3]

<mark>Arquitetura ANSI/SPARC</mark> (ou **arquitetura de três esquemas**), proposta em 1975 pelo ANSI: o objetivo é <mark>separar a aplicação do banco de dados físico</mark>, sem dependência desnecessária entre eles, e alcançar a **independência de dados** *(TEC · ANSI, p. 1–2)*.

⚠️ **Não é a mesma coisa que as fases de projeto** (conceitual → lógico → físico): as fases são etapas percorridas para **construir** o banco; os três esquemas são um design abstrato de banco de dados (p. 2).

| Nível | Esquema | O que descreve | Quantidade |
| --- | --- | --- | --- |
| **Interno** | esquema interno | estrutura **física**: como os dados são guardados no hardware, estruturas, índices, caminhos de acesso; é o nível de menor abstração | **um único** por banco |
| **Conceitual** | esquema conceitual | estrutura do banco para uma **comunidade de usuários**: quais dados são guardados, como se relacionam, restrições; oculta detalhes de implementação | **um único** por banco |
| **Externo (visão)** | esquemas externos ou visões do usuário | a parte do banco que interessa a um usuário ou grupo; oculta o resto e o que o usuário não está autorizado a acessar | **vários**, um por usuário (ou grupo) |

**Mapeamento:** toda solicitação do usuário é feita no esquema externo, convertida para o conceitual e depois para o interno; essa conversão entre níveis é o <mark>mapeamento</mark> (p. 3). Os três esquemas são só descrição dos dados: os <mark>registros são armazenados apenas no nível interno</mark> (p. 4).

**Independência de dados** *(p. 4–5)*: capacidade de **alterar um esquema de um nível sem alterar um esquema do nível mais alto**.

| Tipo | Capacidade | Exemplo do PDF |
| --- | --- | --- |
| <mark>Lógica</mark> | alterar o esquema **conceitual** sem alterar o esquema **externo** | incluir o campo validade na tabela produto não afeta a aplicação que consulta o valor do produto |
| <mark>Física</mark> | alterar o esquema **interno** sem alterar o conceitual (e, por consequência, o externo) | criar um índice para acelerar consultas não altera o esquema conceitual nem o externo; a única consequência é o ganho de desempenho |

**Na prática, nos SGBDs atuais** *(p. 5–6)*: a maioria **não implementa por completo** a arquitetura. A <mark>independência física é alcançada na maioria dos SGBDs</mark>; a <mark>independência lógica é muito difícil</mark>, porque as aplicações dependem muito da estrutura lógica dos dados que acessam.

> [!tip]- Lupa: mapeamento e independência lógica × física
> **A ideia em uma frase:** cada nível esconde do de cima os detalhes do de baixo, então dá para mexer num nível sem quebrar quem está acima.
>
> **O passo a passo:**
> 1. O usuário pede um dado no esquema **externo** (a visão dele).
> 2. O pedido é convertido para o **conceitual** e depois para o **interno**: cada conversão é um mapeamento (TEC · ANSI, p. 3).
> 3. Mudou o **interno** (ex.: índice novo)? Independência **física**: conceitual e externo seguem iguais.
> 4. Mudou o **conceitual** (ex.: campo validade em produto)? Independência **lógica**: o externo da aplicação que só lê o valor segue igual (p. 4–5).
>
> **O erro clássico:** a banca troca os pares ("independência lógica é alterar o esquema interno"), diz que os registros ficam no nível conceitual ou externo (ficam só no interno), ou diz que a independência lógica é a fácil de obter nos SGBDs atuais (é a difícil).

> [!example] 📊 Figura: Arquitetura ANSI/SPARC (3 esquemas) × Fases do Projeto de BD
> Figura ilustrativa (sem lastro). Separa visualmente os três esquemas (independência física × lógica) das 4 fases de construção (requisitos → conceitual → lógico → físico).
> ![[Grafico - ansi sparc e fases projeto.svg]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Conceitos e Fases de Projeto e Modelagem de Dados|Conceitos e Fases de Projeto]] e [[P2 - Fluência de Dados BD#modelagem de um banco de dados|Modelagem de um banco de dados]]: as fases conceitual, lógica e física **não** são os três esquemas.
> - [[P2 - Fluência de Dados BD#1.6 AS REGRAS DE CODD|Regras de Codd]]: a #8 (independência de dados físicos) e a #9 (independência lógica de dados) cobrem o mesmo par.
> - [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices|Visão (View), Triggers, Índices]]: índices (nível interno) e visões (nível externo), heading ainda sem corpo.

## - Conceitos e Fases de Projeto e Modelagem de Dados
- [ ] status [dom:: 1] [peso:: 3]

O projeto de banco de dados representa a estrutura em três níveis de abstração, que são **progressivos** (incidência alta). *(Estratégia, Bancos de Dados, p. 61-67, 91)*

| Modelo | O que faz | Dependência | Compreensão pelo usuário |
| --- | --- | --- | --- |
| **Conceitual** (alto nível) | o que é importante para o negócio: entidades, atributos e relacionamentos (DER); responde a "o que armazenar" | não depende de tecnologia | fácil |
| **Lógico** (de implementação ou representativo) | traduz o conceitual para um tipo de modelo de dados (ex.: relacional): tabelas, campos, tipos, chaves; trata relacionamentos, atributos compostos, multivalorados e derivados, e a normalização | <mark>depende do tipo de SGBD</mark> (relacional, hierárquico, rede, OO), não de um produto específico | média |
| **Físico** (baixo nível) | como os dados são armazenados no SGBD escolhido: tipos exatos, índices, particionamento, estrutura de arquivos, tuning | depende do SGBD específico | difícil |

⚠️ A maioria das questões adota que o modelo lógico **depende do SGBD**. Na FIOCRUZ 2024, a afirmativa "o modelo lógico é independente do tipo de SGBD" estava falsa (gabarito V, F, V); o modelo físico inclui os detalhes de desempenho. *(p. 66-67)*

**Projeto × arquitetura ANSI/SPARC**: se a questão não menciona a arquitetura, trata do projeto. A correspondência é aproximada: o modelo físico corresponde ao nível interno, o lógico ao nível conceitual, e <mark>não há correspondência direta entre o modelo conceitual do projeto e o nível externo</mark> da arquitetura. *(p. 67)*

> [!tip]- Lupa: os "conceituais" diferentes
> **A ideia:** a palavra "conceitual" aparece nas duas classificações com sentidos diferentes. No projeto, é o rascunho de negócio (DER). Na ANSI/SPARC, é o nível do meio, a estrutura lógica completa do banco.
> **Passo a passo:** pergunte qual classificação a questão usa. "Projeto, modelagem, DER, entidades": conceitual, lógico, físico. "Três esquemas, ANSI/SPARC, visões de usuário, independência de dados": externo, conceitual, interno. Na tradução entre elas, físico ↔ interno e lógico ↔ conceitual; o conceitual do projeto não tem par.
> **Erro clássico:** igualar o modelo conceitual do projeto ao nível externo, ou dizer que o modelo lógico independe do tipo de SGBD (FIOCRUZ 2024).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]]: os três esquemas e a independência física e lógica.
> - [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]]: o DER é a ferramenta do modelo conceitual.

## - Organização de Arquivos e Métodos de Acesso
- [ ] status [dom:: 2] [peso:: 3]
## - Recuperação de Dados em SGBDs
- [ ] status [dom:: 2] [peso:: 3]
## - Transações (Locks, ACID, etc.)
- [ ] status [dom:: 1] [peso:: 3]

**Transação** *(TEC · Transações, p. 1)*: <mark>unidade lógica de trabalho</mark> que executa um ou mais comandos SQL (inserir, remover, modificar ou recuperar dados). Ao final, as alterações são **confirmadas ou descartadas**. Exemplo do PDF: a transação *transferência* debita a conta de origem e credita a de destino; só está completa quando as duas operações ocorrem.

**Propriedades ACID** *(p. 1–3; resumo p. 8)*: devem ser garantidas pelo SGBD para assegurar a integridade e a validade das transações.

| Propriedade | O que garante | Exemplo do PDF |
| --- | --- | --- |
| <mark>Atomicidade</mark> | a transação é **indivisível**: ou é executada por completo, ou não é executada | queda de energia depois de debitar a origem: a operação é desfeita e o valor volta para a conta de origem |
| <mark>Consistência</mark> | leva o banco de um **estado consistente para outro estado consistente**; as restrições de integridade são sempre obedecidas | — |
| <mark>Isolamento</mark> | cada transação é executada de forma isolada: uma transação não concluída não afeta outra em andamento | 1 unidade em estoque e 2 clientes comprando: só um consegue |
| <mark>Durabilidade</mark> | os dados **permanecem registrados** independentemente de falha ou erro; garantida pelo sistema de recuperação (normalmente o **log**) | — |

**Estados de uma transação** *(p. 3, conforme Navathe)*

| Estado | Quando |
| --- | --- |
| **Ativo** | estado inicial; permanece nele enquanto executa |
| **Parcialmente confirmada** | terminou a execução; as informações **ainda não foram gravadas** no disco |
| **Confirmada** | após o commit; tudo é gravado **permanentemente** no disco |
| **Falha** | uma verificação do estado parcialmente confirmada falha, ou a transação é abortada no estado ativo |
| **Terminada** | sai do sistema; a que falhou ou abortou pode ser reiniciada depois pelo usuário |

**Problemas de concorrência** *(p. 4–5)*: a concorrência ocorre quando duas ou mais transações acessam o mesmo dado ao mesmo tempo; se for **descontrolada**, surgem estes problemas.

| Problema | Quando ocorre | Exemplo do PDF |
| --- | --- | --- |
| <mark>Leitura suja</mark> (*dirty read*) | a transação lê um dado alterado por outra que **ainda não foi confirmada** | estoque 10; A vende 2 (fica 8); B lê 8; A é abortada e o estoque volta a 10; B leu um dado sujo |
| <mark>Leitura não repetitiva</mark> (*nonrepeatable read*) | a transação lê o **mesmo dado duas vezes** e obtém **valores diferentes** | A lê estoque 5; B atualiza para 3; A lê de novo e obtém 3 |
| <mark>Leitura fantasma</mark> (*phantom read*) | a transação executa a **mesma consulta duas vezes** e obtém **número diferente de linhas** | outra transação inseriu ou excluiu linhas nesse intervalo |

**Controle de concorrência** *(p. 5–7)*: busca prevenir esses problemas e preservar o **isolamento** e a **consistência**. Um <mark>bloqueio</mark> é uma variável associada a cada item do banco que expressa o estado do item para as operações possíveis.

| Bloqueio | Estados | Regra |
| --- | --- | --- |
| **Binário** | 2: bloqueado / desbloqueado | bloqueado: quem quer acessar (ler **ou** escrever) entra na fila; na prática não é usado porque limita muito |
| **Compartilhado / exclusivo** (leitura / gravação) | 3: bloqueado para leitura (**compartilhado**), bloqueado para gravação (**exclusivo**), desbloqueado | compartilhado ativo: outras transações podem pegar compartilhado, mas **não exclusivo**; exclusivo ativo: **nem compartilhado nem outro exclusivo**; só uma transação modifica o dado. Limita menos que o binário porque várias transações podem ler o mesmo dado |

- <mark>Deadlock</mark> (impasse): duas ou mais transações têm bloqueios em objetos distintos, **cada uma quer o objeto da outra** e nenhuma libera o seu. Ex. do PDF: T1 tem a tabela 2 e quer a 1; T2 tem a tabela 1 e quer a 2 (p. 6–7).
- <mark>Starvation</mark> (inanição): a transação **espera indefinidamente** por um recurso, o que pode acontecer se o SGBD dá prioridade mais alta a outras sem considerar o tempo de espera. Solução: política justa, como fila **FIFO** (p. 7).
- **Controle por timestamp** (rótulo de tempo): a execução é ordenada pelo carimbo de data e hora de chegada; quem chegou antes executa primeiro. Diferente dos bloqueios, <mark>deadlocks não podem ocorrer</mark> (p. 7).

**Níveis de isolamento** *(p. 7 e 9)*: com bloqueios, os SGBDs geralmente oferecem quatro níveis, que diferem pelos problemas que permitem. "Sim" = o problema **pode ocorrer** naquele nível.

| Nível | Leitura suja | Leitura não repetitiva | Leitura fantasma |
| --- | --- | --- | --- |
| READ UNCOMMITTED | Sim | Sim | Sim |
| READ COMMITTED | Não | Sim | Sim |
| REPEATABLE READ | Não | Não | Sim |
| SERIALIZABLE | Não | Não | Não |

*(Quadro refeito a partir da figura do PDF, p. 7 e 9.)*

> [!tip]- Lupa: níveis de isolamento e bloqueios
> **A ideia em uma frase:** quanto mais alto o nível de isolamento, menos problemas de concorrência o SGBD permite; cada degrau do quadro elimina mais uma leitura anômala.
>
> **O passo a passo** (com o exemplo do estoque do PDF):
> 1. A vende 2 unidades (10 → 8) e ainda não confirmou. Se B lê 8, é **leitura suja**: só acontece em READ UNCOMMITTED.
> 2. A partir de READ COMMITTED, B só enxerga dado confirmado. Mas se A lê 5, B confirma 3 e A relê, A vê valores diferentes: **leitura não repetitiva**, que só some em REPEATABLE READ.
> 3. Se a consulta de A devolve um número diferente de linhas porque B inseriu ou excluiu, é **leitura fantasma**: só SERIALIZABLE a evita.
> 4. Nos bloqueios: o **exclusivo** barra qualquer outro bloqueio (nem leitura compartilhada nem outra escrita) enquanto durar, então ninguém lê o dado enquanto ele está sendo alterado; o **compartilhado** admite várias leituras ao mesmo tempo, mas barra o exclusivo (TEC · Transações, p. 5–6).
>
> **O erro clássico:** a banca inverte um "Sim/Não" do quadro (ex.: dizer que REPEATABLE READ ainda admite leitura não repetitiva), troca **deadlock** (espera circular por objetos) por **starvation** (espera indefinida por prioridade; a fila FIFO resolve), diz que timestamp também gera deadlock, ou atribui ao bloqueio compartilhado o que é do exclusivo.

> [!example] 📊 Figura: ciclo de estados da transação, matriz de isolamento e Locks × 2PC
> Figura ilustrativa (sem lastro). Destaca a escada de isolamento (3 → 2 → 1 → 0 anomalias) e a diferença entre *Exclusive Lock* (isolamento / evita *dirty read*) e 2PC/3PC (atomicidade distribuída).
> ![[Grafico - transacoes estados acid e isolamento.svg]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Banco de dados relacional; modelo entidade-relacionamento; normalização|Banco de dados relacional; modelo ER; normalização]] (linhas 452–456 da nota): a questão FGV com as alternativas A–E (trigger, shared lock, exclusive lock, 2PC, 3PC) sobre o que evita *dirty read*. A regra do exclusive lock está aqui, na tabela de bloqueios.
> - [[ERRO Fluência de Dados BD]]: entrada de 22/10 ("Transações: o que evita dirty read"), onde o caderno registra: Isolamento (o "I" do ACID) = locks; atomicidade em vários bancos = 2PC/3PC. O quadro de níveis de isolamento só existia lá como comentário do TEC.
> - [[P2 - Fluência de Dados BD#RECUPERAÇÃO DE DADOS|Recuperação de dados]]: a durabilidade depende do sistema de recuperação e do log.
> - [[P2 - Fluência de Dados BD#1.6 AS REGRAS DE CODD|Regras de Codd]]: a #5 inclui, entre os itens da sublinguagem de dados, os limites da transação (início, confirmação e reversão).
> - [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados|Conceitos Iniciais de Banco de Dados]]: compartilhamento de dados e transação multiusuário.

## - Visão (View), Triggers, Índices
- [ ] status [dom:: 2] [peso:: 3]

**Visões e índices** *(Estratégia, Modelagem Relacional, p. 80-89, 112-113)*

- **View (visão)**: tabela **virtual** definida por uma consulta SQL sobre uma ou mais tabelas reais. <mark>Não armazena dados fisicamente</mark> (salvo se materializada) e exibe o resultado da consulta a cada acesso. Simplifica o acesso, esconde colunas sensíveis, padroniza consultas e mostra a cada usuário só a parte relevante.
- **View materializada**: o resultado é <mark>gravado em disco</mark>, como tabela pré-calculada; consultas muito mais rápidas, sobretudo em agregações e junções sobre grandes volumes.
- **Índice**: estrutura auxiliar que acelera busca e recuperação, como o índice de um livro; em geral é uma **B-Tree** ou uma estrutura **hash**. Melhora consultas, filtros e junções, mas <mark>tem custo nas inserções, atualizações e exclusões</mark>, porque precisa ser mantido sincronizado.

| Índice | Característica |
| --- | --- |
| **Primário (clusterizado)** | <mark style="background:#fff88f">organiza **fisicamente** os dados da tabela</mark>, em geral pela chave primária: os dados ficam ordenados pelo índice |
| **Secundário (não clusterizado)** | criado em outras colunas muito usadas em buscas; <mark>não muda a ordem física</mark>, mantém um mapa dos valores para as posições |

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Otimização (Tuning) em Banco de Dados]]: tipos de índice (B-tree, hash, bitmap, full-text) por tipo de consulta.
> - [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]]: visões são do nível externo; índices, do interno.

## - Administração de Banco de Dados (DBA) e do Administrador de Dados (DA)
- [ ] status [dom:: 2] [peso:: 3]

Dois profissionais cuidam dos dados da organização, com nomes parecidos e papéis diferentes *(TEC · DBA, p. 1–3)*.

| | **DBA** (Administrador de Banco de Dados) | **DA** (Administrador de Dados) |
| --- | --- | --- |
| **Foco** | o <mark>banco de dados propriamente dito</mark>: conhece a fundo o SGBD e cuida de tarefas práticas, ligadas a como os dados são guardados fisicamente | os <mark>dados em si</mark>: identifica os dados de interesse da organização; cuida do planejamento, da modelagem e da padronização |
| **Tarefas (exemplos do PDF)** | definir o esquema do banco; melhorar a performance das consultas; gerenciar o controle de acesso; fazer backups; garantir a segurança; comprar software e hardware; dar suporte aos usuários | falar com os usuários para entender as necessidades; especificar os dados de interesse; escolher um modelo de dados; criar o dicionário de dados; documentar e padronizar os dados de uso comum |

As tarefas do DA ocorrem principalmente **antes da construção** do banco, porque depois as mudanças são em menor escala (p. 1).

⚠️ As questões tentam confundir misturando as funções: o DBA responde pelo banco em si; o DA pela modelagem e padronização dos dados, não pelo banco físico (p. 2).

*Questão do PDF (p. 2):* CEBRASPE, Analista de Controle Externo (TCE-MG), 2018. Pergunta qual é atribuição da **administração de dados**. Gabarito **E**, "identificar, documentar e modelar os dados que serão armazenados e gerenciados". As outras alternativas (definir e criar tabelas e índices, monitorar e ajustar a performance, manter o tempo de resposta do SGBD, conhecer o funcionamento do SGBD) são do DBA.

> [!tip]- Lupa: DBA × DA, como separar
> **A ideia em uma frase:** DBA mexe no **banco físico**; DA cuida do **significado e da padronização dos dados**.
>
> **O passo a passo:**
> 1. Pergunte: a tarefa mexe no banco e no SGBD (tabelas, índices, backup, performance, acesso, hardware)? É do **DBA**.
> 2. Ou é sobre quais dados importam e como padronizá-los (necessidades dos usuários, modelo de dados, dicionário de dados)? É do **DA**.
> 3. A pegadinha está nas listas do próprio PDF: "definir o **esquema do banco**" é do DBA, mas "escolher um **modelo de dados**" é do DA (p. 1–2).
>
> **O erro clássico:** a banca coloca uma tarefa de DBA (criar tabelas, ajustar performance) na lista do DA, como na alternativa A–D da questão CEBRASPE acima, ou atribui ao DBA a criação do dicionário de dados.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Catálogo e Dicionário de Dados|Catálogo e Dicionário de Dados]]: o DA cria o dicionário de dados; o catálogo é a estrutura do SGBD que guarda os metadados.
> - [[P2 - Fluência de Dados BD#- Segurança em Banco de Dados|Segurança em Banco de Dados]]: controle de acesso e segurança são tarefas do DBA; heading ainda sem corpo.
> - [[ERRO Fluência de Dados BD]]: a entrada de 22/10 sobre SGBD federado cita "esquema, armazenamento e DBA próprios" em cada sistema membro.

## - Segurança em Banco de Dados
- [ ] status [dom:: 2] [peso:: 3]
## - Outros Tipos e Modelos de Bancos de Dados
- [ ] status [dom:: 1] [peso:: 3]

**Classificação de SGBDs quanto ao modelo de dados** (incidência baixa) *(Estratégia, Bancos de Dados, p. 68-80)*

| Modelo | Organização | Uso típico |
| --- | --- | --- |
| **Relacional** | tabelas (linhas e colunas) ligadas por chaves primárias e estrangeiras; base na álgebra relacional; SQL | bancos, ERPs, regras de negócio rígidas |
| **Hierárquico** | <mark>árvore</mark>: cada filho tem um só pai; o pai pode ter vários filhos; irmãos em ordem definida | legados e mainframes; rápido quando os dados são realmente hierárquicos |
| **Em rede** | evolução do hierárquico: <mark>um registro pode ter vários pais</mark>; grafos | redes de transporte, telecomunicações, manufatura |
| **Orientado a objetos** | objetos completos, com atributos e métodos; classes, herança, encapsulamento | CAD, simulações, sistemas científicos |
| **Objeto-relacional** | tabelas e SQL, mais tipos personalizados, coleções, herança, métodos, JSON, XML | relacional robusto com mais liberdade de modelagem |
| **NoSQL** | modelos não tabulares para grandes volumes | ver o heading NoSQL |

⚠️ Na SELECON (CM Várzea Grande 2022), a estrutura em árvore com um só pai e irmãos ordenados era o modelo **hierárquico**. No CESPE (CAU-BR 2024), ocultar a implementação interna da classe e expor interfaces públicas é **encapsulamento**. *(p. 70-72)*

- **SGBD Federado × Multibanco:**
  - **Federado:** cada banco membro mantém **autonomia local** (esquema, armazenamento e DBA próprios), enquanto uma camada de integração (*middleware*) com **esquema global** permite consulta unificada.
  - **Multibanco:** autonomia completa, **sem esquema global** compartilhado.
- **Banco de Dados Vetorial:** armazena dados como **vetores numéricos de dimensão fixa (*embeddings*)** e executa buscas por **similaridade** (ex.: distância cosseno/euclidiana) — muito usado em IA generativa (RAG) e busca semântica (não confundir com banco relacional!).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#NoSQL]]: os modelos não relacionais em detalhe.

## - Catálogo e Dicionário de Dados
- [ ] status [dom:: 2] [peso:: 3]

O **catálogo de dados** (ou **dicionário de dados**) é a estrutura do SGBD que <mark>armazena a descrição de todos os objetos do banco</mark> *(TEC · Catálogo, p. 1–2)*: nomes de tabelas e colunas, tipos de cada coluna, restrições, visões, índices, papéis dos usuários, funções, stored procedures, triggers e outras informações. Ou seja, guarda os <mark>metadados</mark> (dados sobre outros dados).

- É o objeto que torna o banco <mark>autodescritivo</mark>: o banco conhece a própria estrutura.
- Pode ser acessado pelos **usuários** e pelo **próprio SGBD**; por isso as aplicações não precisam guardar a estrutura dos dados (p. 1).
- No SGBD relacional, costuma ficar em **tabelas especiais**, e o usuário acessa **views** criadas a partir delas. Exemplo do PDF: consultar o catálogo para saber se uma coluna é chave estrangeira de alguma outra tabela (p. 1–2).
- ⚠️ Os usuários só têm permissão para **visualizar** o catálogo. Quem registra as alterações é o próprio SGBD: o usuário executa comandos DDL (ex.: CREATE TABLE, DROP INDEX) e o SGBD atualiza o catálogo (p. 2).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#1.6 AS REGRAS DE CODD|Regras de Codd]]: a #4 (catálogo online dinâmico, consultável com a mesma linguagem dos dados) e a #10 (restrições de integridade guardadas no catálogo, não nos programas).
> - [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados|Conceitos Iniciais de Banco de Dados]]: a natureza autodescritiva é uma das características do SGBD.
> - [[P2 - Fluência de Dados BD#- Administração de Banco de Dados (DBA) e do Administrador de Dados (DA)|DBA e DA]]: o DA cria o dicionário de dados.
> - [[P2 - Fluência de Dados BD#- Consultas e Comandos em SQL|Consultas e Comandos em SQL]]: CREATE TABLE e DROP são os comandos que o SGBD registra no catálogo.


# Bloco B:

## - Conceitos e Fundamentos de Modelo Relacional;
- [ ] status [dom:: 2] [peso:: 3] [prova:: 2]

- A principal diferença entre as restrições **PRIMARY KEY** e **UNIQUE** está no tratamento de valores NULL. Ambas impõem unicidade aos valores armazenados, impedindo a ocorrência de duplicidades. Entretanto, <mark class="prova" style="background:rgba(0,170,170,0.28)">a chave primária também exige que todos os seus atributos sejam obrigatoriamente preenchidos, ou seja, não admite valores NULL</mark>.

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q37 (gab. A · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q31 (gab. D · preliminar)
> **Trecho usado:** "a chave primária também exige que todos os seus atributos sejam obrigatoriamente preenchidos, ou seja, não admite valores NULL"
> **Como cobrou:** troca de termo — a errada (D) "A chave primária admite valor nulo em uma de suas colunas, desde que outro atributo da tabela garanta a distinção inequívoca entre as tuplas armazenadas" contraria a nota; a certa é "(A) A chave estrangeira é o atributo, ou o conjunto de atributos, que referencia a chave primária de outra tabela, assegurando a integridade referencial entre elas" (a definição de chave estrangeira não está na nota).
> **Como cobrou:** conceito — a certa é «(D) … estabelecer a Chave Primária para identificar cada registro de forma única, enquanto a Chave Estrangeira … garantir a Integridade Referencial»; (A) admite chave primária nula
> **Lastro:** PDF p. 13 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q37]] · PDF p. 7 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q31]]

-- A Forma Normal Boyce-Codd **(FNBC)** é uma forma de normalização em bancos relacionais que busca eliminar problemas de atualização e garantir a integridade dos dados. É mais rigorosa do que a 3NF e se baseia nas dependências não triviais. Conforme a regra, uma tabela está na **FNBC** se, e somente se, para cada uma de suas dependências não triviais X → Y, X é uma superchave. **Segundo Silberschatz, Korth e Sudarshan:**

> Uma relação de esquema R está na forma normal de Boyce-Codd (BCNF) se, e somente se, para cada uma de suas dependências X → Y que são não triviais (ou seja, Y ∉ X), X é uma superchave para R.
> 
> Uma superchave para uma relação é um conjunto de atributos tal que a relação não contém duas tuplas (ou linhas) com o mesmo valor para esses atributos. Ou seja, um conjunto de atributos X é uma superchave para uma relação R se a dependência funcional X → R é satisfeita pela relação R.
> 
> <mark class="prova" style="background:rgba(0,170,170,0.28)">A condição BCNF é mais forte que a condição 3NF.</mark> Em outras palavras, toda relação que está na BCNF também está na 3NF. No entanto, uma relação pode estar na 3NF, mas não na BCNF.

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q35 (gab. B · preliminar)
> **Trecho usado:** "A condição BCNF é mais forte que a condição 3NF. Em outras palavras, toda relação que está na BCNF também está na 3NF."
> **Como cobrou:** conceito — ordem de aplicação das formas normais; a certa é "(B) 2, 4, 1, 3" (1FN, 2FN, 3FN, BCNF). O item (3) diz "Forma normal de Boyce-Codd, que trata das dependências funcionais cujo determinante não é chave candidata". A nota cobre só o BCNF; 1FN a 3FN não estão nela.
> **Lastro:** PDF p. 13 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q35]]
- Dessa forma, considerando o comando SQL para criação da tabela, podemos identificar os seguintes atributos:  
>**A int not null UNIQUE,** 
   **B int not null UNIQUE,** 
  **C int**

Onde,
**A → B**  (B é determinado por A)
**B → A**  (A é determinado por B)
**A → C**  (C é determinado por A)
**B → C**  (C é determinado por B)
Assim, cada uma dessas dependências é "não trivial" pois não é uma repetição da mesma informação. Além disso, tanto **A** quanto **B** são superchaves, porque são únicos e não nulos. Logo, todas as quatro dependências atendem à condição da **FNBC**.

**Chaves e restrições de integridade** *(Estratégia, Modelagem Relacional, p. 5-57, 106-110)*

O modelo relacional representa os dados por linguagem matemática (teoria dos conjuntos e lógica de predicados de primeira ordem), como uma coleção de relações (tabelas). A quantidade de colunas de uma relação é o seu **grau** ou **aridade**. *(p. 105, 107)*

| Chave | Descrição |
| --- | --- |
| **Superchave** | uma ou mais colunas que, juntas, identificam uma linha de forma unívoca |
| **Candidata** | superchave de tamanho <mark>mínimo</mark>; candidata a primária |
| **Primária** | candidata escolhida para identificar as linhas (em geral, sublinhada) |
| **Alternativa** | candidata não escolhida como primária |
| **Composta** | formada por dois ou mais atributos |
| **Natural** | já existe no mundo real |
| **Artificial / substituta** (*surrogate*) | criada pelo banco quando não há identificador natural adequado |
| **Estrangeira** | referencia a chave candidata de outra tabela ou da própria (autorreferência) |

⚠️ A definição genérica diz que a chave estrangeira referencia a chave **candidata**; o **Cebraspe** adota que referencia a chave **primária**. A chave estrangeira **pode ser nula** quando o relacionamento é opcional (cardinalidade mínima zero); a primária nunca. *(p. 64-65, 109)*

| Restrição | Garante | Implementação |
| --- | --- | --- |
| **Domínio** | tipo, formato e valores válidos do atributo | CHECK |
| **Integridade de entidade** | cada linha é única e o identificador não é nulo | PRIMARY KEY |
| **Integridade referencial** | a chave estrangeira não aponta para registro inexistente | FOREIGN KEY |
| **Definida pelo usuário** | regras de negócio não cobertas pelas anteriores | — |

Ao excluir um registro referenciado, o SGBD pode ser configurado para **proibir** a exclusão, **excluir em cascata** os dependentes, **pôr nulo** ou **pôr um valor padrão** na chave estrangeira. *(p. 65)*

### 1.6 AS REGRAS DE CODD
- [ ] status [dom:: 2] [peso:: 3]
Foram criadas para definir o que é necessário para que um SGBD seja considerado relacional:

- #1: as regras para informações
    - _"Todas as informações em um banco de dados relacional são representadas explicitamente no nível lógico e exatamente de uma maneira - por valores em tabelas"._
- #2: a regra de acesso garantido
    - _"Cada e todos os dados (valor atômico) em um banco de dados relacional têm a garantia de serem logicamente acessíveis pela reclassificação de uma combinação de nomes de tabelas, valor de chave primária e nome de coluna"._
- #3: tratamento sistemático de valores nulos
    - _"Valores nulos (distintos da string de caracteres vazia ou de uma string de caracteres em branco ou de qualquer outro número) são suportados completamente em um SGBD relacional para representar de maneira sistemática as informações ausentes, independentemente do tipo de dados"._
- #4: Catálogo online dinâmico baseado no modelo relacional
    - "A descrição da base de dados é representada no nível lógico da mesma maneira que os dados comuns, de modo que os usuários autorizados podem aplicar a sua interrogação a mesma linguagem relacional que se aplicam aos dados regulares."
- #5: A regra da sublinguagem de dados abrangentes
    - "Um sistema relacional pode suportar vários idiomas e vários modos de uso do terminal (por exemplo, o modo de preencher as lacunas). No entanto, deve haver pelo menos uma linguagem cujas declarações sejam expressas, por alguma sintaxe bem definida, como cadeias de caracteres e que seja abrangente no suporte de todos os seguintes itens:
        - Definição de dados.
        - Definição da visualização.
        - Manipulação de dados (interativa e por programa).
        - Restrições de integridade.
        - Autorização.
        - Limites da transação (início, confirmação e reversão)."
- #6: A regra da visualização atualização
    - _"Todas as visualizações que são teoricamente atualizáveis também são atualizáveis pelo sistema."_
- #7: Inserção, atualização e exclusão de alto nível
    - _"A capacidade de lidar com uma relação de base ou uma relação derivada como um único operando se aplica não apenas à recuperação de dados, mas também à inserção, atualização e exclusão de dados."_
- #8: Independência de dados físicos
    - _"Atividades de programas e atividades de terminais permanecem logicamente intactos sempre que alguma alteração ocorrer na representação de armazenamento ou métodos de acesso."_
- #9: Independência lógica de dados
    - "Programas de aplicações e as atividades de terminais permanecem logicamente intactos quando são feitas alterações de qualquer tipo as tabelas básicas que preservam informações que teoricamente permitem a estabilização dos dados."
- #10: Independência de integridade
    - _"Restrições de integridade específicas para um banco de dados relacional em particular devem ser definidas na sublinguagem de dados relacionais passíveis de serem armazenadas no catálogo, não nos programas de aplicação."_
- #11: Independência de distribuição
    - "Um SGBD relacional tem independência de distribuição"
- #12: A regra de não subversão

**Complementos às regras de Codd** *(Estratégia, Modelagem Relacional, p. 90-102, 114)*

O PDF numera as regras de **0 a 12**. A **regra 0** (fundamental ou base) diz que um sistema só é relacional se gerenciar os dados exclusivamente pelas suas capacidades relacionais. A **regra 11** (independência de distribuição) exige que a distribuição dos dados entre servidores seja transparente para o usuário. A **regra 12** (não subversão) diz que nenhuma operação de baixo nível pode violar as regras de integridade do modelo.

⚠️ **AFRE-RS 2018 (CESPE)**: perguntou em que consiste uma das regras de Codd, e o gabarito foi a **independência de distribuição**. Os distratores falavam em linguagem de programação no SGBD, em subversão das regras por linguagem de baixo nível e em não tratar as atualizações de visões. *(p. 96)*


## - Modelo Entidade-Relacionamento (MER)
- [ ] status [dom:: 2] [peso:: 3]
- #tec/resumo 
(https://www.tecconcursos.com.br/aulas/materias/141/assuntos/4953). 

![[Pasted image 20260820150332.png|724]]

O **MER** é um dos modelos conceituais mais usados em projeto de banco de dados: representação **abstrata**, sem detalhes de implementação, de fácil entendimento mesmo por quem não é da área. Baseia-se em entidades, atributos e relacionamentos *(TEC · MER, p. 1)*.

**Notação** *(p. 1–11; legendas p. 16–17)*

| Componente | Representação | Núcleo |
| --- | --- | --- |
| **Entidade** | retângulo | "objeto" do mundo real, físico (cliente, veículo) ou abstrato (venda, conta bancária) |
| **Atributo** | elipse | informação que caracteriza a entidade |
| Atributo **composto** | estrutura de árvore, ligando o atributo aos subatributos | pode ser dividido em partes (Endereço → rua, número, bairro...) |
| Atributo **multivalorado** | elipse de **borda dupla** | <mark style="background:rgba(255,0,0,0.25)">pode conter vários valores (telefone)</mark> |
| Atributo **derivado** | elipse de **bordas pontilhadas** | obtido de outros atributos armazenados (idade, a partir da data de nascimento) |
| Atributo-**chave** | nome **sublinhado** | único para cada registro da entidade (CPF) |
| **Relacionamento** | losango | como as entidades se associam |
| Entidade **fraca** | retângulo dentro de retângulo | não tem atributo-chave |
| Relacionamento de **identificação** | losango de borda dupla | liga a entidade fraca à forte |
| **Chave parcial** | sublinhado **pontilhado** | identifica a fraca entre as ligadas à mesma entidade forte |
| Participação **total** | linha **dupla** | <mark style="background:rgba(255,0,0,0.25)">a entidade precisa estar no relacionamento para existir</mark> |
| Participação **parcial** | linha **simples** | não é necessário estar no relacionamento |

> [!example]- 🖼️ Notação do MER (lupa visual)
> Desenho da tabela acima (TEC · MER, p. 1–11); os nomes dentro das figuras são exemplo ilustrativo (sem lastro).
> ![[mer-notacao.svg]]

Outros tipos de atributo (p. 2–5): **simples** (atômico) = indivisível (CPF); de **valor único** = um só valor (data de nascimento); **armazenado** = salvo no banco; **domínio** = conjunto de valores válidos do atributo.

⚠️ **Composto × multivalorado** (p. 4): <mark style="background:rgba(255,0,0,0.25)">o composto se divide em vários atributos simples</mark> e **não contém mais de um valor**; o multivalorado **pode** assumir vários valores (não é obrigatório ter mais de um: a pessoa pode ter nenhum, um ou vários cursos de graduação).

> [!tip]- Lupa: composto × multivalorado
> **A ideia em uma frase:** composto é sobre **partes** de um valor; multivalorado é sobre **quantidade** de valores.
>
> **O passo a passo:** o PDF dá o teste: *uma pessoa pode ter mais de um nome?* Não, então `nome` é **composto** (prenome + sobrenome). *Uma pessoa pode ter mais de um curso superior?* Pode, então `curso de graduação` é **multivalorado**, mesmo que algumas pessoas tenham zero ou um (TEC · MER, p. 4).
>
> **O erro clássico:** a banca chama de multivalorado um atributo que só se divide em partes (endereço) ou de composto um que admite vários valores (telefone), ou exige que o multivalorado tenha sempre mais de um valor (o termo é *pode*).

**Relacionamentos** *(p. 5–10)*

- **Grau** = quantas entidades participam: 1 (unário), 2 (binário, o mais comum), 3 (ternário).
- **Papel** = função da entidade no relacionamento; pode ser omitido nos binários, mas é essencial nos **recursivos**.
- **Recursivo** (unário, auto-relacionamento): a entidade se relaciona com ela mesma. Ex.: Empregado *supervisiona* Empregado, com papéis de supervisor e supervisionado.
- **Cardinalidade** = número **mínimo e máximo** de instâncias de uma entidade que podem estar associadas a outra, na notação **(x, y)**. Mínimo **1** = associação **obrigatória**; mínimo **0** = **opcional**. Na prática é comum representar só os máximos: **1:1**, **1:N** (e N:1) e **N:N**.
- **Restrição de participação** = <mark style="background:rgba(255,0,0,0.25)">forma alternativa de representar a cardinalidade mínima</mark>: *total* (dependência de existência, linha dupla) × *parcial* (linha simples). Ex.: Departamento tem participação total (precisa ser gerenciado por um empregado); Empregado, parcial.
- **Atributo de relacionamento**: propriedade do relacionamento, não de uma entidade. Ex.: a data de matrícula do aluno na disciplina vai no relacionamento, porque o aluno cursa várias disciplinas e a disciplina tem vários alunos.

**Notação pé de galinha** *(p. 9; legenda refeita da figura)*: notação alternativa para a cardinalidade, que as bancas gostam de explorar.

| Símbolo junto à entidade | Significado |
| --- | --- |
| traço + círculo | zero ou um |
| um traço | um |
| dois traços | um e apenas um |
| "garra" + círculo | zero ou vários |
| "garra" + traço | um ou vários |
| "garra" | vários |

> [!tip]- Lupa: ler a cardinalidade do lado oposto
> **A ideia em uma frase:** a cardinalidade escrita junto de uma entidade diz **quantas ocorrências dela** se associam a **uma** ocorrência da outra entidade, então se lê olhando o lado oposto.
>
> **O passo a passo** (exemplo do PDF, p. 8–9): no desenho Aluno–Disciplina, junto de **Disciplina** está "um ou vários" e junto de **Aluno** está "zero ou vários". Leitura: um **aluno** cursa uma ou várias **disciplinas**; uma **disciplina** é cursada por nenhum ou vários **alunos**. Com só os máximos, fica N:N.
>
> **O erro clássico:** ler o símbolo do mesmo lado da entidade analisada (e inverter "zero ou vários" com "um ou vários"), ou confundir cardinalidade mínima (0 ou 1) com participação total/parcial.

**Entidade fraca** *(p. 10–11)*: a entidade **forte** (proprietária) tem atributo-chave. A **fraca** não tem atributo capaz de identificar uma ocorrência sozinha, então **precisa estar associada a uma entidade forte para existir**, por um relacionamento de identificação. A **chave parcial** identifica a fraca entre as ligadas à mesma forte. Exemplo do PDF: Autor (CPF, nome) escreve Livro (só título). Livros diferentes podem ter o mesmo título, mas um autor não repete título; logo o par **(CPF, Título)** identifica o livro.

> [!tip]- Lupa: forte × fraca e a chave parcial
> **A ideia em uma frase:** a fraca só se identifica **pelo par** (chave da forte + chave parcial), e por isso não existe sem a forte.
>
> **O passo a passo:** Livro não tem chave própria (títulos repetem entre autores); dentro de **um** autor, o título não repete, então é chave **parcial** (sublinhado pontilhado). Identificar um livro = olhar (CPF do autor, Título) (TEC · MER, p. 11).
>
> **O erro clássico:** a banca diz que a entidade fraca "tem atributo-chave próprio", ou chama a chave parcial de chave primária da entidade fraca isoladamente.

**MER estendido** *(p. 12–15)*: o MER básico descreve a maioria dos bancos e, segundo o professor, representa 95% do que as bancas cobram; o estendido agrega conceitos para modelagens mais complexas.

- **Herança**: entidades com atributos em comum e características particulares. As **subclasses** (subtipos) herdam **todos os atributos e relacionamentos** da **superclasse** (supertipo). Ex.: Cliente → Cliente PF (CPF, data de nascimento) e Cliente PJ (CNPJ).
- **Especialização** = definir subclasses a partir de uma entidade. **Generalização** = o caminho inverso, definir a superclasse a partir das subclasses.
- Não há padrão de representação (também se usa um triângulo ligando a superclasse às subclasses).

| Restrição | Pergunta que responde | Tipos |
| --- | --- | --- |
| <mark>Disjunção</mark> | a entidade pode pertencer a **mais de uma** subclasse? | **disjunta** ("d"): no máximo uma (veículo é carro **ou** moto); **sobreposição** ("o", *overlapping*): pode pertencer a mais de uma (pessoa pode ser trabalhador **e** estudante) |
| <mark>Completude</mark> | a entidade da superclasse **tem que** pertencer a alguma subclasse? | **total**: tem que pertencer a uma (cliente é PF ou PJ, não só "cliente"); **parcial**: pode não pertencer a nenhuma (funcionário pode ser gerente, revisor ou só funcionário) |

Uma restrição **não substitui** a outra; as combinações são disjunção total, disjunção parcial, sobreposição total e sobreposição parcial (p. 15).

> [!warning]- Erro de digitação no PDF
> Na p. 14, o exemplo de completude total diz "Cliente PJ (pessoa física)". Pelo contexto do próprio PDF (PF = pessoa física, PJ = jurídica), é erro de digitação; a nota segue o sentido do texto.

> [!tip]- Lupa: disjunção × completude
> **A ideia em uma frase:** são duas perguntas independentes sobre a mesma especialização: *quantas* subclasses por vez (disjunção) e *se é obrigatório* ter subclasse (completude).
>
> **O passo a passo:** (1) Pode estar em duas subclasses ao mesmo tempo? Não = disjunta; sim = sobreposição. (2) Pode ficar só na superclasse? Não = total; sim = parcial. Responda as duas e tem-se uma das quatro combinações. Ex. do PDF: cliente é PF **ou** PJ (nunca os dois, nunca nenhum) = disjunção total (TEC · MER, p. 13–15).
>
> **O erro clássico:** usar "total/parcial" para responder se pode pertencer a duas subclasses, ou "disjunta/sobreposição" para responder se é obrigatório pertencer a uma.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#modelagem de um banco de dados|Modelagem de um banco de dados]]: o MER é a ferramenta da fase de modelagem conceitual (a questão IBAM Guarulhos Q39 cobrou a ordem das fases).
> - [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional|Modelagem e Mapeamento ER-relacional]]: próximo passo, do MER para tabelas; heading ainda sem corpo.
> - [[P2 - Fluência de Dados BD#- Consultas e Comandos em SQL|Consultas e Comandos em SQL]]: a chave primária composta da tabela LIVRO usa o mesmo par (CPF_AUTOR, TITULO) da entidade fraca.
> - [[P2 - Fluência de Dados BD#NoSQL|NoSQL]]: atributo composto também aparece como atributo aninhado em documentos.




## - Modelagem e Mapeamento ER-relacional
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

A **cardinalidade** indica quantas ocorrências de uma entidade podem ou devem associar-se a outra e define a estrutura física. A solução ideal de mapeamento depende do tipo de relacionamento (incidência média). *(Estratégia, Modelagem Relacional, p. 58-79, 111)*

| Relacionamento | Solução ideal |
| --- | --- |
| **1:1** | depende da cardinalidade mínima, com três possibilidades (nova tabela, chave estrangeira ou fusão de tabelas); cai pouco em prova |
| **1:N** | <mark>chave estrangeira do lado N</mark> (ex.: <mark style="background:rgba(255,0,0,0.25)">o cartão recebe a chave da pessoa</mark>) |
| **N:N** | <mark>nova tabela</mark> (associativa), com as chaves primárias das duas tabelas e eventuais atributos do relacionamento |

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Específicos) · Q5 (gab. A · preliminar)
> **Trecho usado:** "N:N | nova tabela (associativa), com as chaves primárias das duas tabelas e eventuais atributos do relacionamento"
> **Como cobrou:** conceito — a certa é a (A), PRIMARY KEY(id_funcionario, id_projeto) e uma FOREIGN KEY para cada tabela
> **Lastro:** PDF p. 3 · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q5]]

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Específicos) · Q4 (gab. D · preliminar)
> **Trecho usado:** "1:N | chave estrangeira do lado N (ex.: o cartão recebe a chave da pessoa)"
> **Como cobrou:** conceito — a certa é a (D), PROCESSO(id_processo PK, situacao, id_departamento FK → DEPARTAMENTO); FK no lado N
> **Lastro:** PDF p. 3 · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q4]]

⚠️ **SEFAZ-RS 2018 (CESPE, Assistente Administrativo Fazendário)**: o relacionamento que implica criar uma terceira tabela, para onde vão as chaves primárias e os atributos das duas originais, é o **N:N**. Os distratores eram 1:1, 1:N, autorrelacionamento 1:N e ternário. *(p. 63)*

> [!tip]- Lupa: onde vai a chave?
> **A ideia:** a chave estrangeira mora onde há "um só" do outro lado.
> **Passo a passo:** (1) Pergunte, de cada lado, "quantos do outro lado, no máximo?". (2) Se um lado tem "muitos" e o outro "um" (1:N), a chave do lado 1 vai para a tabela do lado N: cada cartão tem uma pessoa, então o cartão guarda a chave da pessoa. (3) Se os dois lados têm "muitos" (N:N), nenhum dos dois consegue guardar uma lista de chaves: cria-se a tabela associativa. (4) 1:1: olhe a cardinalidade mínima.
> **Erro clássico:** pôr a chave estrangeira no lado 1, ou achar que a chave estrangeira não pode ser nula. Pode, quando a participação é opcional (o aluno ainda não matriculado, p. 64).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]]: as cardinalidades vêm do diagrama ER.
> - [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]]: chaves estrangeiras e integridade referencial.

## - Álgebra Relacional
- [ ] status [dom:: 2] [peso:: 3]
## - Normalização
- [ ] status [dom:: 2] [peso:: 3]
- #tec/resumo 
(https://www.tecconcursos.com.br/aulas/materias/141/assuntos/2380).

Processo sistemático de decomposição de tabelas relacionais para **eliminar redundâncias desnecessárias** e **anomalias de inserção, atualização e exclusão**. As formas normais são **cumulativas** (para estar na 3FN, precisa estar antes na 1FN e na 2FN).

| Forma Normal | Requisito prévio | O que elimina | Critério técnico de prova (FCC / Discursiva) |
| --- | --- | --- | --- |
| **1FN** | — | Atributos **multivalorados**, compostos e grupos repetitivos | Todos os atributos devem ser **atômicos** (indivisíveis; 1 valor por célula) |
| **2FN** | 1FN | **Dependência funcional parcial** | Todo atributo não-chave depende da **chave primária inteira** (só há risco de violar 2FN com **PK composta**!) |
| **3FN** | 2FN | **Dependência funcional transitiva** (não-chave $\to$ não-chave) | Para toda dependência não trivial $X \to A$: **$X$ é superchave OU $A$ é membro de chave candidata** |
| **FNBC** | 3FN | Dependência em que determinante não é superchave | Para toda dependência não trivial $X \to Y$: **$X$ tem que ser superchave** (sem a 2ª saída da 3FN!) |
| **4FN** | FNBC | **Dependência multivalorada** ($X \twoheadrightarrow Y$) | Elimina dois ou mais fatos multivalorados independentes na mesma tabela |
| **5FN** | 4FN | **Dependência de junção** (*join dependency*) | Elimina anomalias resolvíveis por projeções (decomposição sem perda) |

> [!example] 📊 Figura: escada da normalização (1FN → 2FN → 3FN → FNBC → 4FN) com exemplos fiscais
> Figura ilustrativa (sem lastro). Visualize o teste de cada degrau e a diferença exata entre 3FN e FNBC (tema recorrente em objetivas e discursivas da FCC).
> ![[Grafico - normalizacao 1fn a 4fn.svg]]

> [!tip]- Foco FCC (Discursiva + Objetiva): roteiro de 3 passos para normalizar até 3FN
> 1. **Tem lista/vários valores numa célula (ex.: telefones ou itens na mesma linha)?** Tire para uma nova tabela com FK da original $\implies$ atingiu **1FN**.
> 2. **A chave primária é composta $(A, B)$ e existe coluna que depende só de $A$ ou só de $B$?** Separe essa coluna numa tabela própria com PK $A$ (ou $B$) $\implies$ atingiu **2FN**.
> 3. **Existe coluna não-chave determinando outra não-chave (ex.: `cod_municipio → nome_municipio`)?** Extraia para uma nova tabela (`MUNICIPIO(cod_municipio PK, nome_municipio)`) deixando `cod_municipio` como FK $\implies$ atingiu **3FN**.







# Bloco C:

## - Modelagem Dimensional
- [ ] status [dom:: 2] [peso:: 3]

**A tabela de fatos armazena os fatos ocorridos e as chave para as características correspondentes, nas tabelas dimensionais**.
As **chaves primárias** das tabelas <font color="#548dd4">Dimensão</font> são **chaves estrangeiras** na tabela <font color="#9bbb59">Fato</font>.

**Modelagem dimensional** organiza os dados para análise em torno de um **fato** (evento mensurável do negócio) descrito por **dimensões** (contexto: tempo, produto, cliente, região). Privilegia consultas rápidas e intuitivas e usa os esquemas estrela, floco de neve e constelação de fatos. *(Estratégia, Modelagem Multidimensional, p. 4-14, 105-107)*

- **Hipercubo denso**: a maioria das células tem valor (ex.: vendas diárias de milhares de produtos em centenas de lojas). **Esparso**: muitas células vazias (muitas dimensões ou eventos raros). *(p. 106)*

| | Modelo dimensional | Modelo relacional |
| --- | --- | --- |
| Objetivo | consultas analíticas e relatórios em DW | dados transacionais e CRUD |
| Estrutura | <mark>desnormalizado</mark>, fato + dimensões | normalizado (3ª/4ª FN) |
| Redundância | alta nas dimensões | baixa |
| Consultas | leitura rápida, menos joins | operações transacionais; consultas analíticas com muitos joins |

**Tabela fato × tabela dimensão** *(p. 15-23, 108-113)*

| | Fato | Dimensão |
| --- | --- | --- |
| Conteúdo | medidas quantitativas de eventos do negócio ("o que está sendo medido?") | atributos descritivos ("quem, o quê, onde, quando, como?") |
| Volume | a <mark>maior tabela</mark>; cresce em linhas | menos registros; pode ter muitas colunas |
| Chave | em geral **composta pelas chaves estrangeiras** das dimensões (ou *surrogate*) | chave própria, em geral **surrogate key** |
| Cardinalidade | N:1 com cada dimensão | 1:N com a fato |
| Normalização | não é foco de normalização; <mark>não é correto chamá-la de desnormalizada</mark> | desnormalizada na estrela; normalizada só no floco de neve |
| Hierarquias | não tem | tem (dia → mês → ano; produto → categoria → departamento) |
| Ordem de criação | depois das dimensões | antes |

**Estrela × floco de neve × constelação** *(p. 24-37, 114-118)*

| Critério | Estrela (*star*) | Floco de neve (*snowflake*) |
| --- | --- | --- |
| Dimensões | <mark>desnormalizadas</mark>, ligadas direto à fato | <mark>normalizadas</mark>, ramificadas em subdimensões |
| Tabelas e joins | menos | mais |
| Desempenho | melhor | em geral inferior |
| Redundância | maior | menor |
| Entendimento | intuitivo para o negócio | exige mais conhecimento técnico |
| Kimball | recomendado como padrão | só quando necessário (dimensões muito grandes ou hierárquicas) |

- **Constelação de fatos**: duas ou mais tabelas fato que <mark>compartilham dimensões</mark> (conformes); não há relacionamento direto entre as fatos; cada fato tem a sua granularidade. O CESPE (TCE-RJ 2021) errou ao dizer que as tabelas de fatos é que são compartilhadas. *(p. 38, 117-118)*
- **FUNDATEC, SEFAZ-RS 2014**: a figura com a fato no centro e as dimensões em volta era o **esquema estrela**, e as três afirmativas (uso em DW, uso facilitado em OLAP, uso em BI) estavam certas. *(p. 188-190)*

**Tipos de medidas** (incidência baixa) *(p. 39-42)*

| Medida | Soma no tempo? | Soma nas outras dimensões? | Exemplo |
| --- | --- | --- | --- |
| **Aditiva** | sim | sim | valor de venda, quantidade |
| **Semiaditiva** | <mark>não</mark> | sim | estoque, saldo (snapshots) |
| **Não aditiva** | não | não | percentual, média, margem |

**Tipos de tabela fato** *(p. 43-55, 119)*

| Tipo | O que registra | Observação |
| --- | --- | --- |
| **Transacional** | eventos individuais (linha por evento ou transação) | o mais comum; granularidade mais fina |
| **Agregada** | dados resumidos de uma área (ex.: dia + loja) | derivada da fato original via ETL; não confundir com a consolidada |
| **Consolidada** | dados integrados de duas ou mais áreas, com a mesma granularidade | ex.: vendas × metas; não é JOIN em tempo de consulta |
| **Snapshot periódico** | estado do negócio em intervalos regulares | pode ter linha mesmo sem evento |
| **Snapshot acumulado** | evolução de um processo com início, meio e fim | uma linha por processo, atualizada a cada marco; os marcos viram colunas |
| **Fato sem fato** (*factless*) | ocorrência de eventos ou associações entre dimensões | não tem medida numérica; analisa-se por COUNT |

**Tipos de dimensão** *(p. 56-63, 120)*

| Tipo | O que é |
| --- | --- |
| **Conforme** | padronizada e compartilhada por várias fatos ou data marts; garante consistência entre áreas |
| **Degenerada** | atributo dimensional guardado <mark>na própria tabela fato</mark>, sem tabela dimensão (ex.: número do pedido) |
| **Lixo** (*junk*) | agrupa atributos de baixa cardinalidade (flags, status) numa dimensão separada |
| **Miniatura** | subdimensão com atributos que mudam com frequência (ex.: faixa de renda) |
| **Lentamente mutável (SCD)** | atributos mudam ao longo do tempo: **Tipo 1** sobrescreve; **Tipo 2** historiza (nova linha, exige *surrogate key*); **Tipo 3** guarda histórico parcial |
| **Role-playing** | a mesma dimensão (ex.: data) assume vários papéis na fato |

**Projeto dimensional em 4 passos** *(p. 91-95, 128)*: (1) selecionar o **processo de negócio**; (2) declarar a **granularidade** (o que é uma linha da fato); (3) identificar as **dimensões**; (4) identificar os **fatos**. O projeto começa pelo processo, não pelas tabelas.

**As 10 regras de Kimball** *(p. 96-98, 130-131)*: (1) carregar dados detalhados; (2) modelar por processo de negócio; (3) toda fato tem dimensão de data; (4) mesma granularidade numa fato; (5) resolver N:M com fatos ou tabelas ponte; (6) resolver M:1 nas dimensões, por desnormalização; (7) descrições ficam nas dimensões (a fato só tem chaves e métricas); (8) usar chaves artificiais (*surrogate*), indispensáveis no SCD Tipo 2; (9) criar dimensões padronizadas (conformes); (10) balancear requisitos e realidade dos dados.

> [!tip]- Lupa: estrela × floco de neve
> **A ideia:** a diferença está só nas **dimensões**. A fato fica no centro, desnormalizada nos dois esquemas. Na estrela, cada dimensão é uma tabela larga; no floco de neve, a dimensão se ramifica em subtabelas normalizadas (produto → categoria → departamento).
> **Passo a passo:** (1) Olhe se alguma dimensão aponta para outra tabela além da fato. Se sim, é floco de neve. (2) Se há mais de uma fato compartilhando dimensões, é constelação. (3) Para desempenho e simplicidade, a resposta da banca é a estrela.
> **Erro clássico:** dizer que no floco de neve a fato é normalizada, chamar a fato de "desnormalizada" (o PDF diz que não é correto, p. 109) ou afirmar que na constelação as fatos é que são compartilhadas (CESPE, TCE-RJ 2021).

> [!example] 📊 Figura: Esquema Estrela × Floco de Neve × Constelação de Fatos
> Figura ilustrativa (sem lastro). Contraste visual: Estrela (menos joins, mais rápido), Floco de Neve (dimensões normalizadas, economiza disco) e Constelação (fatos compartilham dimensões conformes, sem ligação direta entre fatos).
> ![[Grafico - estrela floco de neve e constelacao.svg]]

> [!tip]- Lupa: aditiva × semiaditiva × não aditiva
> **A ideia:** a pergunta é "somar isso faz sentido?", dimensão por dimensão.
> **Passo a passo:** some o valor de venda de dois dias: faz sentido, logo é aditiva. Some o estoque de dois produtos no mesmo dia (50 + 30 = 80): faz sentido; some o estoque do mesmo produto em dois dias (50 + 47): não faz, logo é semiaditiva, porque falha no tempo. Some a margem de dois produtos (30% + 25%): não faz em dimensão nenhuma, logo é não aditiva. *(p. 39-40)*
> **Erro clássico:** somar percentuais ou médias, ou tratar saldo como aditivo no tempo.



## - OLAP e suas diferenças com OLTP
- [ ] status [dom:: 2] [peso:: 3] [prova:: 2]

_O OLAP (On-Line Analytical Processing) é uma ferramenta de análise de dados usada para examinar grandes volumes de informações armazenadas em Data Warehouses → seu foco é permitir análises multidimensionais baseadas em **cubos de dados** → cada cubo contém **dimensões** (como tempo, produto, região) e **medidas** (como vendas ou lucro)._

→ Enquanto o **OLTP (On-Line Transaction Processing)** é voltado para **transações rotineiras** e rápidas, como inserir, atualizar ou excluir registros, o **OLAP** é voltado para **consultas e análises estratégicas**, sem alterar os dados originais.  
→ Assim, OLTP = operação do dia a dia; OLAP = tomada de decisão._

O OLAP se divide em três principais tipos quanto ao **armazenamento**:  
→ **MOLAP:** usa bancos multidimensionais → desempenho alto, mas pouca escalabilidade.  
→ **ROLAP:** usa bancos relacionais → desempenho mais lento, mas grande volume de dados.  
→ **HOLAP:** modelo híbrido → combina desempenho (MOLAP) e escalabilidade (ROLAP)._

Quanto à **origem da consulta**, há duas variações:  
→ **DOLAP:** acesso local via desktop → reduz o tráfego de rede.  
→ **WOLAP:** acesso via navegador web → permite análise remota._

As **operações OLAP** permitem explorar o cubo de dados de diferentes formas:  
→ **Slice:** fixa um valor em uma dimensão → cria uma fatia (ex.: vendas de carros em todas as regiões).  
→ **Dice:** seleciona múltiplos valores → forma um subcubo (ex.: vendas de motos e bicicletas no Sul e Norte entre 2018 e 2019).  
→ **Pivot (Rotate):** gira o cubo → altera a forma de visualização (ex.: trocar linhas por colunas).  
→ <mark class="prova" style="background:rgba(0,170,170,0.28)">**Drill Down (Roll Down):**</mark> aumenta o detalhamento → reduz a granularidade (ex.: de ano → mês).  
→ **Drill Up (Roll Up):** reduz o detalhamento → aumenta a granularidade (ex.: de mês → ano).  
→ **Drill Across:** navega entre níveis da mesma dimensão (ex.: de região → município, sem passar por estado).  
→ **Drill Through:** muda de dimensão na análise (ex.: sair da dimensão região e analisar tempo)._

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Específicos) · Q4 (gab. C · preliminar)
> **Trecho usado:** "Drill Down (Roll Down): aumenta o detalhamento → reduz a granularidade (ex.: de ano → mês)."
> **Como cobrou:** troca de termo — comparar ano → mês → dia; a certa é "(C) execução de drill-down na dimensão tempo, navegando de agregações anuais para mensais e diárias"; as erradas trocam a operação por roll-up (A), slice (D) e dice (E)
> **Lastro:** PDF p. 2 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Específicos)#Q4]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q28 (gab. C · oficial)
> **Trecho usado:** "→ Drill Down (Roll Down): aumenta o detalhamento → reduz a granularidade (ex.: de ano → mês)."
> **Como cobrou:** troca de termo — Drill-down no OLAP; a certa é "(C) drill-down."
> **Lastro:** PDF p. 7 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q28]]

Em resumo → **OLAP = análise estratégica, modelo multidimensional e foco gerencial** → **OLTP = execução operacional, modelo relacional e foco transacional.

A pergunta pede que se identifique, entre as opções, o tipo de aplicação que geralmente opera de forma predominante em _lote_ (batch). Em linhas gerais, processamento em lote se caracteriza por executar grandes quantidades de dados de forma programada, <mark style="background:#fff88f">sem a necessidade de interação imediata do usuário e sem exigir respostas em tempo real.</mark>

**Complementos do PDF do Estratégia** *(Estratégia, Modelagem Multidimensional, p. 64-90, 122-127)*

| Arquitetura | Como funciona | Vantagem | Desvantagem |
| --- | --- | --- | --- |
| **ROLAP** | SQL dinâmico direto no banco relacional | flexível, acessa dados detalhados | mais lento (cálculos dinâmicos e joins) |
| **MOLAP** | cubos pré-calculados em banco multidimensional | consultas muito rápidas | não fornece dados detalhados, só agregados |
| **HOLAP** | combina cubos (agregações) e dados detalhados no relacional | equilibra desempenho e flexibilidade | mais espaço e implementação complexa |

⚠️ **Drill-across e drill-through têm dois sentidos** *(p. 85-89)*:

| Operação | Sentido clássico (Kimball) | Sentido cobrado em prova |
| --- | --- | --- |
| **Drill-across** | comparar ou combinar medidas de **fatos diferentes** que compartilham dimensões conformes (ex.: vendas × metas pela dimensão tempo) | <mark>pular um nível intermediário</mark> dentro da mesma dimensão (ex.: de bairro direto para país; de mês direto para ano) |
| **Drill-through** | sair do cubo agregado e ir aos **dados detalhados de origem** (as transações que formam o total) | passar <mark>de uma dimensão para outra</mark> (ex.: de mês para cidade) |

- **FCC, DPE-SP 2009**: "um usuário pode pular um nível intermediário dentro de uma mesma dimensão" por meio do **drill across**. *(p. 86-87)*
- **CESPE, TCE-MG 2018**: navegação em que os detalhes são recuperados de **outra estrutura** é o **drill-through**. *(p. 88)*
- **Pivot (rotação)**: reorganiza as dimensões nos eixos, sem agregar, filtrar ou detalhar. Passar de produtos × municípios para estados × produtos é **roll-up + pivot** (CESGRANRIO, BASA 2021). *(p. 89-90)*

> [!tip]- Lupa: qual sentido de drill-across e drill-through usar?
> **A ideia:** o PDF registra a polêmica; a prova costuma usar o sentido de "navegação".
> **Passo a passo:** (1) O enunciado fala em pular um nível da mesma hierarquia? Drill-across (sentido de prova; FCC, DPE-SP 2009). (2) Fala em comparar fatos ou data marts diferentes por uma dimensão comum? Drill-across no sentido de Kimball. (3) Fala em sair do resumo para ver os registros de origem, ou recuperar detalhe de outra estrutura? Drill-through (CESPE, TCE-MG 2018). (4) Fala em ir de uma dimensão a outra? Drill-through, no sentido usado em prova. A nota acima já traz esse sentido.
> **Erro clássico:** responder drill-down quando a questão diz "pular um nível". O drill-down desce a hierarquia passo a passo. Além disso, lembre que **decomposição (*slice/dice*)** cria uma exibição **bidimensional** do cubo.

> [!example] 📊 Figura: Operações no Cubo OLAP (Slice, Dice, Drill-Down, Roll-Up, Pivot) × OLTP
> Figura ilustrativa (sem lastro). Visualiza as operações do cubo multidimensional e o contraste estrutural OLTP × OLAP.
> ![[Grafico - cubo olap e oltp.svg]]



## - Otimização (Tuning) em Banco de Dados
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q27 (gab. D · oficial)
> **Trecho usado:** "Resumo para concurso: B-tree = consultas gerais e LIKE 'prefixo%'; Full-text = busca textual por palavras; Hash = igualdade exata; Bitmap = baixa cardinalidade e…"
> **Como cobrou:** conceito — Índices multiníveis dinâmicos; a certa é "(D) árvore B."
> **Lastro:** PDF p. 7 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q27]]

**Resumo para concurso:** B-tree = consultas gerais e `LIKE 'prefixo%'`; Full-text = busca textual por palavras; Hash = igualdade exata; Bitmap = baixa cardinalidade e BI/Data Warehouse; Espacial = dados geográficos.



## - Cloud Computing (Computação em Nuvem)
- [ ] status [dom:: 2] [peso:: 3]
O termo **computação em nuvem** _**(cloud computing)**_ define um tipo de serviço disponibilizado por organizações a fim de entregar tipos específicos de recursos de computação conforme demanda do cliente através da internet, podendo haver definição de preço, tempo de uso, quantidade de dados trafegados, capacidade computacional, armazenamento de dados, limitação de tipos ou características em determinados serviços, etc. conforme contratado pelo cliente. Ou seja, é possível comprar a disponibilização de serviços como _datacenters_, servidores, máquinas virtuais, etc., de forma remota, aumentando e diminuindo os recursos disponíveis rapidamente, conforme acordo entre as partes ou conforme disponibilizado pelo locador do serviço.

De forma geral, existem muitas formas de classificar os modelos de abordagens em nuvem, embora as mais comuns são as que se referem ao modelo de serviços e são classificadas em 3 tipos:

- **IaaS (Infraestrutura como Serviço) -** Usualmente é o modelo usado por gestores de sistemas para a criação de máquinas virtuais, sistemas operacionais, memórias virtuais, etc. É considerada como a camada mais profunda da nuvem e tem como principal objetivo esboçar um ambiente conforme a demanda e necessidade, que seja de fácil compreensão para o usuário final e disponibilize seus múltiplos recursos. De forma geral, um IaaS oferece infraestrutura e recursos necessários para o modelo PaaS e o SaaS. Ou seja, resumidamente, o modelo permite dimensionar servidores, armazenamento, processamento e demais itens de acordo com sua demanda, tendo o usuário autonomia total e flexibilidade para aumentar e diminuir os recursos, realizar configurações de infraestrutura, gerenciamento da rede e diversas outras configurações. Algumas soluções de IaaS são: AWS, Microsoft Azure, Google Cloud, etc.

- **PaaS (Plataforma como Serviço) -** A plataforma como serviço é considerada a camada intermediária entre os modelos de serviços de computação em nuvem. A camada é composta por hardwares virtuais oferecidos como serviço, que são virtualizados e oferecidos na internet por um fornecedor especializado de recursos. Através desse modelo, é possível obter o desenvolvimento de aplicações sem a necessidade de comportar capacidade com servidores, realização de testes e análises de massa de dados, integração com bancos de dados, etc. Através da PaaS é possível realizar a integração de aplicações, experimentações e inserção de _frameworks_. Basicamente, um PaaS oferece infraestrutura e recursos necessários para o modelo SaaS. Ou seja, resumidamente, nesse modelo são disponibilizadas plataformas para que possam ser desenvolvidas e implantadas soluções de tecnologia para a nuvem, como aplicações para disponibilizar sites, bancos de dados e diversas aplicações na internet.

- **SaaS (Software como Serviço) -** Por último, a camada de software é considerada a camada mais externa dos modelos de serviços em nuvem. O modelo de SaaS é formado por um grupo de aplicações que são executadas diretamente no ambiente virtual, através de um interface disponibilizada via web (browser, aplicativo, software, etc). Geralmente, são serviços disponibilizados e utilizados por usuários finais, permitindo acesso a serviços como e-mails, conteúdo on demand, serviços por assinatura, etc.
**Exemplo:**

![[Pasted image 20260902140859.png|778]]

![[Pasted image 20260902140845.png|714]]

<mark style="background:#b1ffff">Uma Zona de Disponibilidade (AZ - Availability Zone)</mark> é projetada para ser uma unidade isolada e independente dentro de uma região de um provedor de nuvem. Cada AZ possui:
- **Datacenters próprios:** Um ou mais datacenters fisicamente separados.
- **Infraestrutura independente:** Energia, refrigeração, rede e segurança próprios, para evitar que falhas em uma AZ afetem outras.
- **Baixa latência entre AZs dentro da mesma região:** Embora isoladas, as AZs dentro de uma mesma região são conectadas por redes de alta velocidade e baixa latência, permitindo a replicação de dados e a criação de aplicações altamente disponíveis.
- **Isolamento de falhas:** O objetivo principal é que, se uma AZ falhar (devido a desastres naturais, falhas de energia, etc.), as outras AZs na mesma região continuem operando, garantindo a resiliência das aplicações.

Portanto, a afirmação de que uma zona de disponibilidade é composta por um conjunto de datacenters que <font color="#9bbb59">não são compartilhados com outras zonas de disponibilidade</font> está **correta**. O não compartilhamento é fundamental para o isolamento e a alta disponibilidade.

> [!example] 📊 Figura: Cloud Computing — matriz de responsabilidade (IaaS × PaaS × SaaS) e Zonas de Disponibilidade
> Figura ilustrativa (sem lastro). Destaca a linha divisória do **Sistema Operacional (SO)**: cliente administra SO e VMs = **IaaS**; cliente fica só com Aplicações e Dados = **PaaS**; provedor cuida de tudo = **SaaS**.
> ![[Grafico - cloud iaas paas saas e az.svg]]

# Bloco D:

## - Big Data
- [x] status [dom:: 4] [peso:: 3] [prova:: 3] ✅ 2026-09-21

<mark class="prova" style="background:rgba(0,170,170,0.28)">Conjunto de dados que supera a capacidade de processamento dos sistemas convencionais</mark>, com alta variedade (estruturados e não estruturados) e que exige escalabilidade horizontal.

<mark class="prova" style="background:rgba(0,170,170,0.28)">**Os 5 V's:**</mark>

| V              | O que mede                                                                                                           |
| -------------- | -------------------------------------------------------------------------------------------------------------------- |
| **Volume**     | quantidade de dados gerados                                                                                          |
| **Velocidade** | ritmo de geração e necessidade de processamento                                                                      |
| **Variedade**  | estruturados, semiestruturados, não estruturados                                                                     |
| **Veracidade** | <mark style="background:rgba(255,0,0,0.25)">qualidade e confiabilidade</mark> — grande volume aumenta o risco de dados imprecisos, incompletos ou de fonte questionável |
| **Valor**      | capacidade de extrair conhecimento e benefício da análise — é o objetivo final                                       |

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q28 (gab. E · preliminar)
> **Trecho usado:** "Os 5 V's: Volume quantidade de dados gerados; Velocidade ritmo de geração e necessidade de processamento; Variedade estruturados, semiestruturados, não estruturados"
> **Como cobrou:** conceito — V/F: "O Big Data costuma ser caracterizado por dimensões como volume, velocidade e variedade dos dados processados" é verdadeira (cita 3 dos 5 Vs); a certa é "(E) V, F, V, F". As alternativas (C) e (E) vêm idênticas no caderno.
> **Lastro:** PDF p. 11 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q28]]

> [!tip]- Lupa de prova: Big Data: os Vs citados
> **O padrão:** a prova deu como verdadeira uma frase que cita só três dos cinco Vs (volume, velocidade e variedade), com "dimensões como" abrindo uma lista exemplificativa. (padrão de 1 prova, não confirmado)
> **A armadilha:** achar o item falso porque a nota traz 5 Vs. O item falso da mesma questão é outro: "A mineração de dados consiste na transferência de grandes volumes de dados brutos entre repositórios, sem a aplicação de algoritmos de descoberta de padrões" (mineração está na nota Fluência de Dados CD).
> **Como resolver:** Big Data = Volume, Velocidade, Variedade, Veracidade e Valor. Citar só parte deles não torna a frase falsa; ela só erra se trocar o que um V mede.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE · Q69 (gab. B · preliminar)
> **Trecho usado:** "Conjunto de dados que supera a capacidade de processamento dos sistemas convencionais, com alta variedade (estruturados e não estruturados) e que exige escalabilidade horizontal."
> **Como cobrou:** conceito — a certa é "(B) corresponde às tecnologias e abordagens voltadas ao processamento e armazenamento de grandes volumes de dados, enquanto o Data Warehouse consiste em um repositório destinado à consolidação de dados para a tomada de decisão"; as erradas igualam os conceitos (A e E) ou trocam Big Data por OLTP (C) e por modelagem dimensional (D)
> **Lastro:** PDF p. 21 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Específicos)#Q69]]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q33 (gab. B · preliminar)
> **Trecho usado:** "Variedade estruturados, semiestruturados, não estruturados"
> **Como cobrou:** conceito — a certa é «(B) os dados estruturados possuem esquema rígido e organização tabular; os semiestruturados possuem metadados e organização hierárquica…»
> **Lastro:** PDF p. 7 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q33]]

<mark style="background:#fff88f">Distinguir de conceitos vizinhos que a banca gosta de confundir:</mark>

- **Big Data ≠ BI.** BI trabalha dados estruturados e predefinidos, com foco em análise descritiva de eventos passados (KPIs). Big Data lida com volume e variedade que superam a capacidade dos sistemas convencionais.
- **Big Data ≠ Streaming.** Streaming é o processamento de fluxos com alta velocidade, cujo valor depende de reagir em tempo (quase) real — é a dimensão "velocidade" do Big Data isolada como conceito próprio.
- **Big Data ≠ Ciência de Dados.** Ciência de Dados usa métodos científicos, estatísticos e modelos computacionais para análise preditiva e prescritiva — descoberta de padrões, antecipação de tendências.

#### Hadoop

Framework de código aberto, implementado em Java, para processamento e armazenamento em larga escala usando máquinas comuns (*commodity hardware*). Fornece armazenamento, processamento, acesso, governança, segurança e operações de dados.

⚠️ **Processamento distribuído, não centralizado** — é a característica de design que a banca inverte. O Hadoop distribui os dados num cluster de hardware comum e processa em paralelo em vários servidores ao mesmo tempo. É justamente rodar em hardware comum, com grande ecossistema de ferramentas, que torna o Hadoop uma opção de baixo custo para armazenar e gerenciar Big Data.

Aplicação típica: cruzar e processar grandes volumes de dados de forma distribuída para identificar dados fora do padrão e inconsistências — por exemplo, identificação de fraude e evasão fiscal.

**MapReduce** processa dados em paralelo para consultas complexas sobre datasets massivos, quando a consulta direta não é viável em tempo real. Os resultados ficam armazenados separadamente dos dados brutos, para consulta posterior — a desvantagem é a **latência**: se o processamento demora horas, a consulta retorna um resultado de horas atrás.

#### Arquiteturas de processamento — Lambda × Kappa

**Lambda** (Nathan Marz) resolve a latência do MapReduce combinando dois fluxos:

| Camada | Também chamada | Função |
| --- | --- | --- |
| **Lote (batch)** | caminho frio | armazena dados brutos, processa em lote, prioriza **precisão** sem pressa — resulta na visão de lote |
| **Velocidade (speed)** | caminho quente | processa em tempo real, baixa latência, **sacrifica precisão** — visão temporária, atualizada depois pela camada de lote |

A camada de lote alimenta uma camada de serviço que indexa a visão de lote para consultas eficientes; a camada de velocidade mantém essa camada atualizada com os dados mais recentes. O aplicativo final escolhe: dados rápidos vêm do caminho quente, dados precisos vêm do caminho frio.

⚠️ Os dados da camada de lote são **imutáveis e sempre acrescidos, nunca substituídos** — uma alteração vira um novo evento com marca temporal, o que permite recálculo histórico conforme o sistema evolui.

**Kappa** é a simplificação da Lambda: um único fluxo de streaming contínuo trata dados em tempo real e históricos da mesma forma, sem duas camadas separadas. Ideal quando o processamento em tempo real é a única preocupação e não há benefício relevante em manter uma camada de lote à parte.

#### Kafka

Um **broker** Kafka é o servidor que gerencia armazenamento e recuperação de dados num cluster — recebe dados dos produtores, grava em disco e particiona para acesso.

⚠️ **Cada broker gerencia múltiplas partições**, não uma só. Garante replicação para tolerância a falhas, atende leitura e escrita, e distribui a carga pelo cluster — é essa distribuição que mantém alta taxa de transferência e baixa latência.

## - Business Intelligence e Analytics
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

<mark class="prova" style="background:rgba(0,170,170,0.28)">Conjunto de ferramentas, processos e aplicações que, a partir de um repositório de dados, extrai e apresenta informações úteis para suporte à análise e à tomada de decisão em ambientes organizacionais.</mark>

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q28 (gab. E · preliminar)
> **Trecho usado:** "Conjunto de ferramentas, processos e aplicações que … extrai e apresenta informações úteis para suporte à análise e à tomada de decisão"
> **Como cobrou:** conceito — V/F: "O Business Intelligence (BI) reúne processos e ferramentas que convertem dados em informações para apoiar a tomada de decisão gerencial" é verdadeira; o item falso é "O termo Analytics designa a produção de relatórios sobre eventos passados, deixando de abranger as análises preditivas de comportamento futuro" (a tabela de Tipos de Análise, abaixo, traz os quatro níveis). A certa é "(E) V, F, V, F"; as alternativas (C) e (E) vêm idênticas no caderno.
> **Lastro:** PDF p. 11 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q28]]

> [!tip]- Lupa de prova: Analytics não é só relatório do passado
> **O padrão:** a prova reduziu Analytics à análise descritiva e a banca esperava que o candidato reconhecesse a frase como falsa. (padrão de 1 prova, não confirmado)
> **A armadilha:** "O termo Analytics designa a produção de relatórios sobre eventos passados, deixando de abranger as análises preditivas de comportamento futuro": a frase corta os tipos preditivo e prescritivo.
> **Como resolver:** a nota traz quatro níveis de análise (descritiva: o que aconteceu; diagnóstica: por que aconteceu; preditiva: o que pode acontecer; prescritiva: o que devemos fazer). A descritiva é só o primeiro; frase que limita Analytics a ela é falsa.

Via ferramentas como **OLAP**, transforma dados em relatórios, dashboards e análises que subsidiam decisão gerencial. Uma das qualidades centrais do BI atual é o **acesso interativo** aos dados — o usuário manipula os dados conforme a necessidade de análise, com painéis dinâmicos, filtros e análises multidimensionais (OLAP) em tempo real.

⚠️ **BI ≠ Data Lake.** Armazenamento de dados brutos num repositório centralizado é [[#- Definições e Funções de Data Warehouse e Data Mart\|Data Lake]], não BI.

⚠️ **Criptografia de dados confidenciais não é ferramenta de BI** — é campo de segurança da informação e governança de dados, sem relação direta com as ferramentas de Business Intelligence.

**Tipos de Análise de Dados** — quatro níveis, em ordem crescente de complexidade e de valor estratégico:

| Tipo | Pergunta-chave | Foco | Exemplo |
| --- | --- | --- | --- |
| Descritiva | O que aconteceu? | Dados históricos | Relatório de vendas do ano passado |
| Diagnóstica | Por que isso aconteceu? | Causas e correlações | Análise do motivo de queda nas vendas |
| Preditiva | O que pode acontecer? | Previsão de eventos futuros | Estimar o lucro do próximo trimestre |
| Prescritiva | O que devemos fazer? | Recomendações e ações | Planejar estratégias para aumentar vendas |

O Gartner define Data and Analytics (D&A) como a forma como as organizações gerenciam e analisam dados para melhorar a tomada de decisão, otimizar processos e identificar novos desafios e oportunidades de negócio. Ferramentas como Qlik e Alteryx transformam dados brutos em informação estratégica para essa tomada de decisão.

## - Definições e Funções de Data Warehouse e Data Mart
- [ ] status [dom:: 2] [peso:: 3]

- **Data Warehouse (DW — definição clássica de Bill Inmon):** repositório centralizado de dados corporativos para apoio à decisão, definido por **4 características obrigatórias** (decorar para FCC/CEBRASPE):
  1. **Orientado a assuntos (*subject-oriented*):** organizado por temas de negócio (ex.: arrecadação, contribuinte, fiscalização), não por sistemas operacionais.
  2. **Integrado (*integrated*):** consolida dados de múltiplas fontes com padrões, códigos e formatos unificados (via ETL).
  3. **Variante no tempo (*time-variant*):** guarda séries **históricas** longas (anos), sempre associadas a uma dimensão de tempo.
  4. **Não volátil (*non-volatile*):** dados são **carregados e consultados**, não sobrescritos nem excluídos em operações rotineiras (só carga e leitura).
- **Data Mart (DM):** subconjunto do Data Warehouse focado em **um único departamento ou área de negócio** (ex.: DM de ICMS, DM de IPVA) — menor custo e implementação mais rápida.
  - **Abordagem *Top-Down* (Inmon):** constrói primeiro o DW corporativo normalizado (CIF) e dele deriva os Data Marts.
  - **Abordagem *Bottom-Up* (Kimball):** constrói primeiro os Data Marts dimensionais (com dimensões conformes) que, integrados, formam o DW.
- **Data Lake** é um repositório centralizado que armazena **todos os tipos de dados** — estruturados, semiestruturados e não estruturados — geralmente em sua forma bruta/original (*schema-on-read*, enquanto o DW usa *schema-on-write*).

| Critério | Data Warehouse (DW) | Data Mart (DM) | Data Lake |
| --- | --- | --- | --- |
| **Escopo** | Corporativo (toda a organização) | Departamental / área específica | Corporativo (dados brutos e variados) |
| **Tipo de dado** | Estruturado e tratado | Estruturado e tratado | Estruturado, semiestruturado e não estruturado |
| **Esquema** | *Schema-on-write* (definido antes da carga) | *Schema-on-write* | *Schema-on-read* (definido na leitura/análise) |
| **Fluxo típico** | ETL | ETL (ou derivado do DW) | ELT |

⚠️ Não é necessário usar plataformas diferentes para cada tipo de dado — um dos principais benefícios do Data Lake é justamente centralizar volumes variados (logs de servidor, vídeos, CSV, dados de sensores) para processamento e análise posteriores. Tecnologias típicas: Hadoop, Amazon S3, Azure Data Lake.

## - ETL (Extração, Transformação e Carga)
- [ ] status [dom:: 2] [peso:: 3]

#### Extração

Pode impactar negativamente o desempenho do sistema de origem quando mal planejada — sobretudo com grande volume de dados extraídos em tempo real, já que acessar e transferir dados sobrecarrega o processamento e a latência do sistema de origem.

**Apache NiFi** é uma plataforma de orquestração de fluxos de dados, de código aberto, que automatiza o fluxo entre sistemas — processa e orquestra dados em tempo real, em grande escala e ambientes distribuídos. Configuração via interface gráfica baseada em fluxo: não exige escrever código nem usar Python.

#### Transformação

| Operação | O que faz |
| --- | --- |
| **Agregação** (GROUP BY) | agrupa dados por variável(is); funções: soma, média, contagem, máximo, mínimo |
| **Pivotamento** | transforma <mark style="background:rgba(255,0,0,0.25)">linhas em colunas</mark> (tabela dinâmica) |
| **Derretimento** | inverso do pivotamento — <mark style="background:rgba(255,0,0,0.25)">colunas em linhas</mark> |
| **Junção** | combina tabelas por chaves (JOIN) |
| **Normalização** | ajusta a escala dos dados (ex.: 0 a 1) ou a estrutura em bancos |

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q19 (gab. B · preliminar)
> **Trecho usado:** "Agregação (GROUP BY) agrupa dados por variável(is); funções: soma, média, contagem, máximo, mínimo"
> **Como cobrou:** conceito — a certa é «(B) padronizar tipos, corrigir chaves de referência e agregar por contribuinte antes da carga final»
> **Lastro:** PDF p. 4 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q19]]

<mark style="background:#fff88f">Junção, Transformação e Derivação não são sinônimos:</mark>

- **Junção** só une registros de fontes diferentes por um campo-chave (ex.: ID do cliente) — não é, por si, responsável por criar novos valores com lógica de negócio.
- **Transformação** é a etapa em que se aplicam as regras de negócio: enriquecer, limpar ou alterar dados para o formato desejado.
- **Derivação** é a técnica específica de aplicar regra de negócio aos dados para obter **novos valores** a partir de valores já existentes.

⚠️ Junção ≠ Derivação — a junção une, a derivação calcula.

#### Carga (Load)

Insere os dados extraídos e transformados no destino final — geralmente um Data Warehouse. O desafio técnico é otimizar a inserção massiva sem estourar a janela de carga disponível.

- **Gerenciamento de índices:** índices aceleram leitura, mas degradam escrita — precisam ser atualizados a cada registro inserido. Prática comum: desabilitar ou remover índices antes do *bulk load* e recriá-los depois.
- **Particionamento:** particionar a tabela de fato (ex.: por data) permite carregar só a partição específica, ou usar *partition switching* — reduz bloqueio (*locking*) e facilita manutenção sem afetar toda a tabela histórica.


# Bloco E:

## - Consultas e Comandos em SQL
- [ ] status [dom:: 3] [peso:: 3]

**SQL** *(TEC · SQL, p. 1)*: linguagem de consulta <mark>declarativa</mark>. Permite definir a estrutura do banco (criar tabelas e visões) e manipular os dados (inserir, remover, atualizar, consultar). Na consulta se especifica **qual resultado** se quer, **não como chegar nele**, o que dá liberdade ao SGBD para otimizar. É a linguagem de consulta **padrão dos SGBDs relacionais**; os SGBDs não seguem o padrão à risca, mas as diferenças são pequenas, o que facilita migrar de um para outro.

### CREATE TABLE, tipos e restrições

```sql
CREATE TABLE ALUNO (
  CPF CHAR(11) PRIMARY KEY,
  Nome VARCHAR(50) NOT NULL,
  Data_Nascimento DATE NOT NULL
);
```

**Tipos de dados** *(p. 2–4)*: o tipo especifica o **domínio** do atributo.

| Tipo | Regra |
| --- | --- |
| Inteiro | `INTEGER` ou `INT`; também `BIGINT` e `SMALLINT` (mudam o valor máximo e mínimo) |
| Decimal | `DECIMAL(precisão, escala)` ou `NUMERIC(precisão, escala)`: precisão = total de dígitos; escala = dígitos à direita da vírgula |
| Tamanho fixo | `CHAR(n)` ou `CHARACTER(n)`: cadeia menor é completada com brancos, ignorados na comparação |
| Tamanho variável | `VARCHAR(n)` ou `CHARACTER VARYING(n)`: n é o máximo de caracteres |
| Booleano | `BOOLEAN`: TRUE ou FALSE |
| Data | `DATE`: só aceita datas válidas (mês não passa de 12) |
| Hora | `TIME`: HH:MM:SS; admite precisão em segundos fracionários e fuso |

Cadeias de caracteres: entre **aspas simples**, **diferenciam maiúsculas de minúsculas**, comparam com `>`, `>=`, `<`, `<=` (ordem alfabética: 'Casa' é menor que 'Piscina') e concatenam com <mark>`||`</mark> (`'abc' || '999'` resulta em `'abc999'`).

> [!warning]- Formato de DATE no PDF
> O PDF (p. 3) informa o formato DD-MM-YYYY para `DATE`, mas os exemplos das consultas usam `22/10/1958` e literais de data sem aspas (p. 12–13). Não tratar o formato como regra de prova sem conferir no SGBD.

**CREATE DOMAIN** *(p. 4)*: cria um domínio personalizado.

```sql
CREATE DOMAIN TIPO_PLACA AS CHAR(7);
```

**Restrições** *(p. 4–8)*: mecanismos que garantem a integridade e a consistência dos dados.

| Restrição | O que faz |
| --- | --- |
| `NOT NULL` | o atributo não aceita nulo; sem ela, o campo pode receber nulo |
| `DEFAULT` | valor padrão usado quando o INSERT não informa o atributo |
| `CHECK` | restrição de **regra de negócio**; o INSERT que a viola falha com erro. Ex. do PDF: `SALARIO DECIMAL(7, 2) NOT NULL CHECK (SALARIO >= 1045.00)` |
| `UNIQUE` | o atributo não aceita valores repetidos |
| `PRIMARY KEY` | equivale a `UNIQUE` **e** `NOT NULL` ao mesmo tempo. Chave simples: na coluna ou como `PRIMARY KEY (CPF)`; chave **composta**: obrigatoriamente na forma `PRIMARY KEY (a, b)` |
| `FOREIGN KEY` | indica o atributo e a tabela referenciados (`REFERENCES tabela(atributo)`). Chave simples: na coluna ou como cláusula `FOREIGN KEY (...) REFERENCES ...`; chave **composta**: obrigatoriamente como cláusula. A tabela pode ter qualquer número de chaves estrangeiras |

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Específicos) · Q3 (gab. B · preliminar)
> **Trecho usado:** "CHECK | restrição de regra de negócio; o INSERT que a viola falha com erro. Ex. do PDF: SALARIO DECIMAL(7, 2) NOT NULL CHECK (SALARIO…"
> **Como cobrou:** conceito — lacunas do CREATE TABLE; a certa é "(B) INTEGER; PRIMARY KEY; VARCHAR(100); CHECK; FOREIGN KEY"; a (D) troca VARCHAR por CHAR
> **Lastro:** PDF p. 2 · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q3]]

```sql
PRIMARY KEY (CPF_AUTOR, TITULO)
CPF_DONO CHAR(11) NOT NULL REFERENCES PESSOA(CPF)
FOREIGN KEY (CPF_AUTOR, TITULO) REFERENCES LIVRO(CPF_AUTOR, TITULO)
```

> [!warning]- Erros de digitação nos exemplos do PDF
> No exemplo de `VENDA_LIVRO` (p. 8) falta a vírgula depois de `CODIGO INT PRIMARY KEY`; e no `INSERT` com colunas fora de ordem (p. 10) faltam aspas em `'joaquim@dominio.com'`. Acima ficam só os trechos que ilustram a regra.

**Integridade referencial** *(p. 8–9)*: o que fazer ao excluir ou atualizar uma linha **referenciada** por chave estrangeira (ex.: apagar a PESSOA cujo CPF está em CACHORRO). Ações, declaradas com `ON DELETE` e `ON UPDATE`:

| Ação | Efeito |
| --- | --- |
| <mark>RESTRICT</mark> | **rejeita** a exclusão/atualização; é o padrão se nenhuma outra for especificada (segundo o PDF) |
| <mark>SET NULL</mark> | permite e coloca **NULL** na chave estrangeira |
| <mark>SET DEFAULT</mark> | permite e coloca o **valor padrão** definido na chave estrangeira |
| <mark>CASCADE</mark> | permite e **propaga**: exclui/atualiza também a linha que referencia |

```sql
CPF_DONO CHAR(11) REFERENCES PESSOA(CPF) ON DELETE CASCADE ON UPDATE CASCADE
```

> [!warning]- Conferir: RESTRICT como ação padrão
> O PDF (p. 8) afirma que RESTRICT é a opção padrão do banco. Uma busca rápida (fontes não oficiais) indica que, no PostgreSQL, o padrão é NO ACTION, que se comporta como RESTRICT quando a restrição não é adiável. Conferir na documentação do SGBD antes de tratar como regra de prova.

> [!tip]- Lupa: as quatro ações referenciais
> **A ideia em uma frase:** a ação diz o que acontece com as linhas **filhas** (as que têm a chave estrangeira) quando a linha **pai** referenciada é excluída ou atualizada.
>
> **O passo a passo** (exemplo do PDF, p. 8–9): PESSOA tem Joaquim (CPF 09809485910) e CACHORRO tem Belinha com `CPF_DONO` = 09809485910. Excluir Joaquim:
> 1. `RESTRICT`: a exclusão é **rejeitada**.
> 2. `SET NULL`: Joaquim sai e a chave de Belinha vira **NULL**.
> 3. `SET DEFAULT`: Joaquim sai e a chave de Belinha recebe o **valor padrão**.
> 4. `CASCADE`: Joaquim sai e **Belinha também é excluída**. Em `ON UPDATE CASCADE`, mudar o CPF de Joaquim muda também o `CPF_DONO` de Belinha.
>
> **O erro clássico:** a banca troca o efeito de uma ação pelo de outra (ex.: SET NULL "exclui as linhas dependentes"), diz que CASCADE só vale para exclusão (vale para `ON DELETE` e `ON UPDATE`), ou que sem cláusula a ação é CASCADE (o PDF diz RESTRICT).

### Remover, limpar, inserir e atualizar

| Comando | Efeito | A tabela continua? |
| --- | --- | --- |
| `DROP TABLE nome;` | remove **completamente** a tabela do banco | **não** |
| `TRUNCATE TABLE nome;` | elimina **todas** as linhas; <mark style="background:rgba(255,0,0,0.25)">desempenho melhor que o DELETE</mark>; internamente é como um DROP seguido de recriar a tabela | **sim** |
| `DELETE FROM nome;` | remove **todas** as linhas | **sim** (vazia) |
| `DELETE FROM nome WHERE condição;` | <mark style="background:rgba(255,0,0,0.25)">remove só as linhas em que a condição é verdadeira</mark> (nenhuma, uma ou várias) | **sim** |

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q9 (gab. D · preliminar)
> **Trecho usado:** "DROP TABLE nome; remove completamente a tabela do banco"
> **Como cobrou:** conceito — a certa é «(D) executar DROP TABLE para remover a tabela e seus dados do banco»; (A) e (E) usam TRUNCATE e DELETE
> **Lastro:** PDF p. 3 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q9]]

> [!tip]- Lupa: DROP × TRUNCATE × DELETE
> **A ideia em uma frase:** só o `DROP` leva a **tabela** embora; `TRUNCATE` e `DELETE` mexem só nas **linhas**.
>
> **O passo a passo:** o objetivo é esvaziar a tabela mantendo a estrutura: `TRUNCATE` (mais rápido) ou `DELETE` sem `WHERE`. O objetivo é tirar só algumas linhas: `DELETE ... WHERE`. O objetivo é apagar a própria tabela: `DROP TABLE` (TEC · SQL, p. 9, 11).
>
> **O erro clássico:** a banca diz que o `TRUNCATE` "remove a tabela do banco" ou que o `DROP` "mantém a estrutura"; ou troca o desempenho (o PDF diz que o `TRUNCATE` tem desempenho melhor que o `DELETE`).

**INSERT** *(p. 10–11)*: insere novas linhas. Sem lista de colunas, os valores seguem **a ordem da tabela**; com lista, qualquer ordem. É possível **omitir** colunas que aceitam nulo (recebem NULL) e as com `DEFAULT` (recebem o padrão). Todas as restrições valem: valor do domínio; chave primária sem nulo e sem repetir; chave estrangeira apontando para valor que existe; `NOT NULL` sem nulo; `UNIQUE` sem repetir.

```sql
INSERT INTO ALUNO VALUES ('12345678912', 'Joaquim', TRUE, 'joaquim@dominio.com');
INSERT INTO ALUNO (CASADO, EMAIL, NOME, CPF) VALUES (TRUE, 'joaquim@dominio.com', 'Joaquim', '12345678912');
```

**UPDATE** *(p. 11–12)*: o `WHERE` é **opcional**; sem ele, o atributo é atualizado em **todas** as linhas. O `SET` aceita vários atributos e operações aritméticas.

```sql
UPDATE ALUNO SET Nome = 'Joaquim Silva' WHERE CPF = '09409894910';
UPDATE produto SET estoque = estoque - 20, valor = valor * 1,2 WHERE codigo = 17;
```

> [!warning]- Vírgula decimal no exemplo do PDF
> O PDF escreve `valor * 1,2` (p. 12). Em SQL o separador decimal costuma ser o ponto (`1.2`); conferir antes de reproduzir em prova ou prática.

### Consultas (SELECT)

`SELECT atributos FROM tabelas WHERE condição;` *(p. 12–13)*. `*` devolve todos os atributos; o `WHERE` é **opcional**; operadores `=`, `>`, `>=`, `<`, `<=`, `<>` (diferente); lógicos `AND`, `OR`, `NOT`.

- **Junção** *(p. 13–14)*: tabelas relacionadas por chave estrangeira; a **condição de junção** vai no `WHERE`: `SELECT Nome, Titulo FROM Autor, Livro WHERE CPF = CPF_Autor AND VALOR < 100;`
- **Nomes iguais em relações diferentes** *(p. 15)*: qualificar com `RELACAO.atributo`. Apelidos: `FROM FUNCIONARIO F, DEPARTAMENTO D` ou `FUNCIONARIO AS F`; renomear coluna: `NOME AS 'Aniversariante'`.

| Operador | Função |
| --- | --- |
| `DISTINCT` | logo após o `SELECT`; devolve só valores **distintos** (sem repetição) |
| `BETWEEN` | valor **pertence a um intervalo**; <mark>inclui os extremos</mark> (`IDADE BETWEEN 20 AND 60` traz 20 e 60); vale também para datas |
| `LIKE` | **casamento de padrão** em cadeia. Curingas: <mark>`%`</mark> = qualquer cadeia, inclusive vazia (zero, um ou vários caracteres); <mark>`_`</mark> = **um único** caractere. `'A%'` começa com A; `'_b%'` tem b na 2ª posição |
| `IS NULL` / `IS NOT NULL` | testa se o valor é (ou não é) nulo |
| `IN` | atributo **pertence a um conjunto** de valores; equivale a vários `OR` (`CATEGORIA IN ('Higiene', 'Comida')`) |

**Funções de agregação** *(p. 18)*: recebem várias linhas e devolvem **um único valor**: `COUNT` (quantidade de linhas), `MAX`, `MIN`, `AVG` (média aritmética), `SUM` (soma). Ex.: `SELECT COUNT(nome) FROM FUNCIONARIOS WHERE SALARIO > 5000.00;`

**ORDER BY** *(p. 18–19)*: vem **depois do `WHERE`**. `ASC` é **opcional** (crescente é o padrão); o decrescente **exige `DESC`**. Funciona com números, datas e qualquer tipo comparável.

> [!tip]- Lupa: LIKE (% × _) e BETWEEN
> **A ideia em uma frase:** no `LIKE`, `%` cobre **qualquer quantidade** de caracteres e `_` cobre **exatamente um**; o `BETWEEN` é um intervalo **fechado**.
>
> **O passo a passo:** `NOME LIKE 'A%'` traz quem começa com A (o `%` aceita zero ou mais caracteres, inclusive nenhum). `NOME LIKE '_b%'` exige **um** caractere qualquer e depois "b": o b fica na 2ª posição. `IDADE BETWEEN 20 AND 60` traz as idades 20, 21, ..., 60 (TEC · SQL, p. 16–17).
>
> **O erro clássico:** a banca troca `%` por `_` (dizer que `_` aceita vários caracteres, ou que `%` exige pelo menos um), ou diz que o `BETWEEN` **exclui** os extremos.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;|Conceitos e Fundamentos de Modelo Relacional]]: a diferença `PRIMARY KEY` × `UNIQUE` (a primária não aceita NULL) foi cobrada pela IBAM Guarulhos Q37; o PDF diz o mesmo (a primária equivale a UNIQUE + NOT NULL).
> - [[P2 - Fluência de Dados BD#1.6 AS REGRAS DE CODD|Regras de Codd]]: a #5 (sublinguagem de dados abrangente: definição de dados, visões, manipulação, restrições de integridade) e a #10 (integridade definida na linguagem relacional, não nos programas).
> - [[P2 - Fluência de Dados BD#- Sublinguagens SQL (DDL, DML, DQL, DCL e DTL)|Sublinguagens SQL]]: heading ainda vazio (o PDF desse tema veio em branco). O PDF de Catálogo chama `CREATE TABLE` e `DROP INDEX` de comandos DDL.
> - [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção|SQL: consulta, agregação, junção]]: heading sem corpo; as consultas ficaram neste heading.
> - [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)|Modelo Entidade-Relacionamento]]: a tabela LIVRO, com chave primária composta, é a entidade fraca Livro do MER.
> - [[P2 - Fluência de Dados BD#- Catálogo e Dicionário de Dados|Catálogo e Dicionário de Dados]]: os comandos DDL (CREATE, DROP) são registrados no catálogo pelo SGBD.

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Específicos) · Q1 (gab. E · preliminar)
> **Trecho usado:** "ORDER BY *(p. 18–19)*: vem depois do WHERE. ASC é opcional (crescente é o padrão); o decrescente exige DESC. Funciona com números, datas e qualquer…"
> **Como cobrou:** conceito — lacunas I, II e III; a certa é "(E) WHERE; AND; ORDER BY"; a (B) põe HAVING no filtro de linhas
> **Lastro:** PDF p. 2 · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q1]]



## - Sublinguagens SQL (DDL, DML, DQL, DCL e DTL)
- [ ] status [dom:: 2] [peso:: 3]

| Sublinguagem | Significado | Comandos principais | O que faz |
| --- | --- | --- | --- |
| **DDL** | *Data Definition Language* | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` | Define e altera a **estrutura** dos objetos (tabelas, views, índices) |
| **DML** | *Data Manipulation Language* | `INSERT`, `UPDATE`, `DELETE` | Manipula os **dados** (linhas) dentro das tabelas |
| **DQL** | *Data Query Language* | `SELECT` | Consulta/recupera dados (alguns autores incluem dentro de DML) |
| **DCL** | *Data Control Language* | `GRANT`, `REVOKE` | Controla **permissões e acesso** de usuários |
| **DTL / TCL** | *Data/Transaction Control Language* | `BEGIN`, `COMMIT`, `ROLLBACK`, `SAVEPOINT` | Controla **transações** (confirmar ou desfazer blocos de operações) |
## - Procedimentos Armazenados (Stored Procedures)

### SGBD


#### RECUPERAÇÃO DE DADOS 
- [ ] status [dom:: 1] [peso:: 3]

A **paginação de sombra** é uma técnica utilizada em sistemas de banco de dados para recuperação de transações, que evita a necessidade de logs complexos, garantindo a integridade e consistência dos dados em caso de falhas. Essa técnica é baseada na manutenção de uma cópia "sombra" da página de dados antes de qualquer modificação, permitindo uma recuperação confiável caso a transação não seja concluída com sucesso.


## modelagem de um banco de dados
- [ ] status [dom:: 1] [peso:: 3] [prova:: 1]

1. <mark class="prova" style="background:rgba(0,170,170,0.28)">**Levantamento de requisitos:**</mark> Essa etapa é fundamental para compreender as necessidades e expectativas dos usuários e stakeholders em relação ao sistema de banco de dados que será desenvolvido. Durante essa fase, são coletadas informações essenciais que guiarão o restante do projeto.
    
2. <mark class="prova" style="background:rgba(0,170,170,0.28)">**Modelagem conceitual:**</mark> Baseando-se nas informações coletadas durante o levantamento de requisitos, esta etapa visa criar um **esquema conceitual que define os objetos e seus relacionamentos relevantes para o sistema de banco de dados.** O modelo entidade-relacionamento (MER) é utilizado para representar essas estruturas em alto nível e de forma abstrata, ou seja, não existem detalhes de implementação especificados nessa etapa.
    
3. <mark class="prova" style="background:rgba(0,170,170,0.28)">**Projeto lógico:**</mark> Nesta fase, o esquema conceitual é transformado em um esquema lógico, utilizando um modelo de dados específico, como o Modelo Relacional. Essa transformação organiza o banco de dados em conjuntos de relações, detalhando tabelas, domínios, tipos de dados, colunas, chaves primárias e estrangeiras. Embora seja importante a definição do modelo de dados, nessa etapa ainda não existe a obrigatoriedade de definição de um SGBD específico.
    
4. <mark class="prova" style="background:rgba(0,170,170,0.28)">**Projeto físico:**</mark> A etapa de projeto físico abrange a escolha do Sistema de Gerenciamento de Banco de Dados (SGBD) que será utilizado, bem como questões relacionadas ao controle de acesso, estratégias de armazenamento e otimização de desempenho. Esse estágio foca em aspectos técnicos específicos que asseguram a implementação eficiente e segura do banco de dados.Além disso, é nesse momento que questões pendentes das etapas anteriores geralmente são resolvidas. Por exemplo, se a escolha de um SGBD específico não foi definida na fase de projeto lógico, a definição completa de certos tipos de dados pode ficar prejudicada. Isso ocorre porque o suporte a tipos de dados, como `bigint` ou `smallint`, entre outros, pode variar dependendo da tecnologia selecionada. Essa integração entre o projeto lógico e físico é essencial para garantir a coerência e a funcionalidade do banco de dados em produção.

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q39 (gab. C · preliminar)
> **Trecho usado:** "Levantamento de requisitos … Modelagem conceitual … Projeto lógico … Projeto físico"
> **Como cobrou:** conceito — ordenar as etapas do projeto: (3) "Levantamento e análise dos requisitos de dados", (4) modelo conceitual "por meio do Modelo Entidade-Relacionamento (MER)", (1) modelo lógico "com o mapeamento do esquema para tabelas, chaves e regras do modelo relacional", (2) modelo físico "com tipos de dados, índices e parâmetros de armazenamento"; a certa é "(C) 3, 4, 1, 2". Os distratores trocam a ordem (a (A) 3, 4, 2, 1 põe o físico antes do lógico).
> **Lastro:** PDF p. 14 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q39]]





## Banco de dados relacional; modelo entidade-relacionamento; normalização
- [ ] status [dom:: 1] [peso:: 3]


>O **modelo relacional** representa um banco de dados como uma **coleção de tabelas** **bidimensionais**(linhas x colunas), onde cada tabela pode ser armazenada como um arquivo separado. As tabelas (relações) representam tanto os dados como os relacionamentos entre esses dados.
 
 >O **modelo de rede** é um modelo legado (mais antigo) que representa os dados como tipos de registro e também representa um tipo limitado de relacionamento **1:N**, chamado de tipo de conjunto. Um relacionamento 1:N (um-para-muitos) relaciona uma instância de um registro a muitas instâncias de registros usando algum mecanismo de ligação com ponteiros nesses modelos.
 O **modelo hierárquico** representa os dados como estruturas de árvore hierárquicas. Cada hierarquia simboliza uma série de registros relacionados em uma estrutura de **“pais” e “filhos”**. O registro principal é chamado de raiz (root). Cada registro tem um único “pai”, mas pode ter vários “filhos”. Um registro que não seja “pai” em nenhum relacionamento é denominado “folha” (leaf). Não existe uma linguagem padrão para o modelo hierárquico, mas uma linguagem hierárquica popular é a DL/1, que foi um padrão de fato na indústria por muito tempo.

>**A)** **Trigger**: um gatilho é um procedimento que é executado automaticamente em resposta a determinados eventos em um banco de dados, como inserções, atualizações ou exclusões. Portanto, não é usado para controlar acessos concorrentes ou evitar dirty reads.
 **B)** **Shared lock**: um bloqueio compartilhado permite que vários usuários leiam (mas não modifiquem) um mesmo recurso simultaneamente. Assim, **<span style="color:rgb(216, 0, 219)">não evita dirty reads</span>, pois permite que outras transações leiam dados que podem estar em processo de alteração.
C)** **Exclusive lock**: um bloqueio exclusivo previne outros usuários de acessar o recurso bloqueado para qualquer operação, seja de leitura ou escrita. Isso garante o isolamento - nenhuma outra transação pode ler ou modificar os dados até que a transação atual seja concluída (commit) ou revertida (rollback), consequentemente previne dirty reads.
**D)** **Two-phase commit**: é um protocolo de controle de transação distribuída que garante que todas as partes envolvidas em uma transação concordem com a sua conclusão antes de ser efetivamente concluída. Não é um mecanismo direto para evitar dirty reads, pois serve para garantir a atomicidade em transações distribuídas.
**E)** **Three-phase commit**: é uma extensão do two-phase commit que visa reduzir o risco de bloqueio em caso de falhas. Assim como o two-phase commit, não é especificamente um mecanismo para evitar dirty reads, mas para gerenciar transações distribuídas.



## SQL: consulta, agregação, junção
- [ ] status [dom:: 2] [peso:: 3]

- **Tipos de JOIN (junção explícita):**
  - `INNER JOIN` (ou apenas `JOIN`): retorna **somente** as linhas que têm correspondência nas duas tabelas.
  - `LEFT [OUTER] JOIN`: retorna **todas** as linhas da tabela à esquerda + correspondências da direita (`NULL` onde não houver par).
  - `RIGHT [OUTER] JOIN`: retorna **todas** as linhas da tabela à direita + correspondências da esquerda.
  - `FULL [OUTER] JOIN`: retorna todas as linhas de ambas as tabelas, preenchendo com `NULL` onde faltar par.
  - `CROSS JOIN`: produto cartesiano (combina cada linha de A com todas de B; sem cláusula `ON`).
- **Agregação (`GROUP BY`) e Filtragem (`WHERE` × `HAVING`):**
  - **`WHERE`** filtra **linhas individuais ANTES** do `GROUP BY` — **não** aceita funções de agregação (`SUM`, `COUNT`, `AVG`).
  - **`HAVING`** filtra **grupos DEPOIS** do `GROUP BY` — aceita funções de agregação (ex.: `HAVING SUM(valor) > 100000`).
  - **`COUNT(*)` × `COUNT(coluna)`:** `COUNT(*)` conta todas as linhas (inclusive `NULL`); `COUNT(coluna)` ignora os `NULL` daquela coluna.
  - **Ordem lógica de execução:** `FROM / JOIN` $\to$ `WHERE` $\to$ `GROUP BY` $\to$ `HAVING` $\to$ `SELECT` $\to$ `DISTINCT` $\to$ `ORDER BY` $\to$ `LIMIT`.

> [!example] 📊 Figura: tipos de JOIN (Venn), ordem lógica de execução do SELECT e as 5 sublinguagens SQL
> Figura ilustrativa (sem lastro). Visualiza exatamente o que cada JOIN retorna e por que `WHERE` e `HAVING` atuam em etapas diferentes do `SELECT`.
> ![[Grafico - sql joins e ordem execucao.svg]]


## NoSQL
- [ ] status [dom:: 1] [peso:: 3] [prova:: 3]

|Tipo de banco NoSQL|Estrutura|Melhor uso|
|---|---|---|
|**Chave/Valor**|Chave → Valor|Cache, sessões, alta velocidade|
|**Documentos**|JSON/BSON/XML|Aplicações web, APIs, dados semiestruturados|
|**Colunas (Column Family)**|Famílias de colunas|Big Data, analytics|
|**Grafos**|Nós + arestas + propriedades|Redes sociais, fraude, recomendações|

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q29 (gab. E · preliminar)
> **Trecho usado:** "Chave/Valor … Documentos … Colunas (Column Family) … Grafos"
> **Como cobrou:** conceito — asserções: I "Os bancos de dados NoSQL são adequados a cenários com altíssimo volume de dados e necessidade de escalabilidade horizontal" PORQUE II "Esses bancos adotam modelos de dados flexíveis, como chave-valor, documento, coluna e grafo, que dispensam a adoção de um esquema relacional prévio e fixo"; a certa é "(E) As asserções I e II são verdadeiras, e a II é uma justificativa correta da I". A nota traz os quatro modelos; "esquema flexível" e "escalabilidade horizontal" do NoSQL não estão nela.
> **Lastro:** PDF p. 12 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q29]]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Específicos) · Q1 (gab. B · preliminar)
> **Trecho usado:** "Grafos|Nós + arestas + propriedades|Redes sociais, fraude, recomendações"
> **Como cobrou:** conceito — vínculos entre empresas, sócios e notas com consultas de caminhos; a certa é "(B) banco de grafos com nós, relacionamentos e propriedades, com consultas orientadas a padrões e caminhos"
> **Lastro:** PDF p. 2 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Específicos)#Q1]]

Como é possível notar nos exemplos acima, os dados em documentos podem conter **atributos aninhados e arrays**.  O **atributo aninhado** presente nesse exemplo é o campo:
"preferencias": {
"idioma": "pt-BR",
"tema": "escuro"
Mais especificamente, '`preferencias'` é um **atributo composto** (ou documento embutido). Dentro dele existem outros atributos: '`idioma'` e '`tema'`. Esses campos **não estão no mesmo nível** do atributo '`usuario'`, por isso são chamados de **aninhados** (_nested attributes_).

> A afirmativa está **CORRETA**, pois o armazenamentos **key–value** (pares chave-valor) são extremamente rápidos e escaláveis, mas oferecem apenas acesso simples, através da **recuperação direta pela chave**.
Isso significa que não oferecem consultas complexas. Essas consultas simples não permitem junções complexas em diferentes locais de armazenamento contendo referências, como nos modelos relacionais, por exemplo. Além disso, não há filtragens por atributos internos (além da chave) e não há padronização entre diferentes bancos key–value.
**Os armazenamentos de pares chave-valor são os menos adequados para uso em sistemas que precisam consultar dados em diferentes armazenamentos de pares chave-valor.**

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q75 (Específicos)
> **Q75 (Específicos, gab. A · oficial, definitivo)**
> **Trecho usado:** "Chave/Valor|Chave → Valor|Cache, sessões, alta velocidade|"
> **Como cobrou:** conceito — a certa diz: "Suporte para recuperação de valores por chave com latência muito baixa, adequado a leituras repetitivas."
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q75]]


## Python

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q78 (gab. C · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Python: iterador com __iter__/__next__; a certa é "(C) 16"
> **Lastro:** PDF p. 19 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q78]]








---



