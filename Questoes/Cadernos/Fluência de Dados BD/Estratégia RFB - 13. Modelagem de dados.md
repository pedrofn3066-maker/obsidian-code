---
tipo: caderno-estrategia
data: 2026-12-13
idCaderno: 941562757
caderno: "Estratégia RFB · 13. Modelagem de dados"
materia: Fluência de Dados BD
questoes: 16
banca: "FGV"
bancas: {"FGV": 16}
ano_min: 2013
ano_max: 2025
fiscal_pct: 12
fonte: "inbox/RFB/Fluencia-Dados/md/13. Modelagem de dados.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 13. Modelagem de dados]]"
---
# Caderno — Estratégia RFB · 13. Modelagem de dados

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/13. Modelagem de dados.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 16. No mapa de headings: 10.

## (sem heading) (6)

### Q1 · #4001507512 · FGV Auditor Tributário Municipal (Pref São José dos Campos/SP) 2024 · sem resposta ⚠️ figura/fórmula

*Prefeitura de São José dos Campos (SP)* · p. 78

A modelagem de dados é tradicionalmente utilizada em organizações públicas e privadas. As ferramentas de design são
baseadas em diagramas ER que adotam, por exemplo, a notação Chen ou a notação pé de galinha.
O símbolo gráfico utilizado para representar uma entidade associativa no diagrama ER, considerando a notação Chen, é

- **A)** 
- **B)**  ✅
- **C)** 
- **D)** 
- **E)** 

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa.
> A letra A está incorreta.
> Incorreto.
> A notação Chen utiliza retângulos para representar entidades, não sendo este o símbolo gráfico de uma entidade
> associativa.
> A letra B está correta.
> Correto.
> Na notação Chen, uma entidade associativa é representada por um losango, que conecta duas ou mais entidades,
> indicando a relação entre elas.
>
> Gabarito: Letra B.
> A letra C está incorreta.
> Incorreto.
> Um círculo na notação Chen representa atributos, não entidades associativas, portanto não é o símbolo correto.
> A letra D está incorreta.
> Incorreto.
> Um triângulo não é utilizado na notação Chen para representar entidades associativas, mas pode ser confundido com
> outros tipos de relacionamentos.
> A letra E está incorreta.
> Incorreto.
> Um quadrado representa uma entidade na notação Chen, não uma entidade associativa, portanto não é a
> representação correta.
> 13.6 Modelagem Conceitual - Atributos
> Atributos
> INCIDÊNCIA EM PROVA: MÉDIA
> Quando a gente fala em atributos dentro do Modelo Entidade-Relacionamento, estamos nos
> referindo às características que ajudam a descrever uma entidade ou até mesmo um
> relacionamento. Vamos ver alguns exemplos? Uma entidade PESSOA pode ter os atributos
> nome, data de nascimento e endereço; uma entidade CARRO pode ter os atributos modelo,
> potência e torque; uma entidade PAÍS pode ter os atributos nome, área e população. Os
> atributos funcionam como os dados que queremos guardar sobre cada “coisa” que estamos
> modelando no nosso banco de dados, ajudando-nos a dar mais detalhes e a registrar
> informações sobre cada instância dessa entidade.
> ATRIBUTO
> São utilizados para descrever as propriedades ou características de uma entidade ou
> relacionamento. Pensem em uma entidade, por exemplo: Pessoa – pode ser modelada por meio
> dos atributos Nome, Endereço, Sexo, Data de Nascimento, etc. Atributos são usados para
> associar informações a ocorrências de entidades ou de relacionamentos e são representados
> através de círculos ou elipses conectadas por meio de uma linha sólida.
>
> De forma gráfica, esses atributos são representados por elipses (ou círculos) ligadas às entidades
> ou relacionamentos por uma linha. Mas atenção: em diagramas grandes ou complexos, com
> muitos atributos, é comum omitir essas elipses para não poluir o desenho. Nesse caso, os
> atributos são listados em uma tabela complementar — algo que a gente chama de
> representação textual, que normalmente acompanha o diagrama.
> […]

### Q3 · #4002128649 · FGV Analista - Perito em Tecnologia da Informação e Comunicação (MPU) 2025 · sem resposta ⚠️ fórmula

