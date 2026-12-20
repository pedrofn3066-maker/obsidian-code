---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 990892132
caderno: "Estratégia RFB · 14. Bancos de dados relacionais"
materia: Fluência de Dados BD
questoes: 20
banca: "FGV"
bancas: {"FGV": 20}
ano_min: 2018
ano_max: 2025
fiscal_pct: 20
fonte: "inbox/RFB/Fluencia-Dados/md/14. Bancos de dados relacionais.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 14. Bancos de dados relacionais]]"
---
# Caderno — Estratégia RFB · 14. Bancos de dados relacionais

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/14. Bancos de dados relacionais.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 20. No mapa de headings: 20.

## Conceitos e Fundamentos de Modelo Relacional (12)

### Q1 · #4002154201 · FGV Técnico da Defensoria Pública - Técnico em Informática - Classe A (DPE RO) 2025 · sem resposta

*Defensoria Pública do Estado de Rondônia* · p. 50

Restrições de integridade em bancos de dados relacionais garantem a consistência e a validade dos dados armazenados. Essas
regras são fundamentais para evitar inconsistências e preservar a confiabilidade das informações.
No contexto de restrições de integridade em bancos de dados relacionais, o conceito de restrição de integridade

- **A)** de entidade especifica a impossibilidade de assunção de valor de chave primária nulo. ✅
- **B)** de estado define o contexto de mudanças no estado de uma relação.
- **C)** de unicidade é inerente ao contexto de chaves de busca secundárias.
- **D)** referencial trata da coesão entre o modelo conceitual e o lógico de dados.
- **E)** semânticas compatibilizam a definição da intenção e da extensão de uma relação.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
>
> (a) Correto. A restrição de integridade de entidade realmente proíbe que uma chave primária tenha valores nulos,
> garantindo que cada registro em uma tabela seja identificável de forma única.
> (b) Errado. A restrição de estado não é uma categoria padrão em bancos de dados relacionais; as restrições geralmente
> se referem a entidades, domínios, unicidade e referencial.
> (c) Errado. A restrição de unicidade se aplica a chaves primárias e não a chaves de busca secundárias, que podem ter
> valores duplicados, desde que não sejam chaves primárias.
> (d) Errado. A restrição referencial assegura a integridade entre tabelas relacionadas, não se referindo à coesão entre
> modelos conceitual e lógico, mas sim à consistência dos dados entre tabelas.
> (e) Errado. Restrições semânticas não são um tipo padrão de restrição de integridade em bancos de dados relacionais;
> as definições de intenção e extensão não se encaixam nas categorias tradicionais de restrições.
> Gabarito: Letra A

### Q2 · #4001677879 · FGV Analista - Tecnologia da Informação - Ciências de Dados - Perfil 7 (CVM) 2024 · sem resposta

*Comissão de Valores Mobiliários* · p. 109

O modelo relacional representa o banco de dados como uma coleção de relações. Considere a relação COLABORADOR
apresentada a seguir, cuja chave primária é Matricula.
COLABORADOR
CARDINALIDADE
IDENTIFICADOR
NÃO IDENTIFICADOR
MUITOS-PARA-MUITOS
–
ZERO, UM OU MUITOS
ZERO OU UM
UM OU MAIS
UM A EXATAMENTE N
RELACIONAMENTO
IDENTIFICADOR
NÃO IDENTIFICADOR
RELACIONAMENTO
OPCIONAL
–

Na relação COLABORADOR, o(a):

- **A)** superchave padrão é representada pelos atributos Matricula e Cpf;
- **B)** estado de relação atual reflete a cardinalidade dos domínios e o produto cartesiano;
- **C)** ordenação das tuplas faz parte da definição da relação sendo influenciada pela alteração da ordem das tuplas;
- **D)** domínio de cada atributo é um conjunto de valores atômicos, indivisível em se tratando de modelo relacional formal; ✅
- **E)** restrição de integridade referencial garante que nenhum valor da chave primária será NULL.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Errado. A superchave pode ser qualquer conjunto de atributos que identifique unicamente uma tupla. Como a
> matrícula já é única, não há necessidade de combiná-la com o CPF para formar uma superchave "padrão".
> (b) Errado. O estado atual da relação representa os dados armazenados no momento, mas não reflete diretamente a
> cardinalidade dos domínios nem o produto cartesiano.
> (c) Errado. A ordem das tuplas não importa no modelo relacional. Relações são conjuntos matemáticos e, portanto,
> não têm ordenação definida.
> (d) Correto. No modelo relacional formal, cada atributo deve ter valores atômicos, ou seja, indivisíveis, como exige a 1ª
> Forma Normal (1FN).
> (e) Errado. A integridade que garante que uma chave primária não seja NULL é a restrição de integridade de entidade,
> não a de integridade referencial (que se aplica às chaves estrangeiras).
> Gabarito: Letra D

### Q3 · #4002300599 · FGV Analista de Gestão - Tecnologia da Informação (AgSUS) 2025 · sem resposta

