---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 989639336
caderno: "Estratégia RFB · 12. Bancos de dados"
materia: Fluência de Dados BD
questoes: 40
banca: "FGV"
bancas: {"FGV": 40}
ano_min: 2008
ano_max: 2025
fiscal_pct: 5
fonte: "inbox/RFB/Fluencia-Dados/md/12. Bancos de dados.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 12. Bancos de dados]]"
---
# Caderno — Estratégia RFB · 12. Bancos de dados

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/12. Bancos de dados.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 40. No mapa de headings: 40.

## Conceitos Iniciais de Banco de Dados (9)

### Q1 · #4001851411 · FGV Analista de Tecnologia da Informação - Arquitetura, Engenharia e Sustentação Tecnológica (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 58

Os sistemas de bancos de dados são fundamentados por um conjunto de conceitos básicos que orientam as decisões de sua
construção.
Nesse contexto, é correto afirmar que

- **A)** a independência de dados é definida como a possibilidade de modificação do esquema de um nível da arquitetura de três esquemas, sem alterar o esquema do nível mais alto adjacente. ✅
- **B)** esquema de um banco de dados representa o conjunto de tuplas existentes em um determinado instante.
- **C)** metadados refere-se à capacidade de generalização de um conjunto de dados que possuem características similares.
- **D)** o modelo de banco de dados de um sistema gerenciador representa o número máximo de usuários suportados pelo sistema.
- **E)** o nível lógico de usuário da arquitetura de três esquemas descreve a estrutura completa do banco de dados para uma comunidade de usuários.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa.
> A letra A está correta.
> Correto.
> A independência de dados refere-se à capacidade de alterar o esquema de um nível (interno ou conceitual) sem
> impactar o nível superior, como permitir alterações físicas sem afetar a lógica do banco ou as visões dos usuários.
> Gabarito: Letra A.
> A letra B está incorreta.
>
> Incorreto.
> O conjunto de tuplas existentes em um instante corresponde ao estado do banco de dados, e não ao seu esquema,
> que representa a estrutura (definições de tabelas, atributos etc.).
> A letra C está incorreta.
> Incorreto.
> Metadados são dados sobre os dados, ou seja, informações que descrevem a estrutura, tipos e restrições dos dados,
> não têm relação com generalização.
> A letra D está incorreta.
> Incorreto.
> O modelo de banco de dados descreve como os dados são organizados, relacionados e manipulados, e não a
> quantidade de usuários suportados.
> A letra E está incorreta.
> Incorreto.
> O nível que descreve a estrutura completa do banco é o nível conceitual, não o "nível lógico de usuário".
> 12.7 Banco de Dados - Projetos de Banco de Dados
> INCIDÊNCIA EM PROVA: ALTA
> Eu já vou começar esse último tópico da nossa aula pedindo desculpas para vocês. Não por
> mim, mas pelos malditos autores de banco de dados e suas manias de fazer classificações
> semelhantes com nomes diferentes! Agora nós vamos estudar uma outra classificação que
> também representa a estrutura ou projeto de um banco de dados em diferentes níveis de
> abstração por meio de modelos que veremos a seguir: Modelo Conceitual, Modelo Lógico e
> Modelo Físico.
> Modelo Conceitual
> O que é o Modelo Conceitual? Imagine que você foi contratado para criar o sistema de uma
> nova livraria. A primeira pergunta que vem à cabeça não é “qual banco de dados vamos usar?”
> — mas sim: “o que precisamos registrar?”. A resposta para isso é justamente o que o Modelo
> Conceitual busca mapear! O Modelo Conceitual (também chamado de Modelo de Alto Nível) é
> a primeira etapa da modelagem de dados e serve para descrever de forma bem abstrata, sem
> entrar em detalhes técnicos, o que é importante para o negócio. É como se fosse o rascunho da
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Projetos de Banco de Dados
>
> estrutura do sistema — feito em uma linguagem que o usuário entende, sem precisar ser
> especialista em banco de dados. Ele foca em três coisas:
> Entidades: o que queremos guardar? (Ex.: Cliente, Produto, Pedido);
> […]

### Q9 · #7211111463 · FGV ALE-TO 2024 · sem resposta

*ALE-TO* · p. 94

Na abordagem de sistemas de banco de dados, a arquitetura
de três esquemas (ou arquitetura ANSI/SPARC) sustenta a abstração entre seus níveis.
Nesse contexto, o conceito que define a capacidade de alteração do esquema
conceitual da arquitetura de três esquemas, sem repercussão nos esquemas externos
ou nos programas de aplicação é definido como independência de dados

- **A)** conceitual.
- **B)** de usuário.
- **C)** física.
- **D)** lógica. ✅
- **E)** visual.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Independência conceitual não é o termo técnico utilizado para esse tipo de
> abstração entre níveis na arquitetura de três esquemas;
> (b) Errado. Independência de usuário não é uma classificação válida no contexto da arquitetura
> ANSI/SPARC;
> (c) Errado. Independência física refere-se à capacidade de modificar o esquema interno (como
> métodos de armazenamento ou índices) sem afetar o esquema conceitual;
> (d) Correto. Independência lógica é a capacidade de alterar o esquema conceitual (como
> adicionar ou remover atributos, tabelas ou relacionamentos) sem impactar os esquemas
> externos ou os programas de aplicação, desde que a interface externa permaneça a mesma;
> (e) Errado. O termo visual não é usado como uma das formas de independência de dados na
> arquitetura de três esquemas.

### Q10 · #7966083080 · FGV AL-PR 2024 · sem resposta

*AL-PR* · p. 94

Com a utilização de uma abordagem de desenvolvimento que
utilize Sistemas Gerenciadores de Bancos de Dados (SGBDs), é possível alterar as
estruturas de arquivos sem que haja necessariamente a modificação dos programas de
aplicação que as utilizam.
Assinale a opção que indica a propriedade que implementa, no âmbito de Sistemas de
Bancos de Dados, tal possibilidade.

- **A)** Controle de concorrência.
- **B)** Controle de redundância.
- **C)** Independência de dados. ✅
- **D)** Oferta de múltiplas interfaces.
- **E)** Recuperação de falhas.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Controle de concorrência refere-se à gestão de acessos simultâneos ao banco de
> dados, garantindo que as transações sejam executadas de forma segura e consistente, mas não
> está relacionado à alteração de estruturas de arquivos.
> (b) Errado. Controle de redundância diz respeito à minimização de dados duplicados no banco
> de dados, mas não aborda a questão da modificação de estruturas sem afetar os programas de
> aplicação.
> (c) Correto. A independência de dados permite que as estruturas de dados sejam alteradas sem
> a necessidade de modificar os programas de aplicação que as utilizam, garantindo flexibilidade
> e manutenção mais fácil.
> (d) Errado. A oferta de múltiplas interfaces refere-se à possibilidade de interagir com o banco
> de dados através de diferentes métodos ou linguagens, mas não se relaciona diretamente à
> alteração de estruturas de arquivos.
> (e) Errado. A recuperação de falhas é a capacidade de restaurar o banco de dados após uma
> falha, mas não se relaciona com a modificação das estruturas de arquivos sem impactar os
> programas de aplicação.

### Q22 · #7374382930 · FGV Prefeitura de Manaus - AM 2022 · sem resposta

*Prefeitura de Manaus - AM* · p. 104

Componentes importantes dos
gerenciadores de bancos de dados, os mecanismos de controle de concorrência são
necessários em ambientes de multiprocessamento para a prevenção de problemas que
incluem

- **A)** falhas do sistema e falhas dos meios de armazenagem.
- **B)** falha de segurança.
- **C)** recuperação de dados.
- **D)** exposição de dados transitórios. ✅
- **E)** manutenção de logs de transações.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Mecanismos de controle de concorrência não previnem falhas do sistema ou de
> meios de armazenamento, mas sim problemas de acesso simultâneo aos dados.
> (b) Errado. Embora a segurança seja importante, os mecanismos de controle de concorrência
> focam na integridade dos dados em ambientes de múltiplos acessos, não diretamente na
> segurança.
> (c) Errado. A recuperação de dados é uma função distinta, relacionada à restauração de dados
> após falhas, não ao controle de concorrência em acessos simultâneos.
> (d)   Correto. Os mecanismos de controle de concorrência são essenciais para evitar a
> exposição de dados transitórios, garantindo que múltiplos processos não interfiram nos dados
> em uso.
> (e) Errado. A manutenção de logs de transações é uma prática importante, mas não é o foco
> dos mecanismos de controle de concorrência, que lidam com o acesso simultâneo a dados.