*Ministério Público da União* · p. 122

Para desenvolver o sistema de controle de processos, o analista Pedro levantou as seguintes regras de negócio:
todo Juiz pode ter nenhum, um ou diversos Processos; e
todo Processo deve ter um e apenas um Juiz.
O modelo de dados que representa essas regras de negócio é:

- **A)** 
- **B)** 
- **C)**  ✅
- **D)** 
- **E)** 

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa.
> A letra A está incorreta.
> Incorreto.
> A descrição não contempla a relação de um juiz com múltiplos processos, o que é essencial para a modelagem correta
> do sistema.
> A letra B está incorreta.
> Incorreto.
> Esta alternativa não reflete a obrigatoriedade de que cada processo deve ter exatamente um juiz, o que é uma regra
> fundamental do modelo de dados.
> A letra C está correta.
> Correto.
> O modelo de dados representa corretamente a relação "um para muitos" entre Juiz e Processo, em que um juiz pode
> ter vários processos, mas cada processo deve ter apenas um juiz.
> Gabarito: Letra C.
>
> A letra D está incorreta.
> Incorreto.
> A alternativa não considera a relação de exclusividade entre processos e juízes, o que compromete a integridade do
> modelo de dados.
> A letra E está incorreta.
> Incorreto.
> Esta opção falha em representar a relação necessária entre juízes e processos, não atendendo às regras de negócio
> estabelecidas.

### Q6 · #4001784157 · FGV Técnico Judiciário - Área Apoio Especializado - Desenvolvimento de Sistemas de Informação (Poder Judiciário 2024 · sem resposta ⚠️ fórmula

*Tribunal Regional Federal (1ª Região)* · p. 127

Joana está elaborando um Diagrama Entidade Relacionamento para representar que a entidade Processo Judicial possui
nenhum ou vários Réus.
Na Notação Crow's foot (Pé de Galinha), para representar esse relacionamento, Joana deve utilizar a notação:

- **A)** 
- **B)** 
- **C)** 
- **D)**  ✅
- **E)** 

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa.
> A letra A está incorreta.
> Incorreto.
>
> A notação Crow's foot para relacionamentos de "um para muitos" não é representada por esta opção, que não
> especifica a cardinalidade correta.
> A letra B está incorreta.
> Incorreto.
> Esta alternativa não apresenta a representação adequada para um relacionamento onde uma entidade pode ter
> múltiplos associados, como no caso de vários Réus.
> A letra C está incorreta.
> Incorreto.
> A notação apresentada não reflete a relação de "nenhum ou vários", que é essencial para o correto entendimento do
> relacionamento entre Processo Judicial e Réus.
> A letra D está correta.
> Correto.
> A notação Crow's foot utiliza um símbolo que indica que a entidade Processo Judicial pode ter nenhum ou vários
> Réus, representando corretamente a cardinalidade do relacionamento.
> Gabarito: Letra D.
> A letra E está incorreta.
> Incorreto.
> Esta opção não representa a notação correta para o relacionamento descrito, falhando em mostrar a possibilidade de
> múltiplos Réus associados a um único Processo Judicial.

### Q13 · #4001089602 · FGV Analista Censitário - Análise de Sistema - Desenvolvimento de Aplicações (IBGE) 2017 · sem resposta ⚠️ figura/fórmula

*Instituto Brasileiro de Geografia e Estatística* · p. 137

Daniel foi designado para fazer a modelagem conceitual de dados utilizando a abordagem de entidades e relacionamentos.
Um dos requisitos levantados para o sistema a ser desenvolvido apresenta o conceito de que uma pessoa pode ser
classificada como pessoa física ou pessoa jurídica.
A alternativa que ilustra a modelagem conceitual de dados para o conceito apresentado é:

- **A)** 
- **B)**  ✅
- **C)** 
- **D)** 
- **E)** 

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas.
> A letra A está incorreta.
> Errado. Não representa a distinção entre pessoa física e pessoa jurídica, que é essencial para a modelagem correta do
> sistema.
> A letra B está correta.
> Correto. A modelagem conceitual deve incluir uma superclasse "Pessoa" com subclasses "Pessoa Física" e "Pessoa
> Jurídica", refletindo a hierarquia e as características específicas de cada tipo.
>
> A letra C está incorreta.
> Errado. Não apresenta a separação necessária entre os tipos de pessoa, o que compromete a clareza da modelagem.
> A letra D está incorreta.
> Errado. A alternativa não ilustra adequadamente a relação entre pessoa física e jurídica, falhando em capturar a
> estrutura necessária.
> A letra E está incorreta.
> Errado. Não aborda a classificação entre pessoa física e jurídica, essencial para a modelagem conceitual correta.

### Q14 · #1567596474 · FGV Analista Judiciário - Analista de Sistemas (TJ RO) 2015 · sem resposta ⚠️ figura

*Tribunal de Justiça do Estado de Rondônia* · p. 140

Considere o diagrama ER, representado pela notação IDEF1X e contendo as entidades A e B, mostrado a seguir.
Considere ainda a figura de um relacionamento a seguir.
A conexão dessas entidades por meio do relacionamento mostrado, na direção em que se encontra, nesse caso provoca o
estabelecimento, entre as duas entidades A e B, de um relacionamento:

- **A)** 1:1 ✅
- **B)** 1:N
- **C)** N:1
- **D)** N:M
- **E)** 1:0

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Correto. O relacionamento 1:1 indica que para cada registro da entidade A, existe um único registro correspondente
> na entidade B, e vice-versa. Essa configuração é comum em relacionamentos que exigem exclusividade.
> (b) Errado. O relacionamento 1:N implica que um registro da entidade A pode estar associado a vários registros da
> entidade B, o que não se aplica aqui, pois a relação é de um para um.
> (c) Errado. O relacionamento N:1 sugere que vários registros da entidade A podem se relacionar com um único registro
> da entidade B, o que não é o caso, pois a relação é exclusiva.
> (d) Errado. O relacionamento N:M indica que múltiplos registros de A podem se relacionar com múltiplos registros de
> B, o que não se encaixa na descrição de um relacionamento 1:1.
> (e) Errado. O relacionamento 1:0 sugere que um registro de A pode não ter um correspondente em B, mas a questão
> fala de um relacionamento direto e exclusivo entre A e B.
> Gabarito: Letra A

### Q16 · #4001401981 · FGV Analista de Sistemas - Programador (ALMT) 2013 · sem resposta ⚠️ figura

*Assembleia Legislativa do Estado do Mato Grosso* · p. 142

Na figura a seguir está representado, de modo resumido, parte de um diagrama ER na chamada notação pé-de-galinha:
Na figura acima, I e II correspondem, respectivamente, às cardinalidades:

- **A)** 0 e N
- **B)** 1 e N.
- **C)** N e M.
- **D)** (0,1) e (0,N).
- **E)** (1,1) e (0, N). ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (a) Errado. A cardinalidade 0 e N indica que uma entidade pode não ter ou ter várias instâncias, mas não é a
> representação correta para as relações descritas no diagrama.
> (b) Errado. A cardinalidade 1 e N sugere que uma entidade deve ter pelo menos uma instância, o que não se aplica a
> todas as relações representadas no diagrama.
> (c) Errado. A cardinalidade N e M não é uma notação padrão em diagramas ER e não reflete as relações típicas que se
> espera encontrar na notação pé-de-galinha.
>
> (d) Errado. A notação (0,1) e (0,N) não representa as relações adequadas para as entidades no diagrama, pois não
> considera a obrigatoriedade de uma instância em uma das entidades.
> (e) Correto. A notação (1,1) indica que uma entidade deve ter exatamente uma instância, enquanto (0, N) permite que a
> outra entidade tenha zero ou várias instâncias, refletindo corretamente as cardinalidades do diagrama.
> Gabarito: Letra  E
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

## Modelo Entidade-Relacionamento (MER) (10)

### Q2 · #4002131774 · FGV Analista - Área Administrativa - Área Tecnologia da Informação (MP RJ) 2025 · sem resposta

*Ministério Público do Estado do Rio de Janeiro* · p. 121