*Agência Brasileira de Apoio à Gestão do Sistema Único de Saúde* · p. 110

Apesar do modelo relacional de bancos de dados ter sido criado por volta dos anos 1970 ele ainda é amplamente utilizado
tanto no mercado quanto nas organizações públicas. A respeito do modelo relacional de bancos de dados, é correto afirmar
que

- **A)** As chaves são a espinha dorsal do modelo para garantir a unicidade e estabelecer ligações entre as tabelas. ✅
- **B)** Os dados são organizados em tabelas multidimensionais onde cada tabela é composta por linhas, colunas e índices.
- **C)** Os dados são exclusivamente armazenados em arquivos binários, semiestruturados ou não estruturados.
- **D)** O modelo usa chaves primárias que são atributos em uma tabela que referência a chave candidata de outra tabela, criando uma ligação entre elas.
- **E)** A estrutura lógica dos dados não é separada da sua estrutura física. Isso permite modificar como os dados são armazenados sem afetar os aplicativos que os utilizam.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Correto. As chaves são fundamentais no modelo relacional, pois garantem a unicidade dos registros e permitem a
> criação de relacionamentos entre diferentes tabelas, essencial para a integridade dos dados.
> (b) Errado. O modelo relacional organiza dados em tabelas bidimensionais, compostas por linhas e colunas, e não em
> tabelas multidimensionais.
> (c) Errado. O modelo relacional armazena dados em tabelas estruturadas, não exclusivamente em arquivos binários ou
> não estruturados.
> (d) Errado. Chaves primárias referenciam chaves candidatas de outras tabelas, mas a afirmação não é precisa, pois não
> menciona que a chave primária é única na tabela onde reside.
> (e) Errado. No modelo relacional, a estrutura lógica dos dados é separada da estrutura física, permitindo que mudanças
> na forma de armazenamento não afetem os aplicativos que acessam os dados.
> Gabarito: Letra A

### Q4 · #4002271770 · FGV Auditor de Controle Externo - Contas Públicas (TCE PE) 2025 · sem resposta

*Tribunal de Contas do Estado de Pernambuco* · p. 111

Texto de apoio 

Bancos de dados são serviços que permitem armazenamento, gerenciamento e recuperação de dados, de forma eficiente e
escalável.
Enunciado
Considerando as características dos bancos de dados relacionais, assinale a afirmativa que descreve corretamente esse tipo de
tecnologia.

- **A)** Implementa um tipo de banco de dados distribuído focado em dados não estruturados e em vetores agrupados com base na similaridade.
- **B)** Elimina a necessidade de vincular tabelas, possuindo recursos integrados de fragmentação e alta disponibilidade que facilitam o dimensionamento horizontal.
- **C)** Exige esquemas e vinculação de tabelas, com foco no gerenciamento de conjuntos de dados estruturados e semiestruturados em formatos específicos, tipicamente associados a bancos de dados transacionais. ✅
- **D)** Implementa pontos de dados representados por vetores com número fixo de dimensões.
- **E)** Utiliza armazenamento de dados em estruturas de dados, como um documento JSON, sem utilizar esquema.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. Bancos de dados relacionais não são focados em dados não estruturados ou em vetores, mas sim em dados
> estruturados organizados em tabelas.
> (b) Errado. Bancos de dados relacionais requerem vinculação de tabelas e não eliminam essa necessidade, além de não
> serem especificamente projetados para fragmentação e dimensionamento horizontal.
> (c) Correto. Bancos de dados relacionais exigem esquemas e vinculação de tabelas, focando no gerenciamento de
> dados estruturados, tipicamente usados em aplicações transacionais.
> (d) Errado. A descrição se refere a bancos de dados orientados a grafos ou não relacionais, que utilizam vetores, não
> se aplicando a bancos de dados relacionais.
> (e) Errado. Essa característica é típica de bancos de dados NoSQL, que utilizam formatos como JSON, enquanto
> bancos de dados relacionais utilizam esquemas rígidos.
>
> Gabarito: Letra C

### Q5 · #4002154200 · FGV Técnico da Defensoria Pública - Técnico em Informática - Classe A (DPE RO) 2025 · sem resposta

*Defensoria Pública do Estado de Rondônia* · p. 114

Proposto há mais de cinquenta anos, o modelo relacional de banco de dados continua sendo uma alternativa eficiente para
aplicações convencionais.
Um dos conceitos básicos do modelo relacional é o de que