### Q23 · #7178719560 · FGV SEFAZ-BA 2022 · sem resposta

*SEFAZ-BA* · p. 104

Com relação aos conceitos de banco de dados relacionais,
analise as afirmativas a seguir.
I. Instância do banco se refere à supressão de detalhes da organização e do
armazenamento de dados, descartando para um melhor conhecimento desses dados os
recursos essenciais.
II. Modelo de dados se refere a uma coleção de conceitos que podem ser utilizados para
descrever a estrutura de um banco de dados, oferecendo os meios necessários para
alcançar essa abstração.
III. Abstração de dados refere aos conjuntos de dados e metadados e usuários presentes
no servidor de dados em um determinado instante. Está correto o que se afirma em

- **A)** I, somente.
- **B)** II, somente. ✅
- **C)** III, somente.
- **D)** I e II, somente.
- **E)** I e III, somente.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado. A instância do banco de dados refere-se ao estado atual dos dados armazenados, não
> à supressão de detalhes. A afirmação confunde conceitos de abstração e instância.
> (II) Correto. O modelo de dados realmente descreve a estrutura de um banco de dados,
> incluindo entidades, atributos e relacionamentos, permitindo a abstração necessária para o
> gerenciamento de dados.
> (III) Errado. A abstração de dados não se refere a conjuntos de dados e metadados em um
> instante, mas sim ao processo de ocultar detalhes de implementação, focando na estrutura
> lógica dos dados.

### Q24 · #7918725376 · FGV CGU 2022 · sem resposta

*CGU* · p. 105

Considere uma transação T1 de bancos de dados que transfere
uma quantia em dinheiro da conta A para a conta B, gravando uma retirada da conta A
e um depósito para a conta B. Analise as três intercorrências independentes que
poderiam surgir numa transação desse tipo.
I. É feita a retirada da conta A, mas T1 falha; a retirada é mantida, mas o depósito na conta
B não é efetuado.
II. A retirada da conta A é efetuada; uma transação T2 lê o saldo da conta A após a
retirada; o depósito na conta B falha e a retirada é revertida. T2 prossegue, com valores
errôneos.
III. T1 é completada normalmente, mas há uma posterior falha na instalação, e as
operações realizadas na execução de T1 são perdidas.
No âmbito das propriedades ACID para bancos de dados, além da consistência, a violação
em cada caso, na ordem, é:

- **A)** atomicidade, durabilidade, isolamento;
- **B)** atomicidade, isolamento, durabilidade; ✅
- **C)** durabilidade, isolamento, atomicidade;
- **D)** isolamento, atomicidade, durabilidade;
- **E)** isolamento, durabilidade, atomicidade.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (I) Viola a Atomicidade. A atomicidade garante que todas as operações de uma transação
> ocorram por completo ou nenhuma ocorra. Se a retirada da conta A foi feita, mas o depósito na
> conta B não, a transação foi executada parcialmente, o que fere a atomicidade;
>
> (II) Viola o Isolamento. O isolamento assegura que uma transação em execução não afete nem
> seja afetada por outras transações simultâneas. Aqui, T2 acessou dados inconsistentes (saldo de
> A alterado por T1, que depois foi revertido), gerando resultados incorretos;
> (III) Viola a Durabilidade. A durabilidade garante que, uma vez concluída uma transação, suas
> alterações persistam, mesmo em caso de falha. Se T1 foi completada mas suas operações
> foram perdidas após uma falha, a durabilidade foi comprometida;

### Q25 · #7218020387 · FGV TJ-RO 2021 · sem resposta

*TJ-RO* · p. 106

No contexto da implementação de bancos de dados, o acrônimo
ACID denota o conjunto de propriedades que devem ser observadas por sistemas
transacionais. Essas quatro propriedades são:

- **A)** Amorfabilidade, Concorrência, Integridade e Durabilidade;
- **B)** Atomicidade, Consistência, Isolamento e Durabilidade; ✅
- **C)** Atualização, Coesão, Inserção e Deleção;
- **D)** Auditabilidade, Conformidade, Independência e Distribuição;
- **E)** Automação, Concorrência, Integridade e Distribuição.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. As propriedades listadas não correspondem ao conceito de ACID, que se refere a
> Atomicidade, Consistência, Isolamento e Durabilidade.
> (b) Correto. ACID é um acrônimo que representa Atomicidade, Consistência, Isolamento e
> Durabilidade, fundamentais para garantir a integridade das transações em bancos de dados.
> (c) Errado. As propriedades mencionadas não fazem parte do conceito de ACID e não são
> reconhecidas como fundamentais para sistemas transacionais.
> (d) Errado. As propriedades listadas não estão relacionadas ao conceito de ACID e não são
> reconhecidas como essenciais para a implementação de bancos de dados.
> (e) Errado. As propriedades apresentadas não correspondem ao conceito de ACID e não são
> reconhecidas como fundamentais para a integridade das transações em bancos de dados.

### Q26 · #7148127370 · FGV MPE-AL 2018 · sem resposta

*MPE-AL* · p. 106

O conjunto de programas responsável pelo gerenciamento de
uma base de dados e que, entre outras funções, suporta uma linguagem de consulta,
gera relatórios e disponibiliza uma interface para que os seus clientes possam incluir,
alterar ou consultar dados, é chamado de

- **A)** Banco de Dados Relacional (BDR).
- **B)** Dicionário de Dados (DD).
- **C)** Modelo Entidade Relacionamento (MER).
- **D)** Sistema de Suporte à Decisão (SSD).
- **E)** Sistema Gerenciador de Bancos de Dados (SGBD). ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Banco de Dados Relacional (BDR) refere-se ao modelo de dados, não ao conjunto de
> programas que gerencia a base de dados.
> (b) Errado. Dicionário de Dados (DD) é um repositório de metadados, não um sistema que
> gerencia a base de dados.
> (c) Errado. Modelo Entidade Relacionamento (MER) é uma representação gráfica de dados, não
> um software para gerenciamento de dados.
> (d) Errado. Sistema de Suporte à Decisão (SSD) é utilizado para análise de dados e tomada de
> decisões, não para gerenciamento de bases de dados.
> (e) Correto. Sistema Gerenciador de Bancos de Dados (SGBD) é o software que gerencia a
> base de dados, permitindo consultas, relatórios e manipulação de dados pelos usuários.

### Q33 · #7002952070 · FGV AL-MT 2013 · sem resposta

*AL-MT* · p. 111

Características que distinguem a abordagem de bancos de
dados
relacionais
e
centralizados
da
abordagem
tradicional,
baseada
em
processamento de arquivos, estão listadas a seguir à exceção de uma. Assinale‐a.

- **A)** Compartilhamento de dados e processamento de transações multiusuários.
- **B)** Suporte para múltiplas visões de dados.
- **C)** Isolamento entre os programas e os dados.
- **D)** Dados são armazenados e tratados somente como cadeias de caracteres. ✅
- **E)** Natureza autodescritiva do sistema de bancos de dados.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. O compartilhamento de dados e o processamento de transações multiusuários são
> características fundamentais dos bancos de dados relacionais, permitindo que vários usuários
> acessem e manipulem dados simultaneamente;
> (b) Errado. O suporte para múltiplas visões de dados é uma característica importante dos
> bancos de dados relacionais, permitindo que diferentes usuários vejam os dados de maneiras
> distintas, conforme suas necessidades;
> (c) Errado. O isolamento entre programas e dados é uma característica essencial dos bancos de
> dados relacionais, que permite que a lógica de aplicação seja separada da estrutura de dados,
> facilitando a manutenção;
> (d) Correto. A afirmação de que os dados são armazenados e tratados somente como cadeias
> de caracteres é incorreta, pois bancos de dados relacionais suportam diversos tipos de dados,
>
> como inteiros, datas e booleanos;
> (e) Errado. A natureza autodescritiva do sistema de bancos de dados é uma característica dos
> bancos de dados relacionais, pois eles armazenam metadados que descrevem a estrutura e os
> dados armazenados.

## Conceitos e Fases de Projeto e Modelagem de Dados (6)

### Q2 · #7436035001 · FGV TCE-RR 2025 · sem resposta

*TCE-RR* · p. 88

