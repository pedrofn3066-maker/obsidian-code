---
disciplina: Fluência de Dados BD
bloco: Fluência de Dados
revisado:
prova: I
peso: 1
pontos: 0
origem: CE 2026 (novidade FCC)
prioridade: importante
pontos_rs: 0
peso_rs: 3
prioridade_rs: importante
prova_rs: II
foco: RFB 2023 (FGV) · desde 2026-12-05
cssclasses:
  - estudo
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

> **Edital RFB 2026 (FGV): Fluência em Dados tem 10 questões · peso 1 · 10 pontos (Módulo I)**
> A disciplina está dividida em [[P2 - Fluência de Dados BD]], [[P2 - Fluência de Dados CD]] e [[P2 - Tecnologia da Informação]].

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
> **A ideia em uma frase:** a independência de dados do programa é o **resultado** (a aplicação não muda quando a estrutura muda); a abstração de dados é o **meio** que a viabiliza (a aplicação enxerga o dado sem os detalhes de como ele é guardado).
>
> **O passo a passo:**
> 1. **Abstração:** o SGBD sabe quantos bytes o campo `data` ocupa e onde ele está no disco, mas só informa à aplicação que o campo devolve uma data no formato dd/mm/aaaa (TEC · SGBD, p. 3–4).
> 2. **Independência:** se um campo novo é incluído na tabela, <mark style="background:rgba(255,0,0,0.25)">nada muda para os programas</mark> que acessavam os outros dados da mesma tabela (p. 3).
> 3. **Contraste:** no processamento de arquivos a estrutura está **<mark style="background:rgba(255,0,0,0.25)">embutida nos programas</mark>** (p. 3).
>
> ```text
> incluir um campo novo
> ├─ no arquivo → obriga a alterar
> │               a aplicação
> └─ na tabela  → nada muda para quem usava
>                 os outros dados dela
> ```
>
> **O erro clássico:**
> - inverter a comparação e dizer que, no processamento tradicional de arquivos, as aplicações "não precisam conhecer" a estrutura dos dados (é o contrário);
> - trocar causa e efeito entre abstração e independência.

**Características adicionais** *(p. 4–5)*

- **Controle de redundância:** <mark class="prova" style="background:rgba(0,170,170,0.28)">redundância é a duplicação desnecessária dos dados</mark> e pode levar à inconsistência; o SGBD deve controlá-la.
- **Restrição de acesso não autorizado:** vale para quem é de fora (nenhum acesso) e para usuários do banco que só podem ver parte das informações.
- **Processamento eficiente de consulta:** acesso eficiente e mecanismos de monitoramento e melhoria de desempenho.
- **Backup e recuperação:** técnicas de <mark style="background:#fff88f">recuperação em caso de falha ou erro</mark> (ex.: queda de energia no meio de uma compra) e ferramentas de backup contra falha de disco.
- **Relacionamentos complexos:** o SGBD permite especificar relacionamentos entre os dados.
- **Restrições de integridade:** <mark style="background:#fff88f">regras que os dados devem obedecer</mark> (ex.: produto vencido não pode ser vendido; salário não pode ficar abaixo do mínimo).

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
> - [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices|Visão (View), Triggers, Índices]]: "múltiplas visões" liga a esse heading.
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

**Complementos do curso RFB: termos básicos** *(Estratégia RFB · Bancos de dados, p. 83 e 86)*

- **Dados** são fatos brutos, que muitas vezes não fazem sentido sozinhos; **informação** é o agrupamento organizado dos dados, que gera conhecimento.

| Termo | O que é | Muda com frequência? |
| --- | --- | --- |
| **Esquema** | a estrutura lógica do banco (o "molde"): <mark>estático</mark> | não |
| **Instância** | o <mark>conjunto atual de dados</mark> armazenados num dado instante: dinâmica | sim |
| **Modelo de dados** | coleção de conceitos para descrever a estrutura do banco; é o meio de alcançar a abstração | — |
| **Abstração de dados** | suprimir detalhes de organização e armazenamento, destacando o essencial | — |

> [!tip]- Lupa: esquema, instância e abstração
> **A ideia em uma frase:** o esquema é a planta da casa; a instância é <mark style="background:#fff88f">quem está morando nela hoje</mark>.
>
> **O passo a passo:** ache a palavra do enunciado.
>
> ```text
> "estrutura", "descrição",
> "definição", "intensão"
>   └─ ESQUEMA
>
> "dados em determinado instante",
> "conjunto de tuplas agora", "estado"
>   └─ INSTÂNCIA
>
> "suprimir detalhes de armazenamento"
>   └─ ABSTRAÇÃO
>
> "coleção de conceitos para descrever
> a estrutura"
>   └─ MODELO DE DADOS
> ```
>
> **O erro clássico:** a FGV troca as definições:
> - "instância = supressão de detalhes" (<mark style="background:rgba(255,0,0,0.25)">é abstração</mark>);
> - "esquema = conjunto de tuplas num instante" (<mark style="background:rgba(255,0,0,0.25)">é instância</mark>).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 12)
> - **FGV, SEFAZ-BA 2022 → só a II certa: modelo de dados é a coleção de conceitos para descrever a estrutura do banco; a I descreve abstração com o nome de instância, e a III descreve instância com o nome de abstração (gab. B) (p. 104–105).**
> - FGV, MPE-AL 2018 → conjunto de programas que gerencia a base, oferece linguagem de consulta, relatórios e interface = SGBD (gab. E) (p. 106).
> - FGV, AL-MT 2013 → **não** distingue o banco de dados do processamento de arquivos: "dados armazenados e tratados só como cadeias de caracteres" (gab. D) (p. 111).
> - FGV, AL-PR 2024 → alterar a estrutura dos arquivos sem modificar os programas = independência de dados (gab. C) (p. 94).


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
> **A ideia em uma frase:** cada nível esconde do de cima os detalhes do de baixo, então dá para <mark style="background:#fff88f">mexer num nível sem quebrar quem está acima</mark>.
>
> ```text
> EXTERNO     a visão do usuário
>    │ mapeamento
>    ▼
> CONCEITUAL  mudou? independência LÓGICA
>    │ mapeamento
>    ▼
> INTERNO     mudou? independência FÍSICA
>             (os registros ficam aqui)
> ```
>
> **O passo a passo:**
> 1. O usuário pede um dado no esquema externo. O pedido é convertido para o conceitual e depois para o interno: cada conversão é um mapeamento (TEC · ANSI, p. 3).
> 2. Mudou o **interno** (ex.: índice novo)? Independência <mark style="background:rgba(255,0,0,0.25)">**física**</mark>: conceitual e externo seguem iguais.
> 3. Mudou o **conceitual** (ex.: campo validade em produto)? Independência <mark style="background:rgba(255,0,0,0.25)">**lógica**</mark>: o externo da aplicação que só lê o valor segue igual (p. 4–5).
>
> **O erro clássico:**
> - trocar os pares ("independência lógica é alterar o esquema interno");
> - dizer que os registros ficam no nível conceitual ou externo (ficam <span class="g-cond">só no interno</span>);
> - dizer que a independência lógica é a fácil de obter nos SGBDs atuais (é a difícil).

> [!example] 📊 Figura: Arquitetura ANSI/SPARC (3 esquemas) × Fases do Projeto de BD
> Figura ilustrativa (sem lastro). Separa visualmente os três esquemas (independência física × lógica) das 4 fases de construção (requisitos → conceitual → lógico → físico).
> ![[Grafico - ansi sparc e fases projeto.svg]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Conceitos e Fases de Projeto e Modelagem de Dados|Conceitos e Fases de Projeto]] e [[P2 - Fluência de Dados BD#modelagem de um banco de dados|Modelagem de um banco de dados]]: as fases conceitual, lógica e física **não** são os três esquemas.
> - [[P2 - Fluência de Dados BD#1.6 AS REGRAS DE CODD|Regras de Codd]]: a #8 (independência de dados físicos) e a #9 (independência lógica de dados) cobrem o mesmo par.
> - [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices|Visão (View), Triggers, Índices]]: índices (nível interno) e visões (nível externo).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 12)
> - FGV, DNIT 2024 → F (não há independência "semântica"; são só duas), V (lógica = alterar o conceitual sem mexer nos externos), F (na física, os externos **não** precisam mudar) (gab. B) (p. 91).
> - FGV, ALE-TO 2024 → alterar o esquema conceitual sem repercutir nos externos = independência lógica (gab. D) (p. 94).
> - FGV, AL-MT 2013 → alterar o conceitual sem alterar externos e programas = independência lógica de dados (gab. A) (p. 110).
> - FGV, DATAPREV 2024 → independência de dados = modificar o esquema de um nível sem alterar o do nível mais alto adjacente; erradas: "esquema = tuplas num instante", nível lógico "de usuário" (gab. A) (p. 95).
> - FGV, INPE 2024 → F (o nível lógico não descreve estruturas complexas de baixo nível), V (o nível de visão dá segurança, ocultando partes), F (o físico não descreve quais dados e relações), V (o lógico descreve o banco inteiro com poucas estruturas simples) (gab. A) (p. 97).
> - FGV, BADESC 2010 → a descrição de como armazenar e os dados de fato armazenados = esquema físico e nível físico (gab. A) (p. 112–113).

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
>
> **Passo a passo:** pergunte qual classificação a questão usa.
> - "Projeto, modelagem, DER, entidades": conceitual, lógico, físico.
> - "Três esquemas, ANSI/SPARC, visões de usuário, independência de dados": externo, conceitual, interno.
>
> Na tradução entre elas:
>
> ```text
> PROJETO              ANSI/SPARC
> conceitual (DER)     (não tem par)
> lógico       ─────── conceitual
> físico       ─────── interno
> ```
>
> <mark style="background:#fff88f">O conceitual do projeto não tem par.</mark>
>
> **Erro clássico:**
> - igualar o modelo conceitual do projeto ao nível externo;
> - dizer que o modelo lógico <mark style="background:rgba(255,0,0,0.25)">independe do tipo de SGBD</mark> (FIOCRUZ 2024).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]]: os três esquemas e a independência física e lógica.
> - [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]]: o DER é a ferramenta do modelo conceitual.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 12)
> - FGV, TCE-RR 2025 → dependente do SGBD = física; foco em entidades e relacionamentos = lógica; tipos de dados genéricos = lógica: 2–1–1–2 (gab. C) (p. 88).
> - FGV, Cuiabá 2024 → certas I (levantar necessidades dos usuários), II (conceitual traduz para esquema conceitual, como o MER) e IV (físico especifica os recursos físicos); errada a III (o lógico não mapeia para "modelo físico") (gab. D) (p. 90).
> - FGV, MF 2024 → ordem dos níveis de abstração: conceitual, lógico, físico (gab. B) (p. 92).
> - FGV, TJ-RJ 2024 → V (conceitual em DER, sem implementação), V (lógico traduz para o modelo do SGBD), F (o item sobre o projeto físico: ele acrescenta detalhes de desempenho sem mudar as funcionalidades) (gab. B) (p. 99).
> - FGV, Banco do Brasil 2023 → o modelo conceitual descreve a visão geral dos principais dados e relações, independente das restrições de implementação (gab. C) (p. 101).
> - FGV, AL-MT 2013 → modelo abstrato independente de SGBD = conceitual (gab. B) (p. 112).

## - Organização de Arquivos e Métodos de Acesso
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
> **A ideia em uma frase:** quanto mais alto o nível de isolamento, menos problemas de concorrência o SGBD permite. Cada degrau elimina mais uma leitura anômala.
>
> ```text
> READ UNCOMMITTED
>    │ sobe → acaba a leitura SUJA
> READ COMMITTED
>    │ sobe → acaba a NÃO REPETITIVA
> REPEATABLE READ
>    │ sobe → acaba a FANTASMA
> SERIALIZABLE
> ```
>
> **O passo a passo** (com o exemplo do estoque do PDF):
> 1. **Suja:** A vende 2 unidades (10 → 8) e ainda não confirmou; B lê 8. <span class="g-cond">Só acontece em READ UNCOMMITTED</span>: a partir de READ COMMITTED, B só enxerga dado confirmado.
> 2. **Não repetitiva:** A lê 5, B confirma 3 e A relê: vê valores diferentes. <mark style="background:rgba(255,0,0,0.25)">Só some em REPEATABLE READ</mark>.
> 3. **Fantasma:** a consulta de A devolve um número diferente de linhas porque B inseriu ou excluiu. <span class="g-cond">Só SERIALIZABLE a evita</span>.
>
> **Nos bloqueios** (TEC · Transações, p. 5–6):
> - **exclusivo:** barra qualquer outro bloqueio enquanto durar (nem leitura compartilhada nem outra escrita), então ninguém lê o dado enquanto ele está sendo alterado;
> - **compartilhado:** admite várias leituras ao mesmo tempo, mas barra o exclusivo.
>
> **O erro clássico:**
> - inverter um "Sim/Não" do quadro (ex.: dizer que REPEATABLE READ ainda admite leitura não repetitiva);
> - trocar **deadlock** (espera circular por objetos) por **starvation** (espera indefinida por prioridade; a fila FIFO resolve);
> - dizer que timestamp também gera deadlock;
> - atribuir ao bloqueio compartilhado o que é do exclusivo.

> [!example] 📊 Figura: ciclo de estados da transação, matriz de isolamento e Locks × 2PC
> Figura ilustrativa (sem lastro). Destaca a escada de isolamento (3 → 2 → 1 → 0 anomalias) e a diferença entre *Exclusive Lock* (isolamento / evita *dirty read*) e 2PC/3PC (atomicidade distribuída).
> ![[Grafico - transacoes estados acid e isolamento.svg]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Banco de dados relacional; modelo entidade-relacionamento; normalização|Banco de dados relacional; modelo ER; normalização]] (linhas 452–456 da nota): a questão FGV com as alternativas A–E (trigger, shared lock, exclusive lock, 2PC, 3PC) sobre o que evita *dirty read*. A regra do exclusive lock está aqui, na tabela de bloqueios.
> - [[ERRO Fluência de Dados BD]]: entrada de 22/10 ("Transações: o que evita dirty read"), onde o caderno registra: Isolamento (o "I" do ACID) = locks; atomicidade em vários bancos = 2PC/3PC. O quadro de níveis de isolamento só existia lá como comentário do TEC.
> - [[P2 - Fluência de Dados BD#RECUPERAÇÃO DE DADOS|Recuperação de dados]]: a durabilidade depende do sistema de recuperação e do log.
> - [[P2 - Fluência de Dados BD#1.6 AS REGRAS DE CODD|Regras de Codd]]: a #5 inclui, entre os itens da sublinguagem de dados, os limites da transação (início, confirmação e reversão).
> - [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados|Conceitos Iniciais de Banco de Dados]]: compartilhamento de dados e transação multiusuário.

**Complementos do curso RFB: transações** *(Estratégia RFB · Bancos de dados, questões comentadas)*

- **Escala serializável:** execução intercalada que produz o mesmo resultado de alguma execução serial das transações; liga-se diretamente ao <mark>Isolamento</mark> (p. 96).
- **Durabilidade:** obtida por <mark>redundância</mark> (replicação em memória estável, log); não por *triggers*, *timestamp* ou *two-phase locking*, que são de concorrência (p. 100 e 108–109).
- **Controle de concorrência** previne a **exposição de dados transitórios** (dado ainda não confirmado lido por outra transação), <mark style="background:rgba(255,0,0,0.25)">não falhas de sistema nem de mídia</mark> (p. 104).

> [!tip]- Lupa: qual letra do ACID o cenário viola
> **A ideia em uma frase:** <mark style="background:#fff88f">pergunte o que deu errado</mark>.
>
> ```text
> O que deu errado?
> ├─ ficou pela metade: uma parte foi
> │  feita e a outra não
> │    └─ ATOMICIDADE
> ├─ outra transação leu o resultado
> │  parcial
> │    └─ ISOLAMENTO
> ├─ completou, e depois a falha apagou
> │    └─ DURABILIDADE
> └─ o dado final fere restrição de
>    integridade
>      └─ CONSISTÊNCIA
> ```
>
> **O erro clássico:** trocar isolamento por consistência quando outra transação lê dado provisório (<mark style="background:rgba(255,0,0,0.25)">é isolamento</mark>). No caso da CGU 2022, a ordem é atomicidade, isolamento, durabilidade.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 12)
> - **FGV, SEFAZ-RJ 2008 → dois usuários alterando ao mesmo tempo o mesmo registro (o mesmo boleto), um recebe falha = deadlock (gab. E) (p. 115–116).** ⚠️ O cenário descreve mais um conflito de bloqueio do que um impasse circular; vale o gabarito oficial.
> - FGV, CGU 2022 → retirada sem depósito; T2 lê saldo depois revertido; T1 completada e perdida na falha = atomicidade, isolamento, durabilidade (gab. B) (p. 105).
> - FGV, AL-PR 2024 → escalas concorrentes serializáveis = isolamento (gab. E) (p. 96).
> - FGV, TJ-MS 2024 → o resultado parcial não deve ser acessado por outra transação até a efetivação = isolamento (gab. C) (p. 93).
> - FGV, SEAD-AP 2022 → a letra I garante o isolamento das transações executadas por processos concomitantes (gab. C) (p. 103).
> - FGV, TCE-PA 2024 → inserção fora da lista de valores permitidos faz a transação não completar = atomicidade e consistência (gab. A) (p. 98).
> - FGV, TJ-RN 2023 → transação percebida como operação lógica única = atomicidade (gab. A) (p. 102).
> - FGV, PROCEMPA 2014 → erro no meio da transferência de A para B: desfazer tudo = atomicidade (gab. A) (p. 109).
> - FGV, TCE-SP 2023 → a durabilidade se obtém com replicação e redundância em memória estável (gab. E) (p. 100).
> - FGV, TJ-PI 2015 → técnica que garante a durabilidade = redundância de dados (gab. D) (p. 108–109).
> - FGV, Manaus 2022 → o controle de concorrência previne a exposição de dados transitórios (gab. D) (p. 104).
> - FGV, BADESC 2010 → incorreta: "as transações controlam melhor apenas a concorrência" (gab. A) (p. 115).
> - FGV, DNIT 2024 → o C e o D do ACID = consistência e durabilidade (gab. E) (p. 92).
> - FGV, Câmara dos Deputados 2023 → ACID = atomicidade, consistência, isolamento e durabilidade (gab. A) (p. 100).
> - FGV, TJ-RO 2021 → as quatro propriedades ACID (gab. B) (p. 106).
> - FGV, Banestes 2018 → as quatro propriedades ACID; erradas as listas com assincronia, concorrência, integridade ou distribuição (gab. E) (p. 107).
> - FGV, Paulínia 2016 → atomicidade, durabilidade, consistência e isolamento (gab. D) (p. 108).
> - FGV, BADESC 2010 → ACID = atomicidade, consistência, isolamento e durabilidade (gab. B) (p. 114).

## - Visão (View), Triggers, Índices
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**Visões e índices** *(Estratégia, Modelagem Relacional, p. 80-89, 112-113)*

- **View (visão)**: tabela **virtual** definida por uma consulta SQL sobre uma ou mais tabelas reais. <mark>Não armazena dados fisicamente</mark> (salvo se materializada) e exibe o resultado da consulta a cada acesso. Simplifica o acesso, esconde colunas sensíveis, padroniza consultas e mostra a cada usuário só a parte relevante.
- **View materializada**: o resultado é <mark>gravado em disco</mark>, como tabela pré-calculada; consultas muito mais rápidas, sobretudo em agregações e junções sobre grandes volumes.
- **Índice**: estrutura auxiliar que acelera busca e recuperação, como o índice de um livro; em geral é uma **B-Tree** ou uma estrutura **hash**. Melhora consultas, filtros e junções, mas <mark>tem custo nas inserções, atualizações e exclusões</mark>, porque precisa ser mantido sincronizado.

| Índice | Característica |
| --- | --- |
| **Primário (clusterizado)** | <mark style="background:#fff88f">organiza **fisicamente** os dados da tabela</mark>, em geral pela chave primária: os dados ficam ordenados pelo índice |
| **Secundário (não clusterizado)** | criado em outras colunas muito usadas em buscas; <mark>não muda a ordem física</mark>, mantém um mapa dos valores para as posições |

**Complementos do curso RFB: view** *(Estratégia RFB · SQL, p. 200–206)*

- View = <mark>consulta salva</mark>, usada como tabela; não armazena dados e **sempre mostra dado atualizado**, porque o SGBD refaz a visão a cada consulta (p. 202–204). Serve para segurança (mostrar só algumas colunas ou linhas) e para simplificar consultas. **Algumas** views são atualizáveis (aceitam INSERT, UPDATE e DELETE), conforme a complexidade da consulta e o SGBD (p. 203).
- `CREATE VIEW nome AS SELECT ...`; `CREATE OR REPLACE VIEW` cria ou substitui sem apagar antes, mantendo nome e permissões; `DROP VIEW` remove a definição e <mark>não afeta os dados</mark> das tabelas (p. 204–206). Manipular views é DDL; alguns chamam de VDL (*View Definition Language*) (p. 206).
- `CREATE DATABASE` e `DROP DATABASE` <mark style="background:#fff88f">também são DDL</mark>; o DROP remove o banco com todos os objetos, e os dois exigem permissão administrativa (p. 200–201).

**Triggers** *(Estratégia RFB · SQL, p. 207–211)*: <mark class="prova" style="background:rgba(0,170,170,0.28)">rotina executada **automaticamente** quando ocorre um evento numa tabela ou visão</mark>. É mais comum em DML (INSERT, UPDATE, DELETE), mas, segundo o PDF, <mark>também pode disparar em DDL</mark> (CREATE, ALTER) (p. 208).

| Quando | Uso indicado pelo PDF |
| --- | --- |
| `BEFORE` | antes do evento: verificar violação de restrição |
| `AFTER` | depois do evento: manter dados derivados, monitorar eventos |
| `INSTEAD OF` | <mark>no lugar do evento</mark>: aplicar nas tabelas-base a atualização feita numa **view** |

| Nível | Dispara |
| --- | --- |
| De **linha** (`FOR EACH ROW`), o mais comum | uma vez **para cada linha** afetada |
| De **instrução** (*statement-level*) | **uma vez por evento**, quantas linhas forem |

Sintaxe: `CREATE TRIGGER nome (BEFORE|AFTER|INSTEAD OF) (INSERT|UPDATE|DELETE) ON tabela FOR EACH ROW WHEN condição DECLARE ... BEGIN ... END;`. O `WHEN` é opcional: sem ele, a ação roda sempre que o evento ocorre (p. 209–210).

```sql
CREATE TRIGGER ATUALIZA_SALDO AFTER INSERT ON MOVIMENTOS
FOR EACH ROW
BEGIN
  UPDATE CONTAS SET SALDO_TOTAL = SALDO_TOTAL + NEW.VALOR WHERE CONTA_ID = NEW.CONTA_id;
END;
```

Usos: <mark>auditar mudanças</mark> (quem alterou e quando), atualizar outras tabelas, impedir ações e validar dados. ⚠️ Mal projetadas, pesam no desempenho e podem entrar em **loop** (uma trigger ativa outra, que ativa a primeira de novo) (p. 211).

> [!tip]- Lupa: trigger × procedure × view
> **A ideia em uma frase:** a trigger <mark style="background:#fff88f">**reage sozinha** a um evento</mark>; a procedure **precisa ser chamada**; a view **é consultada**.
>
> **O passo a passo** (questão da RFB 2023, p. 321–322): monitorar e anotar todo insert e update de uma tabela usada por muitas aplicações e usuários.
>
> ```text
> Tem de rodar sem depender de quem
> fez a operação?
> ├─ trigger   → só ela dispara no
> │              próprio evento
> ├─ procedure → exigiria chamada explícita
> │              em cada aplicação
> └─ view, cursor e utilitário de
>    exportação → não reagem a evento
> ```
>
> **O erro clássico:**
> - trocar BEFORE por INSTEAD OF (<mark style="background:rgba(255,0,0,0.25)">este substitui o evento</mark>; é o das views);
> - dizer que trigger só dispara em DML;
> - dizer que a trigger de linha roda uma vez por comando.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 15)
> - **FGV, RFB 2023 (Analista Tributário)** → monitorar e anotar insert e update de uma tabela usada por várias aplicações e muitos usuários, para auditoria: **triggers** (procedures pedem chamada explícita; cursores, views e exportação não monitoram) (gab. C) (p. 321–322).
> - FGV, MPU 2025 → acessar várias vezes, como tabela, o resultado de uma consulta: **VIEW** (TRIGGER reage a evento; DOMAIN é tipo de dado) (gab. A) (p. 307–308).
> - FGV, TCE-SP 2023 → o que **não** impede a view de ser atualizável: **ORDER BY**; GROUP BY, DISTINCT, UNION e a falta de fonte atualizável no FROM impedem (gab. C) (p. 328–329).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Otimização (Tuning) em Banco de Dados]]: tipos de índice (B-tree, hash, bitmap, full-text) por tipo de consulta.
> - [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]]: visões são do nível externo; índices, do interno.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 14)
> - **FGV, SEFAZ-AM 2022 → índice clusterizado: só a II certa (ganho em consultas que acessam registros de um mesmo valor, como os itens de uma ordem de compra); erradas: "separa as chaves dos registros" e "raramente usados por ocuparem espaço" (gab. E) (p. 126).**
> - FGV, TJ-SE 2023 → para melhorar as consultas: índices adequados nas colunas de filtro e de junção (gab. D) (p. 120).

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q67 (gab. C · oficial)
> **Trecho usado:** "rotina executada automaticamente quando ocorre um evento numa tabela ou visão … auditar mudanças (quem alterou e quando)"
> **Como cobrou:** conceito — auditoria automática em INSERT/UPDATE/DELETE independente da aplicação = Triggers
> **Lastro:** PDF p. 14 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q67]]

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
> **A ideia em uma frase:** DBA mexe no <mark style="background:#fff88f">**banco físico**</mark>; DA cuida do **significado e da padronização dos dados**.
>
> **O passo a passo:**
>
> ```text
> A tarefa é sobre o quê?
> ├─ mexer no banco e no SGBD (tabelas,
> │  índices, backup, performance,
> │  acesso, hardware)
> │    └─ DBA
> └─ quais dados importam e como
>    padronizá-los (necessidades dos
>    usuários, modelo de dados,
>    dicionário de dados)
>      └─ DA
> ```
>
> A pegadinha está nas listas do próprio PDF: "definir o **esquema do banco**" <mark style="background:rgba(255,0,0,0.25)">é do DBA</mark>, mas "escolher um **modelo de dados**" <mark style="background:rgba(255,0,0,0.25)">é do DA</mark> (p. 1–2).
>
> **O erro clássico:**
> - colocar uma tarefa de DBA (criar tabelas, ajustar performance) na lista do DA, como na alternativa A–D da questão CEBRASPE acima;
> - atribuir ao DBA a criação do dicionário de dados.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Catálogo e Dicionário de Dados|Catálogo e Dicionário de Dados]]: o DA cria o dicionário de dados; o catálogo é a estrutura do SGBD que guarda os metadados.
> - [[P2 - Fluência de Dados BD#- Segurança em Banco de Dados|Segurança em Banco de Dados]]: controle de acesso e segurança são tarefas do DBA; heading ainda sem corpo.
> - [[ERRO Fluência de Dados BD]]: a entrada de 22/10 sobre SGBD federado cita "esquema, armazenamento e DBA próprios" em cada sistema membro.

**Complementos do curso RFB: AD × DBA** *(Estratégia RFB · Bancos de dados, p. 85)*

| | AD | DBA |
| --- | --- | --- |
| Perspectiva | conceitual e lógica (semântica dos dados) | física e operacional (técnica) |
| Atua | na análise e na modelagem | na implementação, administração e manutenção do SGBD |
| Exemplo de tarefa | definir que o CPF tem 11 dígitos e é único por cliente | criar índice para melhorar uma consulta SQL |
| Governança de dados | define políticas e regras corporativas | implementa e reforça as políticas no ambiente físico |

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 12)
> - FGV, DPE-RJ 2014 → DBA = responsável pela administração, instalação, configuração e monitoramento de instalações de bancos de dados (gab. A) (p. 110).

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
  - **Federado:** cada banco membro mantém <mark style="background:#fff88f">**autonomia local**</mark> (esquema, armazenamento e DBA próprios), enquanto uma camada de integração (*middleware*) com <mark style="background:#fff88f">**esquema global**</mark> permite consulta unificada.
  - **Multibanco:** autonomia completa, **sem esquema global** compartilhado.
- **Banco de Dados Vetorial:** armazena dados como **vetores numéricos de dimensão fixa (*embeddings*)** e executa <mark style="background:#fff88f">buscas por **similaridade**</mark> (ex.: distância cosseno/euclidiana) — muito usado em IA generativa (RAG) e busca semântica (não confundir com banco relacional!).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#NoSQL]]: os modelos não relacionais em detalhe.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 12)
> - FGV, TJ-RN 2023 → registro-pai com vários filhos (1:N), navegação da raiz às folhas = hierárquico (gab. D) (p. 102).
> - FGV, FIOCRUZ 2010 → orientado a objeto: dados guardados como propriedades de objetos, definidos por classes ou tipos complexos (gab. A) (p. 114).

### Principais SGBDs: Oracle, PostgreSQL, MongoDB e Cassandra
- [ ] status [dom:: 0] [peso:: 1] [prova:: 1]

Incidência baixa em todos, segundo o próprio PDF *(Estratégia RFB · Principais SGBDs, p. 56–71)*.

| SGBD | Tipo | Estrutura que a banca cobra |
| --- | --- | --- |
| **Oracle** | objeto-relacional (SGBDOR) | **banco** = arquivos em disco; **instância** = memória (SGA compartilhada, PGA por sessão) e processos; arquivos físicos: *data files*, *control files* (metadados da estrutura física), *online redo log* (registra todas as alterações); lógica: bloco → extensão → segmento → **tablespace** (o SYSTEM guarda o dicionário de dados) |
| **PostgreSQL** | objeto-relacional, código aberto | tipos próprios (`serial` = inteiro autoincrementável, `json`, `jsonb`, `uuid`...); o gerenciador de conexões é o `postmaster` |
| **MongoDB** | NoSQL de **documentos** | database → <mark>collection</mark> (o equivalente da tabela) → document (BSON, pares campo-valor); replicação e *sharding* |
| **Cassandra** | NoSQL de **família de colunas**, distribuído | **keyspace** (contêiner externo, define a replicação) → column family (tabela) → partition (menor unidade, num só nó) → row → column (nome, valor e *timestamp*); sem ponto único de falha, consistência ajustável, linguagem CQL |

*(p. 56–71; `postmaster`: questão comentada, p. 87)*

- **SYNONYM** (Oracle): <mark>apelido</mark> (*alias*) para tabela, view, sequência, procedure e outros objetos; não ocupa armazenamento além da definição no dicionário de dados (p. 83).
- **MongoDB:** o esquema é flexível (documentos da mesma collection podem ter campos e tipos diferentes), mas há <mark style="background:#fff88f">**validação de esquema** opcional</mark> na inserção e na atualização (p. 75).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]]: documento (MongoDB) e família de colunas (Cassandra) no quadro dos modelos NoSQL.
> - [[P2 - Fluência de Dados BD#- Catálogo e Dicionário de Dados]]: no Oracle, o dicionário fica no tablespace SYSTEM.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 16)
> - **FGV, SEFAZ-MT 2023 → no MongoDB, o elemento que mais se assemelha à tabela relacional é a collection (gab. B) (p. 73).**
> - FGV, CGU 2022 → MongoDB 5.0: certas II (o mesmo campo pode ter tipos diferentes entre documentos) e III (validação de esquema na inserção e na atualização); errada I (todos os documentos com o mesmo número de campos) (gab. D) (p. 75).
> - FGV, IBGE 2017 → documentos BSON compostos por pares campo-valor = MongoDB (gab. D) (p. 84); o comentário do PDF marca a D como "Errado" por erro de digitação.
> - FGV, BANESTES 2018 → SYNONYM no Oracle estabelece um nome alternativo para tabela ou view (gab. A) (p. 83).
> - FGV, PGE-RO 2015 → SYNONYM é usualmente aplicado a tabelas (gab. C) (p. 87).

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q52 (gab. E · oficial, definitivo)
> **Trecho usado:** "Cassandra | NoSQL de família de colunas, distribuído | keyspace (contêiner externo, define a replicação) → column family (tabela) → partition (menor unidade, num só…"
> **Como cobrou:** Bancos NoSQL — Cassandra, Neo4j e MongoDB — Troca clássica: inverter Cassandra (família de colunas) com Neo4j (grafos); a certa é "(E) F – F – V."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q52]]

## NoSQL
- [ ] status [dom:: 1] [peso:: 3] [prova:: 2]

**A ideia em uma frase:** há quatro tipos de banco NoSQL, e <mark style="background:#fff88f">a estrutura do dado indica o tipo</mark>: pares de chave e valor, documentos, famílias de colunas ou grafos.

|Tipo de banco NoSQL|Estrutura|Melhor uso|
|---|---|---|
|**Chave/Valor**|Chave → Valor|Cache, sessões, alta velocidade|
|**Documentos**|JSON/BSON/XML|Aplicações web, APIs, dados semiestruturados|
|**Colunas (Column Family)**|Famílias de colunas|Big Data, analytics|
|**Grafos**|Nós + arestas + propriedades|Redes sociais, fraude, recomendações|

**Chave-valor: rápido, mas com consulta simples** (comentário de questão)

> A afirmativa está **CORRETA**, pois o armazenamentos **key–value** (pares chave-valor) são extremamente rápidos e escaláveis, mas oferecem apenas acesso simples, através da **recuperação direta pela chave**.
Isso significa que não oferecem consultas complexas. Essas consultas simples não permitem junções complexas em diferentes locais de armazenamento contendo referências, como nos modelos relacionais, por exemplo. Além disso, não há filtragens por atributos internos (além da chave) e não há padronização entre diferentes bancos key–value.
**Os armazenamentos de pares chave-valor são os menos adequados para uso em sistemas que precisam consultar dados em diferentes armazenamentos de pares chave-valor.**

**Documentos: atributos aninhados**