- **A)** o domínio de uma relação representa o conjunto de valores atômicos ou compostos, com tipos de dados associados.
- **B)** o significado de um valor NULL em um atributo de uma tupla indica um valor que pode ser interpretado como zero.
- **C)** seu estado pode ser interpretado como uma declaração ou um tipo de asserção sobre entidades ou relacionamentos.
- **D)** sua sustentação baseia-se no princípio da primeira forma normal, no qual cada valor em uma tupla é atômico. ✅
- **E)** uma relação preserva o conceito de ordenação de suas tuplas, sustentada em sua chave primária.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. O domínio de uma relação refere-se ao conjunto de valores atômicos que um atributo pode assumir, mas
> não inclui valores compostos. Cada atributo deve ter um tipo de dado específico.
> (b) Errado. O valor NULL indica a ausência de um valor, não deve ser interpretado como zero. Zero é um valor
> numérico, enquanto NULL representa a falta de informação.
> (c) Errado. O estado de uma relação não é uma declaração sobre entidades, mas sim uma representação de dados em
> um determinado momento, refletindo as tuplas e seus atributos.
> (d) Correto. O princípio da primeira forma normal exige que cada valor em uma tupla seja atômico, ou seja, indivisível,
> garantindo a integridade dos dados no modelo relacional.
> (e) Errado. No modelo relacional, a ordem das tuplas não é garantida, pois as relações são conjuntos matemáticos. A
> chave primária não impõe uma ordenação nas tuplas.
>
> Gabarito: Letra D

### Q6 · #4001628519 · FGV Técnico de Nível Superior - Analista de Sistemas Computacionais - Analista de Governança (TJ MS) 2024 · sem resposta

*Tribunal de Justiça do Estado de Mato Grosso do Sul* · p. 115

Os principais sistemas de informação de uma organização armazenam seus dados transacionais em bancos de
dados relacionais que são  estruturados em tabelas que se relacionam entre si por meio da implementação de:

- **A)** chaves; ✅
- **B)** índices;
- **C)** matrizes;
- **D)** métricas;
- **E)** nós e arestas.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas.
> A letra A está correta.
> Correto. As chaves são fundamentais em bancos de dados relacionais, pois permitem a identificação única de registros
> e a criação de relacionamentos entre tabelas, garantindo a integridade referencial.
> A letra B está incorreta.
> Errado. Índices são utilizados para otimizar a busca e o acesso aos dados, mas não estabelecem relacionamentos entre
> tabelas.
> A letra C está incorreta.
> Errado. Matrizes não são um conceito aplicável em bancos de dados relacionais, que utilizam tabelas para organizar
> dados.
> A letra D está incorreta.
> Errado. Métricas referem-se a medidas de desempenho e não têm relação com a estruturação de dados em bancos de
> dados relacionais.
> A letra E está incorreta.
>
> Errado. Nós e arestas são conceitos da teoria dos grafos, não se aplicam diretamente à estruturação de dados em
> bancos de dados relacionais.

### Q7 · #4001849467 · FGV Analista de Tecnologia da Informação - Gestão de Serviços de TIC (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 116

Em um banco de dados relacional, a integridade referencial garante que

- **A)** todas as tuplas em uma tabela sejam únicas.
- **B)** os valores em uma coluna estejam dentro de um intervalo permitido.
- **C)** os relacionamentos entre tabelas sejam consistentes, prevenindo a criação de registros órfãos. ✅
- **D)** o banco de dados seja protegido contra acessos não autorizados.
- **E)** o desempenho das consultas seja aprimorado através da criação de índices.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. A unicidade das tuplas é garantida pela chave primária, não pela integridade referencial;
> (b) Errado. A integridade de domínio assegura que os valores em uma coluna respeitem um intervalo ou conjunto
> permitido, não a integridade referencial;
> (c) Correto. A integridade referencial assegura que os relacionamentos entre tabelas sejam mantidos, evitando registros
> órfãos, ou seja, referências a dados inexistentes;
> (d) Errado. A proteção contra acessos não autorizados é uma questão de segurança, não de integridade referencial;
> (e) Errado. A criação de índices melhora o desempenho das consultas, mas não está relacionada à integridade
> referencial.
> Gabarito: Letra C

### Q8 · #4001850118 · FGV Analista de Processamento (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 116

Em um banco de dados relacional, a prática essencial para manter a consistência dos dados e garantir que os relacionamentos
entre as tabelas sejam válidos é

- **A)** utilizar apenas chaves primárias em todas as tabelas, incluindo as tabelas de fatos em um modelo dimensional.
- **B)** criar relacionamentos entre tabelas sem definir restrições ou regras de integridade.
- **C)** estabelecer chaves estrangeiras que façam referência a chaves primárias em outras tabelas, assegurando a validade dos dados relacionados. ✅
- **D)** desativar a funcionalidade de exclusão em cascata ao remover registros, mesmo que isso possa levar a dados inconsistentes.
- **E)** evitar a aplicação de qualquer tipo de restrição ou regra nas tabelas, permitindo máxima flexibilidade na inserção de dados.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. Embora chaves primárias sejam importantes, não são suficientes sozinhas para garantir a consistência dos
> dados em um banco relacional, especialmente em modelos dimensionais.
> (b) Errado. Criar relacionamentos sem definir restrições compromete a integridade referencial, podendo resultar em
> dados inconsistentes e inválidos.
> (c) Correto. Estabelecer chaves estrangeiras que referenciam chaves primárias é fundamental para garantir a integridade
> referencial, assegurando que os dados relacionados sejam válidos e consistentes.
> (d) Errado. Desativar a exclusão em cascata pode levar a inconsistências, pois registros relacionados podem
> permanecer em tabelas, mesmo que o registro principal tenha sido removido.
> (e) Errado. Evitar restrições compromete a integridade dos dados, permitindo a inserção de dados inválidos e
> inconsistentes, o que é prejudicial para a qualidade do banco de dados.
> Gabarito: Letra C