Além de relacionamentos e atributos, a modelagem de bancos de dados relacionais oferece o conceito de
generalização/especialização de entidades.
Com relação à generalização/especialização de entidades (considere o modelo ER de Peter Chen), analise as afirmativas a
seguir.
I. Por meio desse conceito é possível atribuir propriedades particulares a um subconjunto das ocorrências (especializadas) de
uma entidade genérica. O símbolo para representar generalização/especialização é uma elipse.
II. Associada ao conceito de generalização/especialização está a ideia de herança de propriedades. Herdar propriedades
significa que cada ocorrência da entidade especializada possui, além de suas próprias propriedades (atributos,
relacionamentos e generalizações/especializações), também as propriedades da ocorrência da entidade genérica
correspondente.
III. A generalização/especialização pode ser classificada em dois tipos, condicional ou incondicional, de acordo com a
obrigatoriedade ou não de a uma ocorrência da entidade genérica corresponder uma ocorrência da entidade especializada.
Por exemplo, em uma generalização/especialização incondicional para cada ocorrência da entidade genérica não existe uma
ocorrência em uma das entidades especializadas. Já em uma generalização/especialização condicional, nem toda ocorrência
da entidade genérica possui uma ocorrência correspondente em uma entidade especializada.
Está correto o que se afirma em

- **A)** II e III, apenas.
- **B)** I e III, apenas.
- **C)** I e II, apenas.
- **D)** III, apenas.
- **E)** II, apenas. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado.
> O símbolo para representar generalização/especialização é um triângulo, não uma elipse.
> A afirmação sobre atribuir propriedades particulares está correta, mas o símbolo está incorreto.
>
> (II) Correto.
> A herança de propriedades é um conceito fundamental na generalização/especialização, onde entidades especializadas
> herdam atributos e relacionamentos da entidade genérica.
> (III) Errado.
> A descrição sobre a obrigatoriedade de correspondência entre entidades genéricas e especializadas está confusa.
> Na generalização incondicional, toda ocorrência da entidade genérica deve ter uma correspondente na especializada.
> Gabarito: Letra E.

### Q4 · #4001677874 · FGV Analista - Tecnologia da Informação - Ciências de Dados - Perfil 7 (CVM) 2024 · sem resposta

*Comissão de Valores Mobiliários* · p. 124

Observe o Modelo de Entidades e Relacionamentos a seguir.
Com base nos relacionamentos apresentados, está explícito que:

- **A)** I e J podem se relacionar com B. ✅
- **B)** H transforma A em uma entidade-forte.
- **C)** B é um relacionamento semântico ternário.
- **D)** G tem uma dependência do tipo todo-parte em relação a C.
- **E)** I é um tipo de E dependente do relacionamento com B.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa.
> A letra A está correta.
> Correto.
> A relação entre I e J com B indica que ambas as entidades podem se associar a B, o que é uma característica típica em
> modelos de entidades e relacionamentos.
> Essa relação é válida e está explícita no modelo.
> Gabarito: Letra A.
> A letra B está incorreta.
> Incorreto.
> H não transforma A em uma entidade-forte, pois a definição de entidade-forte depende da presença de uma chave
> primária que não é dependente de outra entidade.
> A letra C está incorreta.
> Incorreto.
> B não é um relacionamento semântico ternário, pois um relacionamento ternário envolve três entidades, e a descrição
> não indica essa complexidade.
> A letra D está incorreta.
> Incorreto.
> G não possui uma dependência do tipo todo-parte em relação a C, pois essa dependência implica que G não pode
> existir sem C, o que não é mencionado.
> A letra E está incorreta.
> Incorreto.
> I não é um tipo de E dependente do relacionamento com B, pois a dependência de I em relação a B não é explicitada
> no modelo apresentado.

### Q5 · #4001511007 · FGV Técnico Legislativo - Informática (CM São Paulo/SP) 2024 · sem resposta

*Câmara Municipal de São Paulo (SP)* · p. 125

O Diagrama Entidade-Relacionamento abaixo foi criado utilizando a notação de Peter Chen:

Considere as afirmativas acerca deste diagrama e do modelo Entidade-Relacionamento:
I. No diagrama acima os losangos denominados ‘Trabalha’ e ‘Gerencia’ são denominados de Entidades do modelo;
II. A notação das cardinalidades define seus valores na forma (mínima, máxima);
III. O Modelo Entidade-Relacionamento permite associar atributos tanto a entidades como a relacionamentos.
Está correto apenas o que se afirma em