Como é possível notar nos exemplos acima, os dados em documentos podem conter **atributos aninhados e arrays**.  O **atributo aninhado** presente nesse exemplo é o campo:
"preferencias": {
"idioma": "pt-BR",
"tema": "escuro"
Mais especificamente, '`preferencias'` é um **atributo composto** (ou documento embutido). Dentro dele existem outros atributos: '`idioma'` e '`tema'`. Esses campos **não estão no mesmo nível** do atributo '`usuario'`, por isso são chamados de **aninhados** (_nested attributes_).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Específicos) · Q1 (gab. B · preliminar)
> **Trecho usado:** "Grafos|Nós + arestas + propriedades|Redes sociais, fraude, recomendações"
> **Como cobrou:** conceito — vínculos entre empresas, sócios e notas com consultas de caminhos; a certa é "(B) banco de grafos com nós, relacionamentos e propriedades, com consultas orientadas a padrões e caminhos"
> **Lastro:** PDF p. 2 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Específicos)#Q1]]

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q75 (Específicos)
> **Q75 (Específicos, gab. A · oficial, definitivo)**
> **Trecho usado:** "Chave/Valor|Chave → Valor|Cache, sessões, alta velocidade|"
> **Como cobrou:** conceito — a certa diz: "Suporte para recuperação de valores por chave com latência muito baixa, adequado a leituras repetitivas."
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q75]]

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q29 (gab. E · preliminar)
> **Trecho usado:** "Chave/Valor … Documentos … Colunas (Column Family) … Grafos"
> **Como cobrou:** conceito — asserções: I "Os bancos de dados NoSQL são adequados a cenários com altíssimo volume de dados e necessidade de escalabilidade horizontal" PORQUE II "Esses bancos adotam modelos de dados flexíveis, como chave-valor, documento, coluna e grafo, que dispensam a adoção de um esquema relacional prévio e fixo"; a certa é "(E) As asserções I e II são verdadeiras, e a II é uma justificativa correta da I". A nota traz os quatro modelos; "esquema flexível" e "escalabilidade horizontal" do NoSQL não estão nela.
> **Lastro:** PDF p. 12 · Q29

### Conceitos e características
- [ ] status [dom:: 0] [peso:: 2]

**NoSQL** (*Not Only SQL*) é o conjunto de SGBDs **não relacionais**, que não seguem o modelo de tabelas e SQL e foram feitos para grandes volumes, alta escalabilidade, estruturas flexíveis ou semiestruturadas e alta disponibilidade em ambiente distribuído. <mark>Não substitui o relacional: é alternativa complementar</mark> e pode ser usado junto com ele *(Estratégia RFB · NoSQL, p. 4 e 55)*. O PDF marca incidência **altíssima** neste tópico.

| Critério | NoSQL | SQL (relacional) |
| --- | --- | --- |
| Modelo | não relacional | relacional |
| Armazenamento | diversificado (chave-valor, documentos, colunas, grafos) | tabelas (linhas e colunas) |
| Esquema | flexível ou ausente (*schemaless*) | fixo e predefinido |
| Dados mais adequados | semiestruturados ou não estruturados | estruturados |
| Escalabilidade | em geral <mark>horizontal</mark> | em geral vertical |
| Exemplos | MongoDB, Cassandra, HBase, Neo4j, Redis, DynamoDB | Oracle, MySQL, PostgreSQL, SQL Server |

*(p. 56)*

- **Escalabilidade vertical:** <mark style="background:#fff88f">aumentar os recursos de **um** servidor</mark> (RAM, processador, disco); tem limite físico e encarece rápido. **Horizontal:** <mark style="background:#fff88f">acrescentar servidores e distribuir a carga</mark> entre eles (p. 58).
- Em geral **não impõem integridade referencial** nem esquema rígido: a validação e a consistência passam para a **aplicação** (p. 57–58).
- **Não há linguagem de consulta padrão** entre os NoSQL; cada tipo tem a sua (p. 57). Joins entre conjuntos são o ponto fraco.
- Em geral **não garantem ACID pleno**: privilegiam disponibilidade e desempenho (ver ACID × BASE abaixo).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Big Data]]: volume, velocidade e variedade são o motivo de o NoSQL existir.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 22)
> - FGV, DATAPREV 2024 → NoSQL é adequado a alta disponibilidade e escalabilidade horizontal; erradas: "segue estritamente ACID", "usa sempre o modelo relacional", "sempre grafos" (gab. C) (p. 88).
> - FGV, TJ-MS 2024 → o banco que guarda grafos, documentos e chave-valor é o NoSQL (gab. B) (p. 90).
> - FGV, IBGE 2016 → das características "modelo conhecido a priori e estável", "integridade rigorosa" e "velocidade e escalabilidade preponderantes", só a última favorece NoSQL (gab. E) (p. 99).
> - FGV, TJ-BA 2015 → só uma afirmativa certa: privilegiam rapidez e disponibilidade em detrimento da consistência; erradas: esquema previamente definido, proibição de linguagem tipo SQL, garantia ACID (gab. A) (p. 99).
> - FGV, Recife 2014 → certas: em geral não garantem ACID; não exigem esquema prévio; errada: "suportam tabelas relacionais" (gab. C, I e III) (p. 100).

### Distribuição e níveis de consistência
- [ ] status [dom:: 0] [peso:: 2]

| Recurso | O que faz |
| --- | --- |
| **Replicação** | cópias idênticas em vários servidores, para disponibilidade e tolerância a falhas; **síncrona** (atualiza tudo junto) ou **assíncrona** (em segundo plano) |
| **Particionamento (fragmentação)** | divide os dados em partes menores por algum critério (faixa, categoria) |
| **Sharding** | <mark>particionamento horizontal</mark>: cada *shard* (servidor) guarda só uma parte dos dados; o conjunto forma o banco |
| **Hashing consistente** | dados e nós num anel de hash: acrescentar ou retirar nó redistribui pouco |
| **View materializada** | consulta pré-computada guardada fisicamente, para leitura rápida |
| **Indexação** | estrutura que acelera busca em campos (documentos JSON, colunas, propriedades de grafo) |
| **Cache** | dados mais acessados em memória rápida (interno, como no Redis, ou externo) |

*(Estratégia RFB · NoSQL, p. 60)*

**Níveis de consistência:** a **forte** garante que toda leitura receba o valor gravado mais recentemente no sistema (<mark>ou um erro</mark>, se não puder); a **fraca** ou **eventual** tolera atraso na replicação e inconsistência de curto prazo, que converge depois *(p. 79 e 96, nas questões comentadas)*.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]]: view materializada e índice são os mesmos conceitos do relacional.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 22)
> - FGV, DATAPREV 2024 → sharding é o particionamento horizontal que distribui os dados entre nós; erradas: timestamps, conciliação de escrita, ausência de esquema (gab. E) (p. 89).
> - FGV, Câmara dos Deputados 2023 → premissa da coerência forte: toda leitura recebe o valor mais recentemente gravado **no network**, ou um erro; erradas: "no nó de origem", "no nó central" (gab. A) (p. 96).
> - FGV, São José dos Campos 2024 → só a III certa (consistência forte × fraca); erradas: "estruturas tabulares" e "relacional" como tipo de NoSQL (gab. D) (p. 79).

### ACID × BASE e teorema CAP
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

| ACID (relacional) | BASE (NoSQL) |
| --- | --- |
| **Atomicidade**: tudo ou nada | **Basically Available**: o sistema sempre aceita a requisição, mesmo sem processá-la na hora |
| **Consistência**: de um estado válido a outro válido | **Soft state**: o estado não precisa ser constante e pode convergir depois |
| **Isolamento**: transações simultâneas não interferem | **Eventual consistency**: as réplicas <mark>convergem com o tempo</mark> para o mesmo estado |
| **Durabilidade**: o confirmado persiste mesmo com falha | |

*(Estratégia RFB · NoSQL, p. 63)*

**Teorema CAP** (ou **teorema de Brewer**): num sistema **distribuído** é impossível garantir ao mesmo tempo as três propriedades; <mark>só duas por vez</mark> *(p. 29 e 64)*.

| Letra | Propriedade | Significado |
| --- | --- | --- |
| **C** | *Consistency* (consistência) | todos os clientes veem o mesmo dado, o mais recente, em qualquer nó; a gravação só é "bem-sucedida" depois de replicada |
| **A** | *Availability* (disponibilidade) | toda requisição recebe resposta, mesmo com nós fora do ar (pode não ser a mais atual) |
| **P** | *Partition tolerance* (tolerância a partição) | o sistema continua funcionando mesmo com falha de comunicação entre nós |

*(p. 65)*

| Tipo | Garante | Sacrifica | Exemplos do PDF |
| --- | --- | --- | --- |
| **CP** | consistência + partição | disponibilidade: o nó inconsistente fica fora até a partição acabar | MongoDB (em certas configurações), Redis |
| **AP** | disponibilidade + partição | consistência: nós isolados podem devolver dado velho; ressincroniza depois | Cassandra, DynamoDB |
| **CA** | consistência + disponibilidade | tolerância a partição; <mark>não é viável em ambiente distribuído real</mark> | — |

*(p. 30–32)* Como a partição de rede não se evita, na prática a escolha é **entre C e A quando P acontece**. Em geral os NoSQL <mark>enfraquecem a consistência</mark> (consistência eventual) para manter disponibilidade e tolerância a partição (p. 32–33). O PDF marca incidência **baixa**, mas a RFB cobrou em 2023.

> [!tip]- Lupa: o que a banca troca no CAP
> **A ideia em uma frase:** CAP = Consistency, Availability, Partition tolerance; com a rede partida, <mark style="background:#fff88f">escolhe-se entre C e A</mark>.
>
> **O passo a passo:**
> 1. Confira as três palavras da sigla.
> 2. Apareceu atomicidade, durabilidade, persistência, completude, concorrência, cache ou performance? A alternativa é falsa, porque isso é ACID ou outra coisa.
> 3. Confira a definição de cada letra: P é <mark style="background:rgba(255,0,0,0.25)">**continuar operando** apesar da falha de comunicação</mark>, não "parar de operar com consistência".
> 4. Em "o NoSQL costuma abrir mão de...", a resposta é consistência.
>
> **O erro clássico:** ler o "A" do CAP como Atomicidade.
>
> | Sigla | O "A" é |
> | --- | --- |
> | ACID | atomicidade |
> | CAP | <mark style="background:rgba(255,0,0,0.25)">disponibilidade (*availability*)</mark> |

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]]: o ACID das transações relacionais, que o BASE relaxa.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q79 (gab. C · definitivo)
> **Trecho usado:** "**Teorema CAP** (ou **teorema de Brewer**): num sistema **distribuído** é impossível garantir ao mesmo tempo as três propriedades" + a tabela C (*Consistency*), A (*Availability*), P (*Partition tolerance*)
> **Como cobrou:** conceito — pediu os três requerimentos; a certa é "(C) Consistency, Availability e Partition Tolerance"; as erradas trocam termos por *Atomic transactions*, *Persistency*, *Concurrency* e *Caching*.
> **Lastro:** Estratégia RFB · NoSQL, p. 29 e 64–65 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q79]]

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 22)
> - **FGV, RFB 2023 (AFRFB) → CAP = Consistency, Availability e Partition Tolerance (gab. C) (p. 93).**
> - **FGV, SEFAZ-AM 2022 → só a I certa (consistência = dados mais atualizados); erradas: "atomicidade" e "performance" como propriedades do CAP (gab. A) (p. 97).**
> - FGV, ALESC 2024 → muitos NoSQL relaxam a consistência; as outras duas propriedades são disponibilidade e tolerância a partições (gab. A) (p. 87).
> - FGV, TRF-1 2024 → a propriedade presente em bancos para grandes volumes é ser eventualmente consistente (gab. E) (p. 88).
> - FGV, TJ-RJ 2024 → F–F–F: a sigla não é Completeness/Atomicity; atomicidade não é propriedade do CAP; tolerância a partição é **continuar** operando (gab. E) (p. 90).
> - FGV, PROCEMPA 2014 → CAP = Consistency, Availability, Partition tolerance (gab. C) (p. 101).

### Os quatro modelos e quando usar cada um
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

| Modelo | Como guarda | Forte em | Fraco em | Exemplos |
| --- | --- | --- | --- | --- |
| **Chave-valor** | pares chave → valor, como uma **tabela hash**; o valor pode ser qualquer coisa | acesso muito rápido pela chave exata: cache, sessão, carrinho | consulta por valor, filtro, relacionamento; sem ACID e sem integridade referencial | Redis, Voldemort, BerkeleyDB |
| **Colunar** (família de colunas) | dados guardados <mark>por atributo</mark>, não por registro | ler um subconjunto (todos os valores de uma coluna); Big Data, análise | recuperar o registro inteiro, que exige ir a várias colunas | Cassandra, HBase, BigTable |
| **Documento** | documentos autocontidos em **JSON, BSON ou XML**, com identificador único, agrupados em coleções | <mark>schemaless</mark>: documentos da mesma coleção podem ter campos diferentes; aninhamento e listas; aplicações web, APIs, consultas dinâmicas | relacionamentos complexos entre documentos | MongoDB, CouchDB, Riak |
| **Grafo** | **nós** (instâncias), **arestas** (relacionamentos) e **propriedades** em ambos, com rótulos | percorrer relacionamentos: redes sociais, recomendação, fraude, genealogia | — (é o que mais se distancia dos outros) | Neo4j, AllegroGraph, Virtuoso |

*(Estratégia RFB · NoSQL, p. 35–50 e 66–71)*

- **Chave-valor:** é o modelo mais simples; não há linguagem padrão, só inserir, ler e remover pela chave; <mark style="background:#fff88f">o relacionamento fica na aplicação</mark> (p. 35–37).
- **Documento:** o JSON permite campo multivalorado (lista) e documento aninhado; o **JSONPath** seleciona e extrai dados de um JSON (p. 44–45).
- **Grafo:** os nós correspondem às <mark style="background:rgba(255,0,0,0.25)">**linhas** (tuplas) do relacional, não às colunas</mark>; as chaves de acesso aos nós são geradas pelo sistema; há dois modelos principais, o **RDF** (triplas sujeito–predicado–objeto, Web Semântica) e o **LPG** (*Labeled Property Graph*, nós e arestas com rótulos e propriedades) (p. 48–50).

> [!tip]- Lupa: o cenário decide o modelo
> **A ideia em uma frase:** a FGV descreve um sistema e pergunta o modelo; <mark style="background:#fff88f">a palavra-chave do cenário aponta a resposta</mark>.
>
> **O passo a passo:**
>
> | Palavra-chave do cenário | Modelo | SGBD |
> | --- | --- | --- |
> | "relações", "conexões", "caminhos", "rede", "muitos-para-muitos", "rastreabilidade entre..." | **grafo** | Neo4j |
> | "JSON", "perfil com campos variados", "estrutura hierárquica", "registro autocontido" | **documento** | MongoDB |
> | "acesso pela chave", "cache", "sessão", "velocidade de leitura e escrita" | **chave-valor** | Redis |
> | "análise de grandes volumes por atributo", "Big Data analítico" | **colunar** | <mark style="background:rgba(255,0,0,0.25)">Cassandra</mark> |
>
> **O erro clássico:**
> - trocar os SGBDs de modelo (Cassandra "orientado a grafos", Neo4j "família de colunas");
> - dizer que documentos escalam "verticalmente".

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#JSON]] e [[P2 - Fluência de Dados CD#XML]]: os formatos do modelo de documentos.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 22)
> - **FGV, RFB 2023 (cargo não indicado no PDF) → o *store* que privilegia velocidade de leitura e escrita, sem esquema prévio, é o *Key Value* (gab. B) (p. 92).**
> - **FGV, SEFAZ-RS 2025 → F–F–V: Cassandra não é grafo nem ACID pleno; Neo4j não é colunar; MongoDB guarda documentos (gab. E) (p. 77). ⚠️ O PDF discorda do item III (MongoDB não armazena XML nativamente) e acha que cabia recurso; vale o gabarito oficial.**
> - FGV, TCE-RR 2025 → o modelo que guarda JSON e XML sem esquema rígido é o de documentos (gab. A) (p. 73).
> - FGV, TCE-RR 2025 → Cassandra (colunas) e MongoDB (documentos) (gab. B) (p. 76).
> - FGV, TCE-PE 2025 → grafo para relações entre servidores, empresas e licitações: eficiência em **travessias e consultas de caminhos**; errada: "ACID completo em escrita distribuída" (gab. E) (p. 73).
> - FGV, TCE-PE 2025 → perfis de servidores = documento; análise de relacionamentos = grafo (gab. E) (p. 74).
> - FGV, TCE-PE 2025 → relações numerosas e complexas, muitos-para-muitos = grafos (gab. B) (p. 75).
> - FGV, DPE-RO 2025 → documentos são autoexplicativos, com atributos e tipos diferentes (gab. C) (p. 77).
> - FGV, MPU 2025 → rede de promotores, juízes, réus e advogados = grafo (gab. D) (p. 78).
> - FGV, TCE-PA 2024 → F–F–F: nós correspondem às linhas, não às colunas; grafo não usa chave estrangeira; grafo aguenta grande volume (gab. E) (p. 80).
> - FGV, TJ-MT 2024 → banco de documentos guarda JSON, BSON ou XML com estrutura flexível (gab. E) (p. 81).
> - FGV, TCE-PA 2024 → V–F–F: documentos usam JSON/BSON; escalam **horizontalmente**; não usam normalização para evitar redundância (gab. C) (p. 81).
> - FGV, Macaé 2024 → documental para dados hierárquicos e complexos (gab. D) (p. 83).
> - FGV, TRF-1 2024 → esquema definido *a posteriori*, conforme o dado chega: orientado a grafo (gab. E) (p. 84). ⚠️ Documento também seria natural; vale o gabarito oficial.
> - FGV, CVM 2024 → rastreabilidade entre documentos: modelo sem esquema que guarda as associações direta e explicitamente (grafo) (gab. E) (p. 85).
> - FGV, Belo Horizonte 2024 → grafos: V–F–F; manipulação por caminhos e adjacência é V; "não suporta restrição de integridade" e "não precisa de índice" são F (gab. B) (p. 85).
> - FGV, Belo Horizonte 2024 → documentos: certas II (livres de esquema, validação na aplicação) e III (pares atributo-valor aninhados, sem integridade referencial); errada I ("não podem ser multimídia") (gab. D) (p. 86).
> - FGV, TJ-SE 2023 → schemaless com entidades em nós e relacionamentos em arestas = grafo (gab. A) (p. 91).
> - FGV, TJ-RN 2023 → figura com nós, arestas e propriedades = grafo (gab. B) (p. 93).
> - FGV, TJ-RN 2023 → dataset ilustrado com nós e arestas rotuladas = grafo (gab. A) (p. 94).
> - FGV, BBTS 2023 → `{titulo, corpo, categoria, vistas, assuntos: [...]}` é um documento (gab. A) (p. 95).
> - FGV, IBGE 2017 → vértices e arestas com propriedades = grafo (gab. C) (p. 98).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 12)
> - FGV, MPU 2025 → descobrir padrões nas relações entre promotores, juízes, réus e advogados (uma "rede social") = NoSQL orientado a grafos, com nós e arestas (gab. D) (p. 89).
> - FGV, INPE 2024 → relação certa entre SGBD e tipo: Neo4j, grafos; erradas: Cassandra de documentos, HBase chave-valor, MongoDB colunar, Redis de documentos (gab. D) (p. 97–98).

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q68 (gab. B · oficial)
> **Trecho usado:** "pares chave → valor, como uma tabela hash … acesso muito rápido pela chave exata: cache, sessão, carrinho"
> **Como cobrou:** conceito — NoSQL Key-Value privilegia velocidade, alta vazão de leitura/escrita e ausência de esquema
> **Lastro:** PDF p. 15 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q68]]

> [!tip]- Lupa de prova: NoSQL Key-Value — velocidade sem esquema (padrão de 1 prova)
> **O padrão:** ATRFB 2023 Q68, modelo NoSQL pelo caso de uso; esta regra só apareceu aqui até agora (padrão de 1 prova, não confirmado).
>
> **A armadilha:** confundir Key-Value com os vizinhos.
> - **Key-Value:** acesso ultrarrápido pela chave, sem esquema.
> - **Document** (JSON <mark style="background:rgba(255,0,0,0.25)">consultável por campos</mark>) ou **Wide-Column:** não são ele.
>
> **Como resolver:** velocidade máxima + alta vazão leitura/escrita + sem esquema prévio = <mark style="background:#fff88f">**Key-Value** (chave-valor)</mark>.

### Orientação a agregados
- [ ] status [dom:: 0] [peso:: 2]

**Agregado** é a unidade lógica de dados <mark>lida e gravada como um todo</mark> (ex.: o pedido com cliente, itens e endereço num único documento). A classificação, popularizada por **Martin Fowler**, não é um quinto tipo: agrupa os modelos que trabalham assim *(Estratégia RFB · NoSQL, p. 53–54)*.

- **São orientados a agregados:** chave-valor (o agregado é o valor), documento (o documento inteiro) e colunar (a linha ou família de colunas).
- **Não é:** o **grafo**, porque o valor dele está em atravessar relacionamentos, sem fronteira rígida de agregado.
- Vantagens: menos joins, leitura em bloco, <mark style="background:#fff88f">particionamento fácil entre servidores</mark> (escala horizontal), modelagem flexível. O PDF marca incidência **baixíssima**.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]]: o join que o agregado evita, porque guarda junto o que o relacional espalha em tabelas.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 22)
> - FGV, Macaé 2024 → orientação a agregados = guardar juntos os dados relacionados, em documentos ou coleções; errada: "normalizar em várias tabelas" e "exclusivo do relacional" (gab. C) (p. 82).



## - Catálogo e Dicionário de Dados
- [ ] status [dom:: 2] [peso:: 3]

O **catálogo de dados** (ou **dicionário de dados**) é a estrutura do SGBD que <mark>armazena a descrição de todos os objetos do banco</mark> *(TEC · Catálogo, p. 1–2)*: nomes de tabelas e colunas, tipos de cada coluna, restrições, visões, índices, papéis dos usuários, funções, stored procedures, triggers e outras informações. Ou seja, guarda os <mark>metadados</mark> (dados sobre outros dados).

- É o objeto que torna o banco <mark>autodescritivo</mark>: o banco conhece a própria estrutura.
- Pode ser acessado pelos **usuários** e pelo **próprio SGBD**; por isso as aplicações não precisam guardar a estrutura dos dados (p. 1).
- No SGBD relacional, costuma ficar em <mark style="background:#fff88f">**tabelas especiais**</mark>, e o usuário acessa **views** criadas a partir delas. Exemplo do PDF: consultar o catálogo para saber se uma coluna é chave estrangeira de alguma outra tabela (p. 1–2).
- ⚠️ Os usuários <mark style="background:rgba(255,0,0,0.25)">só têm permissão para **visualizar**</mark> o catálogo. Quem registra as alterações é o próprio SGBD: o usuário executa comandos DDL (ex.: CREATE TABLE, DROP INDEX) e o SGBD atualiza o catálogo (p. 2).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#1.6 AS REGRAS DE CODD|Regras de Codd]]: a #4 (catálogo online dinâmico, consultável com a mesma linguagem dos dados) e a #10 (restrições de integridade guardadas no catálogo, não nos programas).
> - [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados|Conceitos Iniciais de Banco de Dados]]: a natureza autodescritiva é uma das características do SGBD.
> - [[P2 - Fluência de Dados BD#- Administração de Banco de Dados (DBA) e do Administrador de Dados (DA)|DBA e DA]]: o DA cria o dicionário de dados.
> - [[P2 - Fluência de Dados BD#- Consultas e Comandos em SQL|Consultas e Comandos em SQL]]: CREATE TABLE e DROP são os comandos que o SGBD registra no catálogo.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 12)
> - FGV, FIOCRUZ 2010 → metadados = informações estruturadas que descrevem os dados, facilitando o gerenciamento (gab. A) (p. 113).


# Bloco B:

## - Conceitos e Fundamentos de Modelo Relacional;
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**A ideia em uma frase:** o modelo relacional guarda os dados em tabelas ligadas por chaves, e <mark style="background:#fff88f">as restrições de integridade</mark> impedem linha sem identificador e referência a registro inexistente.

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

- A principal diferença entre as restrições **PRIMARY KEY** e **UNIQUE** está no tratamento de valores NULL. Ambas impõem unicidade aos valores armazenados, impedindo a ocorrência de duplicidades. Entretanto, <mark class="prova" style="background:rgba(0,170,170,0.28)">a chave primária também exige que todos os seus atributos sejam obrigatoriamente preenchidos, ou seja, não admite valores NULL</mark>.

| Restrição | Garante | Implementação |
| --- | --- | --- |
| **Domínio** | tipo, formato e valores válidos do atributo | CHECK |
| **Integridade de entidade** | cada linha é única e o identificador não é nulo | PRIMARY KEY |
| **Integridade referencial** | a chave estrangeira não aponta para registro inexistente | FOREIGN KEY |
| **Definida pelo usuário** | regras de negócio não cobertas pelas anteriores | — |

Ao excluir um registro referenciado, o SGBD pode ser configurado para **proibir** a exclusão, **excluir em cascata** os dependentes, **pôr nulo** ou **pôr um valor padrão** na chave estrangeira. *(p. 65)*

**Complementos do curso RFB: a relação formal** *(Estratégia RFB · Bancos de dados relacionais, p. 99–103 e questões comentadas)*

- O modelo relacional representa os dados por <mark style="background:#fff88f">**teoria dos conjuntos**</mark> e lógica de predicados de primeira ordem: o banco é uma coleção de **relações** (tabelas) (p. 99).
- O **domínio** de cada atributo é um conjunto de <mark>valores atômicos</mark>: é o princípio da 1FN, base do modelo (p. 109 e 114).
- A relação é um **conjunto**: <mark>as tuplas não têm ordem</mark>, nem pela chave primária (p. 109 e 114).
- **NULL** é <mark style="background:rgba(255,0,0,0.25)">ausência de valor, nunca zero</mark> (p. 114). O **estado** da relação são as tuplas de agora (a instância). O **grau** (aridade) é o <mark style="background:#fff88f">número de colunas</mark> (p. 100).
- **Restrições semânticas** (ou de regra de negócio): as que <mark>o modelo não consegue expressar</mark> e por isso são impostas pelos programas de aplicação (p. 122); correspondem à linha "definida pelo usuário" do quadro acima.

**Forma normal de Boyce-Codd (FNBC)**

-- A Forma Normal Boyce-Codd **(FNBC)** é uma forma de normalização em bancos relacionais que busca eliminar problemas de atualização e garantir a integridade dos dados. É mais rigorosa do que a 3NF e se baseia nas dependências não triviais. Conforme a regra, uma tabela está na **FNBC** se, e somente se, para cada uma de suas dependências não triviais X → Y, X é uma superchave. **Segundo Silberschatz, Korth e Sudarshan:**

> Uma relação de esquema R está na forma normal de Boyce-Codd (BCNF) se, e somente se, para cada uma de suas dependências X → Y que são não triviais (ou seja, Y ∉ X), X é uma superchave para R.
> 
> Uma superchave para uma relação é um conjunto de atributos tal que a relação não contém duas tuplas (ou linhas) com o mesmo valor para esses atributos. Ou seja, um conjunto de atributos X é uma superchave para uma relação R se a dependência funcional X → R é satisfeita pela relação R.
> 
> <mark class="prova" style="background:rgba(0,170,170,0.28)">A condição BCNF é mais forte que a condição 3NF.</mark> Em outras palavras, toda relação que está na BCNF também está na 3NF. No entanto, uma relação pode estar na 3NF, mas não na BCNF.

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

> [!tip]- Lupa: qual restrição de integridade
> **A ideia em uma frase:** cada restrição protege uma coisa diferente: o identificador, a ligação, o valor ou a regra de negócio.
>
> **O passo a passo:**
>
> ```text
> O que a restrição protege?
> ├─ identificador: chave primária não
> │  pode ser nula nem repetir
> │    └─ integridade de ENTIDADE
> ├─ ligação: chave estrangeira não pode
> │  apontar para registro inexistente
> │  (sem registro órfão)
> │    └─ integridade REFERENCIAL
> ├─ valor: tipo, formato, valores válidos
> │    └─ DOMÍNIO (CHECK)
> └─ regra que o esquema não expressa e a
>    aplicação impõe
>      └─ SEMÂNTICA (definida pelo usuário)
> ```
>
> **O erro clássico:**
> - dizer que a integridade referencial impede chave primária nula (<mark style="background:rgba(255,0,0,0.25)">é a de entidade</mark>);
> - dizer que ela trata da "coesão entre o modelo conceitual e o lógico".

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 14)
> - **FGV, SEFAZ-BA 2022 → restrições que não podem ser expressas no modelo e são impostas pelos programas de aplicação = semânticas (gab. D) (p. 122).**
> - FGV, DPE-RO 2025 → a restrição de integridade de entidade proíbe chave primária nula; erradas: referencial como "coesão entre conceitual e lógico", unicidade "de chaves secundárias" (gab. A) (p. 50).
> - FGV, CVM 2024 → na relação COLABORADOR, o domínio de cada atributo é um conjunto de valores atômicos; erradas: ordem das tuplas faz parte da relação, integridade referencial impede PK nula (gab. D) (p. 109).
> - FGV, DPE-RO 2025 → o modelo relacional se sustenta na 1FN (cada valor da tupla é atômico); erradas: NULL = zero, tuplas ordenadas pela chave primária (gab. D) (p. 114).
> - FGV, AgSUS 2025 → as chaves são a espinha dorsal do modelo: unicidade e ligação entre tabelas; erradas: tabelas multidimensionais, estrutura lógica não separada da física (gab. A) (p. 110).
> - FGV, TCE-PE 2025 → o relacional exige esquema e vinculação de tabelas, com foco em dados estruturados e transacionais (gab. C) (p. 111).
> - FGV, TJ-MS 2024 → as tabelas se relacionam por meio de chaves (gab. A) (p. 115).
> - FGV, DATAPREV 2024 → a integridade referencial mantém os relacionamentos consistentes, sem registros órfãos (gab. C) (p. 116).
> - FGV, DATAPREV 2024 → prática essencial: chaves estrangeiras que referenciam chaves primárias de outras tabelas (gab. C) (p. 116).
> - FGV, INPE 2024 → certas I (tabelas são o componente básico), II (relacionadas por chaves estrangeiras) e V (chave primária identifica a linha); erradas: só relacionamentos 1:1, SQL não manipula dados (gab. D) (p. 117).
> - FGV, INPE 2024 → erradas: só relacionamentos 1:1 e "I" do ACID = Insert, "D" = Delete (gab. D) (p. 119).
> - FGV, TJ-SE 2023 → para os dados de processos, autores e advogados: esquema lógico de tabelas relacionadas, mantendo a integridade referencial (gab. E) (p. 120).
> - FGV, Manaus 2021 → tabelas de associação (bar × cerveja, cliente × preferência): em cada tabela, as duas colunas juntas formam a chave primária (gab. B) (p. 123).

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q37 (gab. A · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q31 (gab. D · preliminar)
> **Trecho usado:** "a chave primária também exige que todos os seus atributos sejam obrigatoriamente preenchidos, ou seja, não admite valores NULL"
> **Como cobrou:** troca de termo — a errada (D) "A chave primária admite valor nulo em uma de suas colunas, desde que outro atributo da tabela garanta a distinção inequívoca entre as tuplas armazenadas" contraria a nota; a certa é "(A) A chave estrangeira é o atributo, ou o conjunto de atributos, que referencia a chave primária de outra tabela, assegurando a integridade referencial entre elas" (a definição de chave estrangeira está no quadro de chaves deste heading).
> **Como cobrou:** conceito — a certa é «(D) … estabelecer a Chave Primária para identificar cada registro de forma única, enquanto a Chave Estrangeira … garantir a Integridade Referencial»; (A) admite chave primária nula
> **Lastro:** PDF p. 13 · Q37 · PDF p. 7 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q31]]

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q35 (gab. B · preliminar)
> **Trecho usado:** "A condição BCNF é mais forte que a condição 3NF. Em outras palavras, toda relação que está na BCNF também está na 3NF."
> **Como cobrou:** conceito — ordem de aplicação das formas normais; a certa é "(B) 2, 4, 1, 3" (1FN, 2FN, 3FN, BCNF). O item (3) diz "Forma normal de Boyce-Codd, que trata das dependências funcionais cujo determinante não é chave candidata". O BCNF está neste heading; 1FN a 3FN, em [[P2 - Fluência de Dados BD#- Normalização]].
> **Lastro:** PDF p. 13 · Q35

### 1.6 AS REGRAS DE CODD
- [ ] status [dom:: 2] [peso:: 3]
Foram criadas para definir o que é necessário para que um SGBD seja considerado relacional:

- #1: as regras para informações
    - _"Todas as informações em um banco de dados relacional são representadas explicitamente no nível lógico e exatamente de uma maneira - <mark style="background:#fff88f">por valores em tabelas</mark>"._
- #2: a regra de acesso garantido
    - _"Cada e todos os dados (valor atômico) em um banco de dados relacional têm a garantia de serem logicamente acessíveis recorrendo a uma combinação de <mark style="background:#fff88f">nomes de tabelas, valor de chave primária e nome de coluna</mark>"._
- #3: tratamento sistemático de valores nulos
    - _"Valores nulos (distintos da string de caracteres vazia ou de uma string de caracteres em branco ou de qualquer outro número) são suportados completamente em um SGBD relacional para representar <mark style="background:#fff88f">de maneira sistemática as informações ausentes</mark>, independentemente do tipo de dados"._
- #4: Catálogo online dinâmico baseado no modelo relacional
    - "A descrição da base de dados é representada no nível lógico <mark style="background:#fff88f">da mesma maneira que os dados comuns</mark>, de modo que os usuários autorizados podem aplicar a sua interrogação a mesma linguagem relacional que se aplicam aos dados regulares."
- #5: A regra da sublinguagem de dados abrangentes
    - "Um sistema relacional pode suportar vários idiomas e vários modos de uso do terminal (por exemplo, o modo de preencher as lacunas). No entanto, deve haver <mark style="background:#fff88f">pelo menos uma linguagem</mark> cujas declarações sejam expressas, por alguma sintaxe bem definida, como cadeias de caracteres e que seja abrangente no suporte de todos os seguintes itens:
        - Definição de dados.
        - Definição da visualização.
        - Manipulação de dados (interativa e por programa).
        - Restrições de integridade.
        - Autorização.
        - Limites da transação (início, confirmação e reversão)."
- #6: A regra da visualização atualização
    - _"Todas as visualizações que são teoricamente atualizáveis também são atualizáveis pelo sistema."_
- #7: Inserção, atualização e exclusão de alto nível
    - _"A capacidade de lidar com uma relação de base ou uma relação derivada como um único operando se aplica não apenas à recuperação de dados, mas também à <mark style="background:#fff88f">inserção, atualização e exclusão</mark> de dados."_
- #8: Independência de dados físicos
    - _"Atividades de programas e atividades de terminais permanecem logicamente intactos sempre que alguma alteração ocorrer na <mark style="background:#fff88f">representação de armazenamento ou métodos de acesso</mark>."_
- #9: Independência lógica de dados
    - "Programas de aplicações e as atividades de terminais permanecem logicamente intactos quando são feitas nas tabelas básicas <mark style="background:#fff88f">alterações de qualquer tipo</mark> que preservem a informação e que, em teoria, permitam que eles não sejam afetados."
- #10: Independência de integridade
    - _"Restrições de integridade específicas para um banco de dados relacional em particular devem ser definidas na sublinguagem de dados relacionais passíveis de serem <mark style="background:rgba(255,0,0,0.25)">armazenadas no catálogo, não nos programas de aplicação</mark>."_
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
| Entidade **associativa** | <mark>losango **dentro** de um retângulo</mark> | relacionamento tratado como entidade: N:N com atributos próprios, ou ao qual outro relacionamento precisa se ligar *(TI Descomplicada · MER, p. 7, 14 e 38)* |
| Entidade **fraca** | retângulo dentro de retângulo | não tem atributo-chave |
| Relacionamento de **identificação** | losango de borda dupla | liga a entidade fraca à forte |
| **Chave parcial** | sublinhado **pontilhado** | identifica a fraca entre as ligadas à mesma entidade forte |
| Participação **total** | linha **dupla** | <mark style="background:rgba(255,0,0,0.25)">a entidade precisa estar no relacionamento para existir</mark> |
| Participação **parcial** | linha **simples** | não é necessário estar no relacionamento |

> [!example]- 🖼️ Notação do MER (lupa visual)
> Desenho da tabela acima (TEC · MER, p. 1–11).
>
> Os nomes dentro das figuras são exemplo ilustrativo (sem lastro).
>
> ![[mer-notacao.svg]]

Outros tipos de atributo (p. 2–5): **simples** (atômico) = indivisível (CPF); de **valor único** = um só valor (data de nascimento); **armazenado** = salvo no banco; **domínio** = conjunto de valores válidos do atributo.

⚠️ **Composto × multivalorado** (p. 4): <mark style="background:rgba(255,0,0,0.25)">o composto se divide em vários atributos simples</mark> e **não contém mais de um valor**; o multivalorado **pode** assumir vários valores (não é obrigatório ter mais de um: a pessoa pode ter nenhum, um ou vários cursos de graduação).

> [!tip]- Lupa: composto × multivalorado
> **A ideia em uma frase:** composto é sobre <mark style="background:#fff88f">**partes** de um valor</mark>; multivalorado é sobre <mark style="background:#fff88f">**quantidade** de valores</mark>.
>
> **O passo a passo:** o PDF dá o teste (TEC · MER, p. 4).
>
> ```text
> Uma pessoa pode ter mais de um nome?
> └─ não → nome é COMPOSTO
>          (prenome + sobrenome)
>
> Uma pessoa pode ter mais de um
> curso superior?
> └─ pode → curso de graduação é
>           MULTIVALORADO
> ```
>
> Continua multivalorado mesmo que algumas pessoas tenham zero ou um.
>
> **O erro clássico:**
> - chamar de multivalorado um atributo que só se divide em partes (endereço);
> - chamar de composto um que admite vários valores (telefone);
> - exigir que o multivalorado tenha sempre mais de um valor (<mark style="background:rgba(255,0,0,0.25)">o termo é *pode*</mark>).

**Relacionamentos** *(p. 5–10)*

- **Grau** = quantas entidades participam: 1 (unário), 2 (binário, o mais comum), 3 (ternário).
- **Papel** = função da entidade no relacionamento; pode ser omitido nos binários, mas é essencial nos **recursivos**.
- **Recursivo** (unário, auto-relacionamento): a entidade <mark style="background:#fff88f">se relaciona com ela mesma</mark>. Ex.: Empregado *supervisiona* Empregado, com papéis de supervisor e supervisionado.
- **Cardinalidade** = número <mark style="background:#fff88f">**mínimo e máximo**</mark> de instâncias de uma entidade que podem estar associadas a outra, na notação **(x, y)**. Mínimo **1** = associação **obrigatória**; mínimo **0** = **opcional**. Na prática é comum representar só os máximos: **1:1**, **1:N** (e N:1) e **N:N**.
- **Restrição de participação** = <mark style="background:rgba(255,0,0,0.25)">forma alternativa de representar a cardinalidade mínima</mark>: *total* (dependência de existência, linha dupla) × *parcial* (linha simples). Ex.: Departamento tem participação total (precisa ser gerenciado por um empregado); Empregado, parcial.
- **Atributo de relacionamento**: <mark style="background:#fff88f">propriedade do relacionamento, não de uma entidade</mark>. Ex.: a data de matrícula do aluno na disciplina vai no relacionamento, porque o aluno cursa várias disciplinas e a disciplina tem vários alunos.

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
> **A ideia em uma frase:** a cardinalidade escrita junto de uma entidade diz **quantas ocorrências dela** se associam a **uma** ocorrência da outra entidade, então <mark style="background:#fff88f">se lê olhando o lado oposto</mark>.
>
> **O passo a passo** (exemplo do PDF, p. 8–9):
>
> ```text
> ┌───────┐                   ┌────────────┐
> │ Aluno ├───────────────────┤ Disciplina │
> └───────┘                   └────────────┘
>  zero ou vários              um ou vários
> ```
>
> - Um **aluno** cursa <mark style="background:rgba(255,0,0,0.25)">uma ou várias **disciplinas**</mark>.
> - Uma **disciplina** é cursada por <mark style="background:rgba(255,0,0,0.25)">nenhum ou vários **alunos**</mark>.
> - Com só os máximos, fica N:N.
>
> **O erro clássico:**
> - ler o símbolo do mesmo lado da entidade analisada (e inverter "zero ou vários" com "um ou vários");
> - confundir cardinalidade mínima (0 ou 1) com participação total/parcial.

**Entidade fraca** *(p. 10–11)*: a entidade **forte** (proprietária) tem atributo-chave. A **fraca** não tem atributo capaz de identificar uma ocorrência sozinha, então **precisa estar associada a uma entidade forte para existir**, por um relacionamento de identificação. A **chave parcial** identifica a fraca entre as ligadas à mesma forte. Exemplo do PDF: Autor (CPF, nome) escreve Livro (só título). Livros diferentes podem ter o mesmo título, mas um autor não repete título; logo o par **(CPF, Título)** identifica o livro.

> [!tip]- Lupa: forte × fraca e a chave parcial
> **A ideia em uma frase:** a fraca só se identifica <mark style="background:#fff88f">**pelo par** (chave da forte + chave parcial)</mark>, e por isso não existe sem a forte.
>
> **O passo a passo** (TEC · MER, p. 11):
>
> ```text
> Autor (forte)        Livro (fraca)
> chave: CPF           chave parcial: Título
>      │                    │
>      └─────────┬──────────┘
>                ▼
>    identifica UM livro:
>    (CPF do autor, Título)
> ```
>
> - Livro não tem chave própria: títulos repetem entre autores.
> - Dentro de **um** autor, o título não repete. Por isso é chave **parcial** (sublinhado pontilhado).
>
> **O erro clássico:**
> - dizer que a entidade fraca "tem atributo-chave próprio";
> - chamar a <mark style="background:rgba(255,0,0,0.25)">chave parcial</mark> de chave primária da entidade fraca isoladamente.

**MER estendido** *(p. 12–15)*: o MER básico descreve a maioria dos bancos e, segundo o professor, representa 95% do que as bancas cobram; o estendido agrega conceitos para modelagens mais complexas.

- **Herança**: entidades com atributos em comum e características particulares. As **subclasses** (subtipos) <mark style="background:#fff88f">herdam **todos os atributos e relacionamentos**</mark> da **superclasse** (supertipo). Ex.: Cliente → Cliente PF (CPF, data de nascimento) e Cliente PJ (CNPJ).
- **Especialização** = definir subclasses a partir de uma entidade. <mark style="background:rgba(255,0,0,0.25)">**Generalização** = o caminho inverso</mark>, definir a superclasse a partir das subclasses.
- Não há padrão de representação (também se usa um triângulo ligando a superclasse às subclasses).

| Restrição | Pergunta que responde | Tipos |
| --- | --- | --- |
| <mark>Disjunção</mark> | a entidade pode pertencer a **mais de uma** subclasse? | **disjunta** ("d"): no máximo uma (veículo é carro **ou** moto); **sobreposição** ("o", *overlapping*): pode pertencer a mais de uma (pessoa pode ser trabalhador **e** estudante) |
| <mark>Completude</mark> | a entidade da superclasse **tem que** pertencer a alguma subclasse? | **total**: tem que pertencer a uma (cliente é PF ou PJ, não só "cliente"); **parcial**: pode não pertencer a nenhuma (funcionário pode ser gerente, revisor ou só funcionário) |

Uma restrição **não substitui** a outra; as combinações são disjunção total, disjunção parcial, sobreposição total e sobreposição parcial (p. 15).

> [!warning]- Erro de digitação no PDF
> Na p. 14, o exemplo de completude total diz "Cliente PJ (pessoa física)". Pelo contexto do próprio PDF (PF = pessoa física, PJ = jurídica), é erro de digitação; a nota segue o sentido do texto.

> [!tip]- Lupa: disjunção × completude
> **A ideia em uma frase:** são <mark style="background:#fff88f">duas perguntas independentes</mark> sobre a mesma especialização: *quantas* subclasses por vez (disjunção) e *se é obrigatório* ter subclasse (completude).
>
> **O passo a passo:** responda as duas e tem-se uma das quatro combinações.
>
> ```text
> DISJUNÇÃO
> Pode estar em duas subclasses
> ao mesmo tempo?
> ├─ não → disjunta
> └─ sim → sobreposição
>
> COMPLETUDE
> Pode ficar só na superclasse?
> ├─ não → total
> └─ sim → parcial
> ```
>
> Ex. do PDF: cliente é PF **ou** PJ (nunca os dois, nunca nenhum) = <mark style="background:rgba(255,0,0,0.25)">disjunção total</mark> (TEC · MER, p. 13–15).
>
> **O erro clássico:**
> - usar "total/parcial" para responder se pode pertencer a duas subclasses;
> - usar "disjunta/sobreposição" para responder se é obrigatório pertencer a uma.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#modelagem de um banco de dados|Modelagem de um banco de dados]]: o MER é a ferramenta da fase de modelagem conceitual (a questão IBAM Guarulhos Q39 cobrou a ordem das fases).
> - [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional|Modelagem e Mapeamento ER-relacional]]: próximo passo, do MER para tabelas.
> - [[P2 - Fluência de Dados BD#- Consultas e Comandos em SQL|Consultas e Comandos em SQL]]: a chave primária composta da tabela LIVRO usa o mesmo par (CPF_AUTOR, TITULO) da entidade fraca.
> - [[P2 - Fluência de Dados BD#NoSQL|NoSQL]]: atributo composto também aparece como atributo aninhado em documentos.

**Complementos do curso RFB: Chen e especialização** *(Estratégia RFB · Modelagem de dados, questões comentadas)*

- Na notação de **Chen**: entidade = retângulo; relacionamento = losango; atributo = elipse. A **entidade associativa** (relacionamento tratado como entidade) é a do gab. B da questão de São José dos Campos, <mark>**losango dentro de um retângulo**</mark>; losango sozinho é só relacionamento (figuras conferidas em TI Descomplicada · MER, p. 7, 14, 67 e 68). O distrator é o inverso, o retângulo dentro do losango.
- Especialização **incondicional** (total): <mark style="background:#fff88f">toda ocorrência da genérica tem correspondente</mark> numa especializada; **condicional** (parcial): <mark style="background:#fff88f">nem toda tem</mark>. As especializadas **herdam** atributos e relacionamentos (p. 121).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 13)
> - **FGV, São José dos Campos 2024 (Auditor Tributário) → símbolo da entidade associativa na notação de Chen (gab. B, losango dentro de um retângulo) (p. 36; figura conferida em TI Descomplicada · MER, p. 67).**
> - **FGV, SEFIN-RO 2017 → cada disciplina tem um só professor e aceita vários alunos: certas I (alunos × professores N:M) e II (professores × disciplinas 1:N); errada III (o professor não ministra "necessariamente uma só") (gab. D) (p. 136).**
> - FGV, MPU 2025 → juiz tem nenhum, um ou vários processos; processo tem um e só um juiz: o diagrama 1:N da alternativa C (p. 122); a figura é imagem.
> - FGV, MP-RJ 2025 → generalização/especialização: só a II certa (herança de propriedades); erradas: símbolo de elipse e a definição trocada de incondicional (gab. E) (p. 121).
> - FGV, CVM 2024 → no modelo da figura, I e J podem se relacionar com B (gab. A) (p. 124).
> - FGV, CM São Paulo 2024 → certas II (cardinalidade na forma (mínima, máxima)) e III (atributos em entidades e em relacionamentos) (gab. B) (p. 125).
> - FGV, TRF-1 2024 → processo judicial com nenhum ou vários réus, em pé de galinha: a notação "círculo + garra" da alternativa D (p. 127).
> - FGV, TRF-1 2024 → a entidade A pode se relacionar com B nenhuma ou muitas vezes (gab. E) (p. 128).
> - FGV, EPE 2024 → certas II (relacionamentos 1:1, 1:n ou n:n) e III (elipses são atributos); errada I (DER "em projetos sem banco") (gab. D) (p. 129).
> - FGV, DPE-RS 2023 → dependentes (filhos, pai, mãe) como propriedade de Pessoa = atributo multivalorado (gab. D) (p. 132).
> - FGV, DPE-RS 2023 → no contexto da imobiliária, o objeto básico que é entidade = Cliente (gab. B) (p. 134).
> - FGV, TJ-RN 2023 → o modelo da figura impõe que, para ser cliente, é preciso pelo menos uma compra (gab. C) (p. 135).
> - FGV, IBGE 2017 → pessoa física ou jurídica = superclasse Pessoa com subclasses PF e PJ (gab. B) (p. 137).
> - FGV, TJ-AM 2013 → F (entidade não é losango), F (relacionamento não é retângulo), V (definição de cardinalidade) (gab. E) (p. 141).
> - FGV, AL-MT 2013 → no pé de galinha da figura, I e II = (1,1) e (0,N) (gab. E) (p. 142).




## - Modelagem e Mapeamento ER-relacional
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**A ideia em uma frase:** mapear é transformar o relacionamento em tabela, e <mark style="background:#fff88f">a cardinalidade decide onde a chave fica</mark>: do lado N no 1:N, em tabela nova no N:N.

A **cardinalidade** indica quantas ocorrências de uma entidade podem ou devem associar-se a outra e define a estrutura física. A solução ideal de mapeamento depende do tipo de relacionamento (incidência média). *(Estratégia, Modelagem Relacional, p. 58-79, 111)*

| Relacionamento | Solução ideal |
| --- | --- |
| **1:1** | depende da cardinalidade mínima, com três possibilidades (nova tabela, chave estrangeira ou fusão de tabelas); cai pouco em prova |
| **1:N** | <mark>chave estrangeira do lado N</mark> (ex.: <mark style="background:rgba(255,0,0,0.25)">o cartão recebe a chave da pessoa</mark>) |
| **N:N** | <mark>nova tabela</mark> (associativa), com as chaves primárias das duas tabelas e eventuais atributos do relacionamento |

**Complemento do curso RFB: mapeamento 1:1 pela cardinalidade mínima** *(Estratégia RFB · Bancos de dados relacionais, p. 104)*

| Cardinalidades | Solução ideal |
| --- | --- |
| (0,1) e (0,1) | **nova tabela** |
| (0,1) e (1,1) | **chave estrangeira** |
| (1,1) e (1,1) | **fusão** das tabelas |
| 1:N | chave estrangeira do lado N |
| N:N | nova tabela |

⚠️ **SEFAZ-RS 2018 (CESPE, Assistente Administrativo Fazendário)**: o relacionamento que implica criar uma terceira tabela, para onde vão as chaves primárias e os atributos das duas originais, é o **N:N**. Os distratores eram 1:1, 1:N, autorrelacionamento 1:N e ternário. *(p. 63)*

> [!tip]- Lupa: onde vai a chave?
> **A ideia:** a chave estrangeira mora onde há "um só" do outro lado.
>
> **Passo a passo:**
>
> ```text
> De cada lado: quantos do outro lado,
> no máximo?
> ├─ um lado "muitos", o outro "um" (1:N)
> │    └─ a chave do lado 1 vai para a
> │       tabela do lado N
> ├─ os dois lados "muitos" (N:N)
> │    └─ cria-se a tabela associativa
> └─ 1:1
>      └─ olhe a cardinalidade mínima
> ```
>
> - **1:N:** cada cartão tem uma pessoa, então <mark style="background:#fff88f">o cartão guarda a chave da pessoa</mark>.
> - **N:N:** nenhum dos dois consegue guardar uma lista de chaves.
>
> **Erro clássico:**
> - pôr a chave estrangeira no lado 1;
> - achar que a chave estrangeira não pode ser nula. <mark style="background:rgba(255,0,0,0.25)">Pode, quando a participação é opcional</mark> (o aluno ainda não matriculado, p. 64).

**Ler a cardinalidade no `CREATE TABLE`** *(TI Descomplicada · Modelo Relacional, p. 92–93)*

Olhe só para a coluna da chave estrangeira. **Filha** = a tabela que tem a FK; **pai** = a tabela referenciada.

| Declaração da FK | Filha → pai | Pai → filha |
| --- | --- | --- |
| aceita `NULL`, sem `UNIQUE` | <mark>(0,1)</mark> | (0,n) |
| `NOT NULL`, sem `UNIQUE` | (1,1) | (0,n) |
| aceita `NULL`, com `UNIQUE` | (0,1) | (0,1) |
| `NOT NULL` e `UNIQUE` | (1,1) | (0,1) |

A apostila resolve a primeira linha; as outras três aplicam as mesmas regras.

> [!tip]- Lupa: duas palavras decidem a cardinalidade
> **A ideia em uma frase:** `NULL` mexe no <mark style="background:#fff88f">**mínimo** da filha</mark>; `UNIQUE` mexe no <mark style="background:#fff88f">**máximo** do pai</mark>.
>
> **O passo a passo** *(FGV, TCE-TO 2022: `B2 int`, FK de T2 para `T1(A1)`)*:
> 1. **Ache a FK:** B2, em T2. Logo, T2 é a filha e T1 é o pai.
> 2. **Aceita nulo?** Não há `NOT NULL`, então aceita: a linha de T2 pode ficar sem par, mínimo **0**.
> 3. **Máximo da filha:** sempre **1**, porque a FK aponta para uma coluna única.
> 4. **Tem `UNIQUE` na FK?** Não: o valor pode se repetir, e uma linha de T1 pode ter **n** linhas em T2.
> 5. **Resposta:** cada linha de T2 se relaciona a <span class="g-num">**0 ou 1** linha de T1</span> (gab. D).
>
> ```text
> T2 (filha)                T1 (pai)
> B2 (FK) ────────────────→ A1
>
> cada linha de T2 → 0 ou 1 linha de T1
> cada linha de T1 → pode ter n em T2
> ```
>
> **O erro clássico:**
> - olhar o `UNIQUE` ou o `NOT NULL` da **chave primária** (A1, A2). <mark style="background:rgba(255,0,0,0.25)">Quem decide é a coluna da **FK**.</mark>
> - inverter o sentido, pois "cada linha de T1" pede a coluna pai → filha.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]]: o que `UNIQUE`, `NOT NULL` e `FOREIGN KEY` fazem, com a mesma questão do TCE-TO.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 14)
> - FGV, MP-SC 2022 → em T2, a coluna A é UNIQUE, não nula e chave estrangeira para a chave primária de T1: o relacionamento é 1:1 (gab. A) (p. 125).
> - FGV, IMBEL 2021 → o relacionamento M:N se implementa com tabela (gab. D) (p. 127).
> - FGV, DPE-RS 2023 → vantagem do modelo E-R: identificar de imediato as chaves estrangeiras a estabelecer (gab. A) (p. 121).

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Específicos) · Q4 (gab. D · preliminar)
> **Trecho usado:** "1:N | chave estrangeira do lado N (ex.: o cartão recebe a chave da pessoa)"
> **Como cobrou:** conceito — a certa é a (D), PROCESSO(id_processo PK, situacao, id_departamento FK → DEPARTAMENTO); FK no lado N
> **Lastro:** PDF p. 3 · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q4]]

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Específicos) · Q5 (gab. A · preliminar)
> **Trecho usado:** "N:N | nova tabela (associativa), com as chaves primárias das duas tabelas e eventuais atributos do relacionamento"
> **Como cobrou:** conceito — a certa é a (A), PRIMARY KEY(id_funcionario, id_projeto) e uma FOREIGN KEY para cada tabela
> **Lastro:** PDF p. 3 · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q5]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]]: as cardinalidades vêm do diagrama ER.
> - [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]]: chaves estrangeiras e integridade referencial.

### Notação IDEF1X
- [ ] status [dom:: 0] [peso:: 2]

IDEF1X (*Integration Definition for Information Modeling*) é um método de modelagem de dados com três estruturas: entidades, atributos e relacionamentos *(Estratégia RFB · Bancos de dados relacionais, p. 90–94)*.

- **Entidade:** retângulo com linha divisória; <mark style="background:#fff88f">cantos **retos** = independente</mark>; <mark style="background:#fff88f">cantos **arredondados** = dependente</mark> (fraca). A chave primária fica **acima** da linha; os atributos levam (PK), (FK), (AK) ou (O, opcional) (p. 90–91).
- **Relacionamento identificador** (E1 → E2): a filha E2 <mark>não se identifica sem a pai E1</mark>; a FK entra na chave primária (acima da linha) e o relacionamento é sempre obrigatório (p. 91–92).
- **Não identificador:** E2 se identifica sozinha; a <mark style="background:#fff88f">FK fica abaixo da linha</mark> e pode ser **obrigatória** (o negócio exige o pai) ou **opcional** (a FK pode ser nula; o lado pai leva um losango) (p. 91–94).

| Marca junto à filha | Cardinalidade | Exemplo do PDF |
| --- | --- | --- |
| (sem letra) | 0, 1 ou mais | funcionário possui filhos |
| **P** (positivo) | 1 ou mais | grupo tem pessoas |
| **Z** (zero) | 0 ou 1 | estudante tem bolsa |
| **N** (número) | exatamente N | navio tem 6 turbinas |

*(p. 93 e 108)* O PDF avisa que as questões misturam DER, IDEF1X e pé de galinha no mesmo diagrama (p. 94).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]]: entidade fraca e notação pé de galinha.

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 13 e 14)
> - FGV, ALE-RO 2018 → diagrama IDEF1X em que E2 tem a FK de E1: a cada elemento de E2 está associado um e somente um elemento de E1 (gab. C) (PDF 14, p. 128).
> - FGV, TJ-RO 2015 → ligação de A e B pelo relacionamento IDEF1X da figura = 1:1 (gab. A) (PDF 13, p. 140); a figura é imagem no PDF.

## - Álgebra Relacional
- [ ] status [dom:: 2] [peso:: 3]

Linguagem formal para operar relações (tabelas): cada operação recebe relações e devolve outra relação *(TI Descomplicada · SQL 1, p. 5–24)*.

| Operação | Símbolo | O que faz | Em SQL | Tipo |
| --- | --- | --- | --- | --- |
| <mark>**Seleção**</mark> | σ | escolhe **linhas** | `WHERE` | primitiva |
| <mark>**Projeção**</mark> | π | escolhe **colunas** | `SELECT` | primitiva |
| **Produto cartesiano** | × | combina cada linha de uma com todas da outra | `FROM A, B` | primitiva |
| **União** | ∪ | linhas de uma ou de outra | `UNION` | primitiva |
| **Diferença** | − | linhas da 1ª que não estão na 2ª; **a ordem importa** | `EXCEPT` ou `NOT EXISTS` | primitiva |
| **Renomeação** | ρ | troca o nome | `AS` | primitiva |
| **Interseção** | ∩ | linhas que estão nas duas | `INTERSECT` | adicional |
| **Junção** | ⋈ | produto com condição | `JOIN` | adicional |
| **Divisão** | ÷ | quem se relaciona com **todos** | dois `NOT EXISTS` | adicional |
| **Atribuição** | ← | guarda um resultado intermediário | (sem equivalente direto) | adicional |

União, interseção e diferença eliminam as repetidas. A coluna "Em SQL" cruza as duas aulas de SQL do curso; não é um quadro do PDF. **Primitiva** é a que **não** se obtém combinando as outras (o PDF, p. 22, inverte essa frase; vale o enunciado da FGV da p. 23).

> [!tip]- Lupa: o SELECT do SQL não é a seleção
> **A ideia em uma frase:** a **seleção** da álgebra é o <mark style="background:#fff88f">**WHERE**</mark>; o **SELECT** do SQL é a <mark style="background:rgba(255,0,0,0.25)">**projeção**</mark>.
>
> **O passo a passo:** em `SELECT a.X, b.Y FROM T1 a, T2 b WHERE a.R = b.S` (FGV, PGM Niterói 2023, gab. D, p. 25):
>
> | No SQL | Na álgebra |
> | --- | --- |
> | `FROM` com duas tabelas | **produto** |
> | `WHERE` | **seleção** |
> | lista do `SELECT` | **projeção** |
>
> **O erro clássico:** traduzir pela palavra e casar SELECT com seleção.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · SQL 1; gabarito impresso no PDF)
> - FGV, ALE-RO 2018 → operações primitivas: diferença, projeção, produto, seleção e união (gab. B) (p. 23).
> - FGV, TCE-TO 2022 → consulta com `NOT EXISTS`: além de produto, projeção e seleção, entra a **diferença** (gab. D) (p. 29–30).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]]: diferença e divisão escritas em SQL.
> - [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]]: JOIN e operadores de conjunto.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 15 · SQL)
> - FGV, MPU 2025 → a **seleção** da álgebra relacional corresponde ao **WHERE** do SQL (o SELECT do SQL escolhe colunas) (gab. A) (p. 308–309).
> - FGV, DPE-RO 2025 → **aridade** = número de atributos: `tb_armazem` (cod_a, localizacao, ramal) tem aridade **3** (gab. A) (p. 309–310).

## - Normalização
- [ ] status [dom:: 2] [peso:: 3]
- #tec/resumo 
(https://www.tecconcursos.com.br/aulas/materias/141/assuntos/2380).

Processo sistemático de decomposição de tabelas relacionais para **eliminar redundâncias desnecessárias** e **anomalias de inserção, atualização e exclusão**. As formas normais são **cumulativas** (para estar na 3FN, precisa estar antes na 1FN e na 2FN).

**Dependência funcional: a base das formas normais** *(TI Descomplicada · Modelo Relacional, p. 20 e 24–27)*

<mark>**A → B**</mark>: duas linhas com o mesmo A têm obrigatoriamente o mesmo B. A é o **determinante**; B, o **dependente**.

| Regra | Forma | Tipo |
| --- | --- | --- |
| **Reflexão** | se B está contido em A, então A → B | axioma de Armstrong |
| **Aumento** | A → B, então AC → BC (<mark>o **mesmo** C dos dois lados</mark>) | axioma de Armstrong |
| **Transitividade** | A → B e B → C, então A → C | axioma de Armstrong |
| Autodeterminação | A → A | derivada |
| Decomposição | A → BC, então A → B e A → C | derivada |
| União | A → B e A → C, então A → BC | derivada |
| Composição | A → B e C → D, então AC → BD | derivada |

> [!tip]- Lupa: achar a chave a partir das dependências
> **A ideia em uma frase:** é chave quem, seguindo as setas, <mark style="background:#fff88f">alcança **todas** as colunas</mark>.
>
> **O passo a passo** *(p. 9 e 96–97; FGV, TJ-SE 2023)*: X→Y, X→Z, Z→X, Y→Z, X→W. Parta de cada lado esquerdo e siga as setas até não crescer mais.
>
> ```text
> X → Y, Z e W              alcança tudo
> Z → X → o resto           alcança tudo
> Y → Z → X → o resto       alcança tudo
> W → nada                  não é chave
> ```
>
> 1. Quem alcançou tudo é **superchave**; <span class="g-cond">sem atributo sobrando</span>, é **chave candidata**. Aqui: X, Y e Z.
> 2. No `CREATE TABLE`: `UNIQUE` em X, em Y e em Z, <mark style="background:rgba(255,0,0,0.25)">**separadamente**</mark> (gab. C). `UNIQUE (X, Y, Z)` só garante o trio, não cada coluna.
>
> **O erro clássico:** no aumento, trocar a letra. De X → Y sai XW → **YW**, não XW → ZW.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · Modelo Relacional; gabarito impresso no PDF)
> - FGV, MPE-SC 2022 → certas a transitividade e XYZW → Y (reflexão); errada X → Y, logo XW → ZW (gab. C) (p. 27).
> - FGV, MPE-SC 2023 → CPF e CNH individuais: CPF → Data, CNH → Data, CPF → CNH e CNH → CPF; a data de nascimento não determina nada (gab. A) (p. 91).
> - FGV, TCE-TO 2022 → A e B, cada um `UNIQUE NOT NULL`: cada um determina o outro e as demais colunas (gab. E) (p. 27–28).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]]: superchave, chave candidata e FNBC.
> - [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]]: `UNIQUE` isolado × em conjunto.

**As formas normais**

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

**Atalhos de 2FN e 3FN** *(TI Descomplicada · Modelo Relacional, p. 19–22, 30, 32, 54, 59 e 76)*

| O enunciado diz | Conclua |
| --- | --- |
| está na 1FN e a chave primária tem **uma só coluna** | <mark>já está na **2FN**</mark>: não existe parte da chave (p. 19 e 32) |
| há **campo calculado** a partir de colunas não chave | <mark>fere a **3FN**</mark>: não-chave depende de não-chave (p. 21–22 e 76) |
| "não há dependência transitiva, logo está na 3FN" | **errado**: falta garantir a 1FN e a 2FN (p. 54 e 59) |
| "decomposição de **junção não aditiva**", com n > 2 | **5FN** (p. 30) |

> [!example]- Cobrado em prova (TI Descomplicada · Modelo Relacional; gabarito impresso no PDF)
> - **FGV, SEFAZ-MT 2023 → 2FN = 1FN, e nenhuma coluna fora da chave primária depende parcialmente dela (gab. C) (p. 32).**
> - FGV, DATAPREV 2024 → dependência que exige decomposição de junção não aditiva, com n > 2: 5FN (gab. D) (p. 30).
> - FCC, DPE-AM 2018 → `Valor_Total_Honorario` = percentual × valor da causa: não está na 3FN (gab. C) (p. 21–22).
> - FCC, TJ-MA 2019 → campo calculado viola direta e principalmente a 3FN (gab. C) (p. 76).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]]: chave candidata, que explica por que depender dela não fere a 3FN.







## - Sublinguagens SQL (DDL, DML, DQL, DCL e DTL)
- [ ] status [dom:: 2] [peso:: 3]

| Sublinguagem | Significado | Comandos principais | O que faz |
| --- | --- | --- | --- |
| **DDL** | *Data Definition Language* | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` | Define e altera a **estrutura** dos objetos (tabelas, views, índices) |
| **DML** | *Data Manipulation Language* | `INSERT`, `UPDATE`, `DELETE` | Manipula os **dados** (linhas) dentro das tabelas |
| **DQL** | *Data Query Language* | `SELECT` | Consulta/recupera dados (alguns autores incluem dentro de DML) |
| **DCL** | *Data Control Language* | `GRANT`, `REVOKE` | Controla **permissões e acesso** de usuários |
| **DTL / TCL** | *Data/Transaction Control Language* | `BEGIN`, `COMMIT`, `ROLLBACK`, `SAVEPOINT` | Controla **transações** (confirmar ou desfazer blocos de operações) |

**TCL e DCL** *(Estratégia RFB · SQL, p. 183–199)*

- **Transação**: várias operações tratadas como **uma unidade, tudo ou nada**: atômica, consistente, isolada e persistente (p. 183–184).
- <mark>`COMMIT`</mark>: grava a transação **de forma permanente**; até ele, INSERT, UPDATE e DELETE ficam num estado intermediário (p. 185–187).
- <mark>`ROLLBACK`</mark>: desfaz as alterações desde o último `COMMIT` ou `ROLLBACK`, ou até um `SAVEPOINT`; trabalha com o **log de transações**, não com backup (p. 190).
- `SAVEPOINT` e `SET TRANSACTION` também existem; o PDF não os detalha (p. 184).
- <mark>`GRANT privilégios ON objeto TO usuários;`</mark> concede e <mark>`REVOKE privilégios ON objeto FROM usuários;`</mark> retira (p. 195–198). Os nove privilégios: SELECT, INSERT, UPDATE, DELETE, REFERENCES, USAGE, UNDER, TRIGGER e EXECUTE (p. 194–195).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 15)
> - FGV, TCE-RR 2025 → só DDL: **ALTER, CREATE e DROP** (INSERT é DML) (gab. B) (p. 288).
> - FGV, TCE-PE 2025 → só DDL: **ALTER, CREATE, DROP e TRUNCATE** (GRANT e REVOKE são DCL; BACKUP e RESTORE não são DDL) (gab. E) (p. 298).
> - FGV, TCE-PE 2025 → V–V–F–F: DELETE é DML e não apaga a estrutura; REVOKE é DCL, UPDATE é DML e TRUNCATE é DDL; **SAVEPOINT é TCL, não DCL** (gab. A) (p. 297).
> - FGV, CM Fortaleza 2024 → GRANT → DCL; TRANSACTION → DTL; SELECT → DQL; INSERT → DML; DROP → DDL (gab. E, 5–4–3–2–1) (p. 320).
> - FGV, INPE 2024 → só DML: **SELECT, INSERT, DELETE e UPDATE** (DROP, CREATE, ALTER e TRUNCATE são DDL) (gab. C) (p. 72).
> - FGV, TCE-ES 2022 → cancelar permissão de alteração já concedida: **REVOKE** (gab. B) (p. 198–199).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]]: as propriedades ACID que o COMMIT e o ROLLBACK garantem.
> - [[P2 - Fluência de Dados BD#- Segurança em Banco de Dados]]: GRANT e REVOKE como controle de acesso.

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
> **A ideia em uma frase:** a ação diz o que acontece com as <mark style="background:#fff88f">linhas **filhas**</mark> (as que têm a chave estrangeira) quando a linha **pai** referenciada é excluída ou atualizada.
>
> **O passo a passo** (exemplo do PDF, p. 8–9): PESSOA tem Joaquim (CPF 09809485910) e CACHORRO tem Belinha com `CPF_DONO` = 09809485910. Excluir Joaquim:
>
> | Ação | O que acontece |
> | --- | --- |
> | `RESTRICT` | a exclusão é **rejeitada** |
> | `SET NULL` | Joaquim sai e a chave de Belinha vira **NULL** |
> | `SET DEFAULT` | Joaquim sai e a chave de Belinha recebe o **valor padrão** |
> | `CASCADE` | Joaquim sai e <mark style="background:rgba(255,0,0,0.25)">**Belinha também é excluída**</mark> |
>
> Em `ON UPDATE CASCADE`, mudar o CPF de Joaquim muda também o `CPF_DONO` de Belinha.
>
> **O erro clássico:**
> - trocar o efeito de uma ação pelo de outra (ex.: SET NULL "exclui as linhas dependentes");
> - dizer que CASCADE só vale para exclusão (vale para `ON DELETE` e `ON UPDATE`);
> - dizer que sem cláusula a ação é CASCADE (<mark style="background:rgba(255,0,0,0.25)">o PDF diz RESTRICT</mark>).

**Complementos do curso RFB** *(Estratégia RFB · SQL, p. 259–271)*

| Tipo | Regra |
| --- | --- |
| `TEXT` / `CLOB` | grandes blocos de texto (CLOB = *Character Large Object*) |
| `BLOB` | dados binários grandes: arquivos, imagens, vídeos, áudios |
| `SMALLINT` / `INT` / `BIGINT` | inteiros de cerca de 2, 4 e 8 bytes |
| `FLOAT` / `REAL` | ponto flutuante, cerca de 4 bytes, valor **aproximado** |
| `DOUBLE` | ponto flutuante com mais precisão, cerca de 8 bytes |
| `DECIMAL(P,S)` / `NUMERIC(P,S)` | precisão <mark>exata</mark>: indicado para valores monetários e contábeis |
| `DATETIME` / `TIMESTAMP` | data e hora no mesmo campo |
| `YEAR` | só o ano, com quatro dígitos |

- <mark>`PRIMARY KEY` = `NOT NULL` + `UNIQUE`</mark>: a coluna `UNIQUE` não se repete, mas **pode ser nula**; a `NOT NULL` não é nula, mas **pode se repetir** (p. 269). Ao definir a chave primária, o banco **cria um índice automaticamente** (p. 269).
- Outros comandos DDL: `ALTER TABLE` (manipula colunas ou restrições) e `RENAME TABLE` (renomeia a tabela) (p. 266).
- `CHECK` aceita qualquer expressão booleana e vale para uma <mark style="background:#fff88f">coluna ou para a tabela inteira</mark> (combinação de colunas); `DEFAULT` aceita constante ou expressão, como `CURRENT_DATE` (p. 270–271).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 15)
> - FGV, TJ-SE 2023 → restrição que identifica cada registro de forma única **sem aceitar nulo**: `PRIMARY KEY` (UNIQUE aceita nulo; NOT NULL não garante unicidade) (gab. E) (p. 58–59).
> - FGV, TJ-SE 2023 → campo `NUM_PROCESSO, INTEGER, NOT NULL, PRIMARY KEY`: identificador único do registro na tabela (gab. E) (p. 325–326).
> - FGV, TJ-RN 2023 → todo brasileiro tem um CPF; alguns têm passaporte e CNH: `CPF ... not null UNIQUE`, `CNH ... UNIQUE`, `Passaporte ... UNIQUE` (gab. B) (p. 323–325).
> - FGV, TRF-1 2024 → implementar os relacionamentos para que nenhuma transação os destrua: `FOREIGN KEY` (gab. E) (p. 61–62).
> - FGV, TCE-PA 2024 → validar a cronologia das etapas no valor inserido: `CHECK` (gab. A) (p. 65–66).
> - FGV, DATAPREV 2024 → acrescentar coluna em tabela que já existe: `ALTER TABLE` (gab. B) (p. 43).
> - FGV, CM Taubaté 2022 → a coluna referenciada pela chave estrangeira tem de ser chave primária ou ter restrição `UNIQUE` (só o item I certo, gab. A) (p. 332–333).
> - FGV, TCE-TO 2022 → `T2.B2` aceita nulo e referencia `T1.A1`, que é `UNIQUE`: cada linha de T2 se relaciona a **0 ou 1** linha de T1 (gab. D) (p. 330–331).
> - FGV, BANESTES 2021 → duas tabelas referenciadas pedem duas cláusulas: `foreign key (A) references T1(A), foreign key (C) references T2(C)`; uma chave estrangeira não aponta para duas tabelas (gab. A) (p. 335–337).
> - FGV, TRT-16 2022 → esquema em imagem (não veio no texto); gab. D, "a tabela Y não pode ter mais linhas que a tabela X" (p. 329–330).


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
> **A ideia em uma frase:** <mark style="background:#fff88f">só o `DROP` leva a **tabela** embora</mark>; `TRUNCATE` e `DELETE` mexem só nas **linhas**.
>
> **O passo a passo** (TEC · SQL, p. 9, 11):
>
> | Objetivo | Comando |
> | --- | --- |
> | esvaziar a tabela mantendo a estrutura | `TRUNCATE` (mais rápido) ou `DELETE` sem `WHERE` |
> | tirar só algumas linhas | `DELETE ... WHERE` |
> | apagar a própria tabela | `DROP TABLE` |
>
> **O erro clássico:**
> - dizer que o `TRUNCATE` "remove a tabela do banco" ou que o `DROP` "mantém a estrutura";
> - trocar o desempenho (o PDF diz que o <mark style="background:rgba(255,0,0,0.25)">`TRUNCATE` tem desempenho melhor</mark> que o `DELETE`).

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

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 15)
> - FGV, MPU 2025 → remover uma **tabela** do banco: `DROP` (ALTER modifica a estrutura; DELETE tira linhas) (gab. A) (p. 295–296).
> - FGV, SEDUC-SP 2024 → F–V–V: o UPDATE **não insere** registros, atualiza os existentes (gab. C) (p. 303–304).
> - FGV, TJ-SE 2023 → DELETE cuja condição é verdadeira em todas as linhas remove **todas** (gab. E) (p. 322–323).
> - FGV, TCE-AM 2021 → `delete from T where b + d = c`: conferir linha por linha; só **uma** satisfaz (gab. B) (p. 338–340).
> - **FGV, RFB 2023 (Analista Tributário)** → linhas apagadas por três DELETEs numa tabela de strings: **6, 5 e 6**; o II compara strings em ordem lexicográfica (gab. D) (p. 326–327). ⚠️ Os comandos estão em imagem e não vieram no texto extraído.