Relacione as etapas de modelagem lógica e física de banco de
dados às afirmativas a elas associadas
1. Modelagem Lógica.
2. Modelagem Física.
( ) É dependente do SGBD.
( ) Tem foco maior nas entidades e relacionamentos.
( ) Utiliza tipos de dados genéricos ou abstratos.
TIPO DE SGBD
DESCRIÇÃO
RELACIONAL
Baseia-se no modelo relacional, onde os dados são organizados em
tabelas com linhas e colunas. Usa SQL como linguagem padrão (Ex:
MySQL, Oracle, etc).
HIERÁRQUICO
Organiza os dados em uma estrutura de árvore, com um pai único para
cada nó filho. É eficiente para dados com hierarquias fixas (Ex: IBM IMS).
EM REDE
Semelhante ao hierárquico, mas permite que um registro tenha múltiplos
pais, formando uma estrutura em grafo. Usa ponteiros para representar
relacionamentos complexos.
ORIENTADO A
OBJETOS
Armazena dados na forma de objetos, como na programação orientada a
objetos. Suporta herança, encapsulamento e polimorfismo (Ex: db4o,
ObjectDB).
ORIENTADO A
DOCUMENTOS
Armazena dados em documentos estruturados (geralmente JSON, BSON,
XML). Cada documento pode ter uma estrutura única (Ex: MongoDB,
CouchDB).
ORIENTADO A
CHAVE-VALOR
Usa um modelo simples de pares chave e valor, ideal para acessos
rápidos e armazenamento de dados não estruturados (Ex: Redis,
DynamoDB).
ORIENTADO A
GRAFOS
Ideal para representar relacionamentos complexos entre dados, como
redes sociais. Os dados são armazenados em nós, arestas e propriedades
(Ex: Neo4j, ArangoDB).

( ) Considera itens de desempenho tais como índices, particionamento, etc.
A relação correta, na ordem apresentada, é

- **A)** 1 – 2 – 2 – 2.
- **B)** 2 – 2 – 1 – 1.
- **C)** 2 – 1 – 1 – 2. ✅
- **D)** 1 – 2 – 2 – 1.
- **E)** 2 – 1 – 1 – 1.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. A primeira afirmativa se refere à modelagem física, que é dependente do SGBD, e
> não à modelagem lógica, que é mais abstrata e independente.
> (b) Errado. A segunda afirmativa está correta, mas a primeira e a terceira não correspondem à
> modelagem lógica, que não é dependente do SGBD e utiliza tipos de dados genéricos.
> (c) Correto. A modelagem física é dependente do SGBD e considera desempenho, enquanto a
> modelagem lógica foca em entidades e relacionamentos e utiliza tipos de dados genéricos.
> (d) Errado. A primeira afirmativa é incorreta para a modelagem lógica, que não é dependente
> do SGBD. A última afirmativa também não se aplica à modelagem lógica.
> (e) Errado. A primeira e a última afirmativas estão incorretas, pois a modelagem lógica não
> considera itens de desempenho e não é dependente do SGBD.

### Q4 · #7970594378 · FGV Prefeitura de Cuiabá - MT 2024 · sem resposta

*Prefeitura de Cuiabá - MT* · p. 90

Um projeto de banco de dados é composto
de várias etapas (também chamadas de projetos ou subprojetos), como o projeto de
esquema de banco de dados, o projeto dos programas que acessam e atualizam os
dados e o projeto de segurança para controlar o acesso aos dados. Com relação ao
projeto de banco de dados, considere as afirmações abaixo:
I. A fase inicial do projeto é especificar as necessidades de dados dos prováveis usuários
do sistema, através de descrições textuais e gráficas.
II. O projeto conceitual traduz as necessidades dos usuários para um esquema conceitual,
como por exemplo o modelo entidade-relacionamento. Bem como, nesta fase, é elaborado
uma especificação das necessidades funcionais (os usuários descrevem os tipos de
operações que serão realizadas sobre os dados.
III. O projeto lógico mapeia o esquema conceitual de alto nível para um modelo físico do
sistema de banco de dados, como definição de tabela e seus relacionamentos.
IV. Na fase do projeto físico, o projetista especifica os recursos físicos do esquema
resultante do modelo lógico. Esses recursos incluem a forma de organização do arquivo e
as estruturas de armazenamento internas.
Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas.
- **D)** I, II e IV apenas. ✅
- **E)** I, II, III, IV.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. A fase inicial realmente envolve a especificação das necessidades de dados,
> utilizando descrições textuais e gráficas para entender o que os usuários precisam.
>
> (II) Correto. O projeto conceitual traduz as necessidades dos usuários em um esquema
> conceitual, como o modelo entidade-relacionamento, e inclui especificações das operações
> que serão realizadas.
> (III) Errado. O projeto lógico não mapeia o esquema conceitual para um modelo físico, mas sim
> para um modelo lógico, que ainda é independente do sistema de gerenciamento de banco de
> dados.
> (IV) Correto. Na fase do projeto físico, são especificados os recursos físicos do esquema
> resultante do modelo lógico, incluindo a organização do arquivo e estruturas de
> armazenamento.

### Q6 · #7821531817 · FGV DNIT 2024 · sem resposta

*DNIT* · p. 92

As propriedades ACID são essenciais no contexto do
processamento de transações em bancos dados relacionais. As propriedades que
correspondem as letras C e D são, respectivamente,

- **A)** completude e desacoplamento
- **B)** coordenação e deslocamento.
- **C)** commit e delete.
- **D)** cooperação e distribuição.
- **E)** consistência e durabilidade. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Completude e desacoplamento não são propriedades ACID. As propriedades ACID
> são fundamentais para garantir a integridade das transações em bancos de dados.
> (b) Errado. Coordenação e deslocamento não fazem parte das propriedades ACID. As
> propriedades ACID são específicas e bem definidas, não se relacionando com esses termos.
> (c) Errado. Commit e delete não são as propriedades corretas. Commit é parte da propriedade
> de Durabilidade, mas delete não é uma propriedade ACID.
> (d) Errado. Cooperação e distribuição não são propriedades ACID. As propriedades ACID são
> consistência, isolamento, durabilidade e atomicidade, que garantem a integridade das
> transações.
> (e) Correto. Consistência e durabilidade são as propriedades ACID correspondentes às letras C
> e D. Consistência garante que as transações levem o banco de dados de um estado válido a
> outro, enquanto durabilidade assegura que uma vez que uma transação é confirmada, suas
> alterações persistem.

### Q7 · #7984290093 · FGV MF 2024 · sem resposta

*MF* · p. 92

Com relação aos modelos de dados em aplicações de bancos de
dados, a prática adotada em muitos casos é um modelo progressivo, baseado em
níveis de abstração. Assinale esses níveis, na ordem em que são usualmente
empregados nessa estratégia.

- **A)** Modelo conceitual – Modelo funcional – Modelo físico.
- **B)** Modelo conceitual – Modelo lógico – Modelo físico. ✅
- **C)** Modelo funcional – Modelo conceitual – Modelo lógico.
- **D)** Modelo funcional – Modelo lógico – Modelo físico.
- **E)** Modelo lógico – Modelo físico – Modelo funcional.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. O modelo funcional não é uma etapa padrão na sequência de desenvolvimento de
> um banco de dados, que normalmente segue do conceitual para o lógico e, em seguida, para o
> físico;
> (b) Correto. A sequência correta de níveis de abstração em bancos de dados é: primeiro o
> modelo conceitual, que define a estrutura de alto nível; seguido pelo modelo lógico, que
> detalha a estrutura sem considerar a implementação; e, por último, o modelo físico, que trata
> da implementação real;
> (c) Errado. O modelo funcional não é uma fase reconhecida na sequência de desenvolvimento
> de modelos de dados, que deve seguir do conceitual para o lógico;
> (d) Errado. A sequência correta não inicia com o modelo funcional, que não é uma etapa
> padrão no desenvolvimento de bancos de dados. A ordem correta é conceitual, lógico e físico;
> (e) Errado. O modelo lógico deve preceder o modelo físico, e o modelo funcional não é uma
> parte reconhecida dessa sequência de desenvolvimento.

### Q15 · #7182309330 · FGV TJ-RJ 2024 · sem resposta

*TJ-RJ* · p. 99

Com relação às três fases de um projeto de um novo banco de
dados, avalie se as afirmativas a seguir são verdadeiras (V) ou falsas (F).
(   ) O modelo conceitual pode ter a forma de um diagrama entidade-relacionamentos e
captura as necessidades de uma organização em termos de armazenamento de dados
independentemente da sua implementação.
(  ) O projeto lógico tem como objetivo transformar o modelo conceitual obtido na primeira
fase em um modelo lógico que definirá como o banco de dados será implementado em um
SGBD.
(   ) Na etapa do projeto físico, o modelo de banco d e dados é enriquecido com detalhes
que influenciam no desempenho do banco mas interferem em suas funcionalidades.
As afirmativas são, respectivamente,

