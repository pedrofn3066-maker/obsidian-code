---
tipo: caderno-tec
data: 2026-12-01
idCaderno: 110366871
caderno: "FLUÊNCIA DE DADOS - Bloco II - FCC (Fiscal 4.0) VINTEUM"
materia: Fluência de Dados BD
questoes: 40
banca: "FCC"
bancas: {"FCC": 40}
ano_min: 2022
ano_max: 2026
fiscal_pct: 38
pontos: "[[Questoes/Pontos/2026-12-01 FLUÊNCIA DE DADOS - Bloco II - FCC (Fiscal 4.0) VINTEUM]]"
---
# Caderno — FLUÊNCIA DE DADOS - Bloco II - FCC (Fiscal 4.0) VINTEUM (01/12/2026)

Texto do TEC, gravado por `PY/tec-caderno-nota.py` para a `/absorver-caderno` montar itens combinados. Não edite à mão: regerar sobrescreve. O ponto cobrado de cada questão fica na nota de [[Questoes/Pontos/2026-12-01 FLUÊNCIA DE DADOS - Bloco II - FCC (Fiscal 4.0) VINTEUM|pontos]].

Status: sem resposta 25, acertou 13, errou 2. Bancas: FCC 40.

## Normalização (8)

### Q14 · #3863461 · FCC Fiscal de Tributos Estaduais (MT) 2026 · acertou

Uma Secretaria da Fazenda Estadual mantém um sistema corporativo de controle de lançamentos tributários. O modelo inicial utiliza:

LANÇAMENTO_FISCAL (CPF_Contribuinte, Nome_Contribuinte, Endereço, Código_Tributo, Descrição_Tributo, Alíquota, Número_Lançamento, Data_Lançamento, Valor_Devido)

Auditorias internas identificaram redundâncias, anomalias de atualização e inconsistências históricas, especialmente quando há alteração de alíquotas e atualização cadastral de contribuintes. Diante disso, a equipe de TI decidiu reestruturar o modelo aplicando normalização até a Terceira Forma Normal (3FN), sob a perspectiva estritamente estrutural, desconsiderando requisitos de histórico temporal ou versionamento de dados e respeitando dependências funcionais clássicas e integridade referencial. Considerando a aplicação prática das formas normais nesse contexto, a técnica que representa corretamente um modelo em 3FN é:

- **A)** Modelar entidades distintas para Contribuinte, Tributo e Lançamento Fiscal, assegurando que os atributos cadastrais do contribuinte dependam exclusivamente do CPF; os atributos descrição e alíquota dependam apenas do Código_Tributo; e a tabela de Lançamento contenha somente chaves estrangeiras e atributos diretamente relacionados ao evento do lançamento. ✅ ← marcou
- **B)** Estruturar o modelo em Contribuinte, Tributo e Lançamento Fiscal, mantendo, porém, a alíquota também na tabela de lançamento para garantir rastreabilidade histórica, considerando que a duplicidade é aceitável desde que exista consistência lógica controlada por regras de aplicação.
- **C)** Decompor a relação original em tabelas de Contribuinte e Lançamento Fiscal, mantendo os atributos de tributo (descrição e alíquota) na tabela de lançamento, sob o argumento de que a alíquota está funcionalmente associada ao momento do lançamento e, portanto, não caracteriza dependência transitiva.
- **D)** Criar tabelas independentes para Contribuinte, Tributo e Lançamento Fiscal, permitindo que a tabela de Tributo possua múltiplos registros por código, diferenciados pela data de vigência da alíquota, mesmo sem uma entidade específica de histórico, assumindo que isso não compromete a 3FN por se tratar de dependência temporal.
- **E)** Separar Contribuinte e Tributo em entidades próprias, mas manter na tabela de lançamento Fiscal tanto o Código_Tributo quanto a Descrição_Tributo, visando reduzir junções em consultas analíticas, aceitando a duplicação controlada como compatível com a 3FN em ambientes de Data Warehouse operacional.

Gabarito: **A**

### Q15 · #3806042 · FCC Analista do Ministério Público de Sergipe 2026 · acertou

Uma organização registra seus colaboradores e os telefones associados no sistema com a seguinte tabela:

**ColaboradorID** |
**Nome** |
**Telefones** |

1 |
Ana Paula |
(11) 95678-8976; (11) 9887-1267 |

2 |
Carlos Pereira |
(41) 9789-2234 |

3 |
Joana Silva |
(11) 9689-3393; (21) 9523-4962 |

Nesse caso, ColaboradorID é chave primária e a coluna Telefones armazena múltiplos valores (separados por ";").

Para garantir que a tabela esteja em 1ª forma normal (1NF), deve-se

- **A)** repetir o registro do colaborador para cada telefone dentro da mesma tabela, resultando em múltiplas linhas com o mesmo ColaboradorID.
- **B)** colocar os telefones em um campo aninhado (array ou lista) JSON, mantendo ColaboradorID e Nome na tabela atual.
- **C)** manter a tabela, mas garantir que não haja duplicatas de linha e tornar a coluna Telefones do tipo texto com separador padrão.
- **D)** substituir a coluna Telefone por duas colunas fixas Telefone1 e Telefone2, reservado espaço para até 2 telefones por colaborador.
- **E)** quebrar a tabela em duas: uma tabela Colaborador (ColaboradorID, Nome) e outra tabela Telefones (ColaboradorID, Telefone), com cada telefone em uma linha. ✅ ← marcou

Gabarito: **E**

### Q16 · #3806119 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Em um Ministério Público, há uma tabela AtuacaoInfracao, que relaciona promotores a infrações que investigam:

**PromotorID** |
**InfracaoID** |
**NomePromotor** |
**TipoInfracao** |
**DataInicioInvestigacao** |

101 |
301 |
Mauro Azevedo |
Ambiental |
10/03/2025 |

101 |
302 |
Mauro Azevedo |
Corrupção |
01/04/2025 |

102 |
301 |
Marcelo Costa |
Ambiental |
10/03/2025 |

A chave primária é composta: (PromotorID, InfracaoID).

Para garantir que a tabela atenda à 2ª Forma Normal (2NF), a melhor solução é