### Consultas (SELECT)

`SELECT atributos FROM tabelas WHERE condição;` *(p. 12–13)*. `*` devolve todos os atributos; o `WHERE` é **opcional**; operadores `=`, `>`, `>=`, `<`, `<=`, `<>` (diferente); lógicos `AND`, `OR`, `NOT`.

- **Junção** *(p. 13–14)*: tabelas relacionadas por chave estrangeira; a **condição de junção** vai no `WHERE`: `SELECT Nome, Titulo FROM Autor, Livro WHERE CPF = CPF_Autor AND VALOR < 100;`
- **Nomes iguais em relações diferentes** *(p. 15)*: <mark style="background:#fff88f">qualificar com</mark> `RELACAO.atributo`. Apelidos: `FROM FUNCIONARIO F, DEPARTAMENTO D` ou `FUNCIONARIO AS F`; renomear coluna: `NOME AS 'Aniversariante'`.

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
> **A ideia em uma frase:** no `LIKE`, `%` cobre **qualquer quantidade** de caracteres e `_` cobre <mark style="background:#fff88f">**exatamente um**</mark>; o `BETWEEN` é um intervalo <mark style="background:rgba(255,0,0,0.25)">**fechado**</mark>.
>
> **O passo a passo** (TEC · SQL, p. 16–17):
>
> | Condição | O que traz |
> | --- | --- |
> | `NOME LIKE 'A%'` | quem começa com A (o `%` aceita zero ou mais caracteres, inclusive nenhum) |
> | `NOME LIKE '_b%'` | **um** caractere qualquer e depois "b": o b fica na 2ª posição |
> | `IDADE BETWEEN 20 AND 60` | as idades 20, 21, ..., 60 |
>
> **O erro clássico:**
> - trocar `%` por `_` (dizer que `_` aceita vários caracteres, ou que `%` exige pelo menos um);
> - dizer que o `BETWEEN` **exclui** os extremos.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;|Conceitos e Fundamentos de Modelo Relacional]]: a diferença `PRIMARY KEY` × `UNIQUE` (a primária não aceita NULL) foi cobrada pela IBAM Guarulhos Q37; o PDF diz o mesmo (a primária equivale a UNIQUE + NOT NULL).
> - [[P2 - Fluência de Dados BD#1.6 AS REGRAS DE CODD|Regras de Codd]]: a #5 (sublinguagem de dados abrangente: definição de dados, visões, manipulação, restrições de integridade) e a #10 (integridade definida na linguagem relacional, não nos programas).
> - [[P2 - Fluência de Dados BD#- Sublinguagens SQL (DDL, DML, DQL, DCL e DTL)|Sublinguagens SQL]]: o PDF de Catálogo chama `CREATE TABLE` e `DROP INDEX` de comandos DDL.
> - [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção|SQL: consulta, agregação, junção]]: as junções (JOIN); as consultas ficaram neste heading.
> - [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)|Modelo Entidade-Relacionamento]]: a tabela LIVRO, com chave primária composta, é a entidade fraca Livro do MER.
> - [[P2 - Fluência de Dados BD#- Catálogo e Dicionário de Dados|Catálogo e Dicionário de Dados]]: os comandos DDL (CREATE, DROP) são registrados no catálogo pelo SGBD.

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Específicos) · Q1 (gab. E · preliminar)
> **Trecho usado:** "ORDER BY *(p. 18–19)*: vem depois do WHERE. ASC é opcional (crescente é o padrão); o decrescente exige DESC. Funciona com números, datas e qualquer…"
> **Como cobrou:** conceito — lacunas I, II e III; a certa é "(E) WHERE; AND; ORDER BY"; a (B) põe HAVING no filtro de linhas
> **Lastro:** PDF p. 2 · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q1]]

**CASE: o "se" dentro do SELECT** *(TI Descomplicada · SQL 2, p. 16–18, 144 e 159–160)*

| Forma | Sintaxe |
| --- | --- |
| Com condição | `CASE WHEN cond1 THEN v1 WHEN cond2 THEN v2 ELSE v3 END AS coluna` |
| Simples (compara um valor) | `CASE genero WHEN 'M' THEN 'Masculino' ELSE 'Feminino' END AS genero_por_extenso` |

- Avalia na ordem escrita e <mark>**para na primeira condição verdadeira**</mark>. Com `> 30` QUENTE, `> 15` AGRADAVEL e o resto FRIO, inverter as duas primeiras faz 32 virar AGRADAVEL.
- Cria uma coluna **no resultado**; não altera a tabela. Também cabe no UPDATE: `SET coluna = CASE ... END` (p. 144).
- Sem ELSE e sem condição verdadeira, devolve NULL (teste próprio; o PDF não diz).

> [!example]- Cobrado em prova (FGV, TI Descomplicada · SQL 2; gabarito impresso no PDF)
> - FGV, TRT-16 2022 → a sintaxe certa é a forma simples do quadro acima (gab. A). Erradas: `equal to`, `otherwise`, `when` sem `case` e falta do `then` (p. 159–160).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#NULL e lógica de três valores]]: `COALESCE` e a contagem condicional com CASE.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 15)
> - FGV, PC-MG 2025 → igualdade exata: `SELECT * FROM clientes WHERE cidade = 'São Paulo';` (LIKE é para padrão; IN pede parênteses) (gab. B) (p. 289–290).
> - FGV, CM Fortaleza 2024 → "Smart" em qualquer posição do tipo: `Tipo LIKE '%Smart%'` (gab. C) (p. 301–303).
> - FGV, MPU 2025 → o valor gravado é 'Trabalhista', com T maiúsculo: `descricao = 'trabalhista'` falha; `descricao ilike 'trabalhista'` compara sem distinguir maiúsculas (gab. B) (p. 296–297).
> - FGV, TCE-PI 2025 → eliminar registros redundantes: `DISTINCT` (INTERSECT e UNION combinam consultas) (gab. B) (p. 290–291).
> - FGV, TCE-PI 2025 → vendedores sem repetição com venda acima de 10.000: `SELECT DISTINCT VendedorID FROM Vendas WHERE ValorVenda > 10000;` (gab. D) (p. 291–292).
> - FGV, SEAD-AP 2022 → `SELECT DISTINCT A, C` em 4 linhas com uma combinação repetida: **3** linhas (gab. B) (p. 331–332).
> - FGV, MP-AL 2018 → tabela com 1, 2, 3, 3, 4, 4, 5: os quatro comandos, executados em bloco, dão o mesmo resultado; o primeiro é um `DISTINCT` (gab. E) (p. 359–364).
> - FGV, DETRAN-RN 2010 → `SELECT * FROM tabela;` seleciona **todas as colunas** (gab. C) (p. 91).
> - FGV, TRT-24 2025 → script com CREATE, INSERT e um SELECT de soma: gab. A (370). ⚠️ O comentário do PDF soma 1.056 e não bate com o gabarito; a tabela não veio no texto (p. 305–307).