- **A)** V – F – F.
- **B)** V – V – F. ✅
- **C)** F – F – F.
- **D)** F – V – V.
- **E)** F – F – V.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (V) O modelo conceitual realmente utiliza diagramas entidade-relacionamento e captura as
> necessidades de dados sem considerar a implementação, focando na estrutura lógica dos
> dados.
>  (V) O projeto lógico transforma o modelo conceitual em um modelo lógico, definindo como o
> banco será implementado em um SGBD, considerando as regras e estruturas do sistema.
> (F) O projeto físico enriquece o modelo com detalhes que afetam o desempenho, mas não
> interfere nas funcionalidades do banco de dados, que devem permanecer intactas.

### Q18 · #7800594573 · FGV Banco do Brasil 2023 · sem resposta

*Banco do Brasil* · p. 101

Em projetos de banco de dados, os modelos conceituais
são elaborados para descrever, necessariamente,

- **A)** os aspectos de software e de hardware que serão utilizados para armazenamento de dados.
- **B)** as chaves de acesso, os controles de chaves duplicadas e a integridade referencial.
- **C)** a visão geral dos principais dados e  suas relações, independentemente das restrições de implementação. ✅
- **D)** as entidades, os relacionamentos, os índices e o sistema gerenciador de banco de dados escolhido.
- **E)** as necessidades e as preocupações para normalização das estruturas de dados.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Modelos conceituais não abordam aspectos de software e hardware, mas sim a
> estrutura lógica dos dados e suas inter-relações, sem considerar a implementação técnica.
> (b) Errado. Embora chaves e integridade sejam importantes, o modelo conceitual foca na
> representação dos dados e suas relações, não em controles específicos de acesso ou
> duplicidade.
> (c) Correto. O modelo conceitual visa descrever a visão geral dos dados e suas relações,
> abstraindo-se das limitações e detalhes de implementação, o que é fundamental para o design
> (d) Errado. O modelo conceitual não inclui detalhes sobre índices ou sistemas gerenciadores de
> banco de dados, pois seu foco é na representação das entidades e relacionamentos de forma
> abstrata.
> (e) Errado. A normalização é uma preocupação da modelagem lógica e física, não do modelo
> conceitual, que se concentra na descrição das entidades e suas inter-relações sem se
> preocupar com a normalização.

## Os quatro modelos e quando usar cada um (1)

### Q3 · #7976040481 · FGV MPU 2025 · sem resposta

*MPU* · p. 89

O analista Paulo precisa analisar e descobrir padrões nas relações
entre as diversas entidades nos processos judiciais do MPU, como promotores, juízes,
autores, réus, secretários e advogados. Para isso, Paulo vai utilizar um banco de dados
NoSQL para armazenar essa rede social judiciária que chamou de SocialJud. Para
implementar o SocialJud, Paulo deve usar um banco de dados:

- **A)** colunar;
- **B)** chave-valor;
- **C)** orientado a documento;
- **D)** orientado a grafos com nós e arestas; ✅
- **E)** matricial com dimensões hierárquicas.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Bancos de dados colunar são mais adequados para análises de grandes volumes de
> dados estruturados, mas não são ideais para modelar relações complexas entre entidades.
>
> (b) Errado. O modelo chave-valor é simples e eficiente para armazenar dados não estruturados,
> mas não permite a representação de relações complexas entre entidades, como no caso do
> SocialJud.
> (c) Errado. Bancos orientados a documento são úteis para armazenar dados semi-estruturados,
> mas não são a melhor escolha para representar relações dinâmicas entre múltiplas entidades.
> (d) Correto. Bancos de dados orientados a grafos são ideais para modelar redes complexas,
> permitindo a representação de entidades (nós) e suas relações (arestas), o que se aplica
> perfeitamente ao SocialJud.
> (e) Errado. Bancos matriciais com dimensões hierárquicas são mais adequados para dados
> estruturados em múltiplas dimensões, mas não são eficazes para representar relações
> complexas entre entidades como no contexto do SocialJud.

## Arquitetura ANSI/SPARC (três esquemas) (8)

### Q5 · #7314383539 · FGV DNIT 2024 · sem resposta

*DNIT* · p. 91

A arquitetura de três camadas, tradicional nos SBGDs relacionais,
pode ser usada para explicar o conceito de independência de dados. A esse respeito,
avalie se as afirmativas a seguir são verdadeiras (V) ou falsas (F).
( ) Existem três tipos de independência de dados no SGBDs relacionais: a independência
lógica, a semântica e a física.
( ) A independência lógica dos dados é a capacidade de alterar o esquema conceitual sem
ter que alterar esquemas externos ou programas aplicativos. É possível alterar o esquema
conceitual para expandir o banco de dados, para alterar restrições ou para reduzir o banco
de dados (removendo um tipo de registro ou itens de dados).
( ) A independência física dos dados é a capacidade de alterar o esquema interno sem ter
que alterar o esquema conceitual. No entanto, os esquemas externos também precisam ser
alterados.
As afirmativas são, respectivamente,

- **A)** V – V – F.
- **B)** F – V – F. ✅
- **C)** V – F – F.
- **D)** F – V – V.
- **E)** F – F – V.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (F) Existem apenas duas independências de dados nos SGBDs relacionais: a independência
> lógica e a independência física. A semântica não é considerada uma forma de independência
> de dados.
> (V) A independência lógica permite que o esquema conceitual seja alterado sem impactar os
> esquemas externos ou aplicativos, possibilitando expansões ou reduções no banco de dados.
> (F) A independência física permite alterações no esquema interno sem afetar o esquema
> conceitual, mas não implica que os esquemas externos precisem ser alterados.

### Q12 · #7973603939 · FGV INPE 2024 · sem resposta

*INPE* · p. 97

Para que o sistema de banco de dados seja funcional, ele precisa
recuperar dados de maneira eficiente. A necessidade de eficiência tem levado os
projetistas a usarem estruturas de dados complexas para representar dados no banco
de dados. Como muitos usuários de sistema de banco de dados não são treinados em
computação, os desenvolvedores ocultam a complexidade dos usuários sob vários
níveis de abstração de dados, para simplificar as interações do usuário com o sistema.
Com relação à abstração de dados, analise as afirmativas a seguir assinale (V) para a
verdadeira e (F) para a falsa.
( ) O nível lógico descreve em detalhes estruturas de dados complexas de baixo nível.
( ) O nível de visão fornece um mecanismo de segurança de modo a evitar que os usuários
acessem certas partes do banco de dados.
( ) O nível físico descreve quais dados estão armazenados no banco de dados e que
relações existem entre eles.
( ) O nível lógico descreve o banco de dados inteiro em termos de um pequeno número de
estruturas relativamente simples.
As afirmativas são, respectivamente,

- **A)** F – V – F – V. ✅
- **B)** V – V – F – V.
- **C)** V – F – F – V.
- **D)** V – V – V – F.
- **E)** F – V – V – F.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (F) O nível lógico não descreve estruturas de dados complexas de baixo nível, mas sim a
> estrutura lógica dos dados, sem se preocupar com a implementação física.
> (V) O nível de visão realmente fornece um mecanismo de segurança, limitando o acesso dos
> usuários a partes específicas do banco de dados.
> (F) O nível físico descreve como os dados são armazenados fisicamente, não quais dados estão
> armazenados ou suas relações.
> (V) O nível lógico descreve o banco de dados em termos de estruturas simples, representando
> a organização dos dados de forma mais acessível.

### Q13 · #7452205838 · FGV INPE 2024 · sem resposta

*INPE* · p. 97

Bancos de dados não relacionais empregam modelos de
armazenamento otimizados para os requisitos específicos do tipo de dados que está
sendo armazenado em vez de esquemas de tabelas de linhas e colunas como na
maioria dos sistemas de banco de dados tradicionais. Como variam conforme os
modelos de dados a serem processados, foram desenvolvidas diferentes categorias de
sistemas gerenciadores de bancos de dados (SGBD) com potencialidades específicas.

Assinale a opção que apresenta a correta relação entre o SGBD e o tipo de dados para o
qual foi desenvolvido.