### Q9 · #4001678670 · FGV Tecnologista Júnior I - Operação de Sistemas Espaciais Embarcados (INPE) 2024 · sem resposta

*Instituto Nacional de Pesquisas Espaciais* · p. 117

Relativamente a Bancos de Dados Relacionais, analise os itens a seguir.
I. As tabelas são os componentes fundamentais de um banco de dados relacional e são usadas para organizar e armazenar
dados de forma estruturada.
II. As tabelas podem estar relacionadas entre si por meio de chaves estrangeiras.

III. Os relacionamentos em um banco de dados relacionais são conexões lógicas entre diferentes tabelas que permitem
combinar dados e estão restritos a relacionamentos um-para-um entre tabelas.
IV. SQL (Structured Query Language) é uma linguagem usada exclusivamente para definir a estrutura dos dados, o que inclui
a criação, alteração da estrutura e deleção de tabelas. Para manipular dados em um banco de dados relacional (consultar,
inserir, deletar e alterar registros) é necessário utilizar outra linguagem.
V. A chave primária é uma coluna (ou conjunto de colunas) com valor único para cada linha de uma tabela e é usada para
identificar registros de forma única.
Está correto o que se afirma em

- **A)** I, II e III, apenas.
- **B)** II, IV e V, apenas.
- **C)** I, III e V, apenas.
- **D)** I, II e V, apenas. ✅
- **E)** I, III e IV, apenas.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. As tabelas são, de fato, os componentes fundamentais de um banco de dados relacional, organizando
> dados de forma estruturada.
> (II) Correto. As tabelas podem ser relacionadas por chaves estrangeiras, permitindo a integridade referencial entre os
> dados.
> (III) Errado. Os relacionamentos em bancos de dados relacionais não se restringem a um-para-um; podem ser um-para-
> muitos ou muitos-para-muitos.
> (IV) Errado. SQL é uma linguagem que permite tanto a definição da estrutura dos dados quanto a manipulação dos
> mesmos, incluindo consultas e alterações.
> (V) Correto. A chave primária identifica registros de forma única, garantindo a integridade dos dados em uma tabela.
> Gabarito: Letra D

### Q10 · #4001678673 · FGV Tecnologista Júnior I - Desenvolvimento de Software Para Operação de Satélites (INPE) 2024 · sem resposta

*Instituto Nacional de Pesquisas Espaciais* · p. 119

Em relação a Bancos de Dados Relacionais, analise as afirmativas a seguir.
I. As tabelas são os componentes fundamentais de um banco de dados relacional e são usadas para organizar e armazenar
dados de forma estruturada.
II. A chave primária é uma coluna (ou conjunto de colunas) com valor único para cada linha de uma tabela e é usada para
identificar registros de forma única.
III. Os relacionamentos em um banco de dados relacionais são conexões lógicas entre diferentes tabelas que permitem
combinar dados e estão restritos a relacionamentos um-para-um entre tabelas.
IV. A sigla ACID está relacionada à manipulação de dados em bancos de dados relacionais onde o “I” da sigla refere-se à
inserção (Insert) de registros em uma tabela e o “D” à deleção (Delete) de registros em uma tabela.
V. As tabelas podem estar relacionadas entre si por meio de chaves estrangeiras.
Está correto o que se afirma em

- **A)** I, II e IV, apenas.
- **B)** I, III e V, apenas.
- **C)** III, IV e V, apenas.
- **D)** I, III e IV, apenas. ✅
- **E)** I, II e V, apenas.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. As tabelas são, de fato, os componentes fundamentais de um banco de dados relacional, organizando e
> armazenando dados de forma estruturada.
> (II) Correto. A chave primária é uma coluna ou conjunto de colunas que garante a unicidade dos registros em uma
> tabela, permitindo a identificação única de cada linha.
> (III) Errado. Os relacionamentos em bancos de dados relacionais não se restringem apenas a um-para-um; podem ser
> um-para-muitos e muitos-para-muitos.
>
> (IV) Errado. O "I" da sigla ACID refere-se à "Atomicidade" e não à inserção, enquanto o "D" refere-se à "Durabilidade",
> não à deleção.
> (V) Correto. As tabelas podem ser relacionadas entre si através de chaves estrangeiras, que estabelecem vínculos entre
> dados de diferentes tabelas.
> Gabarito: Letra E

### Q14 · #4001072686 · FGV Agente de Tributos Estaduais - Tecnologia da Informação (SEFAZ BA) 2022 · sem resposta

*Secretaria de Estado da Fazenda da Bahia* · p. 122