### NULL e lógica de três valores
- [ ] status [dom:: 0] [peso:: 2] [prova:: 2]

**O que o NULL representa** *(Estratégia RFB · SQL, p. 262)*:

| Interpretação | Exemplo do PDF |
| --- | --- |
| Valor **desconhecido** | existe, mas não se sabe (data de nascimento não conhecida) |
| Valor **ausente** (retido) | existe, mas foi retido de propósito (telefone que a pessoa não quer listar) |
| Valor **indefinido** | o atributo não se aplica à tupla (CONJUGE de quem não é casado) |

**Comparar com NULL** *(p. 140)*: o NULL não é considerado um valor válido, e <mark>`NULL = NULL` não é verdadeiro</mark>. Comparação com `=`, `!=` ou outro operador relacional dá um terceiro valor, <mark><mark style="background:rgba(255,0,0,0.25)">UNKNOWN</mark></mark>. Para testar nulo, só <mark>`IS NULL` / `IS NOT NULL`</mark>.

**Lógica de três valores** *(p. 263)*:

| Expressão | Resultado |
| --- | --- |
| `TRUE AND NULL` | UNKNOWN |
| `FALSE AND NULL` | <mark>FALSE</mark> (o FALSE domina o AND) |
| `TRUE OR NULL` | <mark>TRUE</mark> (o TRUE domina o OR) |
| `FALSE OR NULL` | UNKNOWN |
| `NOT NULL` | UNKNOWN |

O AND e o OR são simétricos: `NULL AND TRUE` dá o mesmo que `TRUE AND NULL` (p. 263).

**Tratar faltantes e duplicados** *(p. 227–228)*:

- `COALESCE(a, b, ...)`: devolve o <mark style="background:#fff88f">**primeiro argumento não nulo**</mark>, da esquerda para a direita; se todos forem nulos, devolve NULL. Ex.: `SELECT COALESCE(ENDERECO, 'ENDEREÇO NÃO INFORMADO') FROM CLIENTES;`
- `IFNULL(a, b)`: função do **MySQL**, com dois argumentos: se `a` é nulo, devolve `b`.
- Excluir os nulos: `DELETE FROM CLIENTES WHERE ENDERECO IS NULL;`
- <mark style="background:#fff88f">Achar duplicados</mark>: `DISTINCT` ou `SELECT NOME FROM CLIENTES GROUP BY NOME HAVING COUNT(*) > 1;`. Tirar nulos e duplicados antes de processar é boa prática do ETL (p. 228).

> [!tip]- Lupa: o WHERE só deixa passar TRUE
> **A ideia em uma frase:** o WHERE mantém <mark style="background:#fff88f">só a linha cuja condição dá **TRUE**</mark>; o UNKNOWN cai fora junto com o FALSE.
>
> **O passo a passo:**
> 1. Troque cada comparação que envolve NULL por `?` (UNKNOWN): `nota <> null`, `Z = null` e `Z < X` com Z nulo, tudo vira `?`.
> 2. Resolva AND e OR pela tabela: o `?` só desaparece diante de quem domina (FALSE no AND, TRUE no OR).
> 3. `NOT ?` continua `?`.
>
> **Exemplo do PDF** (FGV STN 2024, p. 140–141): X = 10, Y = 20, Z = null.
>
> | Condição | Conta | A linha |
> | --- | --- | --- |
> | `Z is null or Z = null` | TRUE OR ? = **TRUE** | volta |
> | `not Z is null or Z = null` | FALSE OR ? = ? | não volta |
>
> **O erro clássico:**
> - achar que `nota <> null` traz as linhas preenchidas (<mark style="background:rgba(255,0,0,0.25)">traz **zero**</mark>);
> - achar que `NOT (E = NULL)` equivale a `NOT (E IS NULL)` (não equivale).

**NULL nas funções de agregação** *(TI Descomplicada · SQL 2, p. 49–51; contagens refeitas em banco de teste, porque o PDF erra a linha de RH 2025)*

Tabela `receita`: Vendas 120 e NULL (2025), Vendas 200 (2026), RH 60 (2025), RH 80 (2026), TI NULL (2026). Agrupando por setor e ano:

| Grupo | `COUNT(valor)` | `COUNT(*)` |
| --- | --- | --- |
| Vendas 2025 | 1 | 2 |
| Vendas 2026 | 1 | 1 |
| RH 2025 | 1 | 1 |
| RH 2026 | 1 | 1 |
| TI 2026 | <mark>**0**</mark> | 1 |

- O grupo que só tem nulo **continua aparecendo**, com contagem 0.
- ⚠️ `COUNT(valor > 100)` <mark style="background:rgba(255,0,0,0.25)">**não** conta quem passa de 100</mark>: conta todo resultado não nulo (na tabela, 4; só 2 valores passam). O PDF ensina o contrário na p. 49. Contagem condicional se faz com `COUNT(CASE WHEN valor > 100 THEN 1 END)` ou com WHERE.
- `AVG` ignora os nulos: `AVG(valor)` = 460 ÷ 4 = **115**; `AVG(COALESCE(valor, 0))` = 460 ÷ 6 ≈ **76,67** (teste próprio, com a tabela do PDF).
- <mark style="background:#fff88f">Sem nenhuma linha</mark>, `COUNT` dá **0** e `SUM` dá **NULL** ([documentação do PostgreSQL](https://www.postgresql.org/docs/current/functions-aggregate.html)).
- `NULLIF(a, b)`: <mark style="background:#fff88f">devolve **NULL se a = b**</mark>; senão, devolve `a` ([documentação do PostgreSQL](https://www.postgresql.org/docs/current/functions-conditional.html)). É distrator de `COALESCE` (p. 19).

**CHECK × WHERE** *(TI Descomplicada · SQL 1, p. 75–77)*: <mark>o WHERE só deixa passar TRUE; o CHECK só barra FALSE</mark>. Com UNKNOWN, a linha cai no WHERE e passa no CHECK ([documentação do PostgreSQL](https://www.postgresql.org/docs/current/ddl-constraints.html)).

> [!tip]- Lupa: NULL comparado com ele mesmo
> **A ideia em uma frase:** uma linha com NULL na coluna comparada não casa com ninguém, <mark style="background:#fff88f">**nem com ela mesma**</mark>.
>
> **O passo a passo** (IFSP 2026, gab. C, SQL 1, p. 75–77): `CHECK (dt_fim >= dt_inicio AND (status <> 'CONCLUIDO' OR dt_fim IS NOT NULL))`, com `dt_fim` nulo:
>
> ```text
> primeira parte compara com NULL: UNKNOWN
> │
> ├─ status 'AGENDADO'
> │    segunda parte: TRUE
> │    UNKNOWN AND TRUE = UNKNOWN
> │      └─ o CHECK aceita
> │
> └─ status 'CONCLUIDO'
>      segunda parte: FALSE
>      UNKNOWN AND FALSE = FALSE
>        └─ o CHECK rejeita
> ```
>
> Repare: no CHECK, <mark style="background:rgba(255,0,0,0.25)">UNKNOWN é aceito</mark>.
>
> **O erro clássico:**
> - achar que juntar a tabela com ela mesma por colunas iguais sempre casa todas as linhas;
> - achar que `NOT IN` funciona quando a lista tem um NULL.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · SQL 2; gabarito impresso no PDF)
> - FGV, PGM Niterói 2023 → T `LEFT JOIN` T por A, B e C iguais, 4 linhas, 2 delas com NULL: **4** linhas; as duas com NULL não casam, mas o LEFT as mantém (gab. B) (p. 149–150).
> - FGV, DPE-RS 2023 → `delete from R1 where (select count(*) from R1 x where R1.B = x.B) > 0`: sobra só a linha com B nulo (gab. E) (p. 155–156).
> - FGV, CGE-PB 2024 → `delete from T2 where P not in (select P from T2)`, com um P nulo: **0** linhas apagadas (gab. A) (p. 161–162).
> - FGV, CGE-PB 2024 → `FULL OUTER JOIN` por P, 4 e 4 linhas, 2 pares: **6** linhas; a de P nulo entra sem par (gab. C) (p. 162–165).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#CREATE TABLE, tipos e restrições]]: onde o CHECK é declarado.
> - [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]]: GROUP BY, COUNT e JOIN.

> [!warning]- Comentário do PDF: "resulta em false"
> No comentário da questão do MP-AL 2018 (p. 359), o professor diz que qualquer comparação com null "resulta em false". A tabela do próprio PDF (p. 263) e a questão do STN (p. 140–141) tratam o resultado como UNKNOWN. No WHERE o efeito é o mesmo (a linha não passa), mas `NOT` de UNKNOWN continua UNKNOWN.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q80 (gab. D · definitivo)
> **Trecho usado:** "FALSE AND NULL → FALSE; TRUE OR NULL → TRUE; NOT NULL → UNKNOWN"
> **Como cobrou:** cálculo — com T, F e ? (unknown), quais expressões dão unknown: I `(T OR F) AND (? OR T)` = T; II `T AND ((? OR F) OR ?)` = ?; III `NOT (? AND (? AND ?))` = ?; a certa é "(D) II e III, apenas" (a mesma questão está no PDF, p. 19)
> **Lastro:** PDF p. 263 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q80]]

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 15)
> - FGV, STN 2024 → linha com Z nulo: só `(Z is null or Z = null)` devolve 1, porque TRUE OR UNKNOWN = TRUE (gab. A) (p. 140–141).
> - FGV, BANESTES 2021 → `E <> NULL` e `not (E = NULL)` dão o mesmo resultado (nenhuma linha); `not (E is NULL)` é o que traz os preenchidos (gab. B) (p. 333–334).
> - FGV, MP-AL 2018 → 100 registros, 15 com nota nula: `nota <> null` retorna **zero** linhas, sem erro (gab. B) (p. 359).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Consultas (SELECT)]]: `IS NULL` / `IS NOT NULL` na tabela de operadores.
> - [[P2 - Fluência de Dados BD#- ETL (Extração, Transformação e Carga)]]: limpeza de nulos e duplicados antes da carga.
> - [[P1 - Raciocínio Lógico#- Lógica de Proposição e Lógica de Argumentação.]]: a mesma tabela-verdade do AND e do OR, aqui com um terceiro valor.

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q69 (gab. A · oficial)
> **Trecho usado:** "`NULL = NULL` não é verdadeiro … dá um terceiro valor, UNKNOWN. Para testar nulo, só `IS NULL` / `IS NOT NULL`"
> **Como cobrou:** conceito — WHERE com `= NULL` avalia para UNKNOWN e retorna 0 linhas
> **Lastro:** PDF p. 15 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q69]]

> [!tip]- Lupa de prova: Comparação com `= NULL` em SQL sempre retorna 0 linhas
> **O padrão:** a lógica de três valores (`TRUE`, `FALSE`, `UNKNOWN`) caiu nas duas provas da RFB de 2023 (AFRFB Q80 e ATRFB Q69).
>
> **A armadilha:** achar que `NULL = NULL` dá `TRUE` quando a coluna realmente contém `NULL`.
>
> **Como resolver:**
> - `= NULL` e `!= NULL` sempre avaliam para <mark style="background:rgba(255,0,0,0.25)">`UNKNOWN`</mark>, que o `WHERE` descarta.
> - Para testar nulo, <mark style="background:#fff88f">só `IS NULL` / `IS NOT NULL`</mark>.

### Subconsultas: IN, EXISTS e anti-junção
- [ ] status [dom:: 0] [peso:: 2] [prova:: 2]

**IN** *(Estratégia RFB · SQL, p. 141–143)*: testa se o valor pertence a uma lista; abrevia vários `OR`; aceita `NOT IN` e **subconsulta**: `WHERE CIDADE IN (SELECT CAPITAL FROM CAPITAIS)`.

**Dois tipos de subconsulta** *(p. 144–147)*:

| | Não correlacionada | Correlacionada |
| --- | --- | --- |
| Depende da consulta externa? | não: roda sozinha | <mark>sim: referencia coluna da externa</mark> (rodada sozinha, dá erro) |
| Quantas vezes roda | uma: primeiro a interna, depois a externa | <mark>uma vez para cada linha candidata da externa</mark> |
| Exemplo do PDF | `IN (SELECT CAPITAL FROM CAPITAIS)` | `EXISTS (SELECT 1 FROM PEDIDOS P WHERE P.ID_CLIENTE = C.ID_CLIENTE)` |

**EXISTS / NOT EXISTS** *(p. 146–148)*: <mark class="prova" style="background:rgba(0,170,170,0.28)">devolve TRUE se a subconsulta retorna **pelo menos uma linha** e FALSE se não retorna nenhuma</mark>. O conteúdo não importa (por isso `SELECT 1` ou `SELECT *` lá dentro). Para assim que acha a primeira linha; segundo o PDF, é mais eficiente que o IN quando a subconsulta devolve muitos registros. O PDF chama a correlacionada de "o assunto mais difícil de SQL" (p. 152).

**Anti-junção: linhas de R1 sem par em R2** *(questões FGV do PDF, p. 310–314 e 357–359)*:

| Forma | Funciona? |
| --- | --- |
| `WHERE NOT EXISTS (SELECT * FROM R2 WHERE R2.A = R1.A)` | sim |
| `LEFT JOIN R2 ON ... WHERE R2.<coluna> IS NULL` | sim |
| `WHERE (SELECT COUNT(*) FROM R2 WHERE R2.A = R1.A) = 0` | sim |
| `WHERE R1.A NOT IN (SELECT A FROM R2)` | ⚠️ <mark>falha se R2.A tiver NULL</mark>: nenhuma linha volta |
| `INNER JOIN R2 ON R1.A <> R2.A` | **não**: casa com qualquer linha diferente, inclusive nas linhas que têm par |

**"Para todos" (divisão)** *(FGV TCE-RR 2025, p. 299–301)*: a consulta com `NOT EXISTS` e `EXCEPT` devolve os velejadores que reservaram **todos** os barcos, porque não sobra barco sem reserva daquele velejador.

> [!tip]- Lupa: como ler uma subconsulta correlacionada
> **A ideia em uma frase:** a subconsulta é uma pergunta de sim ou não feita <mark style="background:#fff88f">**para cada linha** de fora</mark>, com os valores daquela linha.
>
> **O passo a passo** (exemplo do PDF, p. 149–152): a linha externa volta se `EXISTS (SELECT * FROM ARVORE_GENEALOGICA AG WHERE AG.ASCENDENTE = 'BRUNO' AND AG.DESCENDENTE = ARVORE_GENEALOGICA.ASCENDENTE)`.
>
> ```text
> ARVORE_GENEALOGICA
> ASCENDENTE  DESCENDENTE
> ALICE       LAURA
> BRUNO       ELIS        → filtro fixo
> BRUNO       HUGO        → filtro fixo
> ELIS        CAIO        → VOLTA
> GABI        ALICE
> HUGO        GABI        → VOLTA
> JUDITH      LAURA
> ```
>
> 1. Comece pelo filtro fixo da interna: `AG.ASCENDENTE = 'BRUNO'` só em (BRUNO, ELIS) e (BRUNO, HUGO).
> 2. Logo, a interna devolve alguma linha quando o ASCENDENTE da linha externa é ELIS ou HUGO.
> 3. Linhas externas com esse ascendente: (ELIS, CAIO) e (HUGO, GABI). Resultado: <span class="g-num">**2 linhas**</span>, os registros cujo ascendente é descendente de Bruno.
> 4. O atalho evita as 7 × 7 = 49 avaliações (p. 151).
>
> **O erro clássico:**
> - achar que o EXISTS compara valores (<mark style="background:rgba(255,0,0,0.25)">ele só testa se há linha</mark>);
> - contar as linhas da subconsulta em vez das linhas de fora que passam.

> [!tip]- Lupa: "todos" com dois NOT EXISTS
> **A ideia em uma frase:** o SQL não tem "para todo"; escreve-se <mark style="background:#fff88f">"não existe um que falte"</mark>.
>
> **O passo a passo:**
> 1. **Traduza:** "tenista que venceu **todos** os torneios" = "tenista para quem **não existe** torneio que ele **não** tenha vencido".
> 2. **Cada "não existe" vira um `NOT EXISTS`:**
>
> ```text
> tenista (v1)
> └─ não existe torneio (v2)
>      └─ sem vitória daquele tenista
>         naquele torneio (v3)
> ```
>
> O de fora percorre os torneios (v2); o de dentro procura a vitória (v3).
>
> **Forma da Q77 da RFB 2023:** `select distinct Tenista from Vencedores v1 where not exists (select * from Vencedores v2 where not exists (select * from Vencedores v3 where v2.Torneio = v3.Torneio and v1.Tenista = v3.Tenista))`.
>
> **A TCE-RR 2025** (p. 299–301) faz o mesmo com `NOT EXISTS` + `EXCEPT`: tira dos barcos os que o velejador reservou; <span class="g-cond">se não sobra nenhum</span>, ele reservou todos.
>
> **O erro clássico** (alternativas erradas da Q77):
> - marcar o `exists` com `v1.Torneio = v1.Torneio` (a linha comparada com ela mesma, <mark style="background:rgba(255,0,0,0.25)">sempre verdadeiro</mark>);
> - marcar um `for all`.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q77 (gab. E · definitivo)
> **Trecho usado:** "a consulta com NOT EXISTS e EXCEPT devolve os velejadores que reservaram todos os barcos"
> **Como cobrou:** consulta — tenistas que venceram todos os torneios da tabela Vencedores; a certa é "(E)", com dois `not exists` aninhados; (B) e (C) usam `exists` com `v1.Torneio = v1.Torneio`; (D) usa `for all`
> **Lastro:** PDF p. 299–301 (questão análoga, TCE-RR 2025) · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q77]]

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 15)
> - FGV, TCE-AM 2021 → `update T set a = a + 32 where exists (select * from T t2 where T.c > t2.D)`: toda linha tem algum D menor que seu C; **quatro** linhas alteradas (gab. E) (p. 154–155 e 340–341).
> - FGV, IMBEL 2021 → `select distinct A from R1 where exists (select * from R1 x where x.B > r1.A)`: o maior B é 3, então só A = 1 e A = 2 passam (gab. B). ⚠️ O comentário do PDF fala em NOT IN, que não está no comando; a conta acima segue o enunciado (p. 343–345).
> - FGV, TJ-SE 2023 → TAB com 100 linhas, A chave primária e B = 10 em todas: o comando com subconsulta correlacionada devolve **1** linha (gab. B). O comando é `not exists (... t.B = tt.B and t.A > tt.A)`: sobra a linha de **menor A**, a única sem ninguém abaixo dela (p. 327–328; texto do comando em TI Descomplicada · SQL 2, p. 71).
> - FGV, ALE-RO 2018 → DELETE com EXISTS correlacionado apaga as linhas cuja pessoa é descendente direta de João: **duas** (gab. C) (p. 351–353).
> - FGV, ALEP 2024 → `left join alocacao a on a.id_recurso = r.id where a.id_projeto is null`: recursos alocados a **nenhum** projeto (gab. A) (p. 310–312).
> - FGV, AL-TO 2024 → produtos sem fornecedor: LEFT JOIN com `IS NULL`; o `!=` e o `> all` não servem, e o INNER JOIN traz os fornecidos (gab. D) (p. 312–314).
> - FGV, MP-AL 2018 → R1 sem par em R2: NOT EXISTS, COUNT(*) = 0 e NOT IN sobre INTERSECT funcionam; o `INNER JOIN ... ON r1.A <> r2.A` **não** (gab. C, o terceiro); o NOT IN puro falha se R2.A tiver NULL (p. 357–359).
> - FGV, TCE-RR 2025 → NOT EXISTS com EXCEPT: velejadores com reserva para **todos** os barcos (gab. A) (p. 299–301).
> - FGV, BANESTES 2021 → DELETE com subconsulta (contagem maior que 1 e menor valor): remove (2, 120, 10) e (2, 110, 10) (gab. D). Comando em imagem (p. 334–335).

**Tipos de subconsulta, ANY e ALL** *(TI Descomplicada · SQL 2, p. 55–56 e 62–65)*

| Tipo | Devolve | Onde cabe |
| --- | --- | --- |
| **Escalar** | 1 linha e 1 coluna | com `=`, `>`, no SELECT, no WHERE ou no HAVING |
| **De linha** | 1 linha, várias colunas | comparação de linha |
| **De tabela** | várias linhas e colunas | `IN`, `EXISTS`, `FROM` |

Funcionários ganham 4000, 6000, 8000 e 10000; gerentes, 5000, 7000 e 9000:

| Comparação | Verdadeira quando | Quem passa |
| --- | --- | --- |
| `> ANY` | supera **pelo menos um** da lista (= maior que o **mínimo**) | 6000, 8000 e 10000 |
| `> ALL` | supera **todos** da lista (= maior que o **máximo**) | só 10000 |

O atalho do mínimo e do máximo vale para lista não vazia e sem NULL.