- **A)** Cassandra, para bancos de dados de documentos.
- **B)** HBase, para bancos chave-valor.
- **C)** MongoDB, para bancos de dados colunares.
- **D)** Neo4J, para bancos de dados em grafos. ✅
- **E)** Redis, para bancos de dados de documentos.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Cassandra é um SGBD projetado para bancos de dados colunares, não para
> documentos;
> (b) Errado. HBase é um SGBD para bancos de dados colunares, não para chave-valor;
> (c) Errado. MongoDB é um SGBD para bancos de dados de documentos, não colunares;
> (d) Correto. Neo4J é um SGBD especializado em bancos de dados em grafos, permitindo
> modelar e consultar relacionamentos complexos entre dados;
> (e) Errado. Redis é um SGBD de chave-valor, não para documentos.

### Q31 · #7457655541 · FGV DPE-RJ 2014 · sem resposta

*DPE-RJ* · p. 110

A sigla DBA é usualmente empregada para designar um
profissional que é responsável

- **A)** pela administração, instalação, configuração e monitoramento de instalações de bancos de dados. ✅
- **B)** pela concepção, desenvolvimento e implantação de sistemas gerenciadores de bancos de dados.
- **C)** pelo processo de coleta e exploração de dados para geração de novos conhecimentos.
- **D)** pelo teste e manutenção de sistemas WEB construídos sob a égide de metodologias ágeis.
- **E)** pelo treinamento e certificação para utilização de gerenciadores de bancos de dados.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. O DBA (Database Administrator) é responsável pela administração, instalação,
> configuração e monitoramento de bancos de dados, garantindo seu desempenho e segurança.
> (b) Errado. Essa função é mais relacionada a um desenvolvedor de banco de dados, que se
> concentra na criação e implementação de sistemas gerenciadores, não na administração.
> (c) Errado. Essa descrição se refere a um cientista de dados, que trabalha com a coleta e
> análise de dados para gerar insights, não com a administração de bancos.
> (d) Errado. O teste e manutenção de sistemas WEB sob metodologias ágeis é uma função de
> desenvolvedores ou engenheiros de software, não de DBAs.
> (e) Errado. O treinamento e certificação para uso de gerenciadores de bancos de dados é uma
> atividade de instrutores ou consultores, não do DBA, que se foca na gestão dos bancos.

### Q32 · #7073442677 · FGV AL-MT 2013 · sem resposta

*AL-MT* · p. 110

A capacidade de alterar o esquema conceitual, sem que seja
necessário alterar os esquemas externos ou os programas de aplicação, é denominada

- **A)** independência lógica de dados. ✅
- **B)** independência física de dados.
- **C)** independência interna de dados.
- **D)** fragmentação de dados.
- **E)** transparência de dados.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. A independência lógica de dados permite que alterações no esquema conceitual
> não afetem os esquemas externos ou os programas de aplicação, garantindo flexibilidade e
> manutenção eficiente.
> (b) Errado. A independência física de dados refere-se à capacidade de alterar a forma como os
> dados são armazenados sem impactar o esquema lógico.
> (c) Errado. A independência interna de dados diz respeito à separação entre o esquema interno
> e o esquema lógico, não se aplicando diretamente à alteração do esquema conceitual.
> (d) Errado. Fragmentação de dados é uma técnica de dividir dados em partes menores para
> otimização, não relacionada à independência de esquemas.
> (e) Errado. Transparência de dados refere-se à ocultação da complexidade do armazenamento e
> acesso aos dados, não à alteração de esquemas conceituais.

### Q34 · #7754313062 · FGV AL-MT 2013 · sem resposta

*AL-MT* · p. 112

O modelo de dados abstrato que descreve a estrutura de um
banco de dados de forma independente de um SGBD chama-se modelo

- **A)** lógico.
- **B)** conceitual. ✅
- **C)** físico.
- **D)** algorítmico.
- **E)** funcional.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. O modelo lógico descreve a estrutura de dados de forma mais próxima da
> implementação, já considerando aspectos do SGBD, portanto não é independente dele;
> (b) Correto. O modelo conceitual é uma representação abstrata que descreve a estrutura do
> banco de dados de forma independente do SGBD, focando nos dados e suas relações;
> (c) Errado. O modelo físico se refere à implementação real do banco de dados, considerando o
> SGBD e a forma como os dados são armazenados;
> (d) Errado. O modelo algorítmico não é um tipo de modelo de dados, mas sim uma abordagem
> para resolver problemas através de algoritmos;
> (e) Errado. O modelo funcional se refere a funções e processos, não à estrutura de dados de
> um banco de dados.

### Q35 · #7189419646 · FGV BADESC 2010 · sem resposta

*BADESC* · p. 112

A arquitetura de um SGBD ou a arquitetura de um sistema de
banco de dados, também denominada de arquitetura ANSI/SPARC em três níveis,
determina que um SGBD descreva como os dados devem ser armazenados e
acessados e conter estes mesmos dados de fato armazenados. As terminologias desta
arquitetura que contêm essas descrições e os dados de fato armazenados, são
respectivamente:

- **A)** esquema físico e nível físico. ✅
- **B)** nível físico e esquema físico.
- **C)** nível físico e esquema conceitual.
- **D)** nível conceitual e esquema físico.
- **E)** nível conceitual e esquema conceitual.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. O esquema físico refere-se à descrição de como os dados são armazenados,
> enquanto o nível físico é a implementação real desses dados no sistema. Essa terminologia é
> fundamental na arquitetura ANSI/SPARC.
> (b) Errado. O nível físico é a implementação dos dados, mas o esquema físico é a descrição de
> como os dados são armazenados, não o contrário.
> (c) Errado. O nível físico e o esquema conceitual não se referem à mesma coisa. O nível
> conceitual trata da estrutura lógica dos dados, enquanto o nível físico é sobre armazenamento.
> (d) Errado. O nível conceitual descreve a estrutura lógica dos dados, enquanto o esquema físico
> é a descrição de como os dados são armazenados, não se referindo ao mesmo nível.
> (e) Errado. O nível conceitual é a representação lógica dos dados, enquanto o esquema
> conceitual também se refere à estrutura lógica, não abordando o armazenamento físico.

### Q36 · #7099171960 · FGV FIOCRUZ 2010 · sem resposta

*FIOCRUZ* · p. 113

Sobre os Metadados, assinale a afirmativa correta.

- **A)** São um conjunto de informações estruturadas que descrevem os dados (bases) que representam, facilitando ao usuário o gerenciamento desses dados. ✅
- **B)** São o conjunto total de dados que integram um projeto de geoprocessamento.
- **C)** São dados preliminares que necessitam de averiguação e eventuais correções para, posteriormente, serem utilizados.
- **D)** São o conjunto de dados que já passaram por todas as averiguações e já estão prontos para utilização
- **E)** São dados que não foram utilizados e são arquivados para futuros trabalhos.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. Metadados são dados sobre dados — ou seja, informações estruturadas que
> descrevem, explicam ou contextualizam os dados armazenados, facilitando seu gerenciamento,
> localização, interpretação e uso;
> (b) Errado. Embora metadados possam ser usados em projetos de geoprocessamento, eles não
> se restringem a esse contexto e não representam o conjunto total de dados do projeto;
> (c) Errado. Metadados não são dados preliminares nem precisam de validação para uso
> posterior — eles são descritivos e informativos desde o início;
> (d) Errado. Metadados não são os próprios dados prontos para uso, mas sim descrições que
> ajudam a entender e utilizar esses dados;
> (e) Errado. Metadados não são dados não utilizados ou arquivados; eles são essenciais para o
> gerenciamento ativo dos dados no sistema.

## Transações (Locks, ACID, etc.) (16)

### Q8 · #7294836013 · FGV TJ-MS 2024 · sem resposta

*TJ-MS* · p. 93

No processamento de transações em bancos de dados, é
fundamental garantir que uma transação não sofra interferências de outras transações
executadas simultaneamente. Para isso, o resultado parcial de uma transação não deve
ser acessado por outra transação, até a sua efetivação. Nesse sentido, deve ser
assegurada a propriedade de transação conhecida como:

- **A)** atomicidade;
- **B)** consistência;
- **C)** isolamento; ✅
- **D)** durabilidade;
- **E)** normalização.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Atomicidade garante que todas as operações de uma transação sejam executadas
> por completo ou nenhuma, mas não impede acesso simultâneo de outras transações;
> (b) Errado. Consistência assegura que a transação leve o banco de um estado válido a outro,
> mas não trata de concorrência entre transações;
> (c) Correto. Isolamento garante que os efeitos parciais de uma transação não sejam visíveis por
> outras transações até que ela seja finalizada (commit ou rollback), evitando interferência entre
> transações simultâneas;
> (d) Errado. Durabilidade assegura que, uma vez concluída, a transação tenha seus efeitos
> preservados mesmo em caso de falhas — mas não trata do acesso concorrente;
> (e) Errado. Normalização é um processo de estruturação de dados para eliminar redundâncias e
> não está relacionada à execução de transações.