- **A)** criar um identificador artificial único chamado AtuacaoID para substituir a chave composta, mantendo todos os atributos (incluindo NomePromotor e TipoInfracao) na mesma tabela.
- **B)** deixar NomePromotor e TipoInfracao como atributos calculados que são buscados em outras fontes durante a consulta, evitando redundância, mas sem mudar o esquema original.
- **C)** criar duas tabelas: Promotor (PromotorID, NomePromotor) e Infracao (InfracaoID, TipoInfracao), mantendo a tabela original.
- **D)** dividir em três tabelas: Promotor (PromotorID, NomePromotor), Infracao (InfracaoID, TipoInfracao) e AtuacaoInfracao (PromotorID, InfracaoID, DataInicioInvestigacao).
- **E)** eliminar o campo TipoInfracao da tabela principal, registrando apenas o código InfracaoID e recuperando o nome em consultas, sem alterar a estrutura das demais colunas.

Gabarito: sem gabarito confiável

### Q17 · #3569765 · FCC Analista Judiciário (TRT 2ª Região) 2025 · sem resposta

Uma equipe de TI de um Tribunal do Trabalho está revisando a modelagem lógica de um sistema de controle de intimações judiciais. Inicialmente, havia uma única tabela chamada Intimacoes com os seguintes atributos:

- id_intimacao (chave primária)

- nome_servidor

- cargo_servidor

- data_intimacao

- tipo_intimacao

- descricao_intimacao

Durante uma auditoria, identificou-se que:

- Servidores podem ser intimados várias vezes, mas têm nome e cargo fixos.

- O tipo_intimacao é escolhido de uma lista padronizada.

- Há repetição de dados e dificuldade de atualização nas colunas nome_servidor, cargo_servidor e tipo_intimacao.

Para resolver o problema, a equipe decide aplicar corretamente a terceira forma normal (3FN) por meio da ação:

- **A)** Agrupar os dados por tipo_intimacao usando uma view e aplicar restrições de chave estrangeira apenas na visualização lógica do banco.
- **B)** Normalizar apenas os dados de descricao_intimacao para uma nova tabela, pois ela representa um campo de texto variável, o que reduz o custo de armazenamento.
- **C)** Separar os dados em tabelas relacionadas: Servidores, Tipos_Intimacao e Intimacoes, usando chaves estrangeiras para remover dependências transitivas e garantir integridade referencial.
- **D)** Manter todos os atributos na mesma tabela, mas criar índices compostos sobre nome_servidor e tipo_intimacao para melhorar o desempenho e evitar redundância lógica.
- **E)** Eliminar a coluna cargo_servidor da tabela e normalizar apenas até a segunda forma normal, já que dividir em mais tabelas tornaria o sistema mais lento.

Gabarito: sem gabarito confiável

### Q18 · #2454877 · FCC Analista Ministerial (MPE PB) 2023 · sem resposta

O banco de dados de um órgão do Judiciário foi modelado conforme imagem abaixo, utilizando o Modelo Entidade-Relacionamento (MER).

[imagem: https://cdn.tecconcursos.com.br/figuras/1a4eb5ec-8138-4db1-9735-e05d36c84168]

Foi criado um banco de dados chamado MPEPB123 com as tabelas referentes ao modelo e os dados abaixo foram cadastrados. Considere para todas as questões que o banco de dados está aberto e em condições ideais.

**Tabela Processo**

numeroProc
|
orgaoProc |
tribunalProc |
origemProc
|

0001842672017
|
5 |
01 |
0246 |

0045613912014
|
8 |
19 |
0004 |

0056712432022
|
6 |
14 |
0023 |

0002347652022
|
8 |
02 |
0341 |

**Tabela Advogado**

numeroOABAdv
|
nomeAdv
|

28H418
|
Marcos Vieira Dias
|

34.443
|
Fabiana Duque Zanon
|

**Tabela Advogado_Processo**

numeroOABAdv
|
numeroProc |
papel
|

28H418
|
0001842672017 |
Defesa
|

34.443
|
0045613912014 |
Defesa
|

28H418
|
0056712432022 |
Acusação
|

28H418
|
0045613912014 |
Acusação
|

34.443
|
0056712432022 |
Acusação
|

34.443
|
0001842672017 |
Acusação
|

A afirmação de que o atributo papel identifica a forma como o advogado (numeroOABAdv) atuará em determinado processo (numeroProc), sendo papel dependente da chave primária composta e não somente de parte dela, é requisito básico para indicar que a entidade “Advogado_Processo” está na

- **A)** 3ª FN.
- **B)** 6ª FN.
- **C)** 4ª FN.
- **D)** 2ª FN.
- **E)** 5ª FN.

Gabarito: sem gabarito confiável

### Q19 · #2817172 · FCC Analista Judiciário (TRT 12ª Região) 2023 · sem resposta

Uma tabela está na segunda forma normal (2FN) se e somente se

- **A)** não contém atributos multivalorados, mas contém tabelas aninhadas e atributos candidatos que dependem de somente uma parte da chave primária.
- **B)** contém atributos multivalorados, mas não contém tabelas aninhadas e nem atributos candidatos que dependem de somente uma parte da chave primária.
- **C)** contém tabelas aninhadas, mas não contém atributos multivalorados e nem atributos não chave que dependem de somente uma parte da chave primária.
- **D)** não contém tabelas aninhadas e nem atributos multivalorados.
- **E)** não contém tabelas aninhadas nem atributos multivalorados e todos seus atributos não chave são dependentes da totalidade da chave primária.

Gabarito: sem gabarito confiável

### Q20 · #2324704 · FCC Analista (DETRAN AP) 2022 · sem resposta

Um analista modelou a entidade Motorista com os seguintes atributos:

CPF (identificador)

Endereco1

Endereco2

...

EnderecoN

Categoria

DataDeNascimento

Considerando que cada motorista pode ter vários endereços, a entidade Motorista

- **A)** não está normalizada.
- **B)** está na primeira forma normal.
- **C)** é uma primitiva funcional.
- **D)** é uma entidade primitiva.
- **E)** está potencialmente na segunda forma normal.

Gabarito: sem gabarito confiável

### Q21 · #2163709 · FCC Fiscal da Receita Estadual (SEFAZ AP) 2022 · sem resposta

**Atenção**: Para responder à questão utilize as informações abaixo.

Considere as seguintes tabelas relacionais e seus respectivos campos:
Tabela1: CPF-Contribuinte, Nome-Contribuinte, Idade-Contribuinte
Tabela2: CNPJ-Contribuinte, RazaoSocial, UF, CPF-Contribuinte
CPF-Contribuinte e CNPJ-Contribuinte são definidos como Primary-Key, Unique.

Com base nessas informações, é correto afirmar:

- **A)** A Tabela1 não seria uma entidade no Modelo Entidade-Relacionamento porque o CPF-Contribuinte está em duas tabelas.
- **B)** Ambas as tabelas se relacionam em cardinalidade n:m.
- **C)** A Tabela1 se relaciona com a Tabela2 na ordem de cardinalidade 1:n.
- **D)** A Tabela2 e a Tabela1 podem ser unificadas em uma única tabela relacional normalizada.
- **E)** A Tabela1 se relaciona com a Tabela2 na ordem de cardinalidade n:1.

Gabarito: sem gabarito confiável

## Conceitos e Fundamentos de Modelo Relacional (7)

### Q7 · #3863460 · FCC Fiscal de Tributos Estaduais (MT) 2026 · acertou

O arquiteto de dados de uma Secretaria da Fazenda está projetando o novo banco de dados para o sistema de Arrecadação. O modelo precisa garantir que nenhum Pagamento seja registrado sem estar vinculado a um Contribuinte válido e que cada Estabelecimento seja identificado de forma exclusiva. Para assegurar a integridade e a consistência do ecossistema fiscal, o analista deve

- **A)** tratar os Atributos como as conexões entre tabelas distintas e usar os Relacionamentos para descrever as colunas internas. Nesse cenário, permitir que a Chave Primária receba valores nulos (null) em casos de cadastros provisórios de empresas.
- **B)** considerar que Entidades e Atributos são elementos facultativos no modelo relacional, desde que os dados estejam em Terceira Forma Normal, utilizando chaves primárias e estrangeiras apenas para acelerar as buscas (Índices).
- **C)** utilizar os relacionamentos lógicos para substituir as chaves estrangeiras, confiando que a integridade entre as tabelas será garantida apenas pelo código do sistema, o que torna as restrições (constraints) do banco de dados opcionais.
- **D)** definir as Entidades como os objetos do mundo real, usar os Atributos para detalhar suas características e estabelecer a Chave Primária para identificar cada registro de forma única, enquanto a Chave Estrangeira é utilizada para conectar as tabelas e garantir a Integridade Referencial. ✅ ← marcou
- **E)** configurar a Chave Estrangeira para identificar cada linha dentro de sua própria tabela e reservar a Chave Primária para fazer o vínculo com tabelas externas, especialmente em tabelas de grande volume como a de Notas Fiscais.

Gabarito: **D**

### Q8 · #3561365 · FCC Auditor Fiscal da Fazenda Estadual (SEFAZ PI) 2025 · acertou

Um Departamento Estadual está projetando um banco de dados para gerenciar o Imposto sobre Propriedade de Veículos Automotores (IPVA). O sistema deve incluir as tabelas:

Proprietarios: Dados dos proprietários de veículos (CPF, nome, endereco). Veiculos: Informações dos veículos (placa, modelo, ano, CPF). Pagamentos_IPVA: Registro dos pagamentos do IPVA (Codigo_pagamento, valor, data_pagamento, veiculo_associado).

A configuração **correta **de chaves primárias (PKs) e estrangeiras (FKs) para esse sistema é

- **A)** PK de Proprietarios: CPF; PK de Veiculos: Placa; PK de Pagamentos_IPVA: Codigo_pagamento; sem FK nas tabelas.
- **B)** PK de Proprietarios: CPF; PK de Veiculos: Placa; PK de Pagamentos_IPVA: Data de Pagamento; FK em Veiculos: CPF (ref. Proprietarios); FK em Pagamentos_IPVA: Ano (ref. Veiculos).
- **C)** PK de Proprietarios: Nome; PK de Veiculos: Modelo; PK de Pagamentos_IPVA: Data_Pagamento; FK em Veiculos: Nome (ref. Proprietarios); FK em Pagamentos_IPVA: Modelo (ref. Veiculos).
- **D)** PK de Proprietarios: CPF; PK de Veiculos: Placa; PK de Pagamentos_IPVA: Codigo_pagamento; FK em Veiculos: CPF (ref. Proprietarios); FK em Pagamentos_IPVA: Placa (ref. Veiculos). ✅ ← marcou
- **E)** PK de Proprietarios: CPF; PK de Veiculos: Placa; PK de Pagamentos_IPVA: Codigo_pagamento; FK em Veiculos: Placa (ref. Pagamentos_IPVA); FK em Pagamentos_IPVA: CPF (ref. Proprietarios).

Gabarito: **D**

### Q9 · #3556266 · FCC Analista do Tesouro Estadual (SEFAZ PI) 2025 · acertou

Uma Secretaria da Fazenda está estruturando seu banco de dados para garantir a integridade e a eficiência das consultas sobre as fiscalizações historicamente realizadas. Para isso, foi criada uma estrutura relacional robusta, da qual fazem parte as tabelas abaixo. Considera-se que uma empresa pode ser fiscalizada várias vezes.

CREATE TABLE EMPRESA (

id_empresa INT PRIMARY KEY,

nome VARCHAR(255) NOT NULL

);

CREATE TABLE FISCALIZACAO (

id_fiscalizacao INT PRIMARY KEY,

id_empresa INT,

data_fiscalizacao DATE NOT NULL,

status VARCHAR(20) NOT NULL,

FOREIGN KEY (id_empresa) REFERENCES EMPRESA (id_empresa) ON DELETE CASCADE

);

Em condições ideais, um comportamento **correto **resultante dessa estrutura é:

- **A)** Caso um registro da tabela EMPRESA seja excluído, a exclusão será impedida pelo SGBD, pois há uma relação de integridade referencial entre as tabelas.
- **B)** Para garantir a integridade referencial, seria necessário adicionar um índice à coluna id_empresa na tabela FISCALIZACAO, pois a integridade referencial só pode ser aplicada em colunas indexadas.
- **C)** Se uma empresa for removida da tabela EMPRESA, todas as fiscalizações associadas a essa empresa na tabela FISCALIZACAO serão automaticamente excluídas, devido à cláusula ON DELETE CASCADE definida na FK. ✅ ← marcou
- **D)** Durante a exclusão em cascata (cascading delete), os bloqueios são aplicados apenas às linhas da tabela EMPRESA, garantindo que as operações de exclusão na tabela FISCALIZACAO ocorram sem afetar a concorrência do banco de dados.
- **E)** O comando DELETE FROM EMPRESA WHERE id_empresa = 3 resultará em erro, caso existam registros correspondentes na tabela FISCALIZACAO, pois a integridade referencial impede a exclusão de registros referenciados.

Gabarito: **C**

### Q10 · #3565051 · FCC Auditor Governamental (CGE PI) 2025 · acertou

