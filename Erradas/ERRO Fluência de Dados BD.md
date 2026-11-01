---
materia:
tipo: caderno-de-erros
tags:
---
# 📉 Caderno de Erros: [[P2 - Fluência de Dados BD]]

> [!info] Regra de Ouro
> Copie apenas o estritamente necessário. O objetivo não é reescrever a aula, é registrar a "pegadinha" da banca e a lacuna do seu conhecimento.

---

## 🎯 Mapeamento de Pontos Cegos
*(Liste aqui os subtópicos dessa matéria que você percebeu que são o seu "calcanhar de Aquiles" nas baterias do TEC)*
- **Bloco A de BD, primeiro caderno (C01 TINFO [BD] Ninja, 22/10/2026): 5 erros em 5 tópicos diferentes** (projeto lógico × físico, locks, federado, chave-valor, paginação de sombra), o que aponta para matéria ainda nova (todos os headings do Bloco A estão com domínio 0). Dois pontos para voltar: (1) **isolamento × atomicidade distribuída**: lock exclusivo evita dirty read, 2PC/3PC só confirmam transação distribuída (#2792738); (2) **"nunca"/"exige" em recuperação**: diretório de sombra nunca é alterado, mas pode ficar na memória e não exige log em monousuário (#3176031). Federado (#3076413) não está no cofre; o heading "Outros Tipos e Modelos" está vazio.
- **Padrão comportamental, CEBRASPE (22/10/2026):** os 2 itens C/E do TCE-AC (#3076413 e #3076438) eram **Certo** e marquei **Errado** nos dois. Em ambos o item era literal ao livro; o que pesou foi a desconfiança de frase que parece forçada ("autonomia × centralizado", "menos adequados"). Em item C/E de TI, procurar o que está errado antes de marcar Errado: se nada contradiz o conceito, é Certo.

---

## ❌ Registro de Erros (TEC Concursos)

*(Copie e cole o modelo abaixo para cada nova questão errada)*

> [!bug] TEC: Q[Número] - [Banca]
> **Onde caí:** *(Descreva rapidamente por que errou)*
> **A Regra:** *(A explicação direta para não errar mais)* `#tec/erro`
> **Revisão Ativa:** [Pegadinha/Conceito da Questão] :: [A Regra Certa] 


---

# CEBRASPE
- #banca/cebraspe 

- Para ser uma entidade **associativa** precisaria ser um <mark style="background:rgba(5, 117, 197, 0.2)">relacionamento muitos para muitos</mark>;
Relacionamentos:
1:1 (Fusão de tabelas);
1:N ( Criação de mais uma coluna do lado N com a chave estrangeira do lado 1);
N:N ( Criação de mais uma tabela chamada de ''entidade associativa a qual herda a chave primária das outras duas tabelas).

- A **modelagem do tipo relacional** organiza os dados em forma de **tabelas**, **com linhas e colunas**, e utiliza os elementos de medidas e dimensões.
- Logo, no modelo relacional de dados todas as relações necessitam de uma chave primária formada por uma ou mais ~~tuplas~~ <mark style="background:#fff88f">colunas</mark> que identificam um único registro <mark style="background:rgba(74, 82, 199, 0.2)">/ linha/ tupla.</mark>
<mark style="background:rgba(5, 117, 197, 0.2)">- Tuplas = linhas = registros = instâncias;</mark>
<mark style="background:rgba(5, 117, 197, 0.2)">- Colunas = Campos = Atributos = Domínios = Cabeçalhos;</mark>
<mark style="background:rgba(5, 117, 197, 0.2)">- Tabelas = Relações = Entidades.</mark>

- **ITEM CERTO**. Em questões de concurso, especialmente aquelas que abordam conceitos teóricos de normalização, o foco está no entendimento **canônico** das formas normais. Nesse contexto, a 5FN é considerada a forma normal que elimina todas as anomalias **passíveis de serem resolvidas por projeções**.




# FCC
- #banca/fcc 

# FGV
- #banca/fgv 

# OUTRAS BANCAS 
- #banca/outras

---

## 💭 Dúvidas respondidas

*(Dúvidas tiradas com `/tirar-duvida`, com a questão e o apontamento. Uma por callout, agrupadas por dia: o dia mais novo fica no topo e cada dia é um bloco recolhível.)*

### 01/11

> [!calendar]- 📅 01/11/2026 (1 dúvida · clique para expandir)
> > [!question]- 01/11 · Fluência de Dados [BD] · Treino de ETL, transformação (estilo FCC, item ilustrativo, sem lastro de prova) — pivotamento é linhas em colunas; derretimento é o inverso
> > Sobre as operações de transformação no ETL:
> >
> > (A) A junção cria novos valores por regra de negócio, a partir de valores já existentes.
> > (B) A derivação une registros de fontes diferentes por um campo-chave.
> > (C) <mark style="background:rgba(163, 67, 31, 0.2)">O pivotamento transforma colunas em linhas.</mark>
> > (D) <mark style="background:#affad1">O derretimento é o inverso do pivotamento e transforma colunas em linhas.</mark>
> > (E) A agregação (GROUP BY) não admite função de contagem.
> >
> > **Marquei:** 🟥 C (com certeza `!`, ilusão de saber) · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > <mark style="background:#fff88f">Pivotamento</mark> vira **linhas em colunas** (tabela dinâmica); o <mark style="background:#fff88f">derretimento</mark> faz o caminho de volta, **colunas em linhas**. A C e a D descrevem o mesmo movimento (colunas → linhas), e só o derretimento tem esse nome. **(A)** e **(B)** trocam junção (une por chave) e derivação (calcula valor novo). **(E)** erra: a agregação aceita soma, média, contagem, máximo e mínimo.
> > >
> > > [!example]- 🧩 Quadro
> > > | Operação | O que faz |
> > > | --- | --- |
> > > | Pivotamento | linhas → colunas |
> > > | **Derretimento** | colunas → linhas |
> > > | Junção | une tabelas por chave |
> > > | Derivação | aplica regra de negócio e gera valor novo |
> > > | Agregação (GROUP BY) | agrupa; soma, média, contagem, máximo, mínimo |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca troca o **nome** da operação, não o efeito: a descrição "colunas em linhas" é verdadeira, mas pertence ao derretimento. Erro com certeza: releia a tabela da nota antes de refazer.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#Transformação]] (`MATERIAS/P2 - Fluência de Dados BD.md:923` e `:924`) · grifado em vermelho
> > > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:921-925`; agregação: [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q19]]

### 22/10

> [!calendar]- 📅 22/10/2026 (5 dúvidas · clique para expandir)
> > [!question]- 22/10 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Auditor Fiscal Tributário, Pref. Cuiabá, 2024) — Fases do projeto de banco de dados: lógico × físico
> > Um projeto de banco de dados é composto de várias etapas (também chamadas de projetos ou subprojetos), como o projeto de esquema de banco de dados, o projeto dos programas que acessam e atualizam os dados e o projeto de segurança para controlar o acesso aos dados. Com relação ao projeto de banco de dados, considere as afirmações abaixo:
> >
> > I. A fase inicial do projeto é especificar as necessidades de dados dos prováveis usuários do sistema, através de descrições textuais e gráficas.
> > II. O projeto conceitual traduz as necessidades dos usuários para um esquema conceitual, como por exemplo o modelo entidade-relacionamento. Bem como, nesta fase, é elaborado uma especificação das necessidades funcionais (os usuários descrevem os tipos de operações que serão realizadas sobre os dados).
> > III. O projeto lógico mapeia o esquema conceitual de alto nível para um modelo físico do sistema de banco de dados, como definição de tabela e seus relacionamentos.
> > IV. Na fase do projeto físico, o projetista especifica os recursos físicos do esquema resultante do modelo lógico. Esses recursos incluem a forma de organização do arquivo e as estruturas de armazenamento internas.
> >
> > Está correto o que se afirma em
> >
> > (A) I, apenas.
> > (B) I e II, apenas.
> > (C) I e III, apenas.
> > (D) <mark style="background:#affad1">I, II e IV apenas.</mark>
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">I, II, III, IV.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > **III** é a única errada: o projeto lógico mapeia o esquema conceitual para um <mark style="background:#fff88f">modelo lógico</mark> (no relacional: tabelas, chaves, domínios), e só o **projeto físico** lida com recursos físicos (SGBD, armazenamento, índices). **I** (levantamento de requisitos), **II** (conceitual, com MER) e **IV** (físico: organização de arquivo e estruturas internas) estão certas.
> >
> > > [!example]- 🧩 Quadro
> > > | Fase | O que produz | Pergunta-chave |
> > > | --- | --- | --- |
> > > | Requisitos | Necessidades dos usuários, em texto e diagramas | O que o usuário precisa? |
> > > | Conceitual | Esquema de alto nível (MER), sem detalhe de implementação | Quais entidades e relacionamentos? |
> > > | **Lógico** | Esquema no modelo de dados escolhido (tabelas, chaves); <span class="g-cond">ainda sem SGBD obrigatório</span> | Como fica no modelo relacional? |
> > > | **Físico** | Escolha do SGBD, armazenamento, acesso, desempenho | Como fica no disco? |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A banca troca **físico** por **lógico** no destino do mapeamento (item III). Tabela e relacionamento são lógicos; arquivo e estrutura de armazenamento são físicos.
> >
> > > [!tip] 💡 Macete
> > > Conceitual = **O quê** (MER) · Lógico = **Como no modelo** (tabelas) · Físico = **Como no disco** (SGBD, índices).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#modelagem de um banco de dados]] — **já estava no cofre** (as 4 fases, linhas 426–432, com o "ainda não existe a obrigatoriedade de definição de um SGBD específico" do projeto lógico). Nada a grifar agora. Heading de índice: [[P2 - Fluência de Dados BD#- Conceitos e Fases de Projeto e Modelagem de Dados]] (sem corpo).
> > > **Fonte:** TEC #3195677 · comentário do TEC (Elmasri/Navathe, Heuser, Date) · cofre `MATERIAS/P2 - Fluência de Dados BD.md:428`
>
> > [!question]- 22/10 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Auditor de Contas Públicas, CGE-PB, 2024) — Transações: o que evita dirty read
> > Na operação normal de um banco de dados relacional, as transações que alteram dados podem incluir os comandos commit e rollback.
> >
> > O mecanismo usualmente utilizado nos gerenciadores de bancos de dados para evitar o dirty read, enquanto a transação não for encerrada, é conhecido como:
> >
> > (A) Trigger;
> > (B) Shared lock;
> > (C) <mark style="background:#affad1">Exclusive lock;</mark>
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">Two-phase commit;</mark>
> > (E) Three-phase commit.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > <mark style="background:#fff88f">Exclusive lock</mark> (bloqueio de escrita): enquanto T1 altera o dado e não dá commit/rollback, nenhuma outra transação lê nem escreve nele. Sem ele, T2 leria dado <span class="g-cond">não confirmado</span> que T1 pode reverter (leitura suja).
> > >
> > > **(D)** 2PC e **(E)** 3PC são protocolos de **efetivação em sistemas distribuídos** (atomicidade: ou todos confirmam, ou todos cancelam), não de bloqueio. **(B)** shared lock permite que outros leiam, então não impede dirty read; está mais ligado à leitura não repetitiva. **(A)** trigger é gatilho por evento, sem relação com concorrência.
> >
> > > [!example]- 🧩 Quadro
> > > | Anomalia | Ocorre em | Quem previne |
> > > | --- | --- | --- |
> > > | Leitura suja | READ UNCOMMITTED | Bloqueio **exclusivo** (T2 não lê o que T1 alterou sem confirmar) |
> > > | Leitura não repetitiva | READ UNCOMMITTED e READ COMMITTED | Bloqueio **compartilhado** mantido |
> > > | Fantasmas | READ UNCOMMITTED, READ COMMITTED e REPEATABLE READ | Isolamento mais forte |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > "Commit" aparece no enunciado e atrai **two-phase commit**. Mas 2PC trata de confirmar transação **distribuída**, e a pergunta é de **isolamento** (concorrência). Commit no nome ≠ controle de concorrência.
> >
> > > [!tip] 💡 Macete
> > > Isolamento (o "I" do ACID) = **locks**. Atomicidade em vários bancos = **2PC/3PC**.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#Banco de dados relacional; modelo entidade-relacionamento; normalização]] — o comentário das alternativas A–E (trigger, shared, exclusive, 2PC, 3PC) **já estava no cofre**, nas linhas 452–456, dentro dessa seção (fora do heading próprio [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]], que está sem corpo). Os níveis de isolamento × anomalias do quadro vieram só do comentário do TEC.
> > > **Fonte:** TEC #2792738 · comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados BD.md:452`
>
> > [!question]- 22/10 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · CEBRASPE (Analista de TI, TCE-AC, 2024) — Banco de dados federado
> > (C/E) Em um banco de dados federado, cada banco de dados mantém sua estrutura e gerenciamento próprios, enquanto a federação permite que os bancos sejam acessados e consultados de maneira centralizada.
> >
> > **Marquei:** 🟥 Errado · **Gabarito:** 🟩 Certo
> >
> > > [!success] ✅ Resposta — Certo
> > > No SGBD federado cada sistema membro é <mark style="background:#fff88f">autônomo</mark> (esquema, armazenamento e DBA próprios), e uma camada de integração (middleware) com <span class="g-comp">esquema global</span> permite consultar tudo de forma unificada. A autonomia é **local**; o acesso é **integrado**.
> >
> > > [!example]- 🧩 Quadro
> > > | | Federado | Multibanco de dados |
> > > | --- | --- | --- |
> > > | Autonomia local | Alta | Completa |
> > > | Esquema global | **Existe** (visão compartilhada pelas aplicações) | **Não existe** (construído conforme a aplicação) |
> > > | Acesso | Unificado, via middleware | Cada base pelo seu esquema |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > O item mistura duas ideias que parecem opostas (autonomia × acesso centralizado) e ambas são verdadeiras no federado. "Sem esquema global" é do **multibanco**, não do federado.
> >
> > > [!info] 🔗 Na matéria
> > > **Não está no cofre** (busquei "federado" em `P2 - Fluência de Dados BD.md` e não achei). Heading onde caberia: [[P2 - Fluência de Dados BD#- Outros Tipos e Modelos de Bancos de Dados]] (sem corpo). Conteúdo veio só do comentário do TEC (Elmasri/Navathe, 6ª ed.).
> > > **Fonte:** TEC #3076413 · comentário do TEC
>
> > [!question]- 22/10 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · CEBRASPE (Analista de TI, TCE-AC, 2024) — NoSQL chave-valor: limites de consulta entre armazenamentos
> > (C/E) Os armazenamentos de pares chave-valor são os menos adequados para uso em sistemas que precisam consultar dados em diferentes armazenamentos de pares chave-valor.
> >
> > **Marquei:** 🟥 Errado · **Gabarito:** 🟩 Certo
> >
> > > [!success] ✅ Resposta — Certo
> > > Chave-valor recupera dado <mark style="background:#fff88f">só pela chave exata</mark>: não tem linguagem de consulta padrão, junção nem filtro por atributo interno, e cada tecnologia usa comandos próprios. Consultar vários armazenamentos exige lógica na aplicação, então é o tipo **menos adequado** para esse cenário (relacionais ou colunares servem melhor).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Frase na forma "menos adequados" sobre um modelo conhecido por velocidade e escala. O item está certo porque a força do modelo (acesso simples pela chave) é também o limite para consultas ricas ou cruzadas.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#NoSQL]] — **já estava no cofre**: tabela "Chave/Valor: cache, sessões, alta velocidade" e o comentário dessa mesma afirmativa (linhas 490–492). Nada a grifar agora.
> > > **Fonte:** TEC #3076438 · comentário do TEC (cita Aerospike e dev.to) · cofre `MATERIAS/P2 - Fluência de Dados BD.md:490`
>
> > [!question]- 22/10 (mesma captura, sem hora registrada) · Fluência de Dados [BD] · FGV (Analista de Políticas Públicas, SEPLAG Niterói, 2024) — Recuperação: paginação de sombra
> > No contexto de recuperação de transações em banco de dados, a paginação de sombra é a técnica que mantém as informações originais modificadas por uma transação que foi cancelada.
> >
> > Assinale a opção que corresponde a um aspecto da paginação de sombra.
> >
> > (A) Exige o uso de um log em um ambiente monousuário.
> > (B) <mark style="background:#affad1">Durante a execução da transação, o diretório de sombra nunca é modificado.</mark>
> > (C) Como a recuperação envolve desfazer e refazer itens de dados, pode ser classificada como UNDO/REDO.
> > (D) Para fins de recuperação, considera a base de dados formada por uma série de páginas de disco de tamanho variável.
> > (E) <mark style="background:rgba(163, 67, 31, 0.2)">O diretório de sombra nunca é mantido na memória principal.</mark>
> >
> > **Marquei:** 🟥 E · **Gabarito:** 🟩 B
> > **Obs.:** o cabeçalho do comentário do TEC diz "Gabarito: LETRA A", mas o JSON marca B como correta e o corpo do comentário também (A é "ERRADA"). Registrei B.
> >
> > > [!success] ✅ Resposta — B
> > > Ao iniciar a transação, o diretório ativo é copiado para um <mark style="background:#fff88f">diretório de sombra</mark>, gravado em disco e <span class="g-cond">não modificado</span> durante a transação. As páginas alteradas vão para blocos novos e só o diretório ativo é atualizado. Se falhar, basta descartar o ativo e voltar ao de sombra.
> > >
> > > **(A)** em ambiente <span class="g-cond">monousuário</span> a técnica **não exige** log (em multiusuário, sim, com checkpoints). **(C)** é **NO-UNDO/NO-REDO**: não desfaz nem refaz. **(D)** páginas de tamanho <span class="g-num">fixo</span>, não variável. **(E)** o diretório de sombra **pode** ficar na memória principal se não for muito grande.
> >
> > > [!example]- 🧩 Quadro
> > > | Alternativa | Afirma | Realidade |
> > > | --- | --- | --- |
> > > | A | Exige log em monousuário | Não exige; multiusuário sim |
> > > | C | UNDO/REDO | **NO-UNDO/NO-REDO** |
> > > | D | Páginas de tamanho variável | Tamanho **fixo** |
> > > | E | Diretório de sombra nunca na memória | Pode ficar na memória, se couber |
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > B e E usam "**nunca**", e só B é certa: o diretório de sombra nunca muda, mas pode ficar na memória "se não for muito grande". O livro diz o segundo no condicional, então "nunca" ali é a troca. A ("exige") e D ("variável") também invertem um detalhe.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Fluência de Dados BD#RECUPERAÇÃO DE DADOS]] — o cofre só traz a definição geral (cópia "sombra" antes da modificação, evita logs complexos). **Faltam** diretório ativo × de sombra, NO-UNDO/NO-REDO, páginas de tamanho fixo e a condição do log em multiusuário; vieram do comentário do TEC (Navathe, p. 552–553).
> > > **Fonte:** TEC #3176031 · comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados BD.md:420`