Considerando as restrições do modelo de dados relacionais e os esquemas de bancos de dados relacionais, aquelas que não
podem ser expressas diretamente nos modelos de dados e, portanto, devem ser expressas e impostas pelos programas de
aplicação, denominam-se restrições

- **A)** inerentes
- **B)** explicitas
- **C)** de atributo
- **D)** semânticas ✅
- **E)** de domínio

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. Restrições inerentes referem-se a limitações que são parte do próprio modelo de dados, não necessitando
> de imposição externa.
> (b) Errado. Restrições explícitas são aquelas definidas diretamente no esquema do banco de dados, como chaves
> primárias e estrangeiras, e não se referem a imposições externas.
> (c) Errado. Restrições de atributo são limitações específicas a valores de atributos, como tipos de dados, e não se
> referem a restrições que devem ser impostas por programas de aplicação.
> (d) Correto. Restrições semânticas são aquelas que não podem ser expressas diretamente no modelo relacional e
> precisam ser implementadas na lógica da aplicação, garantindo a integridade dos dados.
> (e) Errado. Restrições de domínio definem os valores permitidos para um atributo, sendo expressas diretamente no
> modelo de dados, ao contrário das semânticas que requerem imposição externa.
> Gabarito: Letra D

### Q15 · #4001037658 · FGV Especialistas em Saúde - Analista de Banco de Dados (Pref Manaus/AM) 2021 · sem resposta

*Prefeitura de Manaus (AM)* · p. 123

Considere do banco de dados relacional happyhour, que contém três tabelas, a saber.

frequencia (cliente, bar)
preferencia (cliente, cerveja)
oferta (bar, cerveja)

A relação frequencia registra o(s) bar(es) que cada cliente frequenta, e tem dois atributos: nome do cliente e nome do bar;

A relação preferencia armazena a(s) cerveja(s) preferida(s) por cada cliente e tem dois atributos: nome do cliente e nome da
cerveja;

A relação oferta relaciona a(s) cerveja(s) que cada bar serve, também com dois atributos: nome do bar e nome da cerveja.

É dado que todo cliente frequenta pelos menos um bar, que nem todos os clientes têm preferências, que todo bar oferece
pelo menos uma cerveja e que toda cerveja é oferecida pelo menos por um bar.

Assinale o esquema correto para a definição de chaves/identificadores para as tabelas do banco de dados happyhour.

- **A)** Em cada tabela, cada coluna é declarada como identificador pela cláusula unique.
- **B)** Em cada tabela, as duas colunas em conjunto formam a primary key. ✅
- **C)** Nenhuma tabela com especificação de identificador ou primary key.
- **D)** Em cada tabela, cada coluna é declarada como identificador pela cláusula unique e declarada como chave estrangeira para as demais tabelas.
- **E)** Em cada tabela, as duas colunas em conjunto formam a primary key e são declaradas, em conjunto, chaves estrangeiras para as demais tabelas.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas.
> A letra A está incorreta.
> Errado. A cláusula unique garante unicidade, mas não define a coluna como identificador principal, que é a função da
> primary key.
> A letra B está correta.
> Correto. A primary key é composta por uma ou mais colunas que garantem a unicidade dos registros na tabela, sendo
> comum usar duas colunas em conjunto para isso.
> A letra C está incorreta.
> Errado. É fundamental que as tabelas tenham identificadores ou chaves primárias para garantir a integridade referencial
> e a unicidade dos registros.
> A letra D está incorreta.
> Errado. A cláusula unique não é suficiente para definir chaves estrangeiras, que requerem uma relação explícita entre
> tabelas.
> A letra E está incorreta.
>
> Errado. Embora a definição de chaves estrangeiras seja importante, a primary key deve ser definida apenas para
> garantir a unicidade, não necessariamente em conjunto com chaves estrangeiras.

## Visão (View), Triggers, Índices (3)

### Q11 · #4001424425 · FGV Analista Judiciário - Área Administrativa - Especialidade: Análise de Sistemas - Suporte Técnico em 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 120

No contexto de administração de banco de dados relacional, para melhorar o desempenho das consultas aos dados, é uma
prática recomendada:

- **A)** dividir as tabelas em várias partições menores para distribuir os dados;
- **B)** remover todos os índices da tabela para reduzir a sobrecarga de acesso;
- **C)** desnormalizar todas as tabelas para reduzir o número de relacionamentos;
- **D)** adicionar índices adequados às colunas usadas em condições de filtro e junções; ✅
- **E)** aumentar o número de colunas em cada tabela para evitar a necessidade de junções.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. Dividir tabelas em partições pode ajudar, mas não é uma prática universalmente recomendada para todas as
> situações, pois pode aumentar a complexidade da administração.
> (b) Errado. Remover índices pode diminuir a sobrecarga, mas também prejudica o desempenho das consultas, pois os
> índices são essenciais para acelerar o acesso aos dados.
> (c) Errado. Desnormalizar tabelas pode reduzir a complexidade de consultas, mas também pode aumentar a
> redundância e a inconsistência dos dados, o que não é sempre desejável.
> (d) Correto. Adicionar índices adequados às colunas utilizadas em filtros e junções é uma prática recomendada, pois
> melhora significativamente o desempenho das consultas, permitindo acesso mais rápido aos dados.
> (e) Errado. Aumentar o número de colunas pode levar a tabelas mais complexas e não necessariamente evita junções,
> podendo até dificultar a manutenção e a eficiência das consultas.
> Gabarito: Letra D