### Q11 · #7126858826 · FGV AL-PR 2024 · sem resposta

*AL-PR* · p. 96

No contexto de processamento de transações em sistemas de
bancos de dados relacionais, definimos uma escala (ou schedule) concorrente a uma
execução intercalada das operações (ou instruções) das transações envolvidas na
escala. Da mesma maneira, uma execução serial é aquela na qual todas as operações
de uma transação são realizadas, sem alternância com operações de outras
transações. O processo se repete até que todas as transações da escala tenham sido
completadas. Ainda, uma escala é dita serializável se o resultado de sua execução
produz o mesmo resultado de alguma execução serial (execução na qual todas as
operações de uma transação são realizadas) das transações envolvidas. Dados os
conceitos anteriormente apresentados, e considerando-se as propriedades ACID de
transações,
Assinale a opção indica a propriedade ACID que guarda relação direta com o conceito
de escalas concorrentes serializáveis.

- **A)** Atomicidade.
- **B)** Consistência.
- **C)** Corretude.
- **D)** Durabilidade.
- **E)** Isolamento. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. A atomicidade refere-se à execução completa de uma transação ou à sua completa
> reversão, não está diretamente relacionada à serialização de escalas concorrentes.
> (b) Errado. A consistência garante que uma transação leve o banco de dados de um estado
> válido a outro estado válido, mas não aborda a questão da execução concorrente e serializável.
> (c) Errado. Corretude não é uma propriedade ACID reconhecida, portanto, não se aplica ao
> conceito de escalas concorrentes serializáveis.
> (d) Errado. A durabilidade assegura que os resultados de uma transação confirmada persistam,
> mas não está diretamente ligada à serialização de escalas concorrentes.
> (e) Correto. A propriedade de isolamento é fundamental para garantir que as transações
> concorrentes não interfiram entre si, permitindo que uma escala concorrente seja considerada
> serializável se o resultado for equivalente a uma execução serial.

### Q14 · #7837405611 · FGV TCE-PA 2024 · sem resposta

*TCE-PA* · p. 98

Um banco de dados projetado para apoiar a tarefa de alocação
automática de analistas para os processos recém inseridos no sistema. O modelo
relacional especificado e implementado restringe a alocação de processos apenas a
analistas disponíveis no departamento. Caso haja tentativa de inserção de nome fora
da lista de valores já registrados, a transação não será completada, ou seja, nenhum
valor será inserido. Selecione a alternativa que contém duas propriedades de transação
aplicáveis ao cenário acima.

- **A)** Atomicidade e Consistência. ✅
- **B)** Consistência e Durabilidade.
- **C)** Durabilidade e Segurança.
- **D)** Isolamento e Segurança.
- **E)** Isolamento e Consistência.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. A atomicidade garante que a transação seja completada em sua totalidade ou não
> ocorra, enquanto a consistência assegura que o banco de dados permaneça em um estado
> válido após a transação, respeitando as regras definidas.
> (b) Errado. A durabilidade refere-se à permanência das alterações após a conclusão da
> transação, mas não se relaciona diretamente com a alocação de analistas e a validação de
>
> dados.
> (c) Errado. A durabilidade é uma propriedade importante, mas segurança não é uma
> propriedade de transação no contexto das ACID (Atomicidade, Consistência, Isolamento e
> Durabilidade).
> (d) Errado. Embora o isolamento seja uma propriedade relevante, segurança não é uma das
> propriedades ACID e não se aplica diretamente ao cenário descrito.
> (e) Errado. O isolamento é importante para garantir que transações concorrentes não interfiram,
> mas a combinação correta com a consistência é a atomicidade, não o isolamento.

### Q16 · #7128998957 · FGV Câmara dos Deputados 2023 · sem resposta

*Câmara dos Deputados* · p. 100

Uma transação ACID em banco de dados
relacionais é uma sequência de operações que satisfaz às propriedades

- **A)** atomicidade, consistência, isolamento e durabilidade. ✅
- **B)** atomicidade, consistência, integridade e distributividade.
- **C)** atomicidade, confidencialidade, isolamento e durabilidade.
- **D)** autenticidade, consistência, integridade e distributividade.
- **E)** autenticidade, confidencialidade, integridade e durabilidade.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. As propriedades ACID em transações de banco de dados são: Atomicidade (todas
> as operações são completadas ou nenhuma), Consistência (o banco vai de um estado válido a
> outro), Isolamento (transações não interferem entre si) e Durabilidade (resultados são
> permanentes).
> (b) Errado. A propriedade "integridade" não faz parte do conceito ACID, e "distributividade" não
> é uma propriedade reconhecida em transações de banco de dados.
> (c) Errado. "Confidencialidade" não é uma propriedade ACID; as propriedades corretas são as
> quatro mencionadas na alternativa A.
> (d) Errado. "Autenticidade" e "distributividade" não são propriedades ACID. As propriedades
> corretas são atomicidade, consistência, isolamento e durabilidade.
> (e) Errado. "Autenticidade" e "confidencialidade" não fazem parte das propriedades ACID; as
> propriedades corretas são as quatro mencionadas na alternativa A.

### Q17 · #7091510372 · FGV TCE-SP 2023 · sem resposta

*TCE-SP* · p. 100

Com relação às propriedades ACID, fundamentais na
implementação de bancos de dados relacionais, a durabilidade das transações é
obtida por meio:

- **A)** da utilização de triggers;
- **B)** de algoritmos baseados em timestamp ordering;
- **C)** de algoritmos two-phase locking;
- **D)** de mecanismos e recursos externos ao SGBD;
- **E)** de replicação e redundância em memória estável. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Triggers são usadas para automatizar ações em resposta a eventos no banco de
> dados, mas não garantem a durabilidade das transações.
>
> (b) Errado. Algoritmos baseados em timestamp ordering ajudam a garantir a consistência, mas
> não são diretamente responsáveis pela durabilidade das transações.
> (c) Errado. Algoritmos two-phase locking garantem a exclusão mútua e a serialização, mas não
> asseguram a durabilidade das transações.
> (d) Errado. Mecanismos externos ao SGBD podem auxiliar na durabilidade, mas a durabilidade é
> primariamente garantida por recursos internos do SGBD.
> (e) Correto. A durabilidade é assegurada por meio de replicação e redundância em memória
> estável, garantindo que as transações completadas sejam preservadas mesmo em falhas.

### Q19 · #7100134446 · FGV TJ-RN 2023 · sem resposta

*TJ-RN* · p. 102

O modelo de banco de dados em que a associação entre dois
registros é feita por meio do relacionamento entre um registropai e vários registros-
filhos com cardinalidade 1:N, e a navegação é feita da raiz para as folhas, é o:

- **A)** em rede;
- **B)** otimizado;
- **C)** relacional;
- **D)** hierárquico; ✅
- **E)** orientado a objetos.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. O modelo em rede permite múltiplas associações entre registros, não se
> restringindo a uma estrutura pai-filho com cardinalidade 1:N.
> (b) Errado. O termo "otimizado" não se refere a um modelo específico de banco de dados, mas
> sim a práticas de melhoria de desempenho em qualquer modelo.
> (c) Errado. O modelo relacional organiza dados em tabelas e não utiliza uma estrutura
> hierárquica de registros pai e filho.
> (d) Correto. O modelo hierárquico é caracterizado pela relação 1:N entre registros, onde um
> registro pai pode ter vários registros filhos, e a navegação ocorre da raiz para as folhas.
> (e) Errado. O modelo orientado a objetos combina dados e comportamentos, não se baseando
> em uma estrutura hierárquica de registros.

### Q20 · #7206536369 · FGV TJ-RN 2023 · sem resposta

*TJ-RN* · p. 102

Em banco de dados, uma transação é composta por diversas
operações sobre os dados, como leitura, alteração, inserção e remoção. Contudo, a
transação é percebida como uma operação lógica única sobre os dados. Com isso,
para garantir a consistência de um banco de dados, as transações devem satisfazer
algumas propriedades, como: (i) todas as operações da transação são executadas em
caso de sucesso; ou (ii) em caso de falhas, todas as operações são desfeitas e o banco
de dados deve voltar ao mesmo estado em que estava antes do início da transação. A
propriedade de uma transação de banco de dados descrita é a:

- **A)** atomicidade; ✅
- **B)** consistência;
- **C)** isolamento;
- **D)** durabilidade;
- **E)** redundância.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. A atomicidade garante que uma transação seja tratada como uma unidade
> indivisível, onde todas as operações devem ser completadas com sucesso ou nenhuma delas
> deve ser aplicada, assegurando a integridade dos dados.
> (b) Errado. A consistência refere-se à manutenção das regras e restrições do banco de dados
> antes e depois da transação, mas não aborda a execução completa ou o rollback das
> operações.
> (c) Errado. O isolamento assegura que as transações sejam executadas de forma independente,
> sem interferência de outras transações, mas não trata da execução total ou reversão em caso
> de falha.
> (d) Errado. A durabilidade garante que, uma vez que uma transação é confirmada, suas
> alterações persistem mesmo em caso de falhas, mas não se relaciona com a execução ou
> reversão das operações.
> (e) Errado. A redundância refere-se à duplicação de dados para aumentar a confiabilidade, mas
> não está relacionada às propriedades das transações em um banco de dados.

### Q21 · #7812263970 · FGV SEAD-AP 2022 · sem resposta

*SEAD-AP* · p. 103

Os sistemas gerenciadores de bancos de dados são
largamente utilizados em aplicações computacionais, pois oferecem um conjunto de
propriedades importantes para a segurança e confiabilidade dos dados, conhecido
pela sigla ACID. O propósito da propriedade correspondente à letra I na referida sigla
é

- **A)** garantir a independência dos dados em relação ao hardware empregado.
- **B)** garantir a independência dos dados em relação ao sistema gerenciador de dados.
- **C)** garantir o isolamento das transições quando executadas por processos concomitantes. ✅
- **D)** permitir a integração de diferentes gerenciadores de bancos de dados.
- **E)** permitir a inter-relação de diferentes padrões internacionais de codificação de dados

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. A independência dos dados em relação ao hardware está mais associada ao
> conceito de abstração de dados, não à propriedade "I" do ACID;
> (b) Errado. A independência em relação ao SGBD está relacionada à portabilidade ou
> independência de sistema, e não à propriedade "I" do ACID;
> (c) Correto. A letra "I" do ACID refere-se a Isolation (Isolamento), cujo propósito é garantir que
> as transações executadas simultaneamente não interfiram entre si, mantendo a consistência do
> banco;
> (d) Errado. A integração entre diferentes SGBDs se relaciona a sistemas distribuídos ou
> heterogêneos, não à propriedade de isolamento;
> (e) Errado. A inter-relação de padrões de codificação trata de interoperabilidade ou
> padronização, não da propriedade "Isolation"

### Q27 · #7437705456 · FGV Banestes 2018 · sem resposta

*Banestes* · p. 107

As propriedades usualmente requeridas para transações em
bancos de dados são identificadas pela sigla ACID. Essas propriedades são:

- **A)** assincronia, concorrência, integridade, durabilidade;
- **B)** assincronia, consistência, isolamento, distribuição;
- **C)** atomicidade, concorrência, integridade, durabilidade;
- **D)** atomicidade, conformidade, independência, distribuição;
- **E)** atomicidade, consistência, isolamento, durabilidade. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. As propriedades ACID não incluem "assincronia" e "concorrência", mas sim
> "atomicidade" e "isolamento", que são fundamentais para garantir a integridade das transações.
> (b) Errado. Embora "consistência" e "isolamento" estejam corretos, "assincronia" e "distribuição"
> não fazem parte das propriedades ACID, que são específicas para garantir a confiabilidade das
> transações.
> (c) Errado. "Atomicidade" e "durabilidade" estão corretas, mas "concorrência" e "integridade"
> não são propriedades ACID. A integridade é um conceito mais amplo, enquanto a concorrência
> é um aspecto do gerenciamento de transações.
> (d) Errado. "Atomicidade" está correta, mas "conformidade", "independência" e "distribuição"
> não são propriedades ACID. As propriedades corretas são "consistência", "isolamento" e
> "durabilidade".
>
> (e) Correto. As propriedades ACID são "atomicidade", "consistência", "isolamento" e
> "durabilidade", que garantem que as transações sejam processadas de forma confiável e segura
> em um banco de dados.

### Q28 · #7388471933 · FGV Prefeitura de Paulínia - SP 2016 · sem resposta

*Prefeitura de Paulínia - SP* · p. 108

A execução de transações de bancos de
dados deve observar um conjunto de propriedades, cuja finalidade é a manutenção da
integridade dos dados armazenados nas tabelas.
Assinale a opção que apresenta as propriedades usualmente implementadas nos
sistemas gerenciadores de bancos de dados.

- **A)** Independência de dados e integridade referencial.
- **B)** Manutenção de logs e extração de backups.
- **C)** Segurança, criptografia e sigilo.
- **D)** Atomicidade, durabilidade, consistência e isolamento. ✅
- **E)** Performance, segurança e escalabilidade.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Embora a independência de dados e a integridade referencial sejam importantes,
> não são as propriedades fundamentais que garantem a integridade das transações em bancos
> de dados.
> (b) Errado. Manutenção de logs e extração de backups são práticas importantes, mas não são
> propriedades que garantem a integridade das transações em si.
> (c) Errado. Segurança, criptografia e sigilo são aspectos relevantes, mas não se referem
> diretamente às propriedades que garantem a integridade das transações em bancos de dados.
> (d) Correto. Atomicidade, durabilidade, consistência e isolamento (ACID) são as propriedades
> essenciais que garantem a integridade das transações em sistemas de gerenciamento de
> bancos de dados.
> (e) Errado. Performance, segurança e escalabilidade são características desejáveis em um
> sistema, mas não são propriedades que asseguram a integridade das transações em bancos de
> dados.

### Q29 · #7946222955 · FGV TJ-PI 2015 · sem resposta

*TJ-PI* · p. 108

Das propriedades desejadas nas implementações de bancos de
dados, designadas pelo acrônimo ACID, o “D” de durabilidade é extremamente
importante porque trata da persistência dos dados mesmo no caso de falhas graves.
Usualmente, a técnica empregada para garantir essa propriedade baseia-se na
utilização de:

- **A)** algoritmos de controle de concorrência;
- **B)** comandos de commit e rollback;
- **C)** chaves estrangeiras e outras cláusulas que possam prevenir os erros mais comuns;
- **D)** redundância de dados; ✅
- **E)** sistemas distribuídos.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Algoritmos de controle de concorrência garantem a integridade dos dados em
> ambientes multiusuário, mas não asseguram a durabilidade em caso de falhas.
> (b) Errado. Comandos de commit e rollback são usados para gerenciar transações, mas não
> garantem a durabilidade dos dados após uma falha.
> (c) Errado. Chaves estrangeiras ajudam a manter a integridade referencial, mas não estão
> diretamente relacionadas à durabilidade dos dados em caso de falhas.
> (d) Correto. A durabilidade é garantida por técnicas como a redundância de dados, que
> assegura que as informações sejam mantidas mesmo após falhas graves, permitindo a
> recuperação.
> (e) Errado. Sistemas distribuídos podem melhorar a disponibilidade, mas não garantem a
> durabilidade dos dados em caso de falhas, que é o foco da propriedade ACID.

### Q30 · #7021529145 · FGV PROCEMPA 2014 · sem resposta

*PROCEMPA* · p. 109

Considere uma transação de banco de dados que transfere
uma quantia X de uma conta A para outra, B. A transação consiste de uma leitura e
gravação de A, seguida da leitura e gravação de B. Admita que o programador
construiu seu programa corretamente. Caso ocorra algum tipo de erro nas operações
sobre B, interrompendo o curso normal da transação, o sistema gerenciador do banco
de dados deve agir para corrigir a situação e garantir que as propriedades da
transação sejam respeitadas. A propriedade resguardada, nesse caso, é conhecida
como

- **A)** atomicidade. ✅
- **B)** consistência.
- **C)** durabilidade.
- **D)** isolamento.
- **E)** independência de dados

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. A atomicidade garante que uma transação seja tratada como uma única unidade,
> ou seja, todas as operações devem ser concluídas com sucesso ou nenhuma delas deve ser
> aplicada. Se ocorrer erro em B, a transação deve ser revertida.
> (b) Errado. A consistência refere-se à integridade dos dados antes e depois da transação, mas
> não aborda a reversão em caso de erro.
>
> (c) Errado. A durabilidade assegura que, uma vez confirmada, a transação não será perdida,
> mesmo em falhas, mas não trata da reversão em caso de erro.
> (d) Errado. O isolamento garante que transações concorrentes não interfiram entre si, mas não
> se relaciona diretamente com a correção de erros em uma transação específica.
> (e) Errado. A independência de dados refere-se à capacidade de modificar a estrutura de dados
> sem afetar a aplicação, não está relacionada às propriedades de transações.