No sistema fiscal estadual, a tabela contribuintes armazena CPFs (chave primária) e a tabela Notas Fiscais registra emissões de notas, referenciando o CPF como chave estrangeira. Durante uma exclusão de dados, o sistema impede a remoção de um contribuinte com notas associadas. O conceito que explica essa restrição é:

- **A)** Chave primária duplicada, que bloqueia alterações em tabelas relacionadas.
- **B)** Integridade de domínio, que limita os valores aceitáveis em campos numéricos.
- **C)** Integridade referencial, que impede a exclusão de registros referenciados por chaves estrangeiras. ✅ ← marcou
- **D)** No SQL, que rejeita exclusões em bancos relacionais SQL.
- **E)** Agregação de dados, que exige a execução de cálculos de valores antes de exclusões.

Gabarito: **C**

### Q11 · #3115941 · FCC Auditor Fiscal Tributário (Pref J Guararapes) 2024 · acertou

Uma prefeitura está implementando um banco de dados para gerenciar as informações dos cidadãos. A técnica que deve ser usada para garantir que a inserção de novos registros no banco de dados não viole as regras de integridade referencial é a

- **A)** criação de views.
- **B)** utilização de chaves estrangeiras. ✅ ← marcou
- **C)** aplicação de triggers.
- **D)** definição de índices.
- **E)** implementação de stored procedures.

Gabarito: **B**

### Q12 · #2456140 · FCC Analista Ministerial (MPE PB) 2023 · acertou

Em um modelo relacional de dados, a restrição de chave serve para garantir que as tuplas de uma relação sejam únicas. Para isso, identifica um conjunto mínimo de atributos que devem ter valores diferentes em todas as tuplas de uma instância da relação. Este conjunto de atributos denomina-se

- **A)** chave estrangeira da relação.
- **B)** chave candidata da relação. ✅ ← marcou
- **C)** chave primária permanente, mas não única.
- **D)** tupla-mãe da relação.
- **E)** tupla-primária da relação.

Gabarito: **B**

### Q13 · #2163711 · FCC Fiscal da Receita Estadual (SEFAZ AP) 2022 · acertou

**Atenção**: Para responder à questão utilize as informações abaixo.

Considere as seguintes tabelas relacionais e seus respectivos campos:
Tabela1: CPF-Contribuinte, Nome-Contribuinte, Idade-Contribuinte
Tabela2: CNPJ-Contribuinte, RazaoSocial, UF, CPF-Contribuinte
CPF-Contribuinte e CNPJ-Contribuinte são definidos como Primary-Key, Unique.

O campo

- **A)** CNPJ-Contribuinte é considerado chave estrangeira na Tabela1.
- **B)** CPF-Contribuinte é considerado chave estrangeira na Tabela2. ✅ ← marcou
- **C)** CPF-Contribuinte não é considerado chave estrangeira na Tabela2 porque é Unique na Tabela1.
- **D)** CPF-Contribuinte é considerado chave estrangeira na Tabela1.
- **E)** CNPJ-Contribuinte é considerado chave estrangeira na Tabela2.

Gabarito: **B**

> [!note]- Anotação do Pedro
> !

## Modelo Entidade-Relacionamento (MER) (6)

### Q1 · #3226513 · FCC Analista Judiciário (TRT 20ª Região) 2024 · acertou

Considere que um processo trabalhista pode ser distribuído em diversos volumes que são identificados pelo número do processo principal a que se referem. Cada volume tem um número que vai de 01 a nn, sequencialmente na medida em que são anexados ao processo principal, como por exemplo: P01V01, P01V02, P02V01, P02V02 e P02V03, onde P é o número do processo e V é o número do volume.

Em um modelo conceitual entidade x relacionam Volume** **,é

- **A)** uma especialização da entidade Processo** **que é a entidade genérica.
- **B)** uma entidade associativa cardinalidade n:m em relação à entidade Processo.
- **C)** uma entidade fraca com cardinalidade n:1 em relação à entidade Processo. ✅ ← marcou
- **D)** um auto relacionamento com cardinalidade** **n: m
- **E)** um relacionamento complementar com cardinalidade 1 : n relação entidade e Processo.

Gabarito: **C**

### Q2 · #3410611 · FCC Analista Governamental (SEAD PI) 2024 · acertou

Um analista está desenvolvendo um modelo conceitual entidade relacionamento (MER) para o sistema de recursos humanos (RH) e observou que os funcionários informam os dados dos seus dependentes no departamento de RH com a finalidade ajuste do imposto de renda e, também, para incluí-los no plano médico oferecido pela Secretaria.

Os dependentes recebem, então, um número sequencial de registro (NSR) vinculado à matrícula do funcionário nó órgão. O NSR é repetível para cada funcionário. Em um MER normalizado, a entidade que representa os dependentes em relação à entidade que representa os funcionários

- **A)** tem seus dados incluídos na entidade que representa os funcionários.
- **B)** É um auto-relacionamento.
- **C)** é uma entidade associativa.
- **D)** um relacionamento muitos para muitos.
- **E)** é uma entidade fraca. ✅ ← marcou

Gabarito: **E**

### Q3 · #3171217 · FCC Analista Judiciário (TRT 7ª Região) 2024 · acertou

Considere o seguinte diagrama:

[imagem: https://cdn.tecconcursos.com.br/figuras/d666c90d-8b1a-4c1c-a212-654fcb67c68b]

No Modelo Entidade-Relacionamento, para que o relacionamento identificado por Faz referência à seja adequado, é necessário que ele seja representado conceitualmente como

- **A)** entidade corelacionada.
- **B)** auto relacionamento.
- **C)** entidade fraca.
- **D)** entidade associativa. ✅ ← marcou
- **E)** relacionamento de domínio.

Gabarito: **D**

### Q4 · #3204376 · FCC Analista de Processos Organizacionais (BAHIAGÁS) 2024 · errou

Considere o seguinte diagrama de relacionamento (notação pé-de-galinha) entre duas entidades projetadas para um banco de dados relacional:

[imagem: https://cdn.tecconcursos.com.br/figuras/dbebc58c-77f3-4f21-b6dd-75c263772196]

As cardinalidades minima & máxima representadas no Relacionamento no sentido A para B são, correta e respectivamente,

- **A)** nenhum ou muitos = um ou muitos. ← marcou
- **B)** um ou nenhum - um e somente um.
- **C)** um ou nenhum — um ou muitos. ✅
- **D)** um e somente um nenhum ou muitos.
- **E)** um ou muitos nenhum ou muitos.

Gabarito: **C**

### Q5 · #2817162 · FCC Analista Judiciário (TRT 12ª Região) 2023 · errou