### Q12 · #4001424119 · FGV Analista Judiciário - Área Administrativa - Especialidade: Análise de Sistemas - Banco de Dados (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 120

O administrador de banco de dados do TJSE deverá projetar um banco de dados relacional para armazenar dados, oriundos
do novo sistema de gestão de processos. O banco de dados armazenará dados sobre processos, autor, advogado, ocorrência,
tipo da ação, município, situação, dentre outros.

Para atender esses requisitos, o administrador deverá criar um banco de dados:

- **A)** com uma única tabela para armazenar todos os dados;
- **B)** separado para cada tabela, distribuindo os dados entre os bancos de dados;
- **C)** com um esquema lógico das tabelas relacionadas, sem definir as chaves estrangeiras;
- **D)** com todas as tabelas desnormalizadas para reduzir a redundância de dados;
- **E)** com um esquema lógico das tabelas relacionadas, mantendo a integridade referencial. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas.
> A letra A está incorreta.
> Errado. Armazenar todos os dados em uma única tabela compromete a organização e a eficiência do banco de dados,
> dificultando a manutenção e a consulta de informações.
> A letra B está incorreta.
> Errado. Criar bancos de dados separados para cada tabela não é uma prática recomendada, pois isso complicaria o
> gerenciamento e a integração dos dados, além de aumentar a complexidade.
> A letra C está incorreta.
> Errado. Um esquema lógico sem definir chaves estrangeiras não garante a integridade referencial, essencial para
> relacionar corretamente os dados entre as tabelas.
> A letra D está incorreta.
> Errado. Tabelas desnormalizadas podem aumentar a redundância de dados, o que é contraproducente em um banco
> de dados relacional, onde a normalização é preferida para evitar duplicações.
> A letra E está correta.
> Correto. Um esquema lógico com tabelas relacionadas e integridade referencial é fundamental para garantir que os
> dados estejam organizados e que as relações entre eles sejam mantidas, promovendo a eficiência e a consistência.

### Q18 · #4001042040 · FGV Analista de Tecnologia da Informação da Fazenda Estadual (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 126

A respeito de índices clusterizados em tabelas de bancos de dados relacionais, analise as afirmativas a seguir.

I. Separam completamente as chaves e os registros da tabela indexada.

II. Podem resultar em ganhos significativos de performance na execução de consultas que acessam registros associados a um
certo valor, como os itens de uma ordem de compra, por exemplo.

III. São raramente utilizados, porque demandam mais espaço de armazenagem.

Está correto o que se afirma em

- **A)** I, II e III.
- **B)** I e II, somente.
- **C)** I e III, somente.
- **D)** II e III, somente.
- **E)** II, somente. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Vamos analisar os itens.
> I. Errado. Em um índice clusterizado, os dados da tabela não são separados das chaves do índice. Na verdade, os
> registros da tabela são organizados fisicamente no disco de acordo com a ordem do índice clusterizado, e as
> folhas do índice contêm os próprios registros. Não há separação entre chaves e registros no índice clusterizado.
> II. Certo. Índices clusterizados são ideais para consultas que acessam valores específicos ou intervalos, pois os
> dados são armazenados de forma física no disco seguindo a ordem do índice. Isso reduz significativamente o
> número de operações de leitura, melhorando a performance de consultas como:
> III. Errado. Índices clusterizados não são raramente utilizados. Pelo contrário, eles são amplamente usados em
> cenários onde o desempenho de consultas sequenciais ou ordenadas é importante. Embora possam consumir
> mais espaço para manutenção de estruturas de ordenação, os benefícios de performance frequentemente
> superam essa desvantagem, especialmente em tabelas grandes.
> Portanto, correto somente o item II. (Gabarito: Letra E)

## Modelagem e Mapeamento ER-relacional (4)

### Q13 · #4001384422 · FGV Analista - Área de Apoio Especializado - Tecnologia da Informação - Banco de Dados (DPE RS) 2023 · sem resposta

*Defensoria Pública do Estado do Rio Grande do Sul* · p. 121

Na fase de projeto de um banco de dados relacional, é comum que seja construído um modelo E-R, pois isso permite
uma compreensão lógica das entidades envolvidas e suas respectivas propriedades.

Uma das vantagens desses modelos é a identificação imediata da lista de:

- **A)** chaves estrangeiras a serem estabelecidas; ✅
- **B)** índices auxiliares para as eventuais buscas;
- **C)** permissões de acesso a serem concedidas;
- **D)** triggers a serem implementados;
- **E)** tipos de dados adequados a cada um dos atributos.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas.
> A letra A está correta.
> Correto. O modelo E-R permite identificar as chaves primárias e estrangeiras, fundamentais para estabelecer
> relacionamentos entre entidades, garantindo a integridade referencial do banco de dados.
> A letra B está incorreta.
> Errado. Embora índices possam ser considerados no projeto, o modelo E-R não fornece informações diretas sobre
> quais índices devem ser criados, focando mais nas entidades e relacionamentos.
> A letra C está incorreta.
> Errado. O modelo E-R não aborda permissões de acesso, que são definidas em fases posteriores do projeto,
> relacionadas à segurança e controle de acesso ao banco de dados.
> A letra D está incorreta.
> Errado. Triggers são mecanismos de programação que respondem a eventos no banco de dados e não são definidos
> no modelo E-R, que se concentra em entidades e relacionamentos.
> A letra E está incorreta.
> Errado. O modelo E-R não especifica tipos de dados, mas sim as entidades e atributos; a definição dos tipos de dados
> ocorre na fase de implementação do banco de dados.

### Q16 · #4001072678 · FGV Agente de Tributos Estaduais - Tecnologia da Informação (SEFAZ BA) 2022 · sem resposta

*Secretaria de Estado da Fazenda da Bahia* · p. 125

Com relação aos conceitos de banco de dados relacionais, analise as afirmativas a seguir.
I. Instância do banco se refere à supressão de detalhes da organização e do armazenamento de dados, descartando para um
melhor conhecimento desses dados os recursos essenciais.
II. Modelo de dados se refere a uma coleção de conceitos que podem ser utilizados para descrever a estrutura de um banco
de dados, oferecendo os meios necessários para alcançar essa abstração.
III. Abstração de dados refere aos conjuntos de dados e metadados e usuários presentes no servidor de dados em um
determinado instante.
Está correto o que se afirma em

- **A)** I, somente.
- **B)** II, somente. ✅
- **C)** III, somente.
- **D)** I e II, somente.
- **E)** I e III, somente.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (I) Errado. A instância do banco de dados refere-se ao estado atual dos dados, não à supressão de detalhes. A
> afirmação confunde conceitos de abstração e instância.
> (II) Correto. O modelo de dados realmente descreve a estrutura de um banco de dados, permitindo a abstração
> necessária para entender como os dados são organizados e interagem.
> (III) Errado. A abstração de dados não se refere a conjuntos de dados e metadados em um instante, mas sim à forma
> como os dados são representados e manipulados, ocultando detalhes de implementação.
> Gabarito: Letra B

### Q17 · #4001080719 · FGV Analista de Dados e Pesquisas (MP SC) 2022 · sem resposta

*Ministério Público do Estado de Santa Catarina* · p. 125

Num banco de dados relacional, considere as tabelas T1 e T2, criadas como descrito a seguir.

▪ T1 tem duas colunas, intituladas A e B, do tipo inteiro; a coluna A é declarada como primary key, e não aceita valores
nulos.

▪ T2 tem duas colunas, intituladas C e A, do tipo inteiro; a coluna C é declarada como primary key, e não aceita valores
nulos; a coluna A foi declarada como UNIQUE, não aceita valores nulos e ainda foi declarada como uma foreign key que
referencia a coluna A da tabela T1.

À luz dessa estrutura, é correto afirmar que o relacionamento entre T1 e T2:

- **A)** é do tipo 1:1; ✅
- **B)** é do tipo 1:N;
- **C)** é do tipo N:1;
- **D)** é do tipo M:N;
- **E)** não pode ser categorizado, pois isso depende das instâncias de cada tabela.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Correto. O relacionamento é 1:1 porque cada valor da coluna A em T1 pode ser associado a no máximo um valor da
> coluna A em T2, que é UNIQUE e não aceita duplicatas. Portanto, cada registro em T1 corresponde a um único
> registro em T2;
> (b) Errado. Um relacionamento 1:N implicaria que um registro em T1 poderia estar associado a múltiplos registros em
> T2, o que não é o caso devido à restrição UNIQUE em T2.
> (c) Errado. Um relacionamento N:1 indicaria que múltiplos registros em T2 poderiam referenciar um único registro em
> T1, o que não se aplica aqui, pois T2 tem a coluna A como UNIQUE.
> (d) Errado. Um relacionamento M:N requer uma tabela intermediária para gerenciar as associações, o que não é
> necessário neste caso, pois a estrutura das tabelas não permite múltiplas associações.
> (e) Errado. A categorização do relacionamento é clara com base nas definições das chaves primárias e UNIQUE, não
> dependendo das instâncias das tabelas.
> Gabarito: Letra A

### Q19 · #4002293636 · FGV Supervisor - Tecnologia da Informação (IMBEL) 2021 · sem resposta

*Indústria de Material Bélico do Brasil* · p. 127

Na criação de esquemas de bancos de dados relacionais a partir de modelos/diagramas de entidades e relacionamentos, a
implementação física de relacionamentos M:N é usualmente feita por meio de