- **A)** I.
- **B)** II e III. ✅
- **C)** I e III.
- **D)** II.
- **E)** III.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado.
> Os losangos no Diagrama Entidade-Relacionamento representam relacionamentos, não entidades.
> Entidades são representadas por retângulos.
> (II) Correto.
> A notação das cardinalidades realmente define os valores na forma (mínima, máxima), indicando a quantidade de
> instâncias que podem participar do relacionamento.
> (III) Correto.
> O Modelo Entidade-Relacionamento permite associar atributos tanto a entidades quanto a relacionamentos, o que é
> uma característica importante desse modelo.
>
> Gabarito: Letra B.

### Q7 · #4001787988 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade Análise de Sistemas de Informação (Poder 2024 · sem resposta

*Tribunal Regional Federal (1ª Região)* · p. 128

Observe a cardinalidade do seguinte diagrama de Entidade Relacionamento:
A entidade A pode se relacionar com B:

- **A)** três vezes.
- **B)** uma ou muitas vezes.
- **C)** uma ou nenhuma vez.
- **D)** uma e apenas uma vez.
- **E)** nenhuma ou muitas vezes. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas.
> A letra A está incorreta.
> Errado. A afirmação sugere que a entidade A pode se relacionar com B em até três instâncias, o que não é uma
> representação comum em diagramas de ER, onde a cardinalidade é geralmente expressa em termos de "um" ou
> "muitos".
> A letra B está incorreta.
> Errado. Essa opção implica que A pode se relacionar com B em uma ou várias instâncias, mas não considera a
> possibilidade de não haver relacionamento, o que não abrange todas as possibilidades de cardinalidade.
> A letra C está incorreta.
> Errado. A afirmação sugere que A pode se relacionar com B uma vez ou não se relacionar, mas não contempla a
> possibilidade de múltiplos relacionamentos, que é uma opção válida em diagramas de ER.
> A letra D está incorreta.
> Errado. Essa alternativa indica que A pode se relacionar com B apenas uma vez, o que limita a cardinalidade e não
> reflete a flexibilidade que um relacionamento pode ter em um diagrama de ER.
> A letra E está correta.
> Correto. Essa opção indica que A pode não se relacionar com B ou pode se relacionar em várias instâncias, o que é
> uma representação válida em diagramas de Entidade Relacionamento, abrangendo a possibilidade de múltiplos
> relacionamentos.

### Q8 · #4001747910 · FGV Analista de Gestão Corporativa - Tecnologia da Informação - Ciência de Dados (EPE) 2024 · sem resposta

*Empresa de Pesquisa Energética* · p. 129

Com relação ao diagrama de entidade relacionamento no contexto da engenharia de software, analise as afirmativas a seguir.
I. O diagrama é utilizado em projetos de desenvolvimento de software que não utilizam banco de dados.

II. Os relacionamentos entre entidades podem ser do tipo 1:1, 1:n ou n:n.
III. No diagrama, elipses representam atributos.
Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I e II, apenas.
- **C)** I e III, apenas.
- **D)** II e III, apenas. ✅
- **E)** I, II e III.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado.
> O Diagrama Entidade-Relacionamento (DER) é amplamente utilizado em sistemas que envolvem banco de dados, pois
> seu objetivo é modelar dados e suas relações.
> Em sistemas sem banco de dados, esse tipo de diagrama normalmente não é utilizado.
> (II) Correto.
> Os relacionamentos entre entidades em um DER podem ter cardinalidade: 1:1 (um para um), 1:n (um para muitos), n:n
> (muitos para muitos), representando quantas ocorrências de uma entidade se relacionam com outra.
> (III) Correto.
> No modelo ER tradicional (como o proposto por Peter Chen), elipses são usadas para representar atributos das
> entidades ou dos relacionamentos.
> Gabarito: Letra D.

### Q9 · #4001384562 · FGV Analista - Área de Apoio Especializado - Tecnologia da Informação - Desenvolvimento de Sistemas (DPE RS) 2023 · sem resposta

*Defensoria Pública do Estado do Rio Grande do Sul* · p. 132