> [!tip]- Lupa: contar linhas sem montar a tabela
> **A ideia em uma frase:** calcule o produto cartesiano e <mark style="background:#fff88f">**subtraia** o que o filtro tira</mark>.
>
> **O passo a passo** *(TI Descomplicada · SQL 2, p. 23–29, 68–73 e 153–155)*: `FROM N n1, N n2` com 100 números e o filtro `n1.numero <> n2.numero` (FGV, ISS-RJ 2023, gab. C).
>
> ```text
> produto           100 × 100 = 10.000
> − pares iguais                   100
> ────────────────────────────────────
> linhas                         9.900
> ```
>
> Com `NOT EXISTS`, o que sai são os pares que existem (FGV, TJ-AP 2024, gab. D):
>
> ```text
> produto               6 × 6
> − disputas                6
> ───────────────────────────
> linhas                   30
> ```
>
> **EXISTS: a pergunta que decide.** A subconsulta cita a tabela de fora? Se **não** cita, o resultado é <mark style="background:rgba(255,0,0,0.25)">**igual para todas as linhas**</mark>: basta a outra tabela ter uma linha para todas passarem.
>
> **O erro clássico:** usar o EXISTS sem vínculo como se filtrasse linha a linha.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · SQL 2; gabarito impresso no PDF)
> - FGV, ALETO 2024 → `where exists (select distinct * from editora) and edicao%2 <> 0`: o EXISTS vale para os 5 livros; quem corta é a edição ímpar: **3** (gab. D) (p. 171–173).
> - FGV, ALETO 2024 → `LEFT JOIN` com `where editora.nome_editora is null`: livros **sem** editora (gab. D) (p. 173–175).
> - FGV, TJ-AP 2024 → `nome = azul and nome = verde` na mesma linha: **0** (gab. A) (p. 166–167).
> - FGV, BBTS 2023 → DELETE em que só o menor satisfaz o `not exists`: **1** linha apagada (gab. B) (p. 153–155).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#SQL: consulta, agregação, junção]]: LEFT JOIN, base da anti-junção com `IS NULL`.
> - [[P2 - Fluência de Dados BD#NULL e lógica de três valores]]: por que o `NOT IN` falha com NULL (a comparação dá UNKNOWN).
> - [[P2 - Fluência de Dados BD#- Álgebra Relacional]]: a divisão relacional é o "para todos" da álgebra.

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q70 (gab. D · oficial)
> **Trecho usado:** "EXISTS / NOT EXISTS … devolve TRUE se a subconsulta retorna pelo menos uma linha e FALSE se não retorna nenhuma"
> **Como cobrou:** cálculo — DELETE com EXISTS (igualdade: 6; concatenação A+B > r1: 5, pois 'EdsonMaria' é a menor) e IN (6)
> **Lastro:** PDF p. 15 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q70]]

> [!tip]- Lupa de prova: DELETE com EXISTS correlacionado e ordem lexicográfica
> **O padrão:** ATRFB 2023 Q70, quantas linhas o DELETE apaga com subconsulta correlacionada; esta regra só apareceu aqui até agora (padrão de 1 prova, não confirmado). A AFRFB 2023 Q77 cobrou a divisão relacional com NOT EXISTS duplo.
>
> **A armadilha:**
> - esquecer que `EXISTS` sem filtro de desigualdade <mark style="background:rgba(255,0,0,0.25)">casa a linha consigo mesma</mark> (apaga tudo);
> - errar qual string concatenada é a menor em ordem alfabética.
>
> **Como resolver:** avalie a subconsulta linha a linha. Em `>` estrito, <mark style="background:#fff88f">exatamente o menor valor do conjunto</mark> (`'EdsonMaria'`) não tem antecessor e sobrevive.

### Funções de texto, data e número
- [ ] status [dom:: 0] [peso:: 2]

Incidência baixíssima, segundo o PDF *(Estratégia RFB · SQL, p. 217–226)*.

| Grupo | Função | O que faz |
| --- | --- | --- |
| texto | `CONCAT()` | concatena: `CONCAT('Olá,', ' ', 'Mundo')` → 'Olá, Mundo' |
| texto | `LENGTH()` / `LEN()` | número de caracteres: `LENGTH('Olá')` → 3 |
| texto | `SUBSTRING()` / `SUBSTR()` | extrai um trecho: `SUBSTRING('Olá, Mundo', 1, 3)` → 'Olá' |
| texto | `UPPER()` / `LOWER()` | maiúsculas / minúsculas |
| texto | `TRIM()` | tira espaços do início e do fim |
| texto | `REPLACE()` | troca um trecho por outro |
| texto | `INSTR()` | posição do trecho, contada a partir de 1; 0 se não achar: `INSTR('Olá, Mundo', 'Mundo')` → 6 |
| data | `CURRENT_DATE()` | data atual (YYYY-MM-DD, sem hora) |
| data | `NOW()` | data e hora atuais |
| data | `EXTRACT()`, `YEAR()`, `MONTH()`, `DAY()` | extraem parte da data |
| data | `DATE_FORMAT()` | formata a data |
| número | `ABS()`, `ROUND()`, `POWER()`, `SQRT()`, `PI()` | absoluto, arredonda, potência, raiz, π |
| número | `CEILING()` / `FLOOR()` | menor inteiro ≥ x / maior inteiro ≤ x |
| número | `MOD()` | resto da divisão |
| número | `RAND()` | aleatório entre 0 e 1 |

### CTE (WITH) e window functions
- [ ] status [dom:: 0] [peso:: 2]

**CTE (*Common Table Expression*)** *(Estratégia RFB · SQL, p. 234–237)*: resultado **temporário com nome**, definido no início da instrução pela cláusula <mark>`WITH`</mark> e usado como tabela na consulta principal (SELECT, INSERT, UPDATE ou DELETE). Não fica salvo no banco: só existe enquanto a consulta roda. Faz o mesmo que uma subconsulta, com mais legibilidade e organização.

```sql
WITH vendas_altas AS (SELECT * FROM vendas WHERE valor > 10000)
SELECT cliente, valor FROM vendas_altas;
```

**CTE recursiva** (`WITH RECURSIVE`, ou só `WITH` em alguns SGBDs): referencia a si mesma para percorrer hierarquias (organograma, árvore de categorias). Tem um **caso base** (o topo) e uma **parte recursiva** (liga um nível ao próximo) (p. 237).

**Window functions (funções analíticas)** *(p. 238–241)*: calculam sobre um conjunto de linhas relacionadas à linha atual <mark>sem agrupar nem eliminar linhas</mark>, ao contrário do GROUP BY. Exemplo do PDF: vendas de Ana (100 e 200) e de Bruno (150 e 50). O GROUP BY devolve 2 linhas (Ana 300, Bruno 200); a função analítica mantém as 4 e põe o total do vendedor ao lado de cada uma.

| Elemento | O que faz |
| --- | --- |
| `OVER()` | torna a função analítica: define a janela e mantém todas as linhas |
| `PARTITION BY` | divide a janela em grupos independentes; o cálculo reinicia em cada um |
| `ROW_NUMBER()` | número sequencial **único**, sem empate |
| `RANK()` | ranking com empate que **pula** posições: 1, 2, 2, 4 |
| `DENSE_RANK()` | ranking com empate **sem pular**: 1, 2, 2, 3 |
| `LEAD()` / `LAG()` | valor da linha **seguinte** / **anterior** na ordem da janela |

> [!tip]- Lupa: ROW_NUMBER × RANK × DENSE_RANK
> **A ideia em uma frase:** os três numeram na ordem do `ORDER BY` da janela; <mark style="background:#fff88f">a diferença aparece só no empate</mark>.
>
> **O passo a passo** (exemplo ilustrativo, sem lastro):
>
> ```text
> nota                  9   8   8   7
> ───────────────────────────────────
> ROW_NUMBER            1   2   3   4
> RANK                  1   2   2   4
> DENSE_RANK            1   2   2   3
> ```
>
> - `ROW_NUMBER()` desempata de qualquer jeito.
> - `RANK()`: o empate <mark style="background:rgba(255,0,0,0.25)">consome duas posições</mark>.
> - `DENSE_RANK()`: o empate não abre lacuna.
>
> **O erro clássico:**
> - trocar RANK e DENSE_RANK (<mark style="background:rgba(255,0,0,0.25)">quem pula é o RANK</mark>);
> - dizer que a window function reduz as linhas como o GROUP BY.

> [!example]- Cobrado em prova (questão do PDF Flu. 15)
> - SEFAZ-RJ, Auditor Fiscal (banca não indicada no PDF) → a principal função do `WITH` é definir blocos de consulta nomeados que podem ser referenciados várias vezes (gab. E) (p. 236).




## SQL: consulta, agregação, junção
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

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

> [!example]- Prova anterior: FGV 2021 · SEFAZ-ES (Específicos) · Q42 (gab. D · oficial)
> **Trecho usado:** "LEFT [OUTER] JOIN: retorna todas as linhas da tabela à esquerda + correspondências da direita (NULL onde não houver par)."
> **Como cobrou:** cálculo — Linhas de LEFT JOIN e RIGHT JOIN; a certa é "(D) Sete/seis."
> **Lastro:** PDF p. 13 · [[FGV 2021 - SEFAZ-ES - AFRE (Específicos)#Q42]]

> [!example] 📊 Figura: tipos de JOIN (Venn), ordem lógica de execução do SELECT e as 5 sublinguagens SQL
> Figura ilustrativa (sem lastro). Visualiza exatamente o que cada JOIN retorna e por que `WHERE` e `HAVING` atuam em etapas diferentes do `SELECT`.
> ![[Grafico - sql joins e ordem execucao.svg]]

**Complementos do curso RFB** *(Estratégia RFB · SQL, p. 104–233)*

- **Produto cartesiano**: tabelas no `FROM` separadas por vírgula, sem condição de junção, combinam **cada linha de uma com todas as da outra**: <mark>linhas = produto das quantidades</mark> (3 × 2 = 6) (p. 104–105). O `CROSS JOIN` é o mesmo produto (p. 108). Colunas de mesmo nome pedem apelido (`P.CODIGO`, `E.CODIGO`) (p. 105–106).
- **Os cinco JOINs do padrão ANSI**: INNER, LEFT, RIGHT, FULL OUTER e CROSS. O **SELF JOIN** (a tabela com ela mesma, como funcionário e gerente) <mark style="background:rgba(255,0,0,0.25)">não faz parte da padronização oficial</mark> (p. 108–109). `OUTER JOIN` sozinho é termo genérico: vem com LEFT, RIGHT ou FULL (p. 113).
- **HAVING**: a coluna usada tem de estar no **`GROUP BY`** <mark style="background:#fff88f">**ou dentro de uma função de agregação**</mark> (`HAVING MAX(VALOR_PAGO) > 100` vale mesmo sem VALOR_PAGO no SELECT) (p. 166; o PDF diz "no `SELECT`", corrigido em 23/12/2026 pela [documentação do PostgreSQL](https://www.postgresql.org/docs/current/sql-select.html), *HAVING Clause*). O `WHERE` não aceita função de agregação <mark style="background:rgba(255,0,0,0.25)">**nem apelido** definido no SELECT</mark>. O HAVING aceita função de agregação; **apelido, depende do SGBD**: no PostgreSQL não vale nem no WHERE nem no HAVING, só no ORDER BY e no GROUP BY (o PDF, p. 164–165, diz que o HAVING aceita os dois; corrigido em 24/12/2026 pela mesma documentação do PostgreSQL).
- Função de agregação sem `GROUP BY` resume a tabela inteira (`SELECT MAX(VALOR_PAGO) FROM ALUNO_ESTRATEGIA`); todas aceitam `DISTINCT` (p. 159–162).
- **ORDER BY**: ASC é o padrão; aceita várias colunas (a segunda desempata) e o **número da coluna** (`ORDER BY 6,1`) (p. 172–173).
- **LIMIT** (incidência baixíssima): <mark style="background:rgba(255,0,0,0.25)">não é do SQL padrão</mark>; no SQL Server é `TOP`, no Oracle `ROWNUM`; se houver menos resultados que o limite, <mark style="background:#fff88f">devolve o que há, sem erro</mark> (p. 177). O valor é número, não string: `LIMIT '10'` dá erro (p. 233).
- **UNION**: junta o resultado de dois SELECTs com <mark>o mesmo número de colunas, tipos semelhantes e a mesma ordem</mark>, e **elimina as duplicatas**; `UNION ALL` mantém as repetidas (p. 178–179).
- **Ordem das cláusulas** (p. 179): FROM, JOIN, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT.
- **Erros comuns** (p. 232–233): coluna no SELECT que não está no `GROUP BY` nem numa agregação (`SELECT CIDADE, NOME, SUM(VALOR_COMPRA) FROM CLIENTES GROUP BY CIDADE`); subconsulta com `=` que <mark style="background:#fff88f">devolve mais de um valor</mark>; subconsulta sem parênteses.
- **Precedência dos operadores** (p. 217): 1 parênteses; 2 `*`, `/`, `%`; 3 `+`, `-`; 4 `||`; 5 comparação (`=`, `>`, `<`, `>=`, `<=`); 6 `IS [NOT] NULL`, `[NOT] LIKE`, `[NOT] IN`, `[NOT] BETWEEN`; 7 `NOT`; 8 <mark>`AND`</mark>; 9 `OR`. O AND é avaliado antes do OR.

**Operadores de conjunto: UNION, INTERSECT e EXCEPT** *(TI Descomplicada · SQL 2, p. 100–107)*

O JOIN põe **colunas lado a lado**; o operador de conjunto **empilha linhas**. Os dois SELECTs precisam ter o mesmo número de colunas e tipos compatíveis. Todos eliminam as repetidas; com `ALL`, elas ficam.

No exemplo do PDF, a turma de SQL tem Ana, Bruno, Carla e Diego; a de Python tem Bruno, Carla, Eduardo e Fernanda:

| Operador | Devolve | Resultado |
| --- | --- | --- |
| `UNION` | tudo, sem repetir | 6 nomes |
| `UNION ALL` | tudo, com as repetições | 8 linhas |
| `INTERSECT` | só o que está nos dois | Bruno e Carla |
| `EXCEPT` | <mark>o que está no 1º e não está no 2º</mark> | Ana e Diego |

⚠️ No `EXCEPT` **a ordem importa**: Python `EXCEPT` SQL dá Eduardo e Fernanda.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · SQL 2; gabarito impresso no PDF)
> - FGV, TJ-RN 2023 → todos os nomes de FILIACAO, sem repetição: `select Pessoa ... UNION select Genitor ...` (gab. B). Erradas: `UNION ALL`, que repete, e `select distinct Pessoa, Genitor`, que devolve pares (p. 152–153).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Álgebra Relacional]]: UNION, INTERSECT e EXCEPT são a união, a interseção e a diferença da álgebra.

> [!example]- Prova anterior: FGV 2021 · SEFAZ-ES (Específicos) · Q43 (gab. D · oficial)
> **Trecho usado:** "O AND é avaliado antes do OR."
> **Como cobrou:** cálculo — Filtro com NOT, OR e AND; a certa é "(D) 10 12040 12 / 10 12041 12 / 50 1497 12 / 50 1498 10"
> **Lastro:** PDF p. 13 · [[FGV 2021 - SEFAZ-ES - AFRE (Específicos)#Q43]]

> [!warning]- Conferir: frases do PDF sem fonte normativa
> O PDF afirma que "a única cláusula obrigatória do SELECT é o FROM" e que, "se houver um HAVING, antes deve existir um GROUP BY" (p. 179). Conferir na documentação do SGBD antes de tratar como regra de prova. A lista de precedência do mapa mental (p. 257) também difere da do texto (p. 217): põe IS NULL, IS NOT NULL, LIKE, IN, NOT IN, BETWEEN e NOT BETWEEN em níveis separados.

> [!tip]- Lupa: contar as linhas de um JOIN
> **A ideia em uma frase:** comece pelo INNER (os pares que casam) e <mark style="background:#fff88f">some o que cada lado acrescenta sem par</mark>.
>
> **O passo a passo** (FGV TJ-MS 2024, p. 304–305): A tem 10 registros, B tem 12, e 9 casam pela chave.
>
> ```text
> sem par em A   10 − 9 = 1
> sem par em B   12 − 9 = 3
>
> INNER JOIN       os pares           9
> LEFT JOIN        9 + 1             10
> RIGHT JOIN       9 + 3             12
> FULL OUTER JOIN  9 + 1 + 3         13
> CROSS JOIN       10 × 12          120
> ```
>
> **Sem saber quantos casam**, mas com chave primária nos dois lados (FGV SEFAZ-AM 2022, p. 122–123: T1 com 20 linhas e T2 com 30): o FULL OUTER fica <span class="g-num">**entre 30** (todas as 20 casam) **e 50** (nenhuma casa)</span>.
>
> **O erro clássico:**
> - somar as duas tabelas no FULL (22), esquecendo que <mark style="background:rgba(255,0,0,0.25)">cada par conta uma vez</mark>;
> - achar que o `DISTINCT *` encolhe um produto cartesiano de tabelas sem linhas repetidas.

> [!tip]- Lupa: WHERE ou HAVING?
> **A ideia em uma frase:** o WHERE julga <mark style="background:#fff88f">**uma linha**</mark>; o HAVING julga <mark style="background:#fff88f">**um grupo já formado**</mark>.
>
> **O passo a passo** *(TI Descomplicada · SQL 2, p. 47–54)*:
>
> ```text
> O que é preciso para decidir a condição?
> ├─ olhar uma linha só → WHERE
> └─ ter o grupo pronto (soma, média,
>    contagem) → HAVING
>      └─ a coluna está no GROUP BY ou
>         dentro de função de agregação?
>           └─ não → comando errado
> ```
>
> Exemplo de linha só: `tipo = 'Transportadora'`.
>
> **O erro clássico:** marcar `GROUP BY cidade HAVING tipo = 'Transportadora'`: `tipo` <mark style="background:rgba(255,0,0,0.25)">não está agrupado nem agregado</mark>. O certo é `WHERE tipo = 'Transportadora' GROUP BY cidade` (FCC, SEFAZ-PI 2025, gab. D, p. 51–52).
>
> **Dois casos que enganam:**
> - HAVING sem agregação é válido <span class="g-cond">se a coluna estiver agrupada</span> (`GROUP BY setor HAVING setor <> 'RH'`, p. 47–48);
> - o WHERE aceita agregação **dentro de uma subconsulta** (`WHERE A = (SELECT MAX(A) FROM T1)`; FGV, SEMA Manaus 2022, gab. B, p. 52–54).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 15)
> - FGV, TJ-MS 2024 → INNER, RIGHT, FULL OUTER, CROSS e LEFT entre A (10) e B (12): **9, 12, 13, 120 e 10** (gab. C) (p. 304–305).
> - FGV, SEFAZ-AM 2022 (Analista de TI) → FULL OUTER JOIN entre T1 (20 linhas) e T2 (30), A chave primária nas duas: **entre 30 e 50** linhas (gab. E) (p. 122–123).
> - FGV, TCE-AM 2021 → `select distinct * from T t1, T t2, T t3` com 4 linhas: **64** (gab. D) (p. 341–343).
> - FGV, IMBEL 2021 → `SELECT DISTINCT * FROM A, B`: o produto das quantidades, **10.000.000** (gab. E) (p. 345–346).
> - FGV, DPE-RJ 2018 → autojunção `f1.pessoa2 = f2.pessoa1` na tabela FAMILIA (duas gerações): **5** linhas (gab. E) (p. 347–350).
> - FGV, DPE-RJ 2018 → GROUP BY pela relação com `HAVING COUNT(*) > 1`: só os grupos com mais de uma linha (gab. D) (p. 346–347).
> - FGV, ALE-RO 2018 → autorrelacionamento de T (A chave primária, 10 registros): **10** linhas (gab. C) (p. 355–357).
> - FGV, ALE-RO 2018 → INSERT a partir da junção da tabela com ela mesma (ancestral indireto), executado duas vezes: gab. D (três); tabela em imagem (p. 353–355).
> - FGV, Niterói 2018 → `C > 5` UNION `C <= 5`: a linha com C nulo não entra em nenhum dos dois; **3** linhas (gab. A) (p. 350–351).
> - FGV, TCE-RR 2025 → **HAVING** não é função de agregação (SUM, MIN, AVG e COUNT são) (gab. E) (p. 287–288).
> - FGV, TJ-MS 2024 → `SELECT COUNT(*) AS [Quantidade], Tipo_Processo FROM Processo GROUP BY Tipo_Processo;`: a quantidade de processos **por tipo** (gab. B) (p. 162–164).
> - **FGV, SEFAZ-PR 2025 (Auditor Fiscal)** → V–V–V: o WHERE filtra antes da agregação; o HAVING filtra os grupos; SUM e AVG não entram no WHERE (gab. E) (p. 294–295).
> - **FGV, SEFAZ-PR 2025 (Auditor Fiscal)** → departamentos com salário médio acima de um valor: `SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento HAVING AVG(salario) > ...` (gab. D) (p. 337–338).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Subconsultas: IN, EXISTS e anti-junção]]: o LEFT JOIN com `IS NULL` é uma das formas de anti-junção.
> - [[P2 - Fluência de Dados BD#- Álgebra Relacional]]: produto cartesiano e junção são operações da álgebra.



## - Procedimentos Armazenados (Stored Procedures)
- [ ] status [dom:: 0] [peso:: 2]

**Stored procedure** *(Estratégia RFB · SQL, p. 212–214)*: bloco de código SQL **guardado no servidor** do banco, pronto para ser chamado. Pode ter variáveis, parâmetros de **entrada e saída**, condicionais (`IF`), laços (`WHILE`, `LOOP`) e `CASE`.

| Característica | O que dá |
| --- | --- |
| Reutilização | chamada várias vezes sem reescrever o SQL |
| Execução no servidor | <mark>menos tráfego de rede</mark>: a consulta não precisa ser enviada a cada vez |
| Parâmetros | recebe dados e devolve resultados ou valores |
| Segurança | o usuário executa a procedure **sem permissão direta** nas tabelas |
| Desempenho | o código fica **pré-compilado** no servidor |

Sintaxe no PDF (estilo SQL Server): `CREATE PROCEDURE nome @parametro tipo AS <comandos> GO;` e chamada com `EXEC nome ...` (p. 213–214). View × procedure: a view é **tabela virtual**; a procedure usa **parâmetros** para executar uma atividade (p. 214).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]]: a view é consultada; a trigger dispara sozinha no evento; a procedure precisa ser chamada.


### SGBD


#### RECUPERAÇÃO DE DADOS 
- [ ] status [dom:: 1] [peso:: 3]

A **paginação de sombra** é uma técnica utilizada em sistemas de banco de dados para recuperação de transações, que evita a necessidade de logs complexos, garantindo a integridade e consistência dos dados em caso de falhas. Essa técnica é baseada na manutenção de uma cópia "sombra" da página de dados antes de qualquer modificação, permitindo uma recuperação confiável caso a transação não seja concluída com sucesso.


# Bloco C:

## - Modelagem Dimensional
- [ ] status [dom:: 2] [peso:: 3]

**A tabela de fatos armazena os fatos ocorridos e as chave para as características correspondentes, nas tabelas dimensionais**.
As **chaves primárias** das tabelas <font color="#548dd4">Dimensão</font> são **chaves estrangeiras** na tabela <font color="#9bbb59">Fato</font>.

**Modelagem dimensional** organiza os dados para análise em torno de um **fato** (evento mensurável do negócio) descrito por **dimensões** (contexto: tempo, produto, cliente, região). Privilegia consultas rápidas e intuitivas e usa os esquemas estrela, floco de neve e constelação de fatos. *(Estratégia, Modelagem Multidimensional, p. 4-14, 105-107)*

- **Hipercubo denso**: a <mark style="background:#fff88f">maioria das células tem valor</mark> (ex.: vendas diárias de milhares de produtos em centenas de lojas). **Esparso**: <mark style="background:#fff88f">muitas células vazias</mark> (muitas dimensões ou eventos raros). *(p. 106)*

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
- **FUNDATEC, SEFAZ-RS 2014**: a figura com a fato no centro e as dimensões em volta era o <mark style="background:#fff88f">**esquema estrela**</mark>, e as três afirmativas (uso em DW, uso facilitado em OLAP, uso em BI) estavam certas. *(p. 188-190)*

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

**Granularidade, nulos e tabela centopeia** *(TI Descomplicada · Modelagem Multidimensional, p. 11–13, 20–21, 34–35 e 68)*

- **Grão** = o menor nível de informação guardado na fato. Na prova: <mark>**mais detalhe = menor granularidade**</mark>; *drill-down* diminui a granularidade, *roll-up* aumenta. Mais detalhe também traz mais volume e mais possibilidades de agregação.
- ⚠️ O Cebraspe já oscilou: no TCE-RJ 2021 tratou "nível de granularidade" como proporcional ao detalhe; no CNMP 2023 voltou ao inverso.
- **Nulos:** a <mark>chave estrangeira da fato nunca é nula</mark>; a **medida pode ser nula** (SUM e AVG a ignoram); o atributo de dimensão nulo vira um valor padrão ("NA").
- **Tabela centopeia** (*centipede fact table*): antipadrão em que a <mark style="background:#fff88f">fato fica cercada de dimensões demais</mark>. Causas: quebrar uma hierarquia em várias dimensões ligadas direto à fato (dia, mês, trimestre, ano) ou criar uma dimensão para cada *flag*. Remédio: juntar a hierarquia numa dimensão só e reunir as *flags* numa <mark style="background:#fff88f">dimensão *junk*</mark>.

> [!info]- Ponte
> - Centopeia **não** é floco de neve: no floco, a subdimensão pendura na **dimensão**; na centopeia, todas penduram na **fato** (dedução dos dois desenhos; o PDF não escreve a frase).
> - [[P2 - Fluência de Dados BD#- OLAP e suas diferenças com OLTP]]: *drill* e *roll-up* são mudança de granularidade.
> - [[P2 - Fluência de Dados BD#NULL e lógica de três valores]]: por que SUM e AVG ignoram o nulo.

> [!tip]- Lupa: estrela × floco de neve
> **A ideia:** <mark style="background:#fff88f">a diferença está só nas **dimensões**</mark>. A fato fica no centro, igual nos dois esquemas.
>
> ```text
> ESTRELA
> fato ── dimensão (uma tabela larga)
>
> FLOCO DE NEVE
> fato ── produto ── categoria
>                      └─ departamento
> (a dimensão se ramifica em subtabelas
>  normalizadas)
> ```
>
> **Passo a passo:**
> 1. Alguma dimensão se liga a uma subdimensão (outra tabela que não a fato)? Se sim, é floco de neve.
> 2. Há mais de uma fato <mark style="background:rgba(255,0,0,0.25)">compartilhando dimensões</mark>? É constelação.
> 3. Para desempenho e simplicidade, a resposta da banca é a estrela.
>
> **Erro clássico:**
> - dizer que no floco de neve a fato é normalizada;
> - chamar a fato de "desnormalizada" (o PDF diz que não é correto, p. 109);
> - afirmar que na constelação as fatos é que são compartilhadas (CESPE, TCE-RJ 2021).

> [!example] 📊 Figura: Esquema Estrela × Floco de Neve × Constelação de Fatos
> Figura ilustrativa (sem lastro). Contraste visual: Estrela (menos joins, mais rápido), Floco de Neve (dimensões normalizadas, economiza disco) e Constelação (fatos compartilham dimensões conformes, sem ligação direta entre fatos).
> ![[Grafico - estrela floco de neve e constelacao.svg]]

> [!tip]- Lupa: aditiva × semiaditiva × não aditiva
> **A ideia:** a pergunta é <mark style="background:#fff88f">"somar isso faz sentido?"</mark>, dimensão por dimensão.
>
> **Passo a passo** *(p. 39-40)*:
>
> ```text
> VALOR DE VENDA
> └─ dois dias → faz sentido
>      └─ ADITIVA
>
> ESTOQUE
> ├─ dois produtos, mesmo dia
> │    50 + 30 = 80 → faz sentido
> └─ mesmo produto, dois dias
>      50 + 47 → não faz
>      └─ SEMIADITIVA (falha no tempo)
>
> MARGEM
> └─ dois produtos: 30% + 25% → não faz
>      em dimensão nenhuma
>      └─ NÃO ADITIVA
> ```
>
> **Erro clássico:**
> - somar percentuais ou médias;
> - tratar <mark style="background:rgba(255,0,0,0.25)">saldo</mark> como aditivo no tempo.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · Multidimensional e Infraestrutura Analítica; gabarito impresso no PDF)
> - **FGV, SEFAZ-MG 2023 → incorreta: "todo o contexto descritivo está nas tabelas de fato" (está nas dimensões); certos os 4 passos e a granularidade como significado de uma linha da fato (gab. C) (p. 37).**
> - **FGV, SEFAZ-AM 2022 → métricas: aditiva, não aditiva e semiaditiva (gab. D) (p. 75).**
> - FGV, MPE-RJ 2025 → medidas são aditivas, semiaditivas e não aditivas; medida nula **não** viola a integridade referencial (gab. B) (p. 67–68).
> - FGV, MPE-RJ 2025 → dia, mês, trimestre e ano como dimensões separadas na mesma fato: **tabela centopeia** (gab. C) (p. 68).
> - FGV, MPU 2025 → `num_processo`, que não é métrica e leva de volta ao transacional: **dimensão degenerada** (gab. D) (p. 70–71).
> - FGV, CGE-SC 2023 → fato VENDAS para analisar o carrinho: chave composta por ChaveProduto + IDTransação, porque uma transação tem vários produtos (gab. C) (p. 74–75).
> - FGV, CGE-SC 2023 → incluir RECLAMAÇÕES e formar constelação: nova fato ligada às dimensões que já existem, sem duplicá-las (gab. B) (p. 78–79).
> - FGV, TCE-TO 2022 → dimensão Tempo ligada à fato por pedido, entrega e postagem: ***role-playing*** (gab. C) (p. 27).
> - FGV, TJ-RO 2015 → uso de salas, sem medida: ***factless fact table*** (gab. D) (p. 19).
> - FGV, Pref. BH 2024 → tipos de fato: transacional, snapshot periódico e snapshot acumulado (gab. D) (p. 74).
> - FGV, TJDFT 2022 e ALERJ 2017 → normalizar a hierarquia da dimensão em outra tabela: ***snowflake*** (gab. D nas duas) (p. 76–77).
> - FGV, TJ-AP 2024 → nível de detalhamento da fato: **granularidade** (gab. B) (Infraestrutura Analítica, p. 94).
> - FGV, TCE-ES 2023 e TJ-SE 2023 → chave artificial, inteiro sequencial, para unir fontes: ***surrogate key*** (gab. C e D) (Infraestrutura Analítica, p. 23; Multidimensional, p. 80).



## - OLAP e suas diferenças com OLTP
- [ ] status [dom:: 2] [peso:: 3] [prova:: 2]

**A ideia em uma frase:** OLTP <mark style="background:#fff88f">registra a operação do dia a dia</mark>; OLAP analisa grandes volumes de dados, em cubos com dimensões e medidas, para apoiar a decisão.

_O OLAP (On-Line Analytical Processing) é uma ferramenta de análise de dados usada para examinar grandes volumes de informações armazenadas em Data Warehouses → seu foco é permitir análises multidimensionais baseadas em **cubos de dados** → cada cubo contém **dimensões** (como tempo, produto, região) e **medidas** (como vendas ou lucro)._

→ Enquanto o **OLTP (On-Line Transaction Processing)** é voltado para **transações rotineiras** e rápidas, como inserir, atualizar ou excluir registros, o **OLAP** é voltado para **consultas e análises estratégicas**, sem alterar os dados originais.  
→ Assim, OLTP = operação do dia a dia; OLAP = tomada de decisão._

Em resumo → **OLAP = análise estratégica, modelo multidimensional e foco gerencial** → **OLTP = execução operacional, modelo relacional e foco transacional**.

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
- **Pivot (rotação)**: reorganiza as dimensões nos eixos, <mark style="background:rgba(255,0,0,0.25)">sem agregar, filtrar ou detalhar</mark>. Passar de produtos × municípios para estados × produtos é **roll-up + pivot** (CESGRANRIO, BASA 2021). *(p. 89-90)*

**Processamento em lote (batch)**

A pergunta pede que se identifique, entre as opções, o tipo de aplicação que geralmente opera de forma predominante em _lote_ (batch). Em linhas gerais, processamento em lote se caracteriza por executar grandes quantidades de dados de forma programada, <mark style="background:#fff88f">sem a necessidade de interação imediata do usuário e sem exigir respostas em tempo real.</mark>

> [!tip]- Lupa: qual sentido de drill-across e drill-through usar?
> **A ideia:** o PDF registra a polêmica; a prova costuma usar o sentido de <mark style="background:#fff88f">"navegação"</mark>.
>
> **Passo a passo:**
>
> ```text
> O enunciado fala em...
> ├─ pular um nível da mesma hierarquia
> │    └─ DRILL-ACROSS (sentido de prova)
> ├─ comparar fatos ou data marts
> │  diferentes por dimensão comum
> │    └─ DRILL-ACROSS (Kimball)
> ├─ sair do resumo para ver os registros
> │  de origem, ou recuperar detalhe de
> │  outra estrutura
> │    └─ DRILL-THROUGH
> └─ ir de uma dimensão a outra
>      └─ DRILL-THROUGH (sentido de prova)
> ```
>
> - Pular um nível: FCC, DPE-SP 2009.
> - Registros de origem ou outra estrutura: CESPE, TCE-MG 2018.
> - De uma dimensão a outra: a nota acima já traz esse sentido.
>
> **Erro clássico:** responder drill-down quando a questão diz "pular um nível". O drill-down desce a hierarquia <mark style="background:rgba(255,0,0,0.25)">passo a passo</mark>.
>
> Além disso, lembre que **decomposição (*slice/dice*)** cria uma exibição **bidimensional** do cubo.

***Slice* × *dice*** *(TI Descomplicada · Modelagem Multidimensional, p. 42–43)*: o ***slice*** fixa **uma** dimensão e <mark>reduz o cubo</mark> (de 3 para 2 dimensões); o ***dice*** recorta um subcubo e <mark>**mantém** as dimensões</mark>. ⚠️ A lupa acima, de outra fonte, junta os dois em "exibição bidimensional"; isso descreve o *slice*.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · Multidimensional e Infraestrutura Analítica; gabarito impresso no PDF)
> - FGV, TCE-RR 2025 → filtrar o último ano, ir de ano para mês, ir de mês para trimestre: ***slice*, *drill-down* e *roll-up*** (gab. A) (p. 73–74).
> - FGV, ALE-MA 2023 → F–F–V: a banca inverteu *roll-up* e *drill-down*; certo que *slice-and-dice* faz operações de projeção nas dimensões (gab. C) (p. 81–82).
> - FGV, DPE-RO 2025 → cubos OLAP suportam **hierarquias irregulares** de profundidade indeterminada, como organograma (gab. D) (p. 68–69).
> - FGV, TJ-RN 2023 → de Estado para cidade: *drill-down* (gab. C) (p. 45).
> - FGV, MPU 2025 → *roll-up*, *slice*, *dice* e *pivot*: ferramenta OLAP (gab. B) (p. 71).
> - FGV, DPE-RS 2023 → *slice*, *rotate* e *drill*: análises multidimensionais (gab. D) (Infraestrutura Analítica, p. 85).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Modelagem Dimensional]]: a granularidade explica o sentido do *drill*.

> [!example] 📊 Figura: Operações no Cubo OLAP (Slice, Dice, Drill-Down, Roll-Up, Pivot) × OLTP
> Figura ilustrativa (sem lastro). Visualiza as operações do cubo multidimensional e o contraste estrutural OLTP × OLAP.
> ![[Grafico - cubo olap e oltp.svg]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q28 (gab. C · oficial)
> **Trecho usado:** "→ Drill Down (Roll Down): aumenta o detalhamento → reduz a granularidade (ex.: de ano → mês)."
> **Como cobrou:** troca de termo — Drill-down no OLAP; a certa é "(C) drill-down."
> **Lastro:** PDF p. 7 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q28]]

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 17)
> - FGV, EPE 2024 → tecnologias de função analítica para grandes volumes e relatórios analíticos = OLAP (gab. D) (p. 145).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Específicos) · Q4 (gab. C · preliminar)
> **Trecho usado:** "Drill Down (Roll Down): aumenta o detalhamento → reduz a granularidade (ex.: de ano → mês)."
> **Como cobrou:** troca de termo — comparar ano → mês → dia; a certa é "(C) execução de drill-down na dimensão tempo, navegando de agregações anuais para mensais e diárias"; as erradas trocam a operação por roll-up (A), slice (D) e dice (E)
> **Lastro:** PDF p. 2 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Específicos)#Q4]]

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

- **IaaS (Infraestrutura como Serviço) -** Usualmente é o modelo usado por gestores de sistemas para a <mark style="background:rgba(255,0,0,0.25)">criação de máquinas virtuais, sistemas operacionais</mark>, memórias virtuais, etc. É considerada como a camada mais profunda da nuvem e tem como principal objetivo esboçar um ambiente conforme a demanda e necessidade, que seja de fácil compreensão para o usuário final e disponibilize seus múltiplos recursos. De forma geral, um IaaS oferece infraestrutura e recursos necessários para o modelo PaaS e o SaaS. Ou seja, resumidamente, o modelo permite dimensionar servidores, armazenamento, processamento e demais itens de acordo com sua demanda, tendo o usuário autonomia total e flexibilidade para aumentar e diminuir os recursos, realizar configurações de infraestrutura, gerenciamento da rede e diversas outras configurações. Algumas soluções de IaaS são: AWS, Microsoft Azure, Google Cloud, etc.

- **PaaS (Plataforma como Serviço) -** A plataforma como serviço é considerada a <mark style="background:#fff88f">camada intermediária</mark> entre os modelos de serviços de computação em nuvem. A camada é composta por hardwares virtuais oferecidos como serviço, que são virtualizados e oferecidos na internet por um fornecedor especializado de recursos. Através desse modelo, é possível obter o desenvolvimento de aplicações sem a necessidade de comportar capacidade com servidores, realização de testes e análises de massa de dados, integração com bancos de dados, etc. Através da PaaS é possível realizar a integração de aplicações, experimentações e inserção de _frameworks_. Basicamente, um PaaS oferece infraestrutura e recursos necessários para o modelo SaaS. Ou seja, resumidamente, nesse modelo são disponibilizadas plataformas para que possam ser <mark style="background:#fff88f">desenvolvidas e implantadas soluções de tecnologia</mark> para a nuvem, como aplicações para disponibilizar sites, bancos de dados e diversas aplicações na internet.

- **SaaS (Software como Serviço) -** Por último, a camada de software é considerada a <mark style="background:#fff88f">camada mais externa</mark> dos modelos de serviços em nuvem. O modelo de SaaS é formado por um grupo de aplicações que são executadas diretamente no ambiente virtual, através de um interface disponibilizada via web (browser, aplicativo, software, etc). Geralmente, são serviços disponibilizados e <mark style="background:#fff88f">utilizados por usuários finais</mark>, permitindo acesso a serviços como e-mails, conteúdo on demand, serviços por assinatura, etc.
**Exemplo:**

![[Pasted image 20260902140859.png|778]]

![[Pasted image 20260902140845.png|714]]

<mark style="background:#b1ffff">Uma Zona de Disponibilidade (AZ - Availability Zone)</mark> é projetada para ser uma unidade isolada e independente dentro de uma região de um provedor de nuvem. Cada AZ possui:
- **Datacenters próprios:** Um ou mais datacenters fisicamente separados.
- **Infraestrutura independente:** Energia, refrigeração, rede e segurança próprios, para evitar que falhas em uma AZ afetem outras.
- **Baixa latência entre AZs dentro da mesma região:** Embora isoladas, as AZs dentro de uma mesma região são conectadas por redes de <mark style="background:#fff88f">alta velocidade e baixa latência</mark>, permitindo a replicação de dados e a criação de aplicações altamente disponíveis.
- **Isolamento de falhas:** O objetivo principal é que, se uma AZ falhar (devido a desastres naturais, falhas de energia, etc.), as <mark style="background:#fff88f">outras AZs na mesma região continuem operando</mark>, garantindo a resiliência das aplicações.

Portanto, a afirmação de que uma zona de disponibilidade é composta por um conjunto de datacenters que <font color="#9bbb59">não são compartilhados com outras zonas de disponibilidade</font> está **correta**. O não compartilhamento é fundamental para o isolamento e a alta disponibilidade.

> [!example] 📊 Figura: Cloud Computing — matriz de responsabilidade (IaaS × PaaS × SaaS) e Zonas de Disponibilidade
> Figura ilustrativa (sem lastro). Destaca a linha divisória do **Sistema Operacional (SO)**: cliente administra SO e VMs = **IaaS**; cliente fica só com Aplicações e Dados = **PaaS**; provedor cuida de tudo = **SaaS**.
> ![[Grafico - cloud iaas paas saas e az.svg]]

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 21)
> - FGV, STN 2024 → usar juntas várias nuvens públicas (AWS, Azure, GCP) para aproveitar o melhor de cada uma = multicloud; híbrida mistura pública com privada (gab. B) (p. 44).
> - FGV, DATAPREV 2024 → Grupo de Recursos do Azure = contêiner lógico que reúne recursos para gerenciá-los como uma entidade (ciclo de vida e segurança) (gab. B) (p. 45).

### Definição NIST e características essenciais
- [ ] status [dom:: 0] [peso:: 2]

A definição que as bancas usam é a do **NIST** (SP 800-145): modelo que permite acesso via rede, **onipresente, conveniente e sob demanda**, a um conjunto compartilhado de recursos configuráveis (redes, servidores, armazenamento, aplicações e serviços), com preço conforme o uso *(Estratégia RFB · Computação em nuvem, p. 4–9 e 61)*.

| Característica essencial | O que a descreve |
| --- | --- |
| **Autosserviço sob demanda** | o usuário obtém recursos de forma automática, <mark>sem interagir com o provedor</mark> |
| **Amplo acesso à rede** | tudo disponível pela rede, para plataformas heterogêneas (celular, notebook, tablet) |
| **Agrupamento de recursos** (*pooling*) | recursos físicos e virtuais servem a vários consumidores e são rearranjados conforme a demanda |
| **Elasticidade rápida** | o sistema se adapta à variação de carga quase instantaneamente, de forma automática e transparente |
| **Serviço mensurável** | o uso é monitorado e medido, com transparência para provedor e consumidor |

*(p. 10–19 e 62)* O que tornou a nuvem possível: **virtualização, internet e computação escalável** (p. 70, na questão comentada).

> [!tip]- Lupa: qual característica o cenário descreve
> **A ideia em uma frase:** cada característica responde a uma pergunta; <mark style="background:#fff88f">ache a palavra do cenário</mark> que aponta para ela.
>
> **O passo a passo:**
>
> ```text
> "sem falar com o provedor",
> "sozinho, pelo portal"
>   └─ AUTOSSERVIÇO SOB DEMANDA
>
> "de qualquer dispositivo"
>   └─ AMPLO ACESSO À REDE
>
> "vários clientes compartilham"
>   └─ AGRUPAMENTO DE RECURSOS
>
> "cresce e encolhe com a carga"
>   └─ ELASTICIDADE RÁPIDA
>
> "paga pelo que usa, uso medido"
>   └─ SERVIÇO MENSURÁVEL
> ```
>
> **O erro clássico:**
> - confundir elasticidade (<mark style="background:rgba(255,0,0,0.25)">automática, nos dois sentidos</mark>) com escalabilidade (capacidade de crescer);
> - pôr o "paga pelo uso" no autosserviço.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Definições, tipos de dados e os Vs]]: a nuvem como infraestrutura do Big Data.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 5)
> - **FGV, SEFAZ-AM 2022 → o que tornou possível a evolução dos serviços em nuvem: virtualização, internet e computação escalável; erradas as que trazem bancos de dados, IoT ou ERP (gab. A) (p. 70).**
> - FGV, Osasco 2014 → a única errada sobre aplicativos em nuvem: "não requer o uso de senhas de acesso" (gab. E) (p. 78).

### Modelos de serviço: quem gerencia o quê
- [ ] status [dom:: 0] [peso:: 2]

Pilha do mais baixo ao mais alto: rede, armazenamento, servidores, virtualização, **sistema operacional**, middleware, *runtime*, dados, aplicações *(Estratégia RFB · Computação em nuvem, p. 63)*.

| Modelo | O cliente gerencia | O provedor gerencia |
| --- | --- | --- |
| *On-premises* | tudo | nada |
| **IaaS** | SO, middleware, *runtime*, dados, aplicações | virtualização, servidores, armazenamento, rede |
| **PaaS** | <mark>só dados e aplicações</mark> | do *runtime* para baixo, inclusive SO e atualizações |
| **SaaS** | nada (só usa, pelo navegador) | tudo |

*(p. 20–30 e 63)* Quanto mais baixo o modelo, **mais autonomia** para o cliente: IaaS é o de maior controle.

| Outros "como serviço" | O que entrega |
| --- | --- |
| **DaaS** (*Data*) | dados sob demanda, independentes de localização e plataforma |
| **FaaS** (*Function*) | executa trechos de código em resposta a eventos, sem provisionar servidor |
| **CaaS** (*Container*) | ambiente gerenciado para implantar e orquestrar contêineres |
| **CaaS** (*Communication*) | comunicação corporativa alugada: VoIP, mensagens, videoconferência |
| **TaaS** (*Testing*) | atividades de teste feitas por um provedor |
| **BDaaS** (*Big Data*) | ferramentas de análise de grandes volumes por fornecedor externo |
| **EaaS** (*Enterprise*) | software, infraestrutura e plataforma com gestão de processos de negócio |
| **DevaaS** (*Development*) | ferramentas de desenvolvimento compartilhadas |

*(p. 64)*

> [!tip]- Lupa: quem administra o sistema operacional
> **A ideia em uma frase:** <mark style="background:#fff88f">a linha do sistema operacional</mark> separa IaaS de PaaS, e o navegador separa PaaS de SaaS.
>
> **O passo a passo:**
>
> ```text
> O que o cliente faz?
> ├─ instala SO, aplica patch,
> │  configura firewall
> │    └─ IaaS
> ├─ só sobe código e dados, sem cuidar
> │  de SO nem servidor de aplicação
> │    └─ PaaS
> └─ usuário final: só usa o software
>    pronto
>      └─ SaaS
> ```
>
> Numa cadeia, separe o que a empresa **recebe** do provedor do que ela **entrega** ao cliente dela.
>
> **O erro clássico:** no streaming por assinatura, dizer que a empresa "recebe SaaS". Ela <mark style="background:rgba(255,0,0,0.25)">recebe a plataforma (PaaS) e entrega o software (SaaS)</mark>.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]]: a figura da linha do SO e o texto de IaaS, PaaS e SaaS, acima.
> - [[P2 - Fluência de Dados BD#Serviços de Big Data na nuvem]]: serviços gerenciados de AWS e Azure (PaaS de dados).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 5)
> - **FGV, SEFAZ-AM 2022 → plataforma de streaming por assinatura recebe PaaS do provedor e entrega SaaS ao usuário final (gab. C) (p. 69).**
> - **FGV, SEFAZ-AM 2022 → maior autonomia de gerenciamento ao cliente: IaaS, porque ele gerencia SO, dados e aplicação (gab. C) (p. 71).**
> - FGV, BANESTES 2018 → provedor disponibiliza o ambiente e a contratante cuida de configuração, instalação e manutenção = IaaS (gab. A) (p. 22).
> - FGV, MP-BA 2017 → livrar-se de instalar servidor de aplicação, SO, certificados e firewalls = PaaS (gab. B) (p. 24).
> - FGV, Senado 2022 → provedor gerencia servidores, SO e atualizações; acesso pelo navegador; equipes colaboram no ciclo de vida do aplicativo = PaaS (gab. E) (p. 68).
> - FGV, TJDFT 2022 → órgão oferece ambientes onde os clientes instalam SO e aplicações = *infrastructure as a service*, pela NIST SP 800-145 (gab. A) (p. 72).
> - FGV, TJ-RO 2021 → Big Data na nuvem, com escalabilidade e elasticidade para armazenar e recuperar informações = DaaS (gab. D) (p. 74).

### Modelos de implantação
- [ ] status [dom:: 0] [peso:: 2]

| Critério | Pública | Privada | Híbrida | Comunitária |
| --- | --- | --- | --- | --- |
| Acesso | aberto ao público, mediante pagamento | uma única organização | combina pública e privada | organizações com interesses comuns |
| Infraestrutura | compartilhada entre muitos clientes | exclusiva | parte compartilhada, parte dedicada | compartilhada no mesmo setor |
| Custo | baixo custo inicial, sob demanda | <mark>alto custo inicial e de manutenção</mark> | intermediário | dividido entre os membros |
| Segurança | boa, com menos controle | alta, controle total | variável | alta, regras entre as partes |
| Escalabilidade | alta | limitada à capacidade interna | alta, pela parte pública | moderada |
| Exemplos | aplicações web, *startups*, testes | instituições financeiras, dados sigilosos | escalar com controle | universidades, órgãos públicos, consórcios de saúde |

*(Estratégia RFB · Computação em nuvem, p. 31–39 e 65)*

- **Híbrida:** duas ou mais nuvens distintas (privada, comunitária ou pública) que continuam entidades únicas, unidas por tecnologia que permite a <mark>portabilidade de dados e aplicações</mark>; uso típico é o *cloud bursting*, transbordar picos de carga da privada para a pública (p. 32 e 37).
- **Multicloud** (várias nuvens públicas juntas) não é o mesmo que híbrida: ver o callout do PDF 21 acima.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 5)
> - **FGV, SEFAZ-AM 2022 → benefício da nuvem privada: melhor controle e estabilidade, contra o compartilhamento da pública; erradas: "menor custo de administração" e "melhor contingenciamento" (vantagens da pública) (gab. B) (p. 71).**

### Armazenamento em nuvem e ferramentas colaborativas
- [ ] status [dom:: 0] [peso:: 2]

Armazenamento em nuvem é **armazenamento virtualizado**, um *backup online*: guardar arquivos em servidores acessados pela internet, de qualquer lugar, sistema operacional ou dispositivo *(Estratégia RFB · Computação em nuvem, p. 40–41 e 66)*.

- **Vantagens:** acesso de qualquer dispositivo, escalabilidade (plano grátis que cresce para pago) e **redundância** (<mark style="background:#fff88f">cópias em vários servidores</mark>), com criptografia, autenticação em duas etapas e controle de acesso (p. 41).
- **Limites:** depende de conexão com a internet e exige atenção à privacidade e à LGPD e ao GDPR (p. 42).

| Serviço | Empresa | Integração nativa |
| --- | --- | --- |
| Google Drive | Google | Docs, Gmail, Android |
| Dropbox | Dropbox, Inc. | sincronização e compartilhamento simples |
| OneDrive (antigo SkyDrive) | Microsoft | Windows e Microsoft 365 |
| iCloud | Apple | iOS, macOS, apps da Apple |

*(p. 66)* **Ferramentas colaborativas**, em geral na nuvem, põem a comunicação no centro (chat, arquivos, videochamada, tarefas): Google Workspace, Microsoft 365, Teams, Zoom, Trello (Kanban), Asana, Slack (p. 53–55 e 67).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 5)
> - FGV, MP-GO 2022 → compartilhar arquivos do trabalho em grupo pela internet = Dropbox; erradas: pendrive, Thunderbird, Windows Explorer e IaaS (gab. A) (p. 73).
> - FGV, CM Caruaru 2015 → serviços de armazenamento de dados em nuvem = iCloud e Dropbox (gab. C) (p. 75).
> - FGV, SEDUC-AM 2014 → três exemplos de serviços em nuvem = SkyDrive, Dropbox e iCloud (gab. D) (p. 77).
> - FGV, DPE-MT 2015 → armazenamento na nuvem: certas a II (conexão robusta é essencial) e a III ("nuvem descartável" para projeto único); errada a I (a função principal não é armazenar) (gab. E) (p. 77). ⚠️ O professor contesta a III; vale o gabarito oficial.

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

#### Apache Spark (RDDs e memória × Hadoop MapReduce)

**A ideia em uma frase:** o Spark processa <mark style="background:#fff88f">em memória</mark> e por isso é mais rápido; o Hadoop MapReduce grava em disco os resultados de cada etapa.

O **Apache Spark** é um motor distribuído baseado na abstração de **RDDs** (*Resilient Distributed Datasets* — coleções de elementos tolerantes a falhas particionadas pelos nós do cluster que podem ser operadas em paralelo — *Apache Spark RDD Programming Guide*, spark.apache.org). Seu diferencial central frente ao Hadoop MapReduce é o <mark style="background:#fff88f">processamento em memória (RAM)</mark>, evitando gravações intermediárias em disco a cada etapa.

| Critério | Apache Hadoop (MapReduce) | Apache Spark (RDDs / DataFrames) |
| --- | --- | --- |
| **Onde processa** | Baseado em **disco** (grava resultados intermediários no HDFS) | Primariamente **em memória (RAM)**, com *spill* para disco se necessário |
| **Velocidade / latência** | Maior latência (E/S intensiva em disco) | Muito **mais rápido** em cargas iterativas (ML, grafos) e interativas |
| **Modelo de programação** | Map → Shuffle → Reduce rígido | DAG de transformações (*lazy*) e ações sobre **RDDs** |
| **Relação entre ambos** | Armazenamento (HDFS) + processamento em lote | Pode rodar sobre o próprio HDFS/YARN (não substitui o HDFS como storage) |

<mark style="background:#fff88f">Distinguir de conceitos vizinhos que a banca gosta de confundir:</mark>

- **Big Data ≠ BI.** BI trabalha dados estruturados e predefinidos, com foco em <mark style="background:#fff88f">análise descritiva de eventos passados</mark> (KPIs). Big Data lida com volume e variedade que superam a capacidade dos sistemas convencionais.
- **Big Data ≠ Streaming.** Streaming é o processamento de fluxos com alta velocidade, cujo valor depende de <mark style="background:#fff88f">reagir em tempo (quase) real</mark> — é a dimensão "velocidade" do Big Data isolada como conceito próprio.
- **Big Data ≠ Ciência de Dados.** Ciência de Dados usa métodos científicos, estatísticos e modelos computacionais para <mark style="background:#fff88f">análise preditiva e prescritiva</mark> — descoberta de padrões, antecipação de tendências.

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q63 (gab. A · oficial)
> **Trecho usado:** "Primariamente em memória (RAM), com *spill* para disco se necessário"
> **Como cobrou:** conceito — Apache Spark (memória / RDDs, mais rápido) × Hadoop (disco / MapReduce)
> **Lastro:** PDF p. 14 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q63]]

> [!tip]- Lupa de prova: Spark (memória/RDDs) × Hadoop (disco/MapReduce)
> **O padrão:** Spark × Hadoop caiu em 2 provas (SEFAZ-MT 2026 Q15 e ATRFB 2023 Q63). As outras provas de Big Data cobraram outros pontos.
>
> **A armadilha:** inverter qual é mais rápido ou afirmar que ambos usam as mesmas técnicas de processamento.
>
> **Como resolver:**
>
> | Hadoop/MapReduce | Spark |
> | --- | --- |
> | grava intermediários <mark style="background:rgba(255,0,0,0.25)">em disco</mark> | processa <mark style="background:#fff88f">em memória com RDDs</mark> |
> | maior latência | mais rápido |

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE · Q69 (gab. B · preliminar)
> **Trecho usado:** "Conjunto de dados que supera a capacidade de processamento dos sistemas convencionais, com alta variedade (estruturados e não estruturados) e que exige escalabilidade horizontal."
> **Como cobrou:** conceito — a certa é "(B) corresponde às tecnologias e abordagens voltadas ao processamento e armazenamento de grandes volumes de dados, enquanto o Data Warehouse consiste em um repositório destinado à consolidação de dados para a tomada de decisão"; as erradas igualam os conceitos (A e E) ou trocam Big Data por OLTP (C) e por modelagem dimensional (D)
> **Lastro:** PDF p. 21 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Específicos)#Q69]]

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q33 (gab. B · preliminar)
> **Trecho usado:** "Variedade estruturados, semiestruturados, não estruturados"
> **Como cobrou:** conceito — a certa é «(B) os dados estruturados possuem esquema rígido e organização tabular; os semiestruturados possuem metadados e organização hierárquica…»
> **Lastro:** PDF p. 7 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q33]]

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q28 (gab. E · preliminar)
> **Trecho usado:** "Os 5 V's: Volume quantidade de dados gerados; Velocidade ritmo de geração e necessidade de processamento; Variedade estruturados, semiestruturados, não estruturados"
> **Como cobrou:** conceito — V/F: "O Big Data costuma ser caracterizado por dimensões como volume, velocidade e variedade dos dados processados" é verdadeira (cita 3 dos 5 Vs); a certa é "(E) V, F, V, F". As alternativas (C) e (E) vêm idênticas no caderno.
> **Lastro:** PDF p. 11 · Q28