Considere o seguinte diagrama hipotético de Entidade x Relacionamento:

[imagem: https://cdn.tecconcursos.com.br/figuras/5fa3c159-f8bc-4d8a-8c35-26580da8d754]

Se um Processo puder ser analisado por, no minimo, um ou por mais de um Juiz, então as cardinalidades, na respectiva ordem minima e máxima, descritas como (1,1)

- **A)** permanecem inalteradas e as (0,n) passam a ser (1,n).
- **B)** permanecem inalteradas e as (0,n) também permanecem inalteradas.
- **C)** passam a ser (n,1) e as (0,n) permanecem inalteradas.
- **D)** passam a ser (1,n) e as (0,n) permanecem inalteradas. ✅
- **E)** passam a ser (n,n) e as (0,n) passam a ser (1,n). ← marcou

Gabarito: **D**

> [!note]- Anotação do Pedro
> ? ( faz sentido na cabeça mas ainda nao peguei os dois numeros de cada)

### Q6 · #2295252 · FCC Analista Judiciário (TRT 5ª Região) 2022 · acertou

Atenção: O Modelo Entidade-Relacionamento abaixo deve ser utilizado para responder a questão.

[imagem: https://cdn.tecconcursos.com.br/figuras/94ca284b-324a-4fb7-970e-0a859bda1ce9]

Observando o Modelo Entidade-Relacionamento apresentado, é possível concluir corretamente que

- **A)** o atributo nomeDepartamento é chave estrangeira na entidade Departamento.
- **B)** a entidade Login não tem chave estrangeira nem primária.
- **C)** a cardinalidade do relacionamento entre as entidades Funcionario e Login é um-para-um. ✅ ← marcou
- **D)** o atributo telefoneFuncionario é adequado para ser chave primária na entidade Funcionario.
- **E)** a chave primária da entidade Login é composta, pois emailFuncionario é chave primaria e chave estrangeira ao mesmo tempo.

Gabarito: **C**

## Segurança em Banco de Dados (4)

### Q36 · #3863033 · FCC Especialista em Regulação de Transporte (ARTESP) 2026 · sem resposta

Uma agência adotou o PostgreSQL como SGBD principal e iniciou a organização de acessos para equipes de desenvolvimento. O administrador do banco precisa permitir que o usuário analista_app possa consultar registros da tabela vendas e inserir novos registros, porém sem permissão para atualizar ou excluir dados existentes.

Os requisitos são:

- O banco já possui o usuário analista_app criado;

- A tabela vendas pertence ao esquema padrão public;

- O analista deve ter privilégios apenas de leitura e inserção.

A política interna determina que cada privilégio deve ser concedido diretamente via comandos SQL executados pelo DBA, sem uso de funções especiais ou extensões externas.

Considerando esse cenário, o conjunto de comandos que configura as permissões desejadas é:

- **A)** GRANT SELECT ON DATABASE postgres TO analista_app;
- **B)** GRANT ALL PRIVILEGES ON TABLE public.vendas TO analista_app;
- **C)** GRANT UPDATE, DELETE ON TABLE public.vendas TO analista_app;
- **D)** GRANT SELECT, INSERT ON TABLE public.vendas TO analista_app;
- **E)** REVOKE ALL ON TABLE public.vendas FROM analista_app;

Gabarito: sem gabarito confiável

### Q37 · #3905651 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Uma equipe de desenvolvimento de software está desenvolvendo uma aplicação web para consultas de processos. O sistema utilizará um banco de dados relacional e o DBA (analista de banco de dados) foi consultado para garantir a segurança e o desempenho. A aplicação, que é acessada por advogados e cidadãos, executa consultas complexas e consultas a dados sensíveis.

Para mitigar os riscos de segurança, como ataques de injeção de SQL (SQL Injection), e otimizar o desempenho das consultas, a prática que a equipe de desenvolvimento e o DBA devem adotar é

- **A)** adotar Prepared Statements (consultas parametrizadas) para todas as interações com o banco de dados, pois essa técnica separa o código SQL dos dados de entrada do usuário, prevenindo ataques de injeção de SQL e, ao mesmo tempo, permite que o banco de dados reutilize planos de execução otimizados para um melhor desempenho.
- **B)** concatenar strings de entrada do usuário diretamente na consulta SQL, pois é uma prática comum e eficiente para criar consultas dinâmicas.
- **C)** utilizar Stored Procedures para todas as consultas, pois elas são compiladas e executadas mais rapidamente que comandos SQL dinâmicos, e previnem ataques de injeção de SQL se os parâmetros forem concatenados em texto dentro da procedure.
- **D)** manter as permissões de acesso ao banco de dados em um nível de superusuário para a aplicação, simplificando a gestão de privilégios e garantindo que o sistema sempre terá acesso a todos os dados necessários.
- **E)** usar Views para simplificar a lógica de consultas complexas, mas conceder acesso direto às tabelas subjacentes para que a aplicação possa realizar operações de INSERT e UPDATE sem restrições.

Gabarito: sem gabarito confiável

### Q38 · #3365800 · FCC Auditor Municipal de Controle Interno (CGM SP) 2025 · sem resposta

Ao analisar o código SQL utilizado para criar e manipular as tabelas do IPTU e de pagamentos de um banco de dados relacional de uma Prefeitura com o objetivo de avaliar a conformidade das linguagens de definição e manipulação de dados utilizadas, um Auditor identificou um potencial risco de segurança. Representam a melhor descrição de um risco e da ação de mitigação mais adequada:

- **A)** Risco: ausência de normalização das tabelas, levando à redundância de dados e inconsistências.  Mitigação: normalizar as principais tabelas até a 5ª Forma Normal e manter as demais até a 2ª Forma Normal. Relatar procedimentos em desacordo com as normas.
- **B)** Risco: utilização de joins complexos, impactando o desempenho das consultas.  Mitigação: criar views para simplificar as consultas. Obter os dez últimos Report Clock Times de desempenho, reportar conduta e recomendar ajustes.
- **C)** Risco: utilização excessiva de índices, impactando o desempenho do banco de dados.  Mitigação: eliminar índices não utilizados e obter todos os pagamentos realizados no último ano para constatação de procedimentos Out of Compliance.
- **D)** Risco: ausência de chaves primárias em todas as tabelas.  Mitigação: criar chaves primárias compostas para garantir a unicidade dos registros e uma lista dos IPTUs em atraso há mais de um ano para constatação e Report de falhas anteriores.
- **E)** Risco: utilização de comandos com privilégios para todos os usuários, permitindo alterações na estrutura do banco de dados.  Mitigação: implementar um sistema de controle de acesso baseado em papéis (Role-based Access Control - RBAC), concedendo apenas os privilégios necessários a cada usuário.