Um Modelo Entidade-Relacionamento (MER) é composto basicamente por entidades e seus relacionamentos, assim como por
atributos que descrevem suas propriedades. Considere  Pessoa como uma entidade que possui diversos dependentes,  como:
filhos, pai, mãe, enteado etc.
Para modelar “Dependentes” como uma propriedade da entidade “Pessoa”, deve-se usar o atributo do tipo:

- **A)** chave.
- **B)** composto.
- **C)** derivado.
- **D)** multivalorado. ✅
- **E)** monovalorado.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa.
> A letra A está incorreta.
> Incorreto.
> Atributos chave são utilizados para identificar unicamente uma entidade, não para representar múltiplos valores como
> dependentes.
> A letra B está incorreta.
> Incorreto.
> Atributos compostos são formados por subatributos, mas não são adequados para representar múltiplos valores de
> uma mesma propriedade, como dependentes.
> A letra C está incorreta.
> Incorreto.
> Atributos derivados são aqueles que podem ser calculados a partir de outros atributos, não se aplicando ao caso de
> dependentes que são valores independentes.
> A letra D está correta.
> Correto.
> Atributo multivalorado é apropriado para representar dependentes, pois permite armazenar múltiplos valores para uma
> única entidade, como filhos e outros dependentes.
> Gabarito: Letra D.
>
> A letra E está incorreta.
> Incorreto.
> Atributos monovalorados armazenam apenas um único valor por entidade, o que não se aplica ao conceito de
> dependentes, que podem ser vários.

### Q10 · #4001380974 · FGV Técnico - Área Apoio Especializado - Especialidade: Programador (DPE RS) 2023 · sem resposta

*Defensoria Pública do Estado do Rio Grande do Sul* · p. 134

Em um Modelo Entidade-Relacionamento (MER), os objetos  básicos de um determinado contexto são modelados
como entidades. Considere o seguinte contexto de uma empresa imobiliária:
“Um cliente aluga um imóvel. Um vendedor vende o imóvel de  um cliente. A alocação do funcionário é em um setor. Um
cliente tem um imóvel.”
No contexto apresentado, o objeto básico que representa uma entidade é:

- **A)** Alocação.
- **B)** Cliente. ✅
- **C)** Aluga.
- **D)** Venda.
- **E)** Tem.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa.
> A letra A está incorreta.
> Incorreto.
> Alocação é um conceito que descreve a relação entre funcionário e setor, não é uma entidade em si.
> A letra B está correta.
>
> Correto.
> Cliente é um objeto básico que representa uma entidade no contexto da empresa imobiliária, pois é um dos principais
> participantes nas transações de aluguel e venda de imóveis.
> Gabarito: Letra B.
> A letra C está incorreta.
> Incorreto.
> Aluga é uma ação ou relação entre entidades, não uma entidade em si.
> A letra D está incorreta.
> Incorreto.
> Venda também representa uma ação ou relação, não uma entidade.
> A letra E está incorreta.
> Incorreto.
> Tem é uma preposição que indica uma relação, mas não representa uma entidade no contexto apresentado.

### Q11 · #4001379422 · FGV Analista Judiciário - Tecnologia da Informação - Análise de Suporte (TJ RN) 2023 · sem resposta

*Tribunal de Justiça do Estado do Rio Grande do Norte* · p. 135

Observe o seguinte Modelo Entidade Relacionamento a seguir.
O modelo ilustrado atende a regra de negócio:

- **A)** um autor pode escrever diversos livros;
- **B)** cada livro pode ser escrito por diversos autores;
- **C)** para se tornar cliente, é necessário pelo menos uma compra; ✅
- **D)** cliente e autor são especializações da entidade pessoa;
- **E)** os atributos ID podem armazenar letras, números e símbolos.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Vamos ás Soluções das Alternativas.
> A letra A está incorreta.
> Errado. Embora um autor possa escrever diversos livros, a afirmação não é suficiente para validar a regra de negócio
> do modelo apresentado, que pode ter outras restrições.
> A letra B está incorreta.
> Errado. A afirmação sugere uma relação muitos-para-muitos, mas não é garantido que cada livro tenha múltiplos
> autores, dependendo do contexto do modelo.
> A letra C está correta.
> Correto. A afirmação indica que um cliente deve realizar pelo menos uma compra para ser considerado cliente, o que
> é uma regra comum em sistemas de vendas.
> A letra D está incorreta.
> Errado. Cliente e autor podem ser subclasses da entidade pessoa, mas isso não é uma regra universal e depende do
> contexto do modelo.
> A letra E está incorreta.
> Errado. A afirmação sobre os atributos ID não é precisa, pois IDs geralmente são numéricos ou alfanuméricos, mas não
> devem conter símbolos especiais.