> [!tip]- Lupa de prova: Big Data: os Vs citados
> **O padrão:** a prova deu como verdadeira uma frase que cita só três dos cinco Vs (volume, velocidade e variedade), com "dimensões como" abrindo uma lista exemplificativa. (padrão de 1 prova, não confirmado)
>
> **A armadilha:** achar o item falso porque a nota traz 5 Vs. O item falso da mesma questão é outro: "A mineração de dados consiste na transferência de grandes volumes de dados brutos entre repositórios, sem a aplicação de algoritmos de descoberta de padrões" (mineração está na nota Fluência de Dados CD).
>
> **Como resolver:**
> - Big Data = Volume, Velocidade, Variedade, Veracidade e Valor.
> - <mark style="background:#fff88f">Citar só parte deles não torna a frase falsa</mark>; ela só erra se <mark style="background:rgba(255,0,0,0.25)">trocar o que um V mede</mark>.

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

### Definições, tipos de dados e os Vs
- [ ] status [dom:: 0] [peso:: 2]

**Big Data** é o grande volume de dados (estruturados, semiestruturados e não estruturados) gerados continuamente e em alta velocidade, por redes sociais, dispositivos móveis, sensores e sistemas transacionais, tão volumosos e complexos que as ferramentas tradicionais não dão conta; o objetivo é transformar essa massa em informação para decisão *(Estratégia RFB · Big Data, p. 49)*.

| Fonte | Definição |
| --- | --- |
| Oxford English Dictionary | dado de grande tamanho, a ponto de a manipulação e o gerenciamento trazerem desafios logísticos |
| Dumbill | dado que <mark>excede a capacidade de processamento convencional</mark> dos bancos de dados |
| Mayer-Schönberger e Cukier | habilidade da sociedade de aproveitar a informação de novas maneiras para produzir *insights* ou bens e serviços de valor |
| IDC | nova geração de tecnologias e arquiteturas para extrair valor de volumes muito grandes, com alta velocidade de captura, descoberta e análise |

*(p. 50)*

| Tipo de dado | O que é | Exemplos |
| --- | --- | --- |
| **Estruturado** | formato fixo e padronizado (linhas e colunas) | planilhas, bancos relacionais |
| **Semiestruturado** | não segue tabelas, mas tem **marcadores** que separam elementos e impõem hierarquia | e-mail, XML, JSON, bancos NoSQL |
| **Não estruturado** | formato desconhecido; não se extraem valores de forma simples | documentos, imagens, vídeos, textos, posts |

*(p. 51)*

**Os Vs.** A definição clássica tem <mark>3 Vs: volume, velocidade e variedade</mark>; veracidade e valor completam os 5 Vs da tabela acima (p. 51). Outras premissas citadas pelo PDF (p. 53):

| V | O que mede |
| --- | --- |
| **Variabilidade** | mudanças imprevisíveis nos dados ao longo do tempo (estrutura, picos e vales no fluxo) |
| **Visualização** | necessidade de ferramentas gráficas (dashboards, mapas) para interpretar |
| **Viabilidade** | se o projeto se sustenta em custo, infraestrutura e retorno |
| **Validade** | qualidade e precisão dos dados coletados; exige validação e limpeza |
| **Vulnerabilidade** | riscos de segurança, privacidade e manipulação (LGPD, GDPR) |
| **Volatilidade** | velocidade com que os dados ficam obsoletos |
| **Viscosidade** | resistência dos dados a fluir pela arquitetura (difíceis de mover e integrar) |

Segundo o **DAMA-DMBOK**, os 3 Vs a mais são <mark>veracidade, volatilidade e viscosidade</mark> (questão FGV, TCE-PA 2024, p. 77).

**Características do banco Big Data** cobradas pela FGV: esquema **dinâmico** ou *schemaless*, **infraestrutura escalável**, dados heterogêneos de alto volume e alta velocidade; **não** exige ACID, SQL, tabelas relacionais nem esquema pré-definido (p. 78–84, nas questões comentadas).

> [!tip]- Lupa: qual V o cenário descreve
> **A ideia em uma frase:** a FGV descreve um problema e pede o V; <mark style="background:#fff88f">a palavra-chave do cenário aponta a resposta</mark>.
>
> **O passo a passo:**
>
> | Palavra-chave | V |
> | --- | --- |
> | "tipos de dados", "formatos", "fontes heterogêneas" | **variedade** |
> | "ruído", "limpeza", "confiabilidade", "precisão", "conformidade" | **veracidade** |
> | "petabytes", "quantidade" | **volume** |
> | "tempo real", "rapidez de geração e tratamento" | **velocidade** |
> | "utilidade", "extrair informação útil", "benefício" | **valor** |
>
> Em "os 3 Vs clássicos", a resposta é <span class="g-num">volume, velocidade e variedade</span>.
>
> **O erro clássico:**
> - pôr veracidade nos 3 Vs originais;
> - ler "volume" como diversidade de fontes (<mark style="background:rgba(255,0,0,0.25)">isso é variedade</mark>).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Conceitos e características]]: o NoSQL é o banco que atende ao esquema dinâmico e à escala horizontal.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 19)
> - **FGV, SEFAZ-AM 2022 → os 3 Vs clássicos são variedade, velocidade e volume (gab. D) (p. 85).**
> - FGV, TCE-RR 2025 → veracidade = confiabilidade dos dados, que afeta a precisão da análise (gab. D) (p. 67).
> - FGV, TCE-RR 2025 → certa: "valor" é a capacidade de extrair informação útil; erradas: volume = diversidade de fontes; 5 Vs com validade e verificação (gab. E) (p. 68).
> - FGV, EBSERH 2024 → associar: múltiplos formatos = variedade; ruído e limpeza = veracidade; petabytes = volume; fluxo em tempo real = velocidade (gab. B, 2–4–1–3) (p. 74).
> - FGV, Nova Iguaçu 2024 → Big Data na auditoria permite análises abrangentes e preditivas, pela variedade de fontes (gab. A) (p. 76). ⚠️ O comentário diz que volatilidade "não é um dos Vs", mas o próprio PDF (p. 53) e a TCE-PA 2024 a listam; a alternativa B erra pela definição, não pelo nome.
> - FGV, TCE-PA 2024 → pelo DAMA-DMBOK, os 3 Vs acrescentados são veracidade, volatilidade e viscosidade (gab. D) (p. 77).
> - FGV, São José dos Campos 2024 → veracidade (termo da IBM, 4º V) = conformidade e precisão; velocidade; volume; variedade (gab. D, 3–4–1–2) (p. 80).
> - FGV, CGM-BH 2024 → são características do Big Data veracidade e valor; validade não entrou (gab. B, I e II) (p. 81).
> - FGV, TJ-SE 2023 → tipos de dados e heterogeneidade das fontes (processos, e-mail, log de rede) = variedade (gab. C) (p. 82).
> - FGV, TJ-RN 2023 → minimizar ruído, eliminar o irrelevante e apoiar a limpeza = veracidade (gab. D) (p. 85).
> - FGV, TJ-SC 2015 → os 3 Vs: variedade, velocidade e volume (gab. C) (p. 87).
> - FGV, ALBA 2014 → as três afirmativas sobre volume, velocidade e variedade estão certas (gab. E) (p. 87).
> - FGV, CVM 2024 → soluções de Big Data processam dados heterogêneos, de alto volume e alta velocidade (gab. A) (p. 78).
> - FGV, TJ-MS 2024 → para implementar banco massivo é necessária infraestrutura computacional escalável; não esquema pré-definido nem transações atômicas (gab. D) (p. 79).
> - FGV, TJ-SE 2023 → característica do banco Big Data: esquema dinâmico ou *schemaless*; não ACID, SQL nem tabelas (gab. E) (p. 82).
> - FGV, SMF-RJ 2023 → petabytes heterogêneos pedem banco com esquema de dados dinâmico (gab. C) (p. 83).
> - FGV, DPE-RS 2023 → bancos Big Data têm esquema não rígido, definido e alterado dinamicamente (gab. C) (p. 84).

### Pipeline de dados
- [ ] status [dom:: 0] [peso:: 2]

**Pipeline de dados** é o fluxo estruturado e automatizado que leva os dados das fontes até o destino, transformando dados brutos e dispersos em informação consistente para decisão *(Estratégia RFB · Big Data, p. 53)*.

| Etapa | O que faz |
| --- | --- |
| **Ingestão** | captura dados de bancos, APIs, arquivos, sensores e *streams*; define formato, frequência e protocolo |
| **Armazenamento temporário (*staging*)** | área intermediária com dados brutos; desacopla a ingestão do resto e permite reprocessar |
| **Limpeza e preparação** | tira inconsistências e duplicados, trata ausentes, padroniza, normaliza, enriquece |
| **Transformação (ETL/ELT)** | agrega, junta, deriva atributos, aplica regras; antes da carga (ETL) ou depois (ELT) |
| **Armazenamento final** | DW, data mart ou data lake analítico |
| **Orquestração e automação** | coordena dependências, agenda, monitora, trata falhas (Airflow, Prefect, Dagster) |
| **Consumo** | dashboards, relatórios, APIs, notebooks, BI |

*(p. 54)*

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- ETL (Extração, Transformação e Carga)]]: a etapa de transformação em detalhe.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 19)
> - FGV, CGM-BH 2024 → V: o pipeline move, transforma e armazena os dados até ficarem prontos para consumo; F: normalização numérica não é método de tratar valores ausentes (gab. B, V–F–V) (p. 79). ⚠️ O comentário do PDF também julga falso o item III (criptografia de ponta a ponta tornaria a deduplicação menos relevante), o que daria V–F–F, alternativa que não existe; vale o gabarito oficial.

### Componentes da arquitetura de Big Data
- [ ] status [dom:: 0] [peso:: 2]

**Arquitetura de Big Data** é o conjunto de componentes, tecnologias e práticas para ingerir, armazenar, processar e analisar grandes volumes, integrando processamento em lote e em fluxo *(Estratégia RFB · Big Data, p. 55)*.

| Componente | Função |
| --- | --- |
| **Fontes de dados** | bancos transacionais, arquivos estáticos (logs), fontes em tempo real (sensores, IoT) |
| **Armazenamento (*data storage*)** | sistema de arquivos distribuído para dados brutos: o **data lake** |
| **Processamento em lote** | tarefas longas sobre dados acumulados; prioriza **precisão e completude** |
| **Ingestão de mensagens em tempo real** | captura eventos à medida que surgem; <mark>buffer que desacopla produtores e consumidores</mark> |
| **Processamento em fluxo (*stream processing*)** | filtra, agrega e transforma dados **em movimento**, quase no instante em que são gerados; baixa latência, em janelas temporais |
| **Armazenamento analítico** | DW relacional ou NoSQL de baixa latência, para consulta |
| **Análise e relatórios** | BI, dashboards, OLAP, ciência de dados |
| **Orquestração** | ordem de execução, dependências, falhas |

*(p. 57–58)*

- **Lambda** tem três camadas: **lote** (armazenamento imutável, *append-only*, de todos os dados), **velocidade** (tempo real, reduz a latência em detrimento da precisão) e **serviço** (<mark>somente leitura</mark>, entrega as visões pré-processadas com baixa latência, com índices de busca, caches distribuídos e bancos em memória) (p. 58–59).
- **Kappa** trata tudo como *stream* de eventos <mark style="background:#fff88f">num único caminho</mark>, sobre **logs imutáveis**; o reprocessamento se faz pelo <mark style="background:#fff88f">**replay** do fluxo</mark> (p. 60).
- **Arquitetura IoT:** orientada a eventos, com dispositivos de borda, gateways, ingestão e processamento em tempo real (p. 61).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Arquiteturas de processamento — Lambda × Kappa]]: o caminho quente e o frio, já na nota.
> - [[P2 - Fluência de Dados BD#Kafka]]: exemplo de ingestão de mensagens em tempo real.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 19)
> - **FGV, SEFAZ-AM 2022 → só a I certa (as arquiteturas suportam lote, tempo real, exploração interativa e ML); a II descreve a Lambda chamando-a de Kappa; a III inverte as duas (gab. A) (p. 86).**
> - FGV, CVM 2024 → processar negociações como sequência de eventos no tempo, agrupando e filtrando à medida que chegam = *Streaming Processor* (gab. D) (p. 71).
> - FGV, TCE-PA 2024 → fluxo produz visão aproximada e o lote a corrige depois = Lambda (gab. B) (p. 72).
> - FGV, TJ-MT 2024 → a camada de processamento transforma e analisa os dados com algoritmos para as outras camadas (gab. C) (p. 73).

### Evolução do armazenamento
- [ ] status [dom:: 0] [peso:: 2]

| Período | Repositório | Característica | Objetivo |
| --- | --- | --- | --- |
| 1960–1980 | arquivos planos | sem padronização nem metadados | registro operacional |
| 1970–1990 | SGBD relacional | SQL e ACID | OLTP |
| 1990–2005 | Data Warehouse | integrado, limpo, historizado, via ETL | BI corporativo |
| 1995–2005 | Data Mart | subconjunto temático do DW | análise departamental |
| 2000–2010 | ODS | integrado, atualização frequente, <mark>pouca história</mark> | visão operacional quase em tempo real |
| 2010–2018 | Data Lake | dados brutos de todo tipo; Hadoop/HDFS; *schema-on-read* | Big Data e ML |
| 2018+ | Data Lakehouse | governança do DW + flexibilidade do lake; tabelas ACID e versionamento | BI e ML no mesmo ambiente |
| 2019+ | Data Mesh | descentralizado: cada domínio trata dados como produto | escala organizacional |

*(Estratégia RFB · Big Data, p. 62–63)*

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Definições e Funções de Data Warehouse e Data Mart]]: DW, DM e Data Lake comparados.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 19)
> - FGV, TCE-PA 2024 → a arquitetura que mais se assemelha ao Big Data é o data lake (gab. E) (p. 72).

### Big Data Analytics, BI e perfis
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

**Big Data Analytics** examina grandes volumes de dados estruturados e não estruturados para achar padrões, tendências e correlações, com estatística, machine learning e mineração; vai além do BI tradicional ao prever comportamentos e detectar anomalias *(Estratégia RFB · Big Data, p. 63)*. Os quatro tipos de análise (descritiva, diagnóstica, preditiva, prescritiva) estão em [[#- Business Intelligence e Analytics]]; o PDF dá como exemplo de **prescritiva** prever as **consequências** de um acontecimento, não só o acontecimento (p. 64).

| Critério | BI | Big Data Analytics | Data Mining |
| --- | --- | --- | --- |
| Objetivo | decisão com dados históricos consolidados | explorar grandes volumes diversos | descobrir padrões ocultos |
| Dado | em geral estruturado | estruturado, semi e não estruturado | principalmente estruturado |
| Foco | descritivo e diagnóstico | <mark>preditivo e prescritivo</mark> | exploratório e preditivo |
| Ferramentas | Power BI, Tableau, Excel | Hadoop, Spark, NoSQL, Python, R, nuvem | Weka, RapidMiner, Python, R |
| Usuário | gestores e analistas de negócio | cientistas e engenheiros de dados | cientistas e analistas especializados |

*(p. 65)*

| Perfil | Faz |
| --- | --- |
| **Cientista de dados** | modelos preditivos, ML, estatística |
| **Engenheiro de dados** | pipelines, armazenamento, ETL (Hadoop, Spark, Redshift, BigQuery) |
| **Arquiteto de soluções** | <mark>define infraestrutura, padrões e frameworks</mark> do projeto |
| **Analista de dados** | relatórios e dashboards |
| **Minerador de dados** | padrões ocultos com estatística e ML |
| **DBA** | gerencia bancos, otimiza consultas, segurança e disponibilidade |
| **Analista de negócios** | traduz dados em estratégia |

*(p. 66)*

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Ciência de dados: análises, processo e papéis]]: os quatro tipos de análise e os papéis vistos pela ciência de dados.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 19)
> - **FGV, SEFAZ-RS 2025 → quem define padrões, frameworks e protocolos e dimensiona CPU, storage e licenças é o arquiteto de soluções (gab. B) (p. 70).**
> - FGV, CNU 2025 → usar padrões já identificados para planejar postagens futuras e sugerir ações = análise prescritiva (gab. A) (p. 69).

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q50 (gab. B · oficial, definitivo)
> **Trecho usado:** "Arquiteto de soluções | define infraestrutura, padrões e frameworks do projeto |"
> **Como cobrou:** Big Data — papel do Arquiteto de Soluções — Trocar arquiteto de soluções por minerador de dados ou analista de negócios; a certa é "(B) arquiteto de soluções."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q50]]

### Serviços de Big Data na nuvem
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

Os provedores de nuvem oferecem serviços gerenciados para cada etapa do Big Data *(Estratégia RFB · Plataformas de nuvem para Big Data, p. 39–41)*:

| Etapa | AWS | Azure |
| --- | --- | --- |
| Armazenamento / data lake | **S3** (objetos), Lake Formation | **Blob Storage** (objetos), **Data Lake Storage (ADLS)** |
| Processamento distribuído | **EMR** (Hadoop, Spark, Hive, Presto) | **HDInsight** (Hadoop, Spark, Hive, HBase, Kafka), Databricks |
| ETL / integração | Glue (*serverless*), Glue Data Catalog | Data Factory |
| Consulta e DW analítico | **Athena** (SQL *serverless* direto no S3), Redshift (DW MPP) | Synapse Analytics (DW MPP + Spark + SQL) |
| Streaming | **Kinesis**, MSK (Kafka gerenciado) | Event Hubs, IoT Hub |
| Outros | — | Cosmos DB (multimodelo, 5 níveis de consistência), Machine Learning, Power BI, Purview (governança) |

O Google Cloud não tem seção no PDF; os serviços dele aparecem só na questão da RFB: Cloud Storage, DataProc, BigQuery e Pub/Sub.

> [!tip]- Lupa: a exceção nos serviços de nuvem
> **A ideia em uma frase:** serviço de Big Data <mark style="background:#fff88f">trabalha o dado</mark> (guardar, processar, consultar, transmitir); serviço de hospedar aplicação não é de Big Data.
>
> **O passo a passo:** classifique cada trio pela etapa.
>
> ```text
> BIG DATA
> ├─ armazenamento
> │    S3, Blob, Cloud Storage
> ├─ processamento
> │    EMR, HDInsight, DataProc
> ├─ análise
> │    Athena, BigQuery
> └─ streaming
>      Kinesis, Pub/Sub
>
> A EXCEÇÃO: PaaS de uso geral
> └─ só implanta e executa aplicações
>      Elastic Beanstalk, App Service,
>      App Engine
> ```
>
> **O erro clássico:** marcar o streaming como exceção por achar que tempo real não é Big Data; <mark style="background:rgba(255,0,0,0.25)">a velocidade é um dos Vs</mark>.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]]: IaaS, PaaS e SaaS; App Engine e congêneres são PaaS.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q74 (gab. E · definitivo)
> **Trecho usado:** a tabela "Etapa | AWS | Azure" (S3/Blob, EMR/HDInsight, Athena, Kinesis) e a lupa "o trio que só implanta e executa aplicações (Elastic Beanstalk, App Service, App Engine) é PaaS de uso geral"
> **Como cobrou:** exceção — quatro trios eram serviços de Big Data (armazenamento, processamento, análise, streaming); a certa é "(E) Aplicações: AWS Elastic Beanstalk, Azure App Service e Google App Engine".
> **Lastro:** Estratégia RFB · Plataformas de nuvem para Big Data, p. 39–41 e 48 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q74]]

## - Business Intelligence e Analytics
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**A ideia em uma frase:** BI <mark style="background:#fff88f">transforma dados em informação para decidir</mark>; as análises de dados vão de "o que aconteceu?" até "o que devemos fazer?".

<mark class="prova" style="background:rgba(0,170,170,0.28)">Conjunto de ferramentas, processos e aplicações que, a partir de um repositório de dados, extrai e apresenta informações úteis para suporte à análise e à tomada de decisão em ambientes organizacionais.</mark>

Via ferramentas como **OLAP**, transforma dados em relatórios, dashboards e análises que subsidiam decisão gerencial. Uma das qualidades centrais do BI atual é o **acesso interativo** aos dados — o usuário manipula os dados conforme a necessidade de análise, com painéis dinâmicos, filtros e análises multidimensionais (OLAP) em tempo real.

O Gartner define Data and Analytics (D&A) como a forma como as organizações gerenciam e analisam dados para melhorar a tomada de decisão, otimizar processos e identificar novos desafios e oportunidades de negócio. Ferramentas como Qlik e Alteryx transformam dados brutos em informação estratégica para essa tomada de decisão.

**Tipos de Análise de Dados** — quatro níveis, em ordem crescente de complexidade e de valor estratégico:

| Tipo | Pergunta-chave | Foco | Exemplo |
| --- | --- | --- | --- |
| Descritiva | O que aconteceu? | Dados históricos | Relatório de vendas do ano passado |
| Diagnóstica | Por que isso aconteceu? | Causas e correlações | Análise do motivo de queda nas vendas |
| Preditiva | O que pode acontecer? | Previsão de eventos futuros | Estimar o lucro do próximo trimestre |
| Prescritiva | O que devemos fazer? | Recomendações e ações | Planejar estratégias para aumentar vendas |

⚠️ **BI ≠ Data Lake.** Armazenamento de dados brutos num repositório centralizado é [[#- Definições e Funções de Data Warehouse e Data Mart\|Data Lake]], não BI.

⚠️ **Criptografia de dados confidenciais não é ferramenta de BI** — é campo de segurança da informação e governança de dados, sem relação direta com as ferramentas de Business Intelligence.

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q59 (gab. B · oficial)
> **Trecho usado:** "Prescritiva | O que devemos fazer? | Recomendações e ações"
> **Como cobrou:** conceito — análise prescritiva recomenda melhor solução/plano de ação com modelos matemáticos e estatísticos
> **Lastro:** PDF p. 13 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q59]]

> [!tip]- Lupa de prova: Quatro tipos de análise — prescritiva
> **O padrão:** ATRFB 2023 Q59, definição de análise prescritiva; esta regra só apareceu aqui até agora (padrão de 1 prova, não confirmado). Guarulhos 2026 Q28 cobrou BI e Analytics em verdadeiro ou falso.
>
> **A armadilha:** confundir diagnóstica ('causas subjacentes', C) ou preditiva ('o que vai acontecer') com prescritiva (<mark style="background:rgba(255,0,0,0.25)">'o que fazer'</mark>).
>
> **Como resolver:**
>
> ```text
> Descritiva   → o que houve
> Diagnóstica  → por que houve
> Preditiva    → o que virá
> Prescritiva  → recomendar a melhor
>                ação/solução
> ```
>
> Na prescritiva, a marca é <mark style="background:#fff88f">**recomendar**</mark>.

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q28 (gab. E · preliminar)
> **Trecho usado:** "Conjunto de ferramentas, processos e aplicações que … extrai e apresenta informações úteis para suporte à análise e à tomada de decisão"
> **Como cobrou:** conceito — V/F: "O Business Intelligence (BI) reúne processos e ferramentas que convertem dados em informações para apoiar a tomada de decisão gerencial" é verdadeira; o item falso é "O termo Analytics designa a produção de relatórios sobre eventos passados, deixando de abranger as análises preditivas de comportamento futuro" (a tabela de Tipos de Análise, acima, traz os quatro níveis). A certa é "(E) V, F, V, F"; as alternativas (C) e (E) vêm idênticas no caderno.
> **Lastro:** PDF p. 11 · Q28

> [!tip]- Lupa de prova: Analytics não é só relatório do passado
> **O padrão:** a prova reduziu Analytics à análise descritiva e a banca esperava que o candidato reconhecesse a frase como falsa. (padrão de 1 prova, não confirmado)
>
> **A armadilha:** "O termo Analytics designa a produção de relatórios sobre eventos passados, deixando de abranger as análises preditivas de comportamento futuro": a frase <mark style="background:rgba(255,0,0,0.25)">corta os tipos preditivo e prescritivo</mark>.
>
> **Como resolver:** a nota traz quatro níveis de análise.
>
> ```text
> descritiva   → o que aconteceu
> diagnóstica  → por que aconteceu
> preditiva    → o que pode acontecer
> prescritiva  → o que devemos fazer
> ```
>
> <mark style="background:#fff88f">A descritiva é só o primeiro</mark>; frase que limita Analytics a ela é falsa.

### Componentes, capacidades e práticas de BI
- [ ] status [dom:: 0] [peso:: 2]

O PDF reúne várias definições de BI com as mesmas palavras-chave: **processo** de coleta, organização, análise e monitoração de dados; **cruzar informações de diferentes bancos**; técnicas e ferramentas para **subsidiar a decisão** *(Estratégia RFB · BI e DW, p. 87–88)*.

**Capacidades (Sabherwal e Becerra-Fernandez):** a jornada vai da **memória organizacional** (dados históricos internos) à **integração** (padronizar, limpar, cruzar), à **criação de insights** (padrões, causa e efeito, previsão) e à **apresentação** (dashboards, relatórios, alertas); o ciclo é **cíclico**, porque o usuário devolve perguntas ao sistema (p. 18–19).

| Componente (Turban) | O que é |
| --- | --- |
| **Data Warehouse** | repositório com os dados-fonte, preparado para apoiar a decisão |
| **Análise de negócios** | ferramentas para manipular, minerar e analisar os dados, relatórios e consultas sob demanda |
| **BPM** (*business performance management*) | liga métricas ao desempenho real e compara com as metas (ex.: *Balanced Scorecard*) |
| **Interface de usuário** | dashboards, painéis, portais, *cockpits*: visão rápida da saúde da organização |

*(p. 90)*

- **Fontes:** CRM/ERP, sistemas legados, bancos de dados, dados web (XML/JSON), planilhas, dados externos (p. 92).
- **<mark style="background:#fff88f">Ferramentas de consumo</mark>:** data mining, text mining, OLAP (*slice*, *dice*, *drill-down*), dashboards interativos, planilhas, relatórios gerenciais (p. 94–95).
- **Metadados** descrevem os dados e facilitam entender, localizar e usar; **KPIs** definidos para o projeto são prática fundamental; no mapeamento de fontes, <mark>coletar tudo sem filtro de qualidade e relevância é prática não recomendada</mark> (p. 149–154, nas questões comentadas).
- **Análise exploratória** é o 5º tipo do PDF: exploração detalhada para achar <mark style="background:#fff88f">padrões, tendências e relações ocultas</mark>, com histogramas e *scatter plots* (p. 89).

O **processo de BI** segue esse fluxo: **Data Sources** (ERP, CRM, planilhas, APIs — lógica OLTP) → **ETL** → **Data Warehouse** (ou EDW) → ferramentas de consulta, relatório e visualização.

⚠️ **BI clássico só faz análise descritiva e diagnóstica** ("o que aconteceu" e "por que aconteceu") — análise preditiva e prescritiva pertencem, a rigor, a Business Analytics, Data Science ou Analytics Avançado. Na prática, porém, ferramentas de BI (Power BI, Tableau, Qlik Sense) já embarcam funções preditivas simples.

**BI 3.0** é a fase que incorpora inteligência artificial para automatizar a tomada de decisão em tempo real.

O **dashboard** organiza a informação em três camadas: **monitoramento** (visão em tempo real), **análise** (exploração para gerar insight) e **gerenciamento** (apoio à decisão).

Em BI, vale a tríade: <mark class="prova" style="background:rgba(0,170,170,0.28)">**dado** (registro bruto) → **informação** (dado organizado)</mark> → **conhecimento** (valor gerado a partir da informação, para apoiar a decisão).

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q27 (gab. B · preliminar)
> **Trecho usado:** "Em BI, vale a tríade: dado (registro bruto) → informação (dado organizado) → conhecimento (valor gerado a partir da informação, para apoiar a decisão)."
> **Como cobrou:** troca de termo — a errada E inverte os conceitos: "A informação corresponde ao registro bruto captado da realidade, ao passo que o dado é o produto de sua interpretação"; a A põe o conhecimento antes da informação. A certa (B) diz que o dado é registro bruto, e a informação resulta de significado e contexto.
> **Lastro:** PDF p. 11 · Q27

| Análise | Pergunta | Técnicas típicas |
| --- | --- | --- |
| **Descritiva** | "O que aconteceu / está acontecendo?" | BI tradicional, gráficos de pizza e barras |
| **Diagnóstica** | "Por que aconteceu?" | detalhamento, descoberta de dados, mineração, correlações; investigação de causa-raiz |
| **Preditiva** | "O que vai acontecer?" | estatística, mineração e *machine learning*, probabilidades |
| **Prescritiva** | "O que deve ser feito?" | simulação, redes neurais, mecanismos de recomendação, heurísticas |
| **Exploratória** | padrões, tendências e relações ocultas; formular hipóteses | histogramas, *scatter plots* |
| **Explanatória** | relações de causa e efeito entre variáveis | modelos estatísticos, como regressão |

*(Estratégia, BI e DW, p. 11-19, 97)*