- **A)** chaves primárias.
- **B)** índices não únicos.
- **C)** restrições de validação.
- **D)** tabelas. ✅
- **E)** triggers.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas.
> A letra A está incorreta.
> Errado. Chaves primárias são usadas para identificar unicamente registros em uma tabela, mas não implementam
> relacionamentos M:N.
> A letra B está incorreta.
> Errado. Índices não únicos melhoram a performance de consultas, mas não são utilizados para modelar
> relacionamentos M:N.
> A letra C está incorreta.
> Errado. Restrições de validação garantem a integridade dos dados, mas não são a forma de implementar
> relacionamentos M:N.
> A letra D está correta.
> Correto. Relacionamentos M:N são implementados através de tabelas intermediárias que conectam as duas entidades,
> permitindo a representação de múltiplas associações.
> A letra E está incorreta.
> Errado. Triggers são procedimentos automáticos que respondem a eventos no banco de dados, mas não servem para
> implementar relacionamentos M:N.

## Notação IDEF1X (1)

### Q20 · #189636965 · FGV Assembleia Legislativa do Estado de Rondônia 2018 · sem resposta

*Assembleia Legislativa do Estado de Rondônia* · p. 128

Analista Legislativo - Especialidade: Tecnologia da Informação - Banco de Dados (ALE-RO)
Considere o relacionamento estabelecido entre as entidades E1 e E2 no diagrama IDEF1X.
Assinale a opção que apresenta a leitura correta que deve ser feita dessa representação.

- **A)** A cada elemento de E1 está associado um e somente um elemento de E2.
- **B)** A cada elemento de E1 estão associados entre 1 e N elementos de E2.
- **C)** A cada elemento de E2 está associado um e somente um elemento de E1. ✅
- **D)** A cada elemento de E2 estão associados entre 1 e N elementos de E1.
- **E)** A cada elemento de E2 podem estar associados zero ou um elemento de E1.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas.
> A letra A está incorreta.
> Errado. A cardinalidade mostrada indica que E2 é filho de E1, e não o contrário. Portanto, E1 pode estar associado a
> vários elementos de E2, e não apenas um;
> A letra B está incorreta.
> Errado. A participação de E2 no relacionamento é opcional (círculo), ou seja, um elemento de E1 pode não estar
> associado a nenhum elemento de E2, invalidando o mínimo 1;
> A letra C está correta.
> Correto. A entidade E2 possui o atributo A1 como chave estrangeira, referenciando E1. Além disso, a notação (1,1) ao
> lado de E1 indica que cada E2 deve estar associado a exatamente um E1;
> A letra D está incorreta.
> Errado. A ligação não indica que vários E1 se associam a um E2, mas sim o oposto: cada E2 se associa a um único E1;
>
> A letra E está incorreta.
> Errado. O símbolo de participação obrigatória (barra vertical) ao lado de E1 indica que E2 precisa obrigatoriamente
> estar associado a um E1, e não pode ser zero.
> Referências e links deste capítulo
> 1
> 2
> http://www.instagram.com/professordiegocarvalho
> https://pt.wikipedia.org/wiki/Vis%C3%A3o_(banco_de_dados)
>
> Denuncie a pirataria
> Os cursos de nosso site são protegidos por direitos autorais (copyright), nos termos da Lei
> 9.610/98, que altera, atualiza e consolida a legislação sobre direitos autorais e dá outras
> providências.
> Grupos de rateio e pirataria são clandestinos, violam a lei e prejudicam os professores que elaboram
> os cursos.
> As pessoas que compram os cursos para revenda desenvolvem atividade ilegal, e já estão em curso
> diversas ações judiciais nos Tribunais de Justiça por este motivo.
> Garantimos o sigilo absoluto dos dados do denunciante, e pedimos que inclua em sua denúncia o
> link (ou e-mail) enviado pelos piratas.
> Caso tenha recebido proposta de participação em atividades desta natureza, faça sua denúncia!

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4002154201 | página |
| 2 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4001677879 | página |
| 3 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4002300599 | página |
| 4 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4002271770 | página |
| 5 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4002154200 | página |
| 6 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4001628519 | página |
| 7 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4001849467 | página |
| 8 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4001850118 | página |
| 9 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4001678670 | página |
| 10 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4001678673 | página |
| 11 | [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] | #4001424425 | página |
| 12 | [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] | #4001424119 | página |
| 13 | [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]] | #4001384422 | página |
| 14 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4001072686 | página |
| 15 | [[P2 - Fluência de Dados BD#- Conceitos e Fundamentos de Modelo Relacional;]] | #4001037658 | página |
| 16 | [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]] | #4001072678 | página |
| 17 | [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]] | #4001080719 | página |
| 18 | [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] | #4001042040 | página |
| 19 | [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]] | #4002293636 | página |
| 20 | [[P2 - Fluência de Dados BD#Notação IDEF1X]] | #189636965 | página |