Gabarito: sem gabarito confiável

### Q39 · #2456009 · FCC Analista Ministerial (MPE PB) 2023 · sem resposta

Dentre os ataques possíveis a vulnerabilidades de bancos de dados relacionais, existe um que consiste em inserções diretas, via Web, de código nos campos de entrada de dados que serão concatenados com comandos SQL e posteriormente executados podendo causar grandes prejuízos à organização atacada. Trata-se de

- **A)** privilégios SQL excessivos.
- **B)** vulnerabilidade SQL no sistema operacional.
- **C)** autenticação SQL fraca.
- **D)** SQL injection.
- **E)** SQL insertion mode.

Gabarito: sem gabarito confiável

## Modelagem e Mapeamento ER-relacional (3)

### Q22 · #3113320 · FCC Analista em Gestão da Receita (Pref J Guararapes) 2024 · sem resposta

Considere uma tabela “cidadao” com os campos CPF (chave primária), nome, contato e uma tabela “imposto” com os campos IDImposto (chave primária), nomeImposto e periodicidade. Cada cidadão paga diversos impostos. Em um banco de dados relacional, considerando o mundo real, bem como as regras de modelagem de dados, a cardinalidade da relação entre as tabelas “cidadao" e “imposto” é

- **A)** muitos-para-muitos e pode ser modelada repetindo-se a chave primária de uma entidade na outra de forma cruzada.
- **B)** muitos-para-muitos e pode ser modelada criando-se uma tabela associativa entre “cidadao' e “imposto”.
- **C)** um-para-muitos e pode ser modelada utilizando as notações pé-de-galinha. UML, Chen ou Information Engineering.
- **D)** um-para-um, poiz cada pagamento de imposto está associado única e exclusivamente a um único cidadão.
- **E)** muitos-para-um, pois muitos cidadãos pagam o mesmo tipo de imposto em periodicidades variáveis (anualmente, mensalmente etc.).

Gabarito: sem gabarito confiável

### Q23 · #2163513 · FCC Auditor da Receita Estadual (SEFAZ AP) 2022 · sem resposta

Considere que durante a modelagem de um banco de dados relacional observou-se a existência de duas entidades, Produto e Venda, que se relacionam com cardinalidade muitos-para-muitos, uma vez que em uma venda pode haver vários produtos e um determinado produto pode estar qualificado em várias vendas (no caso, unidades diferentes do mesmo produto). Como os sistemas gerenciadores de banco de dados relacionais existentes não implementam relacionamento muitos-para-muitos, para criar as tabelas referentes às entidades no banco de dados será necessário

- **A)** estabelecer uma relação de herança, onde a tabela Venda herdará os atributos da tabela Produto.
- **B)** criar uma tabela filha para Produto e uma para Venda e relacionar estas tabelas filhas com cardinalidade um-para- muitos.
- **C)** que a chave primária da tabela Venda apareça como chave estrangeira na tabela Produto e que a chave primária da tabela Produto apareça como chave estrangeira na tabela Venda.
- **D)** criar uma tabela de ligação entre Produto e Venda, onde o relacionamento muitos-para-muitos será dividido em dois relacionamentos um-para-um.
- **E)** criar uma tabela associativa, onde o relacionamento muitos-para-muitos será desmembrado em dois relacionamentos do tipo um-para-muitos.

Gabarito: sem gabarito confiável

### Q24 · #2223882 · FCC Auditor de Controle Externo (TCE-GO) 2022 · sem resposta

Em um modelo de banco de dados há 2 entidades: Gestor e Gasto. Em um levantamento preliminar um analista identificou para a entidade Gestor os atributos idGestor e nomeGestor e para a entidade Gasto os atributos idGasto, descricaoGasto e valorGasto. Considerando que 1 gestor pode realizar muitos gastos diferentes e que um determinado gasto identificado só pode ter sido realizado por um gestor, a cardinalidade entre as entidades Gestor e Gasto é de 1:n. Nesse caso,

- **A)** se idGasto for chave primária na entidade Gasto, deverá aparecer como chave estrangeira na entidade Gestor.
- **B)** será necessário criar uma entidade associativa entre Gestor e Gasto, que terá como chave primária composta idGasto e idGestor.
- **C)** se idGestor for chave primária na entidade Gestor, deverá aparecer como chave estrangeira na entidade Gasto.
- **D)** idGasto deverá aparecer como chave estrangeira na entidade Gestor e idGestor como chave estrangeira na entidade Gasto.
- **E)** nomeGestor é o atributo mais apropriado para ser chave primária na entidade Gestor.

Gabarito: sem gabarito confiável

## Transações (Locks, ACID, etc.) (3)

### Q26 · #3113263 · FCC Analista em Gestão da Receita (Pref J Guararapes) 2024 · sem resposta

Uma prefeitura está criando um banco de dados para gerenciar suas transações e contas de cidadãos. Para assegurar a precisão dos dados, implementaram várias regras para restringir os valores inseridos nas tabelas, como valores não nulos para certas colunas e correspondência entre chaves estrangeiras e primárias. Considerando o modelo de dados relacional, no contexto descrito, uma restrição de integridade

- **A)** assegura a conformidade dos dados com regras especificas, como a unicidade e a validade dos valores.
- **B)** assegura que as transações sejam revertidas em caso de falha, sendo as informações de erros armazenadas em logs de auditoria.
- **C)** impede a criação de índices na tabela e chaves primárias compostas na tabela ou multivaloradas.
- **D)** impede a atualização de qualquer registro no banco de dados sem uso de assinatura digital,
- **E)** garante que todos 05 usuários tenham os mesmos privilégios de acesso provendo unicidade de acesso e transparência.

Gabarito: sem gabarito confiável

### Q27 · #2454918 · FCC Analista Ministerial (MPE PB) 2023 · sem resposta

O banco de dados de um órgão do Judiciário foi modelado conforme imagem abaixo, utilizando o Modelo Entidade-Relacionamento (MER).