⚠️ O PDF lista os seis tipos no capítulo de BI. No rigor, preditiva e prescritiva são de *analytics* avançado.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Big Data Analytics, BI e perfis]]: BI × Big Data Analytics × Data Mining.
> - [[P2 - Fluência de Dados BD#- OLAP e suas diferenças com OLTP]]: a ferramenta de análise multidimensional do BI.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 17)
> - **FGV, RFB 2023 (Analista-Tributário) → a análise prescritiva usa modelos matemáticos e estatísticos para identificar a melhor solução para um problema (gab. B) (p. 158).**
> - **FGV, SEFAZ-AM 2022 → componentes do BI: data warehouse, análise de negócio, BPM e interfaces do usuário (gab. D) (p. 23).**
> - **FGV, SEFAZ-PR 2025 (Auditor Fiscal) → BI: V gera consultas que alimentam relatórios; F "local central para dados brutos" (é data lake); V acesso interativo aos dados; F criptografia de dados confidenciais (gab. C, V–F–V–F) (p. 119).**
> - **FGV, SMF Cuiabá 2024 (Auditor Fiscal) → V dashboards agrupam informações numa tela; F "DW não pode ser hospedado por terceiro"; V BI transforma dados em informação para decisão (gab. D, V–F–V) (p. 152).**
> - FGV, EPE 2024 → preditiva, prescritiva, descritiva e diagnóstica (*drill-down*, correlações) na ordem dada (gab. D, 3–4–1–2) (p. 132).
> - FGV, TCE-RR 2025 → BI para visualizações em tempo real, SQL para consultas em grandes bancos e Excel para análises locais: as três certas (gab. E) (p. 117).
> - FGV, TCE-PA 2024 → certas I (BI acha tendências e anomalias para auditoria) e III (dashboards e DW centralizado); errada II (DW permite "modificação de dados") (gab. C) (p. 153).
> - FGV, São José dos Campos 2024 (Analista) → DW e BI: as três afirmativas certas (fornecer dados integrados; apoiar a decisão; contexto histórico com metadados) (gab. E) (p. 154).
> - FGV, DATAPREV 2024 → metadados descrevem os dados e facilitam compreensão, localização e uso (gab. B) (p. 154).
> - FGV, DATAPREV 2024 → prática fundamental: metas e KPIs específicos para o projeto de BI (gab. A) (p. 149).
> - FGV, DATAPREV 2024 → não recomendado: coletar de todas as fontes sem discriminação, mesmo inconsistentes ou irrelevantes (gab. C) (p. 150).
> - FGV, DATAPREV 2024 → vantagem do dashboard interativo: visualizar e interpretar grandes volumes em tempo real (gab. A) (p. 156).
> - FGV, TRF-1 2024 → painéis com métricas, indicadores e séries temporais = dashboard (gab. B) (p. 148).
> - FGV, TRT-13 2022 → 1 BI, 2 DW (repositório central), 3 OLAP (interface, não armazenamento) (gab. E) (p. 169).

## - Definições e Funções de Data Warehouse e Data Mart
- [ ] status [dom:: 2] [peso:: 3]

- **Data Warehouse (DW — definição clássica de Bill Inmon):** <mark style="background:#fff88f">repositório centralizado de dados corporativos para apoio à decisão</mark>, definido por **4 características obrigatórias** (decorar para FCC/CEBRASPE):
  1. **Orientado a assuntos (*subject-oriented*):** organizado por temas de negócio (ex.: arrecadação, contribuinte, fiscalização), não por sistemas operacionais.
  2. **Integrado (*integrated*):** consolida dados de múltiplas fontes com padrões, códigos e formatos unificados (via ETL).
  3. **Variante no tempo (*time-variant*):** guarda séries **históricas** longas (anos), sempre associadas a uma dimensão de tempo.
  4. **Não volátil (*non-volatile*):** dados são **carregados e consultados**, não sobrescritos nem excluídos em operações rotineiras (só carga e leitura).
- **Data Mart (DM):** subconjunto do Data Warehouse focado em <mark style="background:#fff88f">**um único departamento ou área de negócio**</mark> (ex.: DM de ICMS, DM de IPVA) — menor custo e implementação mais rápida.
  - **Abordagem *Top-Down* (Inmon):** constrói primeiro o DW corporativo normalizado (CIF) e dele deriva os Data Marts.
  - **Abordagem *Bottom-Up* (Kimball):** constrói primeiro os Data Marts dimensionais (com dimensões conformes) que, integrados, formam o DW.
- **Data Lake** é um repositório centralizado que armazena **todos os tipos de dados** — estruturados, semiestruturados e não estruturados — geralmente em sua forma bruta/original <mark style="background:rgba(255,0,0,0.25)">(*schema-on-read*, enquanto o DW usa *schema-on-write*)</mark>.

| Critério | Data Warehouse (DW) | Data Mart (DM) | Data Lake |
| --- | --- | --- | --- |
| **Escopo** | Corporativo (toda a organização) | Departamental / área específica | Corporativo (dados brutos e variados) |
| **Tipo de dado** | Estruturado e tratado | Estruturado e tratado | Estruturado, semiestruturado e não estruturado |
| **Esquema** | *Schema-on-write* (definido antes da carga) | *Schema-on-write* | *Schema-on-read* (definido na leitura/análise) |
| **Fluxo típico** | ETL | ETL (ou derivado do DW) | ELT |

⚠️ Não é necessário usar plataformas diferentes para cada tipo de dado — um dos principais benefícios do Data Lake é justamente centralizar volumes variados (logs de servidor, vídeos, CSV, dados de sensores) para processamento e análise posteriores. Tecnologias típicas: Hadoop, Amazon S3, Azure Data Lake.

### Tipos de DW e Data Mart, Kimball × Inmon
- [ ] status [dom:: 0] [peso:: 2]

| Autor | Definição de DW |
| --- | --- |
| **Inmon** | coleção de dados <mark>orientados por assunto, integrados, variáveis com o tempo e não voláteis</mark>, para apoiar a decisão |
| **Kimball** | conjunto de ferramentas e técnicas de projeto que permite planejar e construir um DW |
| **Arun Sen** | banco para suporte à decisão, com dados históricos sumarizados e consolidados |
| **Laudon** | banco com ferramentas de consulta e relatório que guarda dados atuais e históricos de vários sistemas |

*(Estratégia RFB · BI e DW, p. 99)*

- **Não volátil:** o dado inserido <mark style="background:rgba(255,0,0,0.25)">**não é apagado nem atualizado**</mark>; cargas periódicas acrescentam, sem mudar o que já estava. **Variante no tempo:** o dado é posicionado no tempo e <mark style="background:#fff88f">guarda histórico</mark> (p. 47–52).

| Critério | OLTP (transacional) | OLAP / DW (informacional) |
| --- | --- | --- |
| Finalidade | operação do dia a dia | análise e decisão |
| Organização | por **aplicação** ou processo | por **assunto** do negócio |
| Dados | atuais, detalhados, dinâmicos | históricos, sumarizados, integrados |
| Modelo | relacional normalizado (3FN) | dimensional desnormalizado |
| Atualização | CRUD frequente | carga em lote (ETL/ELT), sem UPDATE direto |
| Acesso | transações curtas e repetitivas | consultas complexas e agregações |
| Usuários | operadores e sistemas | gestores e analistas |
| Tempo de resposta | milissegundos a menos de 1 segundo | segundos a minutos, conforme a complexidade |

*(p. 98)*

**Ecossistema do DW (p. 53–57):**
- **EDW** (*Enterprise Data Warehouse*): repositório central de toda a empresa, "fonte única da verdade".
- **ODS** (*Operational Data Store*): ponte entre o OLTP e o DW; dados operacionais integrados, atualizados com frequência (quase tempo real), <mark>pouco histórico</mark>; apoio tático e operacional.
- **Data Mart**: subconjunto focado num departamento ou área.

| Data Mart | Origem | Abordagem |
| --- | --- | --- |
| **Dependente** | extraído do EDW (dados já integrados) | top-down (Inmon) |
| **Independente** | direto dos sistemas OLTP; risco de "ilhas de informação" | bottom-up (Kimball) |
| **Híbrido** | do DW e de outras fontes | intermediário |

*(p. 101)*

| Critério | Kimball (bottom-up) | Inmon (top-down) |
| --- | --- | --- |
| Começa por | Data Marts, depois integra | EDW corporativo |
| Modelagem | dimensional, desnormalizada | relacional normalizada (3FN) |
| Investimento inicial | menor, resultado mais rápido | maior, resultado mais lento |
| Consultas | nos Data Marts | no EDW ou nos DMs dependentes |

*(p. 103)* Para os Data Marts de Kimball não virarem ilhas, ele propõe o **barramento** (*bus architecture*): <mark>dimensões conformadas</mark>, padronizadas e compartilhadas entre os DMs (p. 59–60).

- **ODS:** pode permitir atualização direta (insert/update/delete), ao contrário do DW.
- **Data mart híbrido** *(p. 110)*: além do dependente (Inmon) e do independente (Kimball), há o **híbrido**, que recebe dados <mark style="background:#fff88f">tanto do DW quanto das fontes transacionais</mark>; é mais consistente que o independente, permite evolução gradual para um EDW e exige governança forte (risco de duplicidade).

> [!tip]- Lupa: Data Mart dependente × independente (Inmon × Kimball)
> **A ideia em uma frase:** a banca cobra <mark style="background:#fff88f">quem defende cada abordagem e a direção do fluxo de dados</mark>.
>
> **O passo a passo:**
>
> ```text
> DEPENDENTE (Top-Down, Bill Inmon)
> EDW ──→ Data Mart
> o Data Mart nasce depois do EDW
>
> INDEPENDENTE (Bottom-Up, Ralph Kimball)
> sistemas transacionais ──→ Data Mart
> sem depender de um DW central
>
> HÍBRIDO
> DW ──────────────────┬──→ Data Mart
> fontes operacionais ─┘
> ```
>
> - **Dependente:** puxa dados já integrados e limpos do EDW. Dá mais governança, mas <span class="g-cond">exige que o EDW já exista</span>.
> - **Independente:** implantação mais rápida, mas com risco de inconsistência entre Data Marts e de "ilhas de informação" (data silos). Para evitar isso, Kimball propõe dimensões conformadas, compartilhadas entre os Data Marts.
>
> **O erro clássico:**
> - trocar a autoria (dizer que Kimball defende o Top-Down ou Inmon o Bottom-Up);
> - afirmar que o modelo independente sempre é pior: ele só <mark style="background:rgba(255,0,0,0.25)">troca governança por velocidade de implantação</mark>.

> [!tip]- Lupa: qual propriedade do Inmon
> **A ideia em uma frase:** cada uma das quatro propriedades responde a uma pergunta diferente, e <mark style="background:#fff88f">a FGV dá a descrição para você achar o nome</mark>.
>
> **O passo a passo:**
>
> | Descrição | Propriedade |
> | --- | --- |
> | "organizado por temas de análise, não por aplicação" | **orientado por assunto** |
> | "formato consistente, resolve conflitos de nomes e unidades" | **integrado** |
> | "foco na mudança ao longo do tempo, histórico, posicionado no tempo" | <mark style="background:rgba(255,0,0,0.25)">**variante no tempo**</mark> |
> | "uma vez inserido, não muda, não é apagado nem atualizado" | **não volátil** |
>
> **O erro clássico:**
> - pôr "posicionar no tempo" na não volatilidade;
> - dizer que o DW é mais volátil que o banco transacional.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- OLAP e suas diferenças com OLTP]]: OLTP × OLAP e as operações no cubo.
> - [[P2 - Fluência de Dados BD#Evolução do armazenamento]]: ODS, DW e DM na linha do tempo.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 17)
> - **FGV, São José dos Campos 2024 (Auditor Tributário) → variante no tempo, integrado, não volátil e orientado por assunto, na ordem dada (gab. C, 4–2–3–1) (p. 126).**
> - FGV, TCE-RR 2025 → não volatilidade: o dado inserido não será apagado nem atualizado (gab. D) (p. 48).
> - FGV, CGE-SC 2023 → transacional é orientado à aplicação de negócio; DW, ao assunto de análise (gab. A) (p. 46).
> - FGV, CGE-SC 2023 → redundância não é problema no modelo dimensional (estrela), pois a normalização não é relevante entre fatos e dimensões (gab. C) (p. 164).
> - FGV, MP-AL 2018 → tabelas do DW não plenamente normalizadas são admitidas porque simplificam as consultas e melhoram o tempo de resposta (gab. E) (p. 172).
> - FGV, MPU 2025 → esquema estrela desnormalizado alimentando cubo OLAP = Data Mart (gab. C) (p. 124).
> - FGV, CVM 2024 → padronizar e compartilhar dimensões comuns entre Data Marts = arquitetura e matriz de barramento (gab. E) (p. 157).
> - FGV, ALE-MA 2023 → só a II certa: Data Mart é focado num subconjunto de setores (gab. B) (p. 161).
> - FGV, EBSERH 2025 → F: o DW não usa "algoritmos de associação" (isso é mineração); V: DW agregado torna a mineração mais eficiente; V: em bases muito grandes, a mineração depende antes de um DW (gab. B, F–V–V) (p. 128).
> - FGV, CM Fortaleza 2024 → função do DW: integrar e armazenar grandes volumes de diversas fontes para a decisão (gab. B) (p. 129).
> - FGV, ALEP 2024 → o que diferencia o DW do OLTP: dimensões e níveis de agregação ilimitados (gab. A) (p. 130).
> - FGV, AL-TO 2024 → o DW tem a dimensão temporal (gab. B) (p. 131).
> - FGV, TJ-MS 2024 → componente orientado a assunto, integrado, variante no tempo e não volátil = data warehouse (gab. C) (p. 133).
> - FGV, EPE 2024 → DWs são otimizados para relatórios de dados estruturados de diversas fontes (gab. E) (p. 135).
> - FGV, TRF-1 2024 → banco centralizado, orientado a assunto, não volátil e histórico = Data Warehouse (gab. D) (p. 136).
> - FGV, MACAEPREV 2024 → consistência ao longo do tempo: versionamento e controle de alterações (*historical versioning*) (gab. E) (p. 137).
> - FGV, CGE-SC 2023 → componentes do DW: sistemas de origem, ETL, o próprio DW e aplicações de *front-end* (gab. E, todos) (p. 160).
> - FGV, TJ-RN 2023 → banco analítico orientado a assunto, não volátil e histórico = Data Warehouse (gab. E) (p. 165).
> - FGV, COMPESA 2018 → só a I certa (facilita a decisão); erradas: "mais voláteis que o transacional" e "modelo QBE" (gab. A) (p. 171).

### Data Lake, Lakehouse e Data Mesh
- [ ] status [dom:: 0] [peso:: 2] [prova:: 2]

| Critério | Data Warehouse | Data Lake | Data Lakehouse |
| --- | --- | --- | --- |
| Dados | estruturados | todos os tipos | todos os tipos |
| Esquema | *schema-on-write* | *schema-on-read* | na leitura ou na escrita |
| Transações ACID | sim | não | <mark>sim</mark> |
| Governança | alta | baixa sem controle | alta |
| ML/IA | limitado | excelente | excelente |
| BI | excelente | limitado | excelente |
| Custo | alto | baixo | médio |

*(Estratégia RFB · BI e DW, p. 108–110)*

- **Data Lake:** repositório central de dados **brutos**, no formato original, <mark style="background:#fff88f">sem modelagem prévia</mark>; ingestão rápida (ELT); usuários típicos são cientistas e engenheiros de dados (p. 106–108).
- **Data Lakehouse:** une a <mark style="background:#fff88f">flexibilidade do lake com a governança e o desempenho do DW</mark> numa plataforma só: menos redundância (o dado não é copiado do lake para o DW), SQL de alto desempenho sobre dados brutos, BI e ML no mesmo lugar, formatos como Parquet, JSON, Avro (p. 108–109).
- **Data Mesh:** gestão **descentralizada**; <mark style="background:#fff88f">cada domínio de negócio é produtor</mark> e trata os dados como **produto** (*data products*); <mark style="background:#fff88f">governança **federada**</mark> (p. 111–112).

O Data Lake adota <mark class="prova" style="background:rgba(0,170,170,0.28)">**schema-on-read**: os dados entram brutos e só são estruturados quando alguém precisa usá-los</mark>. O Data Warehouse, ao contrário, exige **schema-on-write**: <mark style="background:rgba(255,0,0,0.25)">a modelagem vem antes do armazenamento</mark>.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Específicos) · Q6 (gab. E · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q14 (gab. E · preliminar)
> **Trecho usado:** "schema-on-read: os dados entram brutos e só são estruturados quando alguém precisa usá-los. O Data Warehouse, ao contrário, exige schema-on-write: a modelagem vem antes do…"
> **Como cobrou:** conceito — NF-e, EFD, logs e convênios guardados no formato original; a certa é "(E) o armazenamento de dados brutos em múltiplos formatos, aplicando o conceito de schema-on-read no momento da análise"; as erradas descrevem data warehouse e data marts
> **Como cobrou:** conceito — a certa é «(E) Data Lake com schema-on-read para ingestão e retenção de dados brutos multiformato»; o Data Warehouse é schema-on-write
> **Lastro:** PDF p. 2 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Específicos)#Q6]] · PDF p. 4 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q14]]

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q40 (gab. E · preliminar)
> **Trecho usado:** "O Data Lake adota schema-on-read: os dados entram brutos e só são estruturados quando alguém precisa usá-los."
> **Como cobrou:** conceito — afirmativas I, II e III: a II ("armazena dados brutos em múltiplos formatos e posterga a definição do esquema para o momento da leitura") é certa, com a I; a III diz que o Data Lake, "por conter dados já tratados e agregados, dispensa processos de governança" e é errada. A certa é "(E) I e II, apenas".
> **Lastro:** PDF p. 14 · Q40

> [!tip]- Lupa de prova: Data Lake: dado bruto e governança
> **O padrão:** a afirmativa errada dá ao Data Lake o atributo do Data Warehouse (dado tratado) e tira dele a governança. (padrão de 1 prova, não confirmado)
>
> **A armadilha:** "por conter dados já tratados e agregados, dispensa processos de governança". A frase troca <mark style="background:rgba(255,0,0,0.25)">"brutos"</mark> por "tratados e agregados".
>
> **Como resolver:**
>
> ```text
> Data Lake      → schema-on-read,
>                  dados brutos
> Data Warehouse → schema-on-write
>
> Data Lake SEM governança, catalogação,
> controle de acesso e versionamento
>   └─ vira Data Swamp
> ```
>
> <mark style="background:#fff88f">O Data Lake não dispensa governança.</mark>

⚠️ Sem governança, catalogação, controle de acesso e versionamento, o Data Lake vira um **Data Swamp** (pântano de dados): arquivos duplicados, dados desatualizados, sem metadados e sem utilidade prática.

**Arquitetura Medalhão: Bronze, Silver e Gold** *(TI Descomplicada · Infraestrutura Analítica, p. 54–58)*

| Camada | O que guarda | O que se faz nela | Quem usa |
| --- | --- | --- | --- |
| <mark>**Bronze**</mark> | dado **bruto**, o mais próximo da origem; pode ter duplicados e lacunas | só ingestão; preserva o histórico e permite reprocessar | engenheiros de dados |
| <mark>**Silver**</mark> (prata) | dado **limpo**, padronizado e integrado | limpeza, deduplicação, correção de tipos e nulos, junção de fontes | base para outras transformações; em geral não é o consumo final |
| <mark>**Gold**</mark> (ouro) | dado **pronto para consumo** | agregações, métricas e indicadores; pode ter esquema estrela | BI, gestores, relatórios, modelos de ML |

É uma convenção de organização, **não uma tecnologia**; três camadas não é regra absoluta. Cada camada pode ter a sua regra de acesso, qualidade e retenção (p. 56).

> [!tip]- Lupa: qual camada do medalhão?
> **A ideia em uma frase:** <mark style="background:#fff88f">a qualidade sobe a cada camada</mark>: bruto → limpo → pronto.
>
> **O passo a passo:**
>
> ```text
> BRONZE (bruto)
> │  "cópia fiel da origem", "reprocessar"
> ▼
> SILVER (limpo)
> │  "remover duplicados",
> │  "padronizar formatos"
> ▼
> GOLD (pronto)
>    "indicador", "painel", "agregação"
> ```
>
> **O erro clássico:** aceitar <mark style="background:rgba(255,0,0,0.25)">o nome errado</mark> porque a descrição está certa. A FGV (Pref. BH 2024, gab. A, F–F–F) descreveu bem as três camadas e as chamou de "Ouro, Platina e Diamante" (p. 57–58; gabarito impresso no PDF).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#ETL × ELT e staging area]]: a limpeza da Silver é a etapa de transformação.

| Critério | Data Warehouse | Data Lake |
| --- | --- | --- |
| Tratamento dos dados | extraídos, transformados e só então carregados (ETL) | carregados brutos, transformados depois (ELT) |
| Tipo de dados | principalmente estruturados | estruturados, semiestruturados (JSON, XML) e não estruturados (imagem, áudio, vídeo, log) |
| Usuários | analistas de BI, gestores | cientistas e engenheiros de dados, IA/ML |
| Esquema | schema-on-write | schema-on-read |
| Objetivo | relatórios, dashboards, indicadores (KPI) | exploração, Machine Learning, Big Data |

| | Data Warehouse | Data Mart | Data Lake | Data Mesh |
| --- | --- | --- | --- | --- |
| Arquitetura | centralizada e estruturada | subconjunto especializado do DW | centralizada, dados brutos | <mark>descentralizada por domínios</mark> |
| Governança | centralizada e rígida | local, sob as diretrizes do DW | inicialmente flexível | federada |
| Responsabilidade | TI central | equipe departamental | central ou em silos | equipes de domínio |
| Uso ideal | relatórios corporativos e compliance | KPIs por setor | ciência de dados, ML | organizações com muitas áreas produtoras e consumidoras |

*(Estratégia, BI e DW, p. 122-123)*

> [!tip]- Lupa: DW, Lake ou Lakehouse
> **A ideia em uma frase:** DW é dado tratado e estruturado; lake é dado bruto de qualquer tipo; lakehouse é <mark style="background:#fff88f">o lake com ACID e governança</mark>.
>
> **O passo a passo:**
>
> | Pista do enunciado | Resposta |
> | --- | --- |
> | "formato original", "sem esquema pré-definido", "estruturado, semi e não estruturado" | **data lake** |
> | "armazenamento de objetos + atualizações incrementais, exclusões, histórico de tabelas, *rollback*" | **lakehouse** |
> | "orientado a assunto, histórico, relatórios" | **DW** |
> | "domínios, dados como produto, descentralizado" | **data mesh** |
>
> **O erro clássico:**
> - dizer que o lakehouse é anterior ao DW ou que <mark style="background:rgba(255,0,0,0.25)">não tem ACID</mark>;
> - dar ao data lake o *schema-on-write*.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Evolução do armazenamento]]: a linha do tempo até o data mesh.
> - [[P2 - Fluência de Dados BD#Componentes da arquitetura de Big Data]]: o data lake como armazenamento da arquitetura de Big Data.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 17)
> - FGV, TCE-PA 2024 → Lakehouse guarda em armazenamento de objetos e também gerencia atualizações incrementais e exclusões, com histórico de tabelas e *rollback* (gab. D) (p. 79).
> - FGV, TCE-PE 2025 → vantagem do data lake: guardar dados brutos no formato original sem esquema rígido (gab. A) (p. 118).
> - FGV, TCE-PA 2024 → 1 data lake (alternativa aos DWs, dado bruto), 2 data mart (relatórios, camada de apresentação): 1–2–2–1 (gab. A) (p. 134).
> - FGV, CVM 2024 → dados estruturados, semi e não estruturados no formato original = data lake (gab. B) (p. 146).
> - FGV, DATAPREV 2024 → vantagem de IA e ML com data lake: usar todos os tipos de dados, mesmo os crus (gab. D) (p. 147).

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

- **Junção** só une registros de fontes diferentes por um campo-chave (ex.: ID do cliente) — <mark style="background:rgba(255,0,0,0.25)">não é, por si, responsável por criar novos valores</mark> com lógica de negócio.
- **Transformação** é a etapa em que se aplicam as regras de negócio: enriquecer, limpar ou alterar dados para o formato desejado.
- **Derivação** é a técnica específica de aplicar regra de negócio aos dados para obter **novos valores** a partir de valores já existentes.

⚠️ Junção ≠ Derivação — a junção une, a derivação calcula.

#### Carga (Load)

Insere os dados extraídos e transformados no destino final — geralmente um Data Warehouse. O desafio técnico é otimizar a inserção massiva sem estourar a janela de carga disponível.

- **Gerenciamento de índices:** índices <mark style="background:rgba(255,0,0,0.25)">aceleram leitura, mas degradam escrita</mark> — precisam ser atualizados a cada registro inserido. Prática comum: desabilitar ou remover índices antes do *bulk load* e recriá-los depois.
- **Particionamento:** particionar a tabela de fato (ex.: por data) permite <mark style="background:#fff88f">carregar só a partição específica</mark>, ou usar *partition switching* — reduz bloqueio (*locking*) e facilita manutenção sem afetar toda a tabela histórica.

### ETL × ELT e staging area
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

| Etapa | O que faz |
| --- | --- |
| **Seleção** | define o que trazer (tabelas, colunas, período) e sob quais critérios |
| **Extração** | coleta nas fontes: completa, **incremental**, CDC, em lote ou quase em tempo real |
| **Transformação** | limpeza, padronização ("SP" × "São Paulo"), deduplicação, enriquecimento, cálculos, conformidade de chaves |
| **Integração** | consolida as origens num modelo comum (dimensões, códigos, calendários) |
| **Carga** | grava no DW ou no ODS |

*(Estratégia RFB · BI e DW, p. 92)* Depois da carga inicial (todo o histórico), o comum é a **carga incremental**, só do que mudou, identificado por *timestamp*, log de transações ou **CDC** (*Change Data Capture*).

A **staging area** é a <mark>zona de trabalho temporária</mark>, acessível só à equipe técnica, onde os dados ficam durante a extração e a transformação; ali se limpa, consolida e agrega (p. 92). **Latência**, no ETL, é o tempo entre o dado ser gerado na origem e estar disponível no destino (p. 161, na questão comentada).

| Critério | ETL | ELT |
| --- | --- | --- |
| Ordem | extrai → transforma → carrega | extrai → <mark>carrega → transforma</mark> |
| Onde transforma | fora do destino (staging) | dentro do DW ou data lake, com MPP na nuvem |
| Dados guardados | só os escolhidos; o resto é descartado | tudo, bruto (*schema-on-read*) |
| Destino típico | data warehouse | data lake ou lakehouse |
| Origem pensada | bancos relacionais e legados | grandes volumes na nuvem, estruturados ou não |
| Dados sensíveis | mais seguro: anonimiza antes de carregar | exige cuidado: carrega bruto |
| Custo | mais caro e menos escalável | mais econômico em escala |

*(p. 105–106)*

O ETL é considerado uma das etapas mais críticas e demoradas de um projeto de Data Warehouse: estima-se que **70% a 80%** do esforço total do projeto esteja no ETL, e que cerca de **60%** do esforço do próprio ETL esteja só na **extração** — os dados vêm espalhados em sistemas, planilhas, APIs e bancos legados, cada um exigindo captura e conversão diferentes.

No **ELT**, a ordem é Extrair → Carregar → **Transformar**: os dados brutos vão primeiro para o repositório e são transformados dentro dele, sob demanda.

- <mark style="background:rgba(255,0,0,0.25)">**ELT não substitui ETL:**</mark> convivem em arquiteturas híbridas (ETL para dados críticos ou legados, ELT para Big Data em nuvem). Sem governança, o ELT pode virar *data swamp*.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q20 (gab. A · preliminar)
> **Trecho usado:** "No ELT, a ordem é Extrair → Carregar → Transformar"
> **Como cobrou:** conceito — a certa é «(A) ELT, pois a carga ocorre primeiro e a transformação é posterior conforme necessidade»
> **Lastro:** PDF p. 4 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q20]]

> [!tip]- Lupa: ETL × ELT, o que a banca troca
> **A ideia em uma frase:** a diferença é <mark style="background:#fff88f">**onde** e **quando** se transforma</mark>: no ETL, antes de carregar; no ELT, depois, dentro do destino.
>
> ```text
> ETL
> TRANSFORMA ──→ carrega no destino
> (no trânsito, em área de preparação)
>
> ELT
> carrega bruto ──→ TRANSFORMA
> (direto no destino, conforme necessário)
> ```
>
> **O passo a passo:**
> 1. "Transforma no trânsito", "área de preparação": **ETL**.
> 2. "Carrega bruto direto no destino e transforma conforme necessário": **ELT**.
> 3. Destino data lake, grandes volumes na nuvem: <mark style="background:rgba(255,0,0,0.25)">**ELT**</mark>.
> 4. "ELT é mais eficiente com pouco volume e processamento fora do destino" é **falso**.
>
> **O erro clássico:**
> - trocar as descrições (a FGV pôs a definição do ELT com o nome ETL e vice-versa);
> - dizer que a staging area é usada na carga.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Pipeline de dados]]: ETL/ELT como uma das etapas do pipeline.
> - [[P2 - Fluência de Dados BD#Data Lake, Lakehouse e Data Mesh]]: o destino típico do ELT.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 17)
> - **FGV, SEFAZ-PR 2025 (Auditor Fiscal) → objetivo da transformação: converter dados de um formato ou estrutura para outro, para análise ou uso em outros sistemas (gab. B) (p. 116).**
> - FGV, São José dos Campos 2024 (Analista) → F–F–V: o 1º item descreve o ETL como ELT; o 2º descreve o ELT como ETL; certo que no ELT o destino costuma ser data lake (gab. B) (p. 138).
> - FGV, DATAPREV 2024 → incorreta: "ELT é mais eficiente com pouco volume e processamento fora do destino" (gab. D) (p. 144).
> - FGV, SEDUC-SP 2025 → ETL serve para mover, padronizar e integrar dados de várias fontes antes de carregar no repositório analítico (gab. C) (p. 29).
> - FGV, TJ-AP 2024 → componente que guarda os dados temporariamente durante a transformação = stage area (gab. C) (p. 32).
> - FGV, TJ-MS 2024 → armazenamento temporário para transformar dados de diversas fontes = staging area (gab. C) (p. 139).
> - FGV, TJ-SE 2023 → área acessível só aos desenvolvedores, temporária, entre extração e carga = stage area (gab. C) (p. 163).
> - FGV, Manaus 2021 → certas I (staging para limpeza, consolidação, agregação) e II (CSV, planilhas, XML, JSON como fontes); errada III (gab. A) (p. 168).
> - FGV, DPE-RO 2025 → o ETL agrega valor com limpeza e conformidade, alterando e aprimorando os dados (gab. B) (p. 122).
> - FGV, TCE-PE 2025 → ETL integra dados de várias fontes, aplica regras de negócio e carrega num repositório central (gab. D) (p. 125).
> - FGV, TCE-GO 2024 → transformação: dados limpos, filtrados, agregados ou modificados conforme o negócio (gab. E) (p. 140).
> - FGV, EPE 2024 → cópia, transformação e carga em lote para sincronizar DW e OLTP = ETL (gab. D) (p. 141).
> - FGV, DATAPREV 2024 → objetivo do ETL: extrair de diversas fontes, padronizar e carregar no DW (gab. D) (p. 143).
> - FGV, BBTS 2023 → tempo entre gerar o dado na origem e tê-lo no destino = latência (gab. A) (p. 161).
> - FGV, Câmara dos Deputados 2023 → ETL = extração, transformação e carga (gab. B) (p. 162).
> - FGV, TRT-13 2022 → ETL = processos de extração, transformação e carga (gab. D) (p. 170).
> - FGV, TJ-SE 2023 → limpeza e integração para carregar num banco analítico = ETL (gab. A) (p. 166).
> - FGV, TJDFT 2022 → limpeza, formato, brancos e atributos derivados antes de minerar = ferramenta ETL (gab. A) (p. 167).


# Bloco E:

## modelagem de um banco de dados
- [ ] status [dom:: 1] [peso:: 3]

1. <mark class="prova" style="background:rgba(0,170,170,0.28)">**Levantamento de requisitos:**</mark> Essa etapa é fundamental para compreender as necessidades e expectativas dos usuários e stakeholders em relação ao sistema de banco de dados que será desenvolvido. Durante essa fase, são coletadas informações essenciais que guiarão o restante do projeto.
    
2. <mark class="prova" style="background:rgba(0,170,170,0.28)">**Modelagem conceitual:**</mark> Baseando-se nas informações coletadas durante o levantamento de requisitos, esta etapa visa criar um **esquema conceitual que define os objetos e seus relacionamentos relevantes para o sistema de banco de dados.** O modelo entidade-relacionamento (MER) é utilizado para representar essas estruturas em alto nível e de forma abstrata, ou seja, não existem detalhes de implementação especificados nessa etapa.
    
3. <mark class="prova" style="background:rgba(0,170,170,0.28)">**Projeto lógico:**</mark> Nesta fase, o esquema conceitual é transformado em um esquema lógico, utilizando um modelo de dados específico, como o Modelo Relacional. Essa transformação organiza o banco de dados em conjuntos de relações, detalhando tabelas, domínios, tipos de dados, colunas, chaves primárias e estrangeiras. Embora seja importante a definição do modelo de dados, nessa etapa ainda não existe a obrigatoriedade de definição de um SGBD específico.
    
4. <mark class="prova" style="background:rgba(0,170,170,0.28)">**Projeto físico:**</mark> A etapa de projeto físico abrange a escolha do Sistema de Gerenciamento de Banco de Dados (SGBD) que será utilizado, bem como questões relacionadas ao controle de acesso, estratégias de armazenamento e otimização de desempenho. Esse estágio foca em aspectos técnicos específicos que asseguram a implementação eficiente e segura do banco de dados.Além disso, é nesse momento que questões pendentes das etapas anteriores geralmente são resolvidas. Por exemplo, se a escolha de um SGBD específico não foi definida na fase de projeto lógico, a definição completa de certos tipos de dados pode ficar prejudicada. Isso ocorre porque o suporte a tipos de dados, como `bigint` ou `smallint`, entre outros, pode variar dependendo da tecnologia selecionada. Essa integração entre o projeto lógico e físico é essencial para garantir a coerência e a funcionalidade do banco de dados em produção.

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q39 (gab. C · preliminar)
> **Trecho usado:** "Levantamento de requisitos … Modelagem conceitual … Projeto lógico … Projeto físico"
> **Como cobrou:** conceito — ordenar as etapas do projeto: (3) "Levantamento e análise dos requisitos de dados", (4) modelo conceitual "por meio do Modelo Entidade-Relacionamento (MER)", (1) modelo lógico "com o mapeamento do esquema para tabelas, chaves e regras do modelo relacional", (2) modelo físico "com tipos de dados, índices e parâmetros de armazenamento"; a certa é "(C) 3, 4, 1, 2". Os distratores trocam a ordem (a (A) 3, 4, 2, 1 põe o físico antes do lógico).
> **Lastro:** PDF p. 14 · Q39





## Banco de dados relacional; modelo entidade-relacionamento; normalização
- [ ] status [dom:: 1] [peso:: 3]

**A ideia em uma frase:** os modelos de banco mudam na forma de ligar os dados: <mark style="background:#fff88f">tabelas no relacional</mark>, registros ligados por ponteiros no de rede, árvore de pais e filhos no hierárquico.

>O **modelo relacional** representa um banco de dados como uma **coleção de tabelas** **bidimensionais**(linhas x colunas), onde cada tabela pode ser armazenada como um arquivo separado. As tabelas (relações) representam tanto os dados como os relacionamentos entre esses dados.

 >O **modelo de rede** é um modelo legado (mais antigo) que representa os dados como tipos de registro e também representa um tipo limitado de relacionamento **1:N**, chamado de tipo de conjunto. Um relacionamento 1:N (um-para-muitos) relaciona uma instância de um registro a muitas instâncias de registros usando algum mecanismo de ligação com ponteiros nesses modelos.
 O **modelo hierárquico** representa os dados como estruturas de árvore hierárquicas. Cada hierarquia simboliza uma série de registros relacionados em uma estrutura de **“pais” e “filhos”**. O registro principal é chamado de raiz (root). Cada registro tem um único “pai”, mas pode ter vários “filhos”. Um registro que não seja “pai” em nenhum relacionamento é denominado “folha” (leaf). Não existe uma linguagem padrão para o modelo hierárquico, mas uma linguagem hierárquica popular é a DL/1, que foi um padrão de fato na indústria por muito tempo.

**Que mecanismo evita a leitura suja (*dirty read*)?** Comentário de questão, alternativa por alternativa:

>**A)** **Trigger**: um gatilho é um procedimento que é executado automaticamente em resposta a determinados eventos em um banco de dados, como inserções, atualizações ou exclusões. Portanto, não é usado para controlar acessos concorrentes ou evitar dirty reads.
 **B)** **Shared lock**: um bloqueio compartilhado permite que vários usuários leiam (mas não modifiquem) um mesmo recurso simultaneamente. Assim, **<span style="color:rgb(216, 0, 219)">não evita dirty reads</span>, pois permite que outras transações leiam dados que podem estar em processo de alteração.
C)** **Exclusive lock**: um bloqueio exclusivo previne outros usuários de acessar o recurso bloqueado para qualquer operação, seja de leitura ou escrita. Isso garante o isolamento - nenhuma outra transação pode ler ou modificar os dados até que a transação atual seja concluída (commit) ou revertida (rollback), consequentemente previne dirty reads.
**D)** **Two-phase commit**: é um protocolo de controle de transação distribuída que garante que todas as partes envolvidas em uma transação concordem com a sua conclusão antes de ser efetivamente concluída. Não é um mecanismo direto para evitar dirty reads, pois serve para garantir a atomicidade em transações distribuídas.
**E)** **Three-phase commit**: é uma extensão do two-phase commit que visa reduzir o risco de bloqueio em caso de falhas. Assim como o two-phase commit, não é especificamente um mecanismo para evitar dirty reads, mas para gerenciar transações distribuídas.

## Python

### Características, sintaxe e operadores
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

**Lógica de programação:** algoritmo é um conjunto predeterminado e bem definido de passos, em número **finito**, para resolver um problema; pode ser representado em linguagem natural, pseudocódigo, fluxograma ou linguagem de programação. Etapas do programa: entender o problema (entrada, processamento, saída), descrever a solução (fluxograma ou português estruturado) e codificar *(Estratégia RFB · Python, p. 4–17 e 106)*.

| Característica | O que significa |
| --- | --- |
| **Alto nível** | perto da linguagem humana, longe do código de máquina |
| **Interpretada** | o interpretador executa o código-fonte linha a linha; pode compilar para *bytecode* portável |
| **Multiparadigma** | imperativo, procedural, funcional e orientado a objetos (tudo é objeto) |
| **Case-sensitive** | `nome`, `Nome` e `NOME` são variáveis diferentes |
| **Tipagem dinâmica** | o tipo é inferido do valor (*duck typing*) |

*(p. 18–20, 107–108 e 122)* O bloco é delimitado pela **indentação**; o ponto e vírgula é opcional (p. 108).

| Grupo | Operadores |
| --- | --- |
| Aritméticos | `+ - * /`, `//` (divisão com piso: `25 // 4` = 6), `**` <mark style="background:rgba(255,0,0,0.25)">(potência)</mark>, `%` (resto: `30 % 7` = 2) |
| Atribuição | `=`, `+=`, `-=`, `*=`, `/=` |
| Comparação | `== != > < >= <=`; <mark>diferente é `!=`, nunca `<>`</mark> |
| Lógicos | `and`, `or`, `not` |
| Associação | `in`, `not in` |

*(p. 109–110)*

- **Nomes de variável:** começam com letra ou `_`, <mark style="background:rgba(255,0,0,0.25)">nunca com número</mark>; só letras, números e `_` (`nome-variavel`, `nome variavel` e `nome#variavel` são inválidos) (p. 112).
- **Comentários:** `#` numa linha; três aspas simples ou três aspas duplas em várias (p. 40 e 111).

> [!tip]- Lupa: os operadores que a banca troca entre Python e R
> **A ideia em uma frase:** as duas linguagens usam símbolos parecidos para coisas diferentes, e <mark style="background:#fff88f">a FGV põe o símbolo da outra</mark> na alternativa errada.
>
> **O passo a passo:**
>
> | Operação | Python | R |
> | --- | --- | --- |
> | potência | `**` | `^` ou `**` |
> | resto | `%` | `%%` |
> | divisão inteira | `//` | `%/%` |
> | atribuição | `=` (e `+=`, `-=`…), nunca `<-` | `<-`, `=` ou `->` |
> | índice | <mark style="background:rgba(255,0,0,0.25)">começa em 0</mark> | <mark style="background:rgba(255,0,0,0.25)">começa em 1</mark> |
>
> **O erro clássico:** marcar `^` ou `mod` como operador do Python, ou `<>` como "diferente".

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Fundamentos: atribuição, operadores e variáveis]]: os mesmos operadores no R.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 6)
> - FGV, MP-AL 2018 → exponenciação, comparação de igualdade e resto no Python: `**`, `==` e `%` (gab. B) (p. 27).
> - FGV, TJ-RJ 2024 → as três etapas estão certas: estudar o enunciado (entrada, processamento, saída), descrever a solução em fluxograma ou português estruturado e codificar o algoritmo (gab. A) (p. 17).

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q66 (gab. D · oficial)
> **Trecho usado:** "def nome(argumentos): … while condição: / % (resto) / !="
> **Como cobrou:** cálculo — algoritmo de Euclides em Python: xxx(90, 15) retorna 15
> **Lastro:** PDF p. 14 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q66]]

### Tipos e coleções: lista, tupla, set e dicionário
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

Tipos básicos: `bool`, `int`, `float`, `complex` (`2-9j`), `str` *(Estratégia RFB · Python, p. 113)*.

| Critério | Lista `list` | Tupla `tuple` | Conjunto `set` | Dicionário `dict` |
| --- | --- | --- | --- | --- |
| Delimitador | `[ ]` | `( )` | `{ }` | `{chave: valor}` |
| Ordenada | sim | sim | <mark>não</mark> | sim (desde o Python 3.7) |
| Mutável | sim | <mark>não</mark> | sim | sim |
| Duplicatas | permite | permite | não | não (chaves únicas) |
| Indexação | por inteiro | por inteiro | não indexada | pela chave |

*(p. 53–70, 114 e 122)*

- <mark class="prova" style="background:rgba(0,170,170,0.28)">**Índice começa em 0**; o negativo conta do fim</mark> (`S[-1]` é o último). **Fatiamento** `S[início:fim:passo]`: `S[::-1]` devolve a sequência invertida (p. 53–62; questão TCU 2022, p. 120).
- **Matriz** em Python é lista de listas: `[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]` é bidimensional, 3 × 4 = 12 elementos (p. 119).
- `len()` dá o tamanho (p. 63).

> [!tip]- Lupa: qual coleção o enunciado descreve
> **A ideia em uma frase:** <mark style="background:#fff88f">três perguntas resolvem</mark>: muda? tem ordem? aceita repetido?
>
> **O passo a passo:**
>
> ```text
> imutável
>   └─ TUPLA
> sem ordem e sem repetição
>   └─ SET
> acesso por chave
>   └─ DICIONÁRIO
> ordenada, mutável, com repetição
>   └─ LISTA
> ```
>
> **O erro clássico:**
> - dizer que o set é indexável;
> - dizer que a tupla aceita `append` (<mark style="background:rgba(255,0,0,0.25)">ela é imutável</mark>);
> - pôr a ordem do dicionário como "não garantida" (era assim antes da versão 3.7).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Vetores, c() e indexação]]: no R o vetor é homogêneo e o índice começa em 1.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 6)
> - FGV, SEDUC-SP 2024 → `mat = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]` é matriz bidimensional de 12 elementos (gab. D) (p. 119).

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q65 (gab. C · oficial)
> **Trecho usado:** "Índice começa em 0; o negativo conta do fim … Fatiamento `S[início:fim:passo]`"
> **Como cobrou:** cálculo — range(10, 1, -2) = [10, 8, 6, 4, 2]; L[2:4] = [6, 4]
> **Lastro:** PDF p. 14 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q65]]

### Funções, lambda, controle de fluxo e iteradores
- [ ] status [dom:: 0] [peso:: 2] [prova:: 2]

- **Função:** `def nome(argumentos):` e bloco indentado; `return` devolve o valor (p. 111).
- **`lambda`:** <mark style="background:#fff88f">função **anônima** de uma linha</mark>, sem `def` e sem `return` (<mark style="background:#fff88f">o retorno é implícito</mark>): `s = lambda x, y: x + y`; aplicada direto, `(lambda x: x + 1)(5)` dá 6 *(Estratégia RFB · Python, p. 37–38)*.
- **Decisão:** `if` / `elif` / `else`. **Repetição:** `while condição:` e `for variável in coleção:`, <mark class="prova" style="background:rgba(0,170,170,0.28)">com `range(início, fim)` (o fim fica de fora)</mark> (p. 60 e 115–116).
- **`break`** encerra o laço; **`continue`** interrompe só a iteração atual e volta ao teste (p. 116).
- **Exceções:** `try:` / `except ZeroDivisionError:` captura a divisão por zero (p. 35).
- **Gerador:** a função com `yield` devolve uma série de valores, um por vez, a cada pedido do `for` (questão TCU 2022, p. 120).
- **Protocolo de iteração:** o objeto iterável tem `__iter__()`, chamado por `iter(obj)`, que <mark style="background:#fff88f">devolve o iterador</mark>; cada `next(iterador)` chama `__next__()` e devolve o próximo valor *(documentação oficial do Python, glossário "iterator" e tipos iteradores; o PDF não trata do tema)*.

> [!tip]- Lupa: como rastrear um iterador ou gerador
> **A ideia em uma frase:** faça uma tabela com o estado antes e depois de cada `next`, e anote <mark style="background:#fff88f">o que é **devolvido**</mark>, não o que foi guardado.
>
> **O passo a passo:**
> 1. Veja o que `__iter__` (ou o início da função) inicializa.
> 2. A cada `next`, guarde o valor a devolver, <mark style="background:rgba(255,0,0,0.25)">depois atualize o estado</mark>.
> 3. Conte as chamadas (`range(5)` = 5 `next`).
> 4. Responda a posição pedida (o "quarto número").
>
> **O erro clássico:** devolver o valor já atualizado. Na Q78, `__next__` devolve `y` (o valor antigo) e só depois reduz `x` à metade: sai 128, 64, 32, 16, 8.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q78 (gab. C · oficial)
> **Trecho usado:** `iter()` chama `__iter__` (que põe `x = 128`); cada `next()` chama `__next__`, que devolve o valor atual e depois aplica `x - int(x/2)`.
> **Como cobrou:** quarto número exibido por `for k in range(5): print(next(xpto))`; a sequência é 128, 64, 32, 16, 8, e a certa é a C (16).
> **Lastro:** documentação oficial do Python (protocolo de iteração); PDF p. 37–38 (`lambda`) · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q78]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Funções, laços e recursão]]: a mesma técnica de rastrear chamadas, no R.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 6)
> - FGV, TCU 2022 → `xpto(S)` faz `yield` dos elementos de índice par; chamado com `S[::-1]` (lista invertida 6, 5, 4, 3, 2, 1) imprime 6, 4, 2 (gab. C) (p. 120).

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q65 (gab. C · oficial)
> **Trecho usado:** "com `range(início, fim)` (o fim fica de fora)"
> **Como cobrou:** cálculo — range(10, 1, -2) = [10, 8, 6, 4, 2]; L[2:4] = [6, 4]
> **Lastro:** PDF p. 14 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q65]]

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q66 (gab. D · oficial)
> **Trecho usado:** "def nome(argumentos): … while condição: / % (resto) / !="
> **Como cobrou:** cálculo — algoritmo de Euclides em Python: xxx(90, 15) retorna 15
> **Lastro:** PDF p. 14 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q66]]

> [!tip]- Lupa de prova: Rastreamento de Python na FGV — range, slice e while
> **O padrão:** simular código curto passo a passo caiu nas duas provas da RFB de 2023: iterador com `__next__` (AFRFB Q78) e `range`, fatiamento e `while` (ATRFB Q65 e Q66).
>
> **A armadilha:**
> - incluir o limite superior em `range(início, fim, passo)` ou em `L[início:fim]`;
> - começar a indexação em 1.
>
> **Como resolver:** em Python, <mark style="background:rgba(255,0,0,0.25)">índice começa em `0`</mark> e <mark style="background:#fff88f">o `fim` fica sempre de fora</mark>, tanto no `range()` quanto no fatiamento `[i:j]`.

### Arquivos e f-string
- [ ] status [dom:: 0] [peso:: 2]

`open(nome, modo)` abre ou cria o arquivo; `write()` grava; `close()` fecha *(Estratégia RFB · Python, p. 83–92 e 117)*.