### Q12 · #50066351 · FGV Auditor Fiscal de Tributos Estaduais (SEFIN RO) 2017 · sem resposta

*Secretaria de Estado da Fazenda de Rondônia* · p. 136

Considere um banco de dados que registre informações sobre alunos, disciplinas e professores em uma faculdade. Sabe-se
que um aluno pode cursar uma ou mais disciplinas, que cada disciplina é ministrada por um único professor e que cada
disciplina aceita inscrições de um ou mais alunos.
Nesse contexto, analise as afirmativas a seguir.

I. Alunos e professores têm relação N:M ente si.
II. Professores e disciplinas têm uma relação 1:N entre si.
III. Cada professor ministra, necessariamente, apenas uma disciplina.

Está correto o que se afirma em

- **A)** I, apenas.
- **B)** I, II e III.
- **C)** II, apenas.
- **D)** I e II, apenas. ✅
- **E)** III, apenas.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto. Como um aluno pode cursar várias disciplinas e cada disciplina tem um professor, indiretamente há uma
> associação entre alunos e professores. Assim, como vários alunos podem ter aulas com um mesmo professor e um
> aluno pode ter aulas com vários professores (via disciplinas), a relação entre alunos e professores é de cardinalidade
> N:M;
> (II) Correto. A questão afirma que cada disciplina é ministrada por um único professor, mas nada impede que um
> professor ministre várias disciplinas. Portanto, a relação entre professores e disciplinas é de 1:N (um professor para
> várias disciplinas);
> (III) Errado. A afirmativa generaliza ao dizer que cada professor ministra apenas uma disciplina, mas isso não foi
> informado no enunciado. O fato de cada disciplina ser ministrada por um único professor não implica que cada
> professor ministre somente uma disciplina.
> Gabarito: Letra D

### Q15 · #1789610112 · FGV Assistente Judiciário - Programador (TJ AM) 2013 · sem resposta

*Tribunal de Justiça do Estado do Amazonas* · p. 141

Com relação ao Modelo Entidade-Relacionamento (MER), utilizado na modelagem de bancos de dados relacionais, assinale V
para a afirmativa verdadeira e F para a falsa.
(   ) As entidades são representadas por losangos, dentro dos quais deve ser colocado o nome da entidade.
(   ) De acordo com a notação de Chen, um relacionamento corresponde a uma ligação lógica entre entidades e é
representado por um retângulo.
(   ) Cardinalidade é a relação entre o número de ocorrências de uma entidade, com as respectivas ocorrências na outra
entidade com quem tem relacionamento.
As afirmativas são, respectivamente,

- **A)** F, V e F.
- **B)** F, V e V.
- **C)** V, F e F.
- **D)** V, V e F.
- **E)** F, F e V. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> Comentários:
> (F) As entidades são representadas por retângulos, não por losangos, que são usados para representar
> relacionamentos.
> (F) Na notação de Chen, um relacionamento é representado por losangos, e não por retângulos, que são usados para
> entidades.
> (V) A definição de cardinalidade está correta, pois refere-se à quantidade de instâncias de uma entidade que podem se
> relacionar com instâncias de outra entidade.
> Gabarito: Letra E

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 2 | [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] | #4002131774 | página |
| 4 | [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] | #4001677874 | página |
| 5 | [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] | #4001511007 | página |
| 7 | [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] | #4001787988 | página |
| 8 | [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] | #4001747910 | página |
| 9 | [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] | #4001384562 | página |
| 10 | [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] | #4001380974 | página |
| 11 | [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] | #4001379422 | página |
| 12 | [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] | #50066351 | página |
| 15 | [[P2 - Fluência de Dados BD#- Modelo Entidade-Relacionamento (MER)]] | #1789610112 | página |