[imagem: https://cdn.tecconcursos.com.br/figuras/1a4eb5ec-8138-4db1-9735-e05d36c84168]

Foi criado um banco de dados chamado MPEPB123 com as tabelas referentes ao modelo e os dados abaixo foram cadastrados. Considere para todas as questões que o banco de dados está aberto e em condições ideais.

**Tabela Processo**

numeroProc
|
orgaoProc |
tribunalProc |
origemProc
|

0001842672017
|
5 |
01 |
0246 |

0045613912014
|
8 |
19 |
0004 |

0056712432022
|
6 |
14 |
0023 |

0002347652022
|
8 |
02 |
0341 |

**Tabela Advogado**

numeroOABAdv
|
nomeAdv
|

28H418
|
Marcos Vieira Dias
|

34.443
|
Fabiana Duque Zanon
|

**Tabela Advogado_Processo**

numeroOABAdv
|
numeroProc |
papel
|

28H418
|
0001842672017 |
Defesa
|

34.443
|
0045613912014 |
Defesa
|

28H418
|
0056712432022 |
Acusação
|

28H418
|
0045613912014 |
Acusação
|

34.443
|
0056712432022 |
Acusação
|

34.443
|
0001842672017 |
Acusação
|

Em uma transação Oracle, uma analista criou um ponto de salvamento chamado pontoA e inseriu 3 novos advogados na tabela Advogado. Em seguida, criou um ponto de salvamento chamado pontoB e inseriu mais 2 advogados. Se esta analista quiser reverter a inserção dos 2 últimos advogados, mantendo somente as 3 primeiras inserções, ela poderá utilizar o comando

- **A)** ROLLBACK TRANSACTION UNTIL pontoB;
- **B)** RESTORE DATABASE to pontoB;
- **C)** ROLLBACK TO pontoB;
- **D)** RESTORE TRANSACTION TO pontoB;
- **E)** ROLLBACK UNTIL pontoB WITH REVERT STATE;

Gabarito: sem gabarito confiável

### Q28 · #2167412 · FCC Analista Judiciário (TRT 23ª Região) 2022 · sem resposta

Considere o conjunto de instruções abaixo, executadas na tabela colaborador de um banco de dados Oracle aberto e em condições ideais.

INSERT INTO colaborador(matricula, nome) VALUES (5, 'Manoel da Silva');
SAVEPOINT a1;
INSERT INTO colaborador(matricula, nome) VALUES (6, 'Andrea Teixeira');
INSERT INTO colaborador(matricula, nome) VALUES (7, 'Marcos Moraes');

Se na sequência forem executados os comandos ROLLBACK TO a1; e COMMIT;,

- **A)** apenas o insert do colaborador Marcos Moraes será realizado.
- **B)** todos os inserts serão cancelados.
- **C)** apenas os inserts dos colaboradores Andrea Teixeira e Marcos Moraes serão realizados.
- **D)** todos os inserts serão realizados.
- **E)** apenas o insert referente ao colaborador Manoel da Silva será realizado.

Gabarito: sem gabarito confiável

## Triggers (3)

### Q29 · #3863398 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Em um sistema estadual, toda inserção ou alteração de lançamentos fiscais deve gerar auditoria automática com valores anteriores e novos, sem intervenção da aplicação. Respeitando os modelos de estrutura DML do Oracle, a solução técnica mais adequada consiste na criação de

- **A)** um trigger de nível de instrução que calcula agregações e grava um resumo da mudança.
- **B)** um job agendado que varre periodicamente a tabela e infere mudanças por comparação.
- **C)** uma procedure executada após cada INSERT/UPDATE na tabela.
- **D)** uma função armazenada associada à tabela para capturar alterações em tempo de execução.
- **E)** um trigger DML de nível de linha usando qualificadores :OLD e :NEW para registrar auditoria.

Gabarito: sem gabarito confiável

### Q30 · #2456007 · FCC Analista Ministerial (MPE PB) 2023 · sem resposta

Um analista deseja executar um procedimento previamente armazenado em um banco de dados, quando da ocorrência de um evento SQL do tipo delete. Essa execução está corretamente relacionada ao conceito de

- **A)** Broker.
- **B)** Instanciação.
- **C)** Trigger.
- **D)** Generalização.
- **E)** Docker.

Gabarito: sem gabarito confiável

### Q31 · #2132595 · FCC Analista Judiciário (TRT 19ª Região) 2022 · sem resposta

No PostgreSQL 13 um trigger

- **A)** permite chamar uma função se uma cláusula INSERT, UPDATE, DELETE ou TRUNCATE ocorrer em uma tabela.
- **B)** pode modificar os dados na tabela virtual somente após a modificação ocorrer na tabela real.
- **C)** deve ser único em uma tabela, ou seja, não pode haver mais de um trigger para a mesma tabela.
- **D)** pode chamar funções que exibem dados, mas não funções para modificá-los.
- **E)** pode ser acionado para uma tabela, mas não para uma view, chamando sempre uma procedure após o acionamento.

Gabarito: sem gabarito confiável

## Otimização (Tuning) em Banco de Dados (3)

### Q33 · #3905734 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Um Ministério Público mantém uma base de dados com investigações em andamento. Um analista precisa identificar rapidamente quais promotores possuem maior volume de investigações registradas e, para isso, escreveu a seguinte consulta SQL:

SELECT p.nome, COUNT(i.id_investigacao) AS total_investigacoes
FROM Promotor p
JOIN Investigacao i ON p.id_promotor = i.id_promotor
GROUP BY p.nome
ORDER BY total_investigacoes DESC;

Considerando a necessidade de otimizar essa consulta em um banco de dados relacional com grande volume de registros, a ação mais adequada (em condições ideais) para melhorar a performance, sem alterar a lógica do resultado, é

- **A)** criar um índice na coluna id_promotor da tabela Investigacao, que é a chave estrangeira utilizada na condição de junção.
- **B)** criar um índice apenas sobre a coluna nome da tabela Promotor.
- **C)** criar um índice sobre a coluna total_investigacoes, pois ela é utilizada na ordenação.
- **D)** substituir o JOIN por um CROSS JOIN entre as tabelas Promotor e Investigacao e aplicar a condição de junção no WHERE, gerando primeiro o produto cartesiano e filtrando depois.
- **E)** incluir a cláusula DISTINCT no comando SELECT antes do GROUP BY evitando duplicidades.

Gabarito: sem gabarito confiável

### Q34 · #3905761 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

No Ministério Público, a análise e o devido ajuste dos recursos de hardware e software para bancos de dados são fundamentais para garantir a disponibilidade de informações em processos judiciais eletrônicos. Considerando as boas práticas de gestão de desempenho e otimização de ambientes de dados, a ação mais adequada para assegurar o funcionamento eficiente do sistema é:

- **A)** Direcionar esforços para o aumento da área de swap do sistema operacional, pois a memória virtual resolve integralmente as necessidades de caching do banco de dados.
- **B)** Priorizar o aumento da capacidade de CPU como estratégia de otimização, uma vez que maior poder de processamento elimina gargalos de desempenho.
- **C)** Focar em técnicas de compressão de dados para reduzir espaço de armazenamento, já que a diminuição do volume físico é suficiente para manter a performance estável.
- **D)** Realizar monitoramento contínuo de métricas críticas, como tempo de resposta, uso de I/O e bloqueios de transação, ajustando parâmetros do banco e recursos de hardware conforme a demanda real identificada.
- **E)** Optar pela troca de plataforma de banco de dados quando a aplicação apresentar lentidão recorrente, considerando que novas tecnologias tendem a oferecer ganhos imediatos de desempenho.

Gabarito: sem gabarito confiável

### Q35 · #3905739 · FCC Analista do Ministério Público de Sergipe 2026 · sem resposta

Um analista precisa otimizar o desempenho da consulta SQL abaixo, que é crítica para o acompanhamento de processos, mas que está apresentando alto custo de execução devido ao volume superior a 10 milhões de registros na tabela Investigacao:

SELECT p.nome, COUNT(i.id_investigacao) AS total_investigacoes
FROM Promotor p
INNER JOIN Investigacao i ON p.id_promotor = i.fk_promotor
WHERE i.data_abertura >= '2025-01-01'
GROUP BY p.nome
ORDER BY total_investigacoes DESC;

Considerando a necessidade de otimizar, em uma única estrutura de índice na tabela Investigacao, as operações de JOIN (fk_promotor), FILTER (data_abertura) e AGGREGATION (COUNT), a ação de indexação mais completa e tecnicamente adequada para possibilitar um index-only scan (consulta baseada em índice de cobertura) e minimizar o acesso à tabela principal é:

- **A)** CREATE INDEX idx_investigacao_id ON Investigacao (id_investigacao);
- **B)** CREATE INDEX idx_investigacao_fk_data_id ON Investigacao (fk_promotor, data_abertura, id_investigacao);
- **C)** CREATE INDEX idx_investigacao_data ON Investigacao (data_abertura);
- **D)** CREATE INDEX idx_investigacao_fk ON Investigacao (fk_promotor);
- **E)** CREATE INDEX idx_investigacao_fk_data ON Investigacao (fk_promotor, data_abertura);

Gabarito: sem gabarito confiável

## Catálogo e Dicionário de Dados (1)

### Q25 · #2023564 · FCC Técnico em Gestão Procuratorial (PGE AM) 2022 · sem resposta

A principal utilidade de um Dicionário de Dados é

- **A)** armazenar os valores de dados, desde que textuais (não numéricos) em uma base de dados operacional.
- **B)** controlar os parâmetros que são recebidos e enviados a uma base de dados por um processo qualquer.
- **C)** armazenar metadados ou seja, dados sobre os dados, tais como restrições de uso de um dado, suas nomenclaturas, sua semântica, suas características, os valores que podem assumir, dentre outros.
- **D)** controlar o tamanho e/ou o valor de um dado de acordo com definições previamente estabelecidas, desde que estes estejam registrados em modo não estruturado.
- **E)** controlar os metadados organizacionais, ou seja, dados sobre os dados de negócio, e somente estes, tais como restrições de uso, nomenclaturas, semântica, características, valores que podem assumir, dentre outros.

Gabarito: sem gabarito confiável

## Organização de Arquivos e Métodos de Acesso (1)

### Q32 · #2132557 · FCC Analista Judiciário (TRT 19ª Região) 2022 · sem resposta

Considere os dados abaixo relativos a um método hashing.

**chave**
|
**hash (chave)** |

Carlos |
6 |

Maria |
2 |

Fernando |
6 |

Luísa
|
1 |

Adriano
|
1 |

Jorge
|
7 |

Pedro
|
2 |

**vetor** |

1
2
3
4
5
6
7
8
|
**Luísa**
|

**Maria** |

**Adriano** |

|

|

**Carlos**
|

**Fernando**
|

|

Com base no método apresentado acima e na sua continuação, é** correto **afirmar que

- **A)** não há colisões.
- **B)** Jorge ocupará a posição 7 do vetor e Fernando será deslocado para a posição 8.
- **C)** serão realizadas, na pesquisa por Adriano, apenas 2 comparações para encontrá-lo.
- **D)** ocorreu uma pseudocolisão entre Adriano e Luísa.
- **E)** Pedro ocupará a posição 4 do vetor.

Gabarito: sem gabarito confiável

## (sem assunto) (1)

### Q40 · #3863472 · FCC Fiscal de Tributos Estaduais (MT) 2026 · sem resposta

Uma Secretaria da Fazenda está implantando um ambiente analítico para acompanhar a arrecadação de ICMS ao longo dos anos. O objetivo é permitir análises por período, contribuinte, atividade econômica e localidade, bem como cálculos de totais, médias e comparações temporais. O time de TI optou por utilizar modelagem dimensional, avaliando o uso de Star Schema e Snowflake Schema conforme as necessidades de desempenho e manutenção do modelo. Nessa avaliação, o time observou que

- **A)** o Snowflake Schema elimina a necessidade de chaves substitutas nas dimensões, pois prioriza chaves naturais oriundas dos sistemas transacionais, garantindo consistência entre os dados operacionais e o ambiente analítico fiscal.
- **B)** a modelagem dimensional organiza os eventos de arrecadação em uma tabela fato contendo métricas, enquanto dimensões fornecem o contexto analítico; no Star Schema essas dimensões se ligam diretamente à tabela fato de forma desnormalizada, enquanto no Snowflake Schema algumas dimensões são normalizadas para representar hierarquias, com impacto em desempenho e manutenção.
- **C)** a tabela que registra cada documento fiscal com seu respectivo valor de ICMS deve ser modelada como dimensão, pois concentra atributos descritivos relevantes ao negócio, enquanto as informações de tempo e contribuinte devem compor tabelas fato para viabilizar agregações e análises cruzadas no ambiente analítico.
- **D)** as dimensões no Star Schema são obrigatoriamente normalizadas em múltiplas tabelas para representar hierarquias como tempo e localização, reduzindo redundância e aumentando a eficiência das consultas analíticas em ambientes de grande volume de dados fiscais.
- **E)** a modelagem dimensional pressupõe que métricas como valor arrecadado e quantidade de documentos sejam armazenadas em tabelas separadas por tipo de análise, evitando a centralização em uma única tabela fato e facilitando o controle de integridade referencial.

Gabarito: sem gabarito confiável