| Modo | Faz | Se o arquivo não existe |
| --- | --- | --- |
| `'r'` (padrão) | lê do início, sem truncar | erro |
| `'w'` | <mark>trunca</mark> e escreve do início | cria |
| `'a'` | acrescenta no fim, sem truncar | cria |
| `'x'` | cria o arquivo | se **existir**, dá erro |
| `'r+'` | lê e escreve do início, sem truncar | erro |
| `'w+'` | trunca, escreve e lê | cria |
| `'a+'` | acrescenta no fim e lê | cria |

*(p. 117)*

- **f-string:** a string com prefixo `f` interpola expressões entre chaves: `print(f"Nome: {nome}")` (p. 94–95).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 6)
> - FGV, ALE-RO 2018 → cria um arquivo novo com uma linha: `f = open("teste.txt", "w")`, `f.write("Linha de teste\n")`, `f.close()` (gab. A) (p. 91–92).

## Linguagem R

Linguagem especializada em **estatística** e gráficos (criada em 1993 para isso), diferente das de propósito geral como o Python *(Estratégia RFB · Linguagem R, p. 3 e 184)*. Diferencia maiúsculas de minúsculas e comenta com `#`.

### Fundamentos: atribuição, operadores e variáveis
- [ ] status [dom:: 0] [peso:: 2]

| Grupo | Operadores | Detalhe que a banca troca |
| --- | --- | --- |
| Atribuição | `x <- 5`, `x = 5`, `5 -> x` | `=` atribui; <mark>`==` compara</mark> |
| Aritméticos | `+ - * /`, `^` ou `**`, `%%` (resto), `%/%` (divisão inteira) | `10 %% 3` = 1; `10 %/% 3` = 3 |
| Relacionais | `> < >= <= == !=` | devolvem `TRUE` ou `FALSE` |
| Lógicos | `&`, `\|`, `!`, `&&`, `\|\|` | `&` e `\|` avaliam elemento a elemento; `&&` e `\|\|` exigem operandos de um só elemento (desde o R 4.3.0, vetor maior dá erro; antes usavam só o primeiro) |

*(p. 169–170)*

- **Nomes de variável:** letras, números, ponto e sublinhado; começam com letra ou com ponto seguido de letra, <mark style="background:rgba(255,0,0,0.25)">nunca com número</mark> (`1nota` é inválido); palavras reservadas (`if`, `else`, `TRUE`, `FALSE`, `for`) não servem (p. 170–171).
- **Escopo:** a variável **global** é definida fora de qualquer função e vale em todo o código; a **local** nasce dentro da função e <mark style="background:#fff88f">deixa de existir quando ela termina</mark> (p. 171).
- **Funções genéricas:** `print()` exibe; `ls()` lista os objetos do ambiente; `class()` dá a classe (`"numeric"`, `"character"`, `"logical"`...); `xor()` <mark style="background:#fff88f">é o OU exclusivo</mark> (p. 172).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Python]]: a outra linguagem cobrada; em Python a atribuição é só `=` e o índice começa em 0.

### Vetores, c() e indexação
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

O vetor é a estrutura básica: **unidimensional e homogênea**. Misturar tipos faz o R <mark>converter tudo para o tipo mais inclusivo</mark> (por exemplo, caractere) *(Estratégia RFB · Linguagem R, p. 27)*.

- **Criação:** `c()` (de *concatenar*): `notas <- c(7, 8, 6, 10)`; `c()` sozinho <mark style="background:#fff88f">cria o vetor vazio</mark> (p. 28–29). `5:8` gera a sequência 5, 6, 7, 8; `seq()` controla passo (`by`) ou tamanho (`length.out`); `rep()` repete; `rev()` inverte; `sort()` ordena (p. 173).
- **Indexação:** entre colchetes e <mark>a partir de 1</mark> (não de 0): `notas[1]` é 7 (p. 29). Dentro dos colchetes pode ir um vetor de posições: `x[c(1, 3)]` devolve o 1º e o 3º elementos.
- **Operações vetorizadas:** `x + y` soma elemento a elemento; `sum()` e `mean()` operam sobre o vetor inteiro (p. 27–29).
- **NA** (*Not Available*): valor ausente ou indefinido; reatribuir a variável descarta o vetor anterior (p. 36).
- **`grep(padrão, x)`** <mark style="background:rgba(255,0,0,0.25)">devolve as **posições**</mark> dos elementos de `x` que contêm o padrão; por isso `x[grep(padrão, x)]` devolve os próprios elementos *(documentação oficial do R, `?grep`; o PDF não trata do `grep`)*.

> [!tip]- Lupa: ler código R como a FGV cobra
> **A ideia em uma frase:** as alternativas erradas misturam sintaxe de Python ou de outra linguagem num código que se diz R; <mark style="background:#fff88f">quem conhece quatro marcas do R elimina quase tudo</mark>.
>
> **O passo a passo:**
>
> | Marca | Em R | Não é R |
> | --- | --- | --- |
> | função | `nome <- function(args) { }` | `def` |
> | vetor | <mark style="background:rgba(255,0,0,0.25)">`c(...)`</mark> | `[...]` nem `a(...)` |
> | argumento | não leva tipo | `lista:list` (é Python com anotação) |
>
> Colchetes servem para **indexar**, a partir de 1, e aceitam um vetor de posições, como o que o `grep` devolve.
>
> **O erro clássico:** ver `function` e `return` e aceitar a alternativa <span class="g-cond">sem conferir como o vetor foi criado</span>. Na Q76 de 2023, a C só difere da certa no `["manga", ...]`.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q76 (gab. D · definitivo)
> **Trecho usado:** vetor com `c(...)`, função com `function`, `lista[grep(palavra, lista)]` filtra os elementos que contêm a palavra.
> **Como cobrou:** qual código exibe "manga" "banana" "laranja"; a certa é a D: `search_string <- function(lista, palavra){ return(lista[grep(palavra, lista)]) }` e `palavras <- c("manga", "banana", "pera", "laranja")`; a C erra só no `[...]`, a A, a B e a E misturam `def`, tipos e `list of`.
> **Lastro:** PDF p. 28–29; `?grep` · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q76]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Python]]: a Q78 da mesma prova cobrou leitura de código Python.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 8)
> - FGV, TCE-ES 2022 → `x <- c(4, NA)`, depois `x <- 2`, depois `x^2`: a saída é `[1] 4`, porque a reatribuição descarta o vetor (gab. B) (p. 36).

### Matrizes, arrays e data frames
- [ ] status [dom:: 0] [peso:: 2]

| Estrutura | Dimensões | Tipos | Acesso |
| --- | --- | --- | --- |
| Vetor | 1 | homogêneo | `x[i]` |
| **Matriz** | 2 (linhas × colunas) | homogêneo | `m[linha, coluna]` |
| **Array** | n (ex.: linhas, colunas, camadas) | homogêneo | `a[l, c, camada]` |
| **Data frame** | 2 | <mark>cada coluna com seu tipo</mark> | `df[linha, coluna]` ou `df$coluna` |

*(Estratégia RFB · Linguagem R, p. 54, 88–92)*

- `matrix(vetor, nrow, ncol)` <mark>preenche por coluna</mark> por padrão; `array(1:24, dim = c(4, 3, 2))` também preenche coluna a coluna, camada a camada (p. 88–89).
- `dim()` dá ou define as dimensões; `as.matrix()` transforma o vetor numa <mark style="background:#fff88f">matriz de **uma coluna**</mark>; `is.matrix()` testa; `t()` transpõe; `diag()` cria matriz diagonal ou extrai a diagonal; `det()` dá o determinante; `cbind()` junta por colunas e `rbind()` por linhas (p. 174, 187).
- `data.frame()` cria a tabela; `order()` <mark style="background:rgba(255,0,0,0.25)">devolve os **índices** da ordenação, não os valores</mark>; `aggregate(x, by, FUN)` aplica uma função por grupo (p. 175).

> [!tip]- Lupa: matriz se preenche por coluna
> **A ideia em uma frase:** o vetor desce pela <mark style="background:#fff88f">1ª coluna</mark>, depois pela 2ª, e assim por diante, <span class="g-cond">salvo `byrow = TRUE`</span>.
>
> **O passo a passo:**
> 1. Escreva o vetor em ordem.
> 2. Encha a coluna 1 de cima para baixo com os primeiros `nrow` valores.
> 3. Siga para a próxima coluna.
> 4. Só então leia o índice pedido (`m[l, c]` ou `diag()`).
>
> **O erro clássico:** preencher por linha. Em `matrix(16:1, 4, 4)` a diagonal é <mark style="background:rgba(255,0,0,0.25)">16, 11, 6, 1</mark>, e não 16, 15, 14, 13.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 8)
> - FGV, TCE-ES 2022 → `mat <- matrix(c(16:1), ncol = 4, nrow = 4)` e `diag(mat)[1:3]`: saída `[1] 16 11 6` (gab. A) (p. 81).
> - FGV, MP-SC 2022 → `array(c(1:24), dim = c(4, 3, 2))`, elemento da 3ª linha, 2ª coluna, 1ª camada = 7 (gab. B) (p. 88–89).
> - FGV, AL-PR 2024 → `a.x <- c(1,2,5:8)`, `as.matrix`, `dim` e `is.matrix`: saída `[1] 6 1` e `[1] TRUE` (gab. D) (p. 187–188).

### Funções, laços e recursão
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

- **Função:** `nome_funcao <- function(argumentos) { bloco; retorno }`; o `return` é opcional (p. 19–20).
- **`for (variável in sequência) { }`:** percorre a sequência, como `for (i in 1:100)` (p. 154).
- **`while (condição) { }`:** repete enquanto a condição for verdadeira e <mark>pode não executar nenhuma vez</mark> (p. 158).
- **`repeat { }`:** executa ao menos uma vez e só para com `break`; sem ele, laço infinito (p. 156–157).
- **`break`** encerra o laço; **`next`** pula para a próxima iteração (p. 155–157).
- **Recursão:** <mark class="prova" style="background:rgba(0,170,170,0.28)">a função chama a si mesma com um argumento menor até a condição de parada</mark>.

> [!tip]- Lupa: em que ordem a recursão imprime
> **A ideia em uma frase:** se o `print` vem **depois** da chamada recursiva, nada sai na descida; <mark style="background:#fff88f">tudo sai na volta</mark>, do caso mais simples para o mais complexo.
>
> **O passo a passo:**
>
> ```text
> DESCIDA: siga as chamadas (nada sai)
>    │
>    ▼
> PARADA: anote o valor que ela devolve
>    │
>    ▼
> SUBIDA: calcule cada nível com o valor
>         que veio de baixo
>    └─ a ordem dos print é esta
> ```
>
> **O erro clássico:**
> - listar <mark style="background:rgba(255,0,0,0.25)">na ordem da descida</mark> (do maior para o menor);
> - esquecer o nível da primeira chamada.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 8)
> - **FGV, Receita Federal 2023 → função recursiva `lista(param)` que devolve 0 quando `param <= -3`, senão soma `param` ao retorno de `lista(param - 3)` e imprime; `lista(15)` exibe 0, 3, 9, 18, 30, 45 (gab. D) (p. 198–199). O código é imagem no PDF, descrito pelo comentário; não está nas provas de AFRFB do cofre, então o cargo não foi conferido.**
> - FGV, SMPOG Belo Horizonte 2023 → `xpto(k)` soma `k` ao retorno de `xpto(k - 2)` e imprime; `xpto(7)` exibe 1 4 9 16 (gab. B) (p. 190–191).

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q64 (gab. D · oficial)
> **Trecho usado:** "o `return` é opcional … a função chama a si mesma com um argumento menor até a condição de parada"
> **Como cobrou:** cálculo — R recursivo com retorno implícito de print(temp) na subida da pilha: 0, 3, 9, 18, 30, 45
> **Lastro:** PDF p. 14 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q64]]

### Gráficos, estatística e pacotes
- [ ] status [dom:: 0] [peso:: 2]

- **Gráficos do R base** (<mark style="background:#fff88f">sem pacote</mark>): `barplot` (barras), `pie` (pizza), `plot` (dispersão, genérica), `boxplot` (mediana, quartis, outliers), `hist` (frequência por intervalo), além de `coplot`, `curve`, `dotchart`, `mosaicplot`, `pairs`, `qqnorm`, `stem` *(Estratégia RFB · Linguagem R, p. 109, 177)*.
- **Argumentos do `plot`:** `type = "l"` liga por linha; `type = "b"` <mark style="background:#fff88f">mostra pontos e linhas</mark>; `pch` escolhe o símbolo; `cex` o tamanho; `col` a cor; `main` o título (p. 117–120).
- **`ggplot2`:** pacote com as funções `geom_` (`geom_boxplot()`, `geom_histogram()`...), mais personalizável que o R base (p. 109–110).
- **Estatística:** `sum`, `mean`, `median`, `min`, `max`, `var` (<mark style="background:#fff88f">variância amostral</mark>), `sd` (desvio padrão); `cor()` dá a correlação de −1 a +1 (Pearson, Kendall ou Spearman); `lm()` ajusta a regressão linear e `predict()` prevê com ela (p. 176, 179–180).
- **Pacote × biblioteca:** o **pacote** é a coleção de funções, dados e documentação que estende o R; a **biblioteca** é o <mark style="background:#fff88f">local onde os pacotes ficam instalados</mark>. `install.packages()` baixa do CRAN; `library()` <mark style="background:rgba(255,0,0,0.25)">carrega o pacote já instalado</mark> (p. 178, 180).
- **Diretório e arquivos:** `getwd()` e `setwd()`; `write.csv()` (vírgula) × `write.csv2()` (<mark style="background:#fff88f">ponto e vírgula, para países com vírgula decimal</mark>); `head()` mostra as 6 primeiras linhas (p. 178).
- **Python × R** (questão EPE): o Python tem estilo mais padronizado e se integra a aplicações web e à produção; o R é forte em análise estatística isolada (*standalone*); <mark style="background:#fff88f">só o R nasceu para análise de dados</mark> (p. 184).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#- Ferramentas de BI e Visualização de Dados]]: escolha do gráfico conforme a pergunta.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 8)
> - FGV, TCE-ES 2023 → gráfico com triângulos em (1,3), (2,2), (3,3) = `plot(c(1, 2, 3), c(3, 2, 3), cex=2, pch=24)` (gab. E) (p. 117).
> - FGV, TJ-SE 2023 → correlação linear entre dois atributos se vê no *scatter plot* (gab. E) (p. 120).
> - FGV, EPE 2024 → Python × R: certas a I (Python mais padronizado) e a II (Python em web e produção, R *standalone*); errada a III, porque o Python não nasceu para análise de dados (gab. B) (p. 184).

## Versionamento de Código: Git e GitLab

Controle de versão distribuído com **Git**, estratégias de ramificação (**GitFlow** e **Trunk-Based Development**), hospedagem no **GitHub** e automação de pipelines CI/CD no **GitLab** *(Estratégia RFB · PDF 28, 86 p.)*.

### Git: estados, comandos, branches e reversão
- [ ] status [dom:: 0] [peso:: 2]

- **Conceito e arquitetura:** sistema de controle de versão (VCS) **open source e distribuído**, criado em 2005 para o kernel do Linux *(Estratégia RFB · PDF 28, p. 3, 20)*. Diferente da maioria dos VCS (que guardam listas de diferenças), o Git trata os dados como uma <mark>série de snapshots</mark> (fotografias do estado do sistema) (p. 3).
- **Working tree e os 3 estados dos arquivos:** a árvore de trabalho (*working tree*) é o diretório local de edição; a *staging area* (índice) é a <mark style="background:#fff88f">área intermediária antes da confirmação</mark> (p. 3–4). Os três estados são:
  1. **`modified`** — arquivo alterado localmente, ainda fora da *staging area*;
  2. **`staged`** — arquivo marcado na *staging area* (`git add`) para o próximo snapshot;
  3. **`commited`** — alterações confirmadas e gravadas no repositório (`git commit`) (p. 3, 39–40).
- **Branches e `HEAD`:** cada commit gera um ponteiro (identificado por hash, ex. SHA-1) ligado aos ancestrais; um **branch** é uma <mark style="background:#fff88f">ramificação independente</mark> (principal: `main`/`master`) que inclui o commit atual e seus ancestrais (p. 6–7, 14). **`HEAD`** é o <mark style="background:#fff88f">ponteiro simbólico para a posição atual de trabalho</mark> (em geral o commit mais recente do branch ativo, mas pode ser solto via `checkout <hash>`); posicionamento relativo: `HEAD^` = commit pai e `HEAD~n` = n-ésimo ancestral (p. 13–14).
- **Unindo branches (`merge` × `rebase`):** `git merge <branch>` é executado **a partir do branch de destino** (ex.: estando na `main`, puxa `novoBotao`) e cria um novo commit combinando ambos os ramos; `git rebase <branch>` é executado **a partir do branch que será unido** e <mark>reescreve o histórico de commits de forma linear</mark>, como se fossem sequenciais (p. 10–12).
- **Revertendo mudanças (`reset` × `revert`):**
  - **`git reset [modo] [posição]`:** move `HEAD` para trás e <mark>remove commits locais</mark> posteriores (ideal para descartar commits feitos apenas localmente e voltar ao último `push`) (p. 15–17). Modos: `--soft` (mantém alterações na *staging area* e no diretório de trabalho), `--mixed` (desfaz staging, mantém no diretório de trabalho) e `--hard` (descarta tudo no índice e no diretório de trabalho) (p. 15).
  - **`git revert <commit>`:** abordagem segura para histórico compartilhado; <mark>cria um novo commit</mark> que desfaz as alterações do commit problemático sem apagar o histórico (p. 16).
- **Repositórios remotos (`clone` × `fetch` × `pull` × `push`):** ⚠️ `git clone` <mark style="background:rgba(255,0,0,0.25)">**não sincroniza**</mark> — baixa o repositório remoto e o recria localmente (p. 20). `git fetch` baixa commits/branches/metadados do remoto <mark style="background:#fff88f">**sem mesclar** nos arquivos locais</mark> (`-p`/`--prune` remove referências locais obsoletas); `git pull` equivale a **`fetch` + `merge`** (`-r`/`--rebase` <mark style="background:#fff88f">faz rebase em vez de merge</mark>); `git push` envia commits locais para o remoto (`-u`/`--set-upstream` define o remoto padrão) (p. 19–20).

Principais comandos do Git cobrados em prova *(Estratégia RFB · PDF 28, p. 4–29, 36–49)*:

| Grupo | Comando | O que faz / pegadinha de banca |
| --- | --- | --- |
| Início e fluxo | `git init` / `git clone <url>` | Cria repositório local novo / clona repositório remoto (não sincroniza) (p. 4–6, 20) |
| Início e fluxo | `git add <arq>` (`-A`, `-u`, `-i`, `-v`) | Move para a *staging area*; `-A` inclui tudo (inclusive novos); `-u` ignora novos (p. 4, 44–45) |
| Início e fluxo | `git commit -m "msg"` / `--amend` | Grava snapshot no repositório; `--amend` modifica o commit mais recente (p. 5, 45) |
| Branches | `git branch <nome>` / `-m` / `-d` / `-f` | Cria branch; `-m <novo>` <mark>renomeia o branch atual</mark>; `-d` remove; `-f` força ponteiro (p. 7, 14, 27, 39) |
| Branches | `git checkout <branch>` / `-b <nome>` | Alterna de branch; `-b` <mark>cria e alterna em um único comando</mark> (p. 7–9, 48) |
| União e cópia | `git merge` / `git rebase` / `git cherry-pick <hash>` | Mescla criando commit / reescreve linearmente / aplica commit específico em outra branch (pode duplicar commits; não edita hash) (p. 10–12, 17–19) |
| Reversão | `git reset` (`--soft`, `--mixed`, `--hard`) / `git revert` | Apaga commits locais voltando `HEAD` / cria novo commit desfazendo outro (p. 15–17) |
| Remotos | `git fetch` / `git pull` / `git push` | Baixa sem mesclar / baixa e mescla / envia commits e cria branch no remoto (`push origin <branch>`) (p. 19–20, 47–48) |
| Monitoramento | `git status` / `git log` / `git diff` | Lista arquivos alterados e pendentes no diretório local / histórico (`--oneline`, `--graph`, `--follow`) / diferenças (`--cached`/`--staged`, `--name-only`, `--stat`) (p. 21, 25, 40) |
| Depuração | `git bisect` (`start`, `bad`, `good`, `reset`) | <mark>Busca binária</mark> no histórico para achar o commit que introduziu um bug (p. 22–23) |
| Depuração | `git blame <arq>` / `git grep <padrão>` | Exibe <mark>quem modificou cada linha</mark> (último commit e autor) / pesquisa texto em arquivos rastreados (p. 23, 27, 29) |
| Arquivamento | `git stash` (`list`, `show`, `apply`, `pop`, `drop`, `clear`) | Arquiva localmente alterações não commitadas para limpar a área de trabalho; `apply` mantém na lista, `pop` aplica e remove, `clear` apaga todas (não por ordem de pilha) (p. 24–25, 37–38) |
| Outros | `git tag` / `git clean` / `git reflog` / `.gitignore` | Marca versão em commit / remove não rastreados / histórico de referências / arquivo de padrões ignorados (p. 27–28, 42) |

> [!tip]- Lupa: merge × rebase, reset × revert e fetch × pull
> **A ideia em uma frase:** quase toda pegadinha de Git na FGV <mark style="background:#fff88f">troca um comando de uma dupla parecida pelo seu par</mark>.
>
> **O passo a passo:**
>
> 1. **Sincronização**
>    - `fetch`: só traz metadados/commits, sem tocar nos seus arquivos.
>    - `pull`: traz e já mescla (`fetch + merge`).
>    - `push`: empurra para o remoto.
>    - `clone`: só cria a cópia inicial.
> 2. **Integração**
>    - `merge`: preserva bifurcação criando commit de junção (rodado no destino).
>    - `rebase`: lineariza reescrevendo histórico (rodado na origem).
> 3. **Desfazer**
>    - `reset`: volta `HEAD` e descarta commits locais; as alterações nos arquivos <span class="g-cond">só se perdem com `--hard`</span>.
>    - `revert`: <mark style="background:rgba(255,0,0,0.25)">preserva o histórico</mark> criando um commit inverso.
> 4. **Investigar**
>    - `bisect`: busca binária por commit com bug.
>    - `blame`: aponta autor/commit linha a linha.
>    - `stash`: guarda rascunho não commitado.
>
> **O erro clássico:**
> - marcar `git revert` quando o enunciado pede para descartar commits **apenas locais** voltando ao último push (é `git reset`);
> - confundir `git log` com `git blame` quando a questão pede o autor de <mark style="background:rgba(255,0,0,0.25)">**cada linha**</mark> do arquivo.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Python]] e [[P2 - Fluência de Dados BD#Linguagem R]]: linguagens cujos scripts e notebooks são versionados com Git no fluxo de dados.

> [!question]- Cobrado em prova (FGV · PDF 28 — 9 questões)
> - **FGV, SEFAZ-MG (AFR-TI) 2023 (Q4001301594):** comando para descartar commits feitos apenas localmente e trazer o repositório local ao estado do último push remoto → `git reset` (gab. A) *(p. 16–17)*.
> - **FGV, TRT-16 (MA) 2022 (Q4001245803):** comando para exibir a lista dos arquivos alterados no diretório de trabalho local → `git status` (gab. C) *(p. 21–22)*.
> - **FGV, Câmara dos Deputados 2023 (Q4001888337):** comando que faz pesquisa binária no histórico para descobrir qual commit introduziu comportamento errático → `bisect` (gab. A) *(p. 22–23)*.
> - **FGV, TJ-RN 2023 (Q4001368168):** comando que arquiva localmente alterações não commitadas para trocar de branch sem perder o progresso → `stash` (gab. C) *(p. 24–25)*.
> - **FGV, TJ-SE 2023 (Q4001424555):** comando capaz de exibir cada linha de um arquivo junto ao último commit e autor que a modificou → `blame` (gab. E) *(p. 29)*.
> - **FGV, TJ-AP 2024 (Q4001574578):** renomear o branch de trabalho atual (`tarefa10` → `t10_concluida`) com um único comando → `branch -m t10_concluida` (gab. D) *(p. 39)*.
> - **FGV, BB Tecnologia e Serviços 2023 (Q4001379328):** três possíveis estados dos arquivos no Git → `commited, modified e staged` (gab. B) *(p. 39–40)*.
> - **FGV, TJ-TO 2022 (Q4001094088):** replicar commits locais e criar o branch `pluginConnector` no repositório remoto `origin` em um único comando → `push origin pluginConnector` (gab. D) *(p. 47–48)*.
> - **FGV, TRT-16 (MA) 2022 (Q4001247769):** criar o branch `feature_n` (e alternar para ele) → `git checkout -b feature_n` (gab. B) *(p. 48)*.

### GitFlow, Trunk-Based Development e GitHub
- [ ] status [dom:: 0] [peso:: 2]

- **GitFlow (2010):** modelo de ramificação recomendado para projetos com <mark style="background:#fff88f">versionamento semântico e ciclos de release planejados</mark> *(Estratégia RFB · PDF 28, p. 30–33)*. Classifica as branches em <span class="g-num">**2 de linha contínua**</span> e <span class="g-num">**3 de suporte**</span>:
  - **`master`** (contínua): código-fonte em produção atual (p. 30).
  - **`develop`** (contínua): ramificação de integração onde funcionalidades são mescladas e testadas antes da `master` (p. 30).
  - **`feature`** (suporte): criada a partir de `develop` para cada nova funcionalidade e mesclada de volta em `develop` (p. 30).
  - **`release`** (suporte): criada a partir de `develop` quando estável para ajustes finais antes do merge na `master` (p. 30).
  - **`hotfix`** (suporte): criada a partir de `master` para corrigir <mark style="background:#fff88f">problema crítico em produção</mark> e mesclada **tanto na `master` quanto na `develop`** (p. 30).
- **Trunk-Based Development (TBD):** estratégia oposta ao GitFlow — todos os desenvolvedores trabalham em uma **única branch principal** (`trunk`/`main`/`master`), com commits pequenos e frequentes ou branches de curtíssima duração (horas a 1–2 dias) (p. 32). O código do trunk permanece sempre implantável (*deployable*), apoiado em **CI/CD obrigatório** com testes automatizados e **<mark>feature flags</mark>** (*feature toggles*), que mantêm funcionalidades incompletas integradas no trunk porém desativadas até ficarem prontas (p. 32–33). Usado por equipes com deploys contínuos várias vezes ao dia (ex.: Google, Facebook, Netflix) (p. 33).

Confronto GitFlow × Trunk-Based Development *(Estratégia RFB · PDF 28, p. 33)*:

| Aspecto | GitFlow | Trunk-Based Development (TBD) |
| --- | --- | --- |
| Número de branches | Múltiplas (`master`, `develop`, `feature`, `release`, `hotfix`) | Uma principal (`trunk`/`main`) |
| Duração das branches | Longa (semanas a meses) | Curtíssima (horas a dias) |
| Frequência de integração | Baixa (ao concluir features) | Alta (várias vezes ao dia) |
| Releases | Via branch `release` dedicada | Diretamente da branch principal |
| Complexidade | Alta (muitas branches e regras) | Baixa (fluxo linear e direto) |
| Ideal para | Releases planejadas, ciclos longos, múltiplas versões | Equipes ágeis com entrega contínua (CI/CD) |

- **GitHub:** serviço baseado em nuvem que funciona como <mark style="background:#fff88f">repositório centralizado para versionamento com Git</mark> (p. 34). Três recursos adicionais cobrados em prova:
  - **GitHub Actions:** permite criar fluxos de trabalho personalizados de **CI/CD** diretamente no repositório (p. 34, 36).
  - **GitHub Pages:** hospedagem de sites diretamente do repositório, no padrão **`https://nomeDoUsuario.github.io`** (p. 34–35).
  - **Fork:** cria uma cópia **independente** de um repositório no Hub; <mark>alterações no fork não atualizam o repositório original</mark> (p. 35–36).

> [!tip]- Lupa: GitFlow × Trunk-Based Development na hora da prova
> **A ideia em uma frase:** GitFlow isola o trabalho em 5 tipos de branches (2 contínuas e 3 de suporte); Trunk-Based integra tudo cedo no tronco único e <mark style="background:#fff88f">esconde o que está incompleto atrás de *feature flags*</mark>.
>
> **O passo a passo:**
>
> ```text
> GITFLOW
> ├─ 2 contínuas: master e develop
> └─ 3 de suporte:
>      ├─ feature: nasce de develop
>      ├─ release: nasce de develop
>      └─ hotfix:  nasce de master
>           └─ fecha em AMBAS
>              (master e develop)
>
> TRUNK-BASED (TBD)
> └─ não há feature branch longa
>      └─ isolamento por feature flag +
>         testes automatizados em CI/CD
> ```
>
> Cheque sempre a origem e o destino: <mark style="background:rgba(255,0,0,0.25)">`hotfix` nasce de `master`</mark> e fecha nas duas.
>
> **O erro clássico:**
> - trocar `hotfix` por `fix` ou `test` na lista de branches de suporte do GitFlow;
> - afirmar que o TBD usa branches de longa duração para isolar funcionalidades incompletas.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Git: estados, comandos, branches e reversão]]: comandos de branch e merge que operacionalizam GitFlow e TBD.
> - [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]]: GitHub como serviço SaaS em nuvem.

> [!question]- Cobrado em prova (FGV · PDF 28 — 1 questão)
> - **FGV, Senado Federal 2022 (Q4001243988):** no GitFlow, além dos branches `master` e `develop` para linha contínua do projeto, os branches de suporte são do tipo → `feature, hotfix ou release` (gab. A) *(p. 31–32)*.

### GitLab CI/CD: pipeline, executores, artifacts × cache e merge
- [ ] status [dom:: 0] [peso:: 2]

- **GitLab (visão geral):** plataforma unificada para todo o ciclo de vida de software (planejamento, criação, verificação, segurança, release e monitoramento), baseada em Git (<mark style="background:rgba(255,0,0,0.25)">não é fork do GitHub nem substitui o Git</mark>), disponível em <mark style="background:#fff88f">**SaaS (nuvem) e on-premises (self-hosted)**</mark> *(Estratégia RFB · PDF 28, p. 50–53)*. Inclui CI/CD nativo (tanto CI quanto CD sem depender de terceiros), segurança embutida (**SAST**, **DAST**, verificação de dependências e **Container Scanning** para imagens Docker), gestão de projetos (Kanban, issues, milestones, wikis) e **snippets** (trechos reutilizáveis pessoais, de projeto ou de grupo) (p. 51, 73–74, 82). Permissões: nível mínimo de **desenvolvedor** para criar branch (convidado só vê interface; relator vê/comenta sem push); tamanho máximo padrão do payload de webhook: <span class="g-num">**25 MB**</span> (p. 72–73).
- **Arquivo `.gitlab-ci.yml`:** arquivo em formato **YAML** na **raiz do repositório** que define o pipeline CI/CD (p. 53, 80, 84–85).
  - **Pipeline, Stages e Jobs:** o pipeline roda em resposta a eventos (commits, merges). **`stages`** define a sequência das etapas; <mark style="background:#fff88f">jobs do mesmo estágio rodam **em paralelo**</mark> (havendo runners), e o próximo estágio só inicia se todos os jobs do atual tiverem sucesso — falha interrompe o pipeline (salvo `allow_failure`) (p. 54–55, 59). Cada **job** tem nome, `stage` e `script` (comandos de terminal) (p. 55, 59).
  - **Diretivas e palavras-chave globais:** `workflow: rules:` <mark style="background:#fff88f">controla quando o pipeline inteiro é criado</mark> (ex.: `$CI_PIPELINE_SOURCE == "web"` → botão *Run Pipeline* na interface; `"push"` → push de **branches ou tags**) (p. 57–58); `default` define padrões globais (ex.: `interruptible`, `timeout`); `include` importa configurações externas (`local`, `remote`) (p. 83–84); `variables` declara variáveis globais (além das pré-definidas: `$CI_COMMIT_SHA`, `$CI_COMMIT_BRANCH`, `$CI_PIPELINE_ID`, `$CI_JOB_ID`, `$CI_PROJECT_NAME`, `$CI_COMMIT_TAG`) (p. 62).
  - **Diretivas de job:** `parallel` (limite de instâncias simultâneas), `only` / `except` (legado: quando rodar / não rodar), `rules` (substitui `only`/`except` com condicionais flexíveis), `needs` (<mark style="background:#fff88f">dependências entre jobs fora da ordem do estágio</mark>), `retry` (reexecuções em falha), `allow_failure` (<mark style="background:#fff88f">permite falhar sem parar o pipeline</mark>), `when` (`on_success`, `on_failure`, `always`, `manual`) (p. 56–59).
- **Runners e Executores:** **Runners** são <mark style="background:#fff88f">agentes independentes que executam os jobs</mark> do `.gitlab-ci.yml` (⚠️ <mark style="background:rgba(255,0,0,0.25)">não fazem versionamento automático do código</mark> — isso é papel do Git) (p. 59–60, 76). Três tipos: **Shared** (compartilhados na instância), **Specific** (dedicados a um projeto/grupo) e **Group Runners** (compartilhados em um grupo) (p. 60).

Executores do GitLab Runner *(Estratégia RFB · PDF 28, p. 60–62)*:

| Executor | Como executa os jobs | Quando usar / pegadinha |
| --- | --- | --- |
| **Shell** | Diretamente no SO do host, <mark>sem isolamento</mark> | Mais simples; acesso pleno a dispositivos físicos conectados ao host e mínima customização (p. 60–61) |
| **Docker** | Cada job em um container isolado | Muito usado; exige `image` (container principal) e suporta `services` (p. 60, 81) |
| **Docker+Machine** | Cria e destrói VMs automaticamente via Docker Machine | Escalonamento automático de ambientes Docker (p. 60) |
| **Kubernetes** | Cada job em um pod Kubernetes | Escalabilidade em clusters (p. 60) |
| **VirtualBox** | Cria VM e roda os jobs dentro dela | Isolamento em VM (dificulta acesso a hardware externo) (p. 60, 62) |
| **SSH** | Roda jobs em servidor remoto via SSH | Dispensa instalar runner no servidor remoto (p. 60) |

- **`artifacts` × `cache` × `services`:**
  - **`artifacts`:** arquivos gerados por um job (binários, logs, relatórios) salvos temporariamente (`expire_in`, baixáveis na web) para compartilhamento entre jobs **<mark>do mesmo pipeline</mark>**; duas categorias: `paths` (arquivos de build) e `reports` (testes/segurança) (p. 63).
  - **`cache`:** armazena dependências e arquivos intermediários **<mark>entre diferentes execuções de pipeline</mark>** para acelerar builds e evitar downloads repetitivos (p. 63–64).
  - **`services`:** <mark style="background:#fff88f">contêineres auxiliares **efêmeros**</mark> (sobem antes do job e desligam ao final — ex.: PostgreSQL, MySQL, MongoDB, Redis, RabbitMQ, Kafka) usados com o executor Docker junto da seção **`image`** (que define o container principal do build) (p. 64, 81).
- **Merge Requests (MR) e estratégias de Merge:** o principal objetivo da MR é iniciar a <mark style="background:#fff88f">**revisão de código** antes da integração</mark> ao branch principal (com testes CI/CD, aprovações e rastreabilidade) (p. 65, 79–80).

Estratégias de merge no GitLab *(Estratégia RFB · PDF 28, p. 65–67)*:

| Estratégia | Comportamento no histórico | Detalhe cobrado pela FGV |
| --- | --- | --- |
| **Merge Commit (padrão)** | Cria um commit extra de merge preservando o histórico completo | Não mantém histórico linear (p. 65, 67) |
| **Fast-Forward Merge** | Move o ponteiro do destino para o commit de origem, <mark>sem commit de merge</mark> | Hash final do destino fica idêntico ao de origem; preserva quantidade e linearidade; exige origem atualizada (p. 65–67) |
| **Squash and Merge** | Junta todos os commits da origem em um único commit antes do merge | Simplifica o histórico, mas não preserva a quantidade original de commits (p. 65–67) |
| **Rebase and Merge** | Reaplica os commits da origem um a um sobre o destino | Evita commits de merge mantendo linearidade (p. 65–66) |

> [!tip]- Lupa: Artifacts × Cache, Image × Services e Fast-Forward no GitLab
> **A ideia em uma frase:** no GitLab CI/CD, a FGV testa quatro pares conceituais onde <mark style="background:#fff88f">uma única palavra define a resposta</mark>.
>
> **O passo a passo:**
>
> | Pista | Resposta |
> | --- | --- |
> | **mesmo pipeline** | `artifacts` |
> | **entre pipelines diferentes** | `cache` |
> | **container principal do build** | `image` |
> | **container auxiliar efêmero** (como banco de dados) | <mark style="background:rgba(255,0,0,0.25)">`services`</mark> |
> | **acesso físico ao host sem isolamento e mínima customização** | executor `shell` |
> | **isolamento em container** | `docker` |
> | **mesmo hash final, linearidade e mesma quantidade de commits** | <mark style="background:rgba(255,0,0,0.25)">`fast-forward merge`</mark> |
>
> O `fast-forward merge` <span class="g-cond">exige branch de origem atualizada</span>.
>
> **O erro clássico:**
> - marcar `artifacts` no lugar de `services` para subir um container de banco de dados no build Docker;
> - marcar `merge commit`/`squash` quando o enunciado diz que o hash do destino ficou idêntico ao da origem.

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Git: estados, comandos, branches e reversão]]: comandos locais (`merge`, `rebase`, `push`) integrados ao fluxo de Merge Requests e pipelines.
> - [[P2 - Fluência de Dados BD#GitFlow, Trunk-Based Development e GitHub]]: comparação com GitHub Actions e uso de CI/CD obrigatório no Trunk-Based Development.

> [!question]- Cobrado em prova (FGV · PDF 28 — 4 questões únicas)
> - **FGV, TRF-1 (Téc. TI) 2024 (Q4001784099):** `.gitlab-ci.yml` com `workflow: rules:` (`$CI_PIPELINE_SOURCE == "web"` e `"push"`) → executa apenas no clique em *Run Pipeline* na interface e em push de branches ou tags (gab. C) *(p. 57–58; repetida p. 69–71)*.
> - **FGV, TRF-1 (Anal. TI) 2024 (Q4001789969):** runner com interação plena com dispositivo físico conectado ao host, escalonamento fixo e mínima customização → executor `shell` (gab. A) *(p. 61–62; repetida p. 68–69)*.
> - **FGV, TCE-SP (Agente Fiscalização TI) 2023 (Q4001469805):** estratégia de merge em que o hash do último commit do destino fica idêntico ao de origem, preservando quantidade e linearidade (exigindo origem atualizada) → `fast-forward merge` (gab. D) *(p. 66–67; repetida p. 74–75)*.
> - **FGV, PGM Niterói 2023 (Q4001417545):** no `.gitlab-ci.yml` com Docker, subseções para imagem principal do build e imagem do banco de dados auxiliar, respectivamente → `image e services` (gab. A) *(p. 81)*.








---