### Q37 · #7976565717 · FGV FIOCRUZ 2010 · sem resposta

*FIOCRUZ* · p. 114

Sobre banco de dados orientado a objeto, pode-se dizer que:

- **A)** é um banco de dados no qual os dados são guardados como propriedades de objetos, e os objetos são valores definidos segundo classes, ou tipos de dados complexos. ✅
- **B)** é formado por tabelas e registros de dados inseridos nas tabelas que estão diretamente vinculados ao dado primário.
- **C)** é um banco de dados que opera em rede e permite que várias tabelas sejam usadas simultaneamente por meio do uso de referências.
- **D)** diferencia-se de outros modelos de bancos de dados no sentido em que especifica a forma do resultado e não o caminho para chegar a ele.
- **E)** é um conjunto de bancos de dados logicamente inter-relacionados, distribuídos em rede.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Correto. Um banco de dados orientado a objeto armazena dados como objetos, que são
> instâncias de classes, permitindo a representação de dados complexos e suas propriedades de
> forma mais natural e intuitiva.
> (b) Errado. Essa descrição se refere a bancos de dados relacionais, que organizam dados em
> tabelas e registros, não a bancos de dados orientados a objeto.
> (c) Errado. Embora bancos de dados orientados a objeto possam usar referências, a descrição é
> mais adequada para bancos de dados em rede, que têm uma estrutura diferente.
> (d) Errado. Essa afirmação se aplica a bancos de dados orientados a consultas, mas não é uma
> característica exclusiva dos bancos de dados orientados a objeto.
> (e) Errado. A definição apresentada descreve um sistema de bancos de dados distribuídos, que
> é distinto do conceito de banco de dados orientado a objeto.

### Q38 · #7565923009 · FGV BADESC 2010 · sem resposta

*BADESC* · p. 114

A propriedade de uma transação denominada de ACID envolve
os seguintes conceitos:

- **A)** Atômico, Concorrente, Isolamento e Durabilidade.
- **B)** Atomicidade, Consistência, Isolamento e Durabilidade. ✅
- **C)** Atomicidade, Concorrente, Inconsistente e Durabilidade.
- **D)** Atomicidade, Consistência, Integridade e Dependência de dados.
- **E)** Atomicidade, Consistência, Isolamento e Dependência de dados.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> ACID é um acrônimo que representa Atomicidade, Consistência, Isolamento e Durabilidade,
> que são propriedades essenciais para garantir a confiabilidade das transações em sistemas de
> banco de dados.

### Q39 · #7644653412 · FGV BADESC 2010 · sem resposta

*BADESC* · p. 115

Acerca das transações realizadas em um Banco de Dados,
assinale a afirmativa incorreta.

- **A)** As transações controlam melhor apenas a concorrência. ✅
- **B)** As transações são unidades lógicas de trabalho numa aplicação.
- **C)** A base de dados está em um estado consistente antes e depois de uma transação.
- **D)** As transações de diferentes usuários que envolvem dados compartilhados são executadas em sequência.
- **E)** Um mecanismo de transação garante que toda transação iniciada termine com sucesso ou é desfeita.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. As transações não controlam apenas a concorrência, mas também garantem a
> atomicidade, consistência, isolamento e durabilidade (ACID), fundamentais para a integridade
> dos dados. Isso vai além do controle de concorrência;
> (b) Correto. As transações são, de fato, unidades lógicas de trabalho que agrupam operações
> em um banco de dados, permitindo que sejam tratadas como uma única unidade.
> (c) Correto. A propriedade de consistência assegura que a base de dados esteja em um estado
> válido antes e depois da execução de uma transação, mantendo a integridade dos dados.
> (d) Correto. As transações de diferentes usuários que envolvem dados compartilhados podem
> ser executadas em sequência, mas isso não é uma regra absoluta, pois podem ocorrer em
> paralelo, dependendo do sistema de gerenciamento de banco de dados
> (e) Correto. Um mecanismo de transação deve garantir que toda transação seja completada
> com sucesso ou revertida em caso de falha, assegurando a atomicidade do processo.

### Q40 · #7072781373 · FGV SEFAZ-RJ 2008 · sem resposta

*SEFAZ-RJ* · p. 115

No funcionamento de um sistema de gerenciamento de banco
de dados, uma situação de falha ocorre quando dois usuários tentam alterar,
simultaneamente, um mesmo registro. Por exemplo, no caso de dois clientes de uma
empresa de cartões de crédito tentarem realizar, num dado instante, a liquidação de
um mesmo boleto da mesma fatura, um deles receberá uma mensagem de falha. A
situação descrita é conhecida por:

- **A)** Multlock.
- **B)** Crashing.
- **C)** Overlock.
- **D)** Locking.
- **E)** Deadlock. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Multlock não é um termo reconhecido em gerenciamento de banco de dados e não
> se aplica à situação descrita.
> (b) Errado. Crashing refere-se a falhas do sistema ou aplicativo, não a conflitos de acesso
> simultâneo a registros.
> (c) Errado. Overlock não é um termo utilizado em gerenciamento de banco de dados e não se
> relaciona com a situação apresentada.
> (d) Errado. Locking refere-se ao mecanismo de bloqueio de registros, mas não descreve a
> situação de impasse entre dois usuários.
> (e) Correto. A situação descrita é um deadlock, que ocorre quando dois ou mais processos
> estão esperando um pelo outro para liberar recursos, resultando em um impasse. No exemplo,
> ambos os usuários tentam acessar o mesmo registro simultaneamente, causando a falha.
> Observação: em um deadlock real, ambos os processos ficam travados esperando
> indefinidamente um pelo outro. No cenário proposto, como um dos usuários recebeu
> imediatamente uma mensagem de falha, o impasse foi resolvido, caracterizando um conflito de
> concorrência ou bloqueio de registro comum (Locking), e não um deadlock clássico".

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] | #4001851411 | curadoria |
| 2 | [[P2 - Fluência de Dados BD#- Conceitos e Fases de Projeto e Modelagem de Dados]] | #7436035001 | página |
| 3 | [[P2 - Fluência de Dados BD#Os quatro modelos e quando usar cada um]] | #7976040481 | página |
| 4 | [[P2 - Fluência de Dados BD#- Conceitos e Fases de Projeto e Modelagem de Dados]] | #7970594378 | página |
| 5 | [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]] | #7314383539 | página |
| 6 | [[P2 - Fluência de Dados BD#- Conceitos e Fases de Projeto e Modelagem de Dados]] | #7821531817 | página |
| 7 | [[P2 - Fluência de Dados BD#- Conceitos e Fases de Projeto e Modelagem de Dados]] | #7984290093 | página |
| 8 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7294836013 | página |
| 9 | [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] | #7211111463 | página |
| 10 | [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] | #7966083080 | página |
| 11 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7126858826 | página |
| 12 | [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]] | #7973603939 | página |
| 13 | [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]] | #7452205838 | página |
| 14 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7837405611 | página |
| 15 | [[P2 - Fluência de Dados BD#- Conceitos e Fases de Projeto e Modelagem de Dados]] | #7182309330 | página |
| 16 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7128998957 | página |
| 17 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7091510372 | página |
| 18 | [[P2 - Fluência de Dados BD#- Conceitos e Fases de Projeto e Modelagem de Dados]] | #7800594573 | página |
| 19 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7100134446 | página |
| 20 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7206536369 | página |
| 21 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7812263970 | página |
| 22 | [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] | #7374382930 | página |
| 23 | [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] | #7178719560 | página |
| 24 | [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] | #7918725376 | página |
| 25 | [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] | #7218020387 | página |
| 26 | [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] | #7148127370 | página |
| 27 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7437705456 | página |
| 28 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7388471933 | página |
| 29 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7946222955 | página |
| 30 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7021529145 | página |
| 31 | [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]] | #7457655541 | página |
| 32 | [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]] | #7073442677 | página |
| 33 | [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] | #7002952070 | página |
| 34 | [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]] | #7754313062 | página |
| 35 | [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]] | #7189419646 | página |
| 36 | [[P2 - Fluência de Dados BD#- Arquitetura ANSI/SPARC (três esquemas)]] | #7099171960 | página |
| 37 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7976565717 | página |
| 38 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7565923009 | página |
| 39 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7644653412 | página |
| 40 | [[P2 - Fluência de Dados BD#- Transações (Locks, ACID, etc.)]] | #7072781373 | página |
