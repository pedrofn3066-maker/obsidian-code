---
tipo: caderno-tec
data: 2026-09-02
idCaderno: 102392047
caderno: "C03. TINFO [BD] (Ninja) - Guruja"
materia: Fluência de Dados BD
questoes: 25
banca: "CEBRASPE"
bancas: {"CEBRASPE": 11, "FCC": 6, "FGV": 5, "FURB": 2, "VUNESP": 1}
ano_min: 2023
ano_max: 2026
fiscal_pct: 72
pontos: "[[Questoes/Pontos/2026-09-02 C03 TINFO -BD- (Ninja) - Guruja]]"
---
# Caderno — C03. TINFO [BD] (Ninja) - Guruja (02/09/2026)

Texto do TEC, gravado por `PY/tec-caderno-nota.py` para a `/absorver-caderno` montar itens combinados. Não edite à mão: regerar sobrescreve. O ponto cobrado de cada questão fica na nota de [[Questoes/Pontos/2026-09-02 C03 TINFO -BD- (Ninja) - Guruja|pontos]].

Status: acertou 20, errou 5. Bancas: CEBRASPE (CESPE) 11, FCC 6, FGV 5, FURB 2, VUNESP 1.

## Cloud Computing (Computação em Nuvem) (8)

### Q18 · #3846778 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · acertou

Uma Secretaria da Fazenda de um estado brasileiro está planejando modernizar sua infraestrutura de TI para melhorar a eficiência dos serviços fiscais, como emissão e validação de notas fiscais eletrônicas (NF-e), processamento de declarações e armazenamento de dados sigilosos. A equipe de TI precisa escolher a abordagem de computação em nuvem mais adequada para diferentes necessidades: desde a hospedagem de um sistema crítico com dados sensíveis até o fornecimento de um ambiente de desenvolvimento ágil para novos aplicativos. A Secretaria identificou três necessidades distintas:

**Necessidade A:** Fornecer aos desenvolvedores uma plataforma padrão para criar e implantar rapidamente novos microsserviços para a API pública de consulta de débitos, sem que a equipe se preocupe com o gerenciamento de servidores, sistemas operacionais ou runtime de software.

**Necessidade B:** Hospedar seu Sistema de Processamento Tributário, que contém dados fiscais confidenciais dos contribuintes. O sistema deve obedecer a rígidas normas de segurança e residência de dados, exigindo controle absoluto sobre o sistema operacional, middleware, máquinas virtuais e quaisquer aplicativos e dados.

**Necessidade C:** Utilizar um software de gestão de contratos e licitações baseado na web, pago por usuário/mês, que seja totalmente gerenciado e atualizado por um fornecedor externo especializado.

Os modelos de serviço de computação em nuvem que atendem corretamente as necessidades **A**, **B** e **C** são, respectivamente,

- **A)** IaaS – PaaS – SaaS
- **B)** PaaS – IaaS – SaaS ✅ ← marcou
- **C)** SaaS – IaaS – PaaS
- **D)** IaaS – SaaS – PaaS
- **E)** SaaS – PaaS – IaaS

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA B.**
>
> O termo** computação em nuvem** **(cloud computing)** define um tipo de serviço disponibilizado por organizações a fim de entregar tipos específicos de recursos de computação conforme demanda do cliente através da internet, podendo haver definição de preço, tempo de uso, quantidade de dados trafegados, capacidade computacional, armazenamento de dados, limitação de tipos ou características em determinados serviços, etc. conforme contratado pelo cliente. Ou seja, é possível comprar a disponibilização de serviços como datacenters, servidores, máquinas virtuais, etc., de forma remota, aumentando e diminuindo os recursos disponíveis rapidamente, conforme acordo entre as partes ou conforme disponibilizado pelo locador do serviço.
>
> De forma geral, existem muitas formas de classificar os modelos de abordagens em nuvem, embora as mais comuns são as que se referem ao modelo de serviços e são classificadas em 3 tipos:
>
>  **IaaS (Infraestrutura como Serviço) - **Usualmente é o modelo usado por gestores de sistemas para a criação de máquinas virtuais, sistemas operacionais, memórias virtuais, etc. É considerada como a camada mais profunda da nuvem e tem como principal objetivo esboçar um ambiente conforme a demanda e necessidade, que seja de fácil compreensão para o usuário final e disponibilize seus múltiplos recursos. De forma geral, um IaaS oferece infraestrutura e recursos necessários para o modelo PaaS e o SaaS. Ou seja, resumidamente, o modelo permite dimensionar servidores, armazenamento, processamento e demais itens de acordo com sua demanda, tendo o usuário autonomia total e flexibilidade para aumentar e diminuir os recursos, realizar configurações de infraestrutura, gerenciamento da rede e diversas outras configurações. Algumas soluções de IaaS são: AWS, Microsoft Azure, Google Cloud, etc.
>
>  **PaaS (Plataforma como Serviço) - **A plataforma como serviço é considerada a camada intermediária entre os modelos de serviços de computação em nuvem. A camada é composta por hardwares virtuais oferecidos como serviço, que são virtualizados e oferecidos na internet por um fornecedor especializado de recursos. Através desse modelo, é possível obter o desenvolvimento de aplicações sem a necessidade de comportar capacidade com servidores, realização de testes e análises de massa de dados, integração com bancos de dados, etc. Através da PaaS é possível realizar a integração de aplicações, experimentações e inserção de frameworks. Basicamente, um PaaS oferece infraestrutura e recursos necessários para o modelo SaaS. Ou seja, resumidamente, nesse modelo são disponibilizadas plataformas para que possam ser desenvolvidas e implantadas soluções de tecnologia para a nuvem, como aplicações para disponibilizar sites, bancos de dados e diversas aplicações na internet.
>
>  **SaaS (Software como Serviço) - **Por último, a camada de software é considerada a camada mais externa dos modelos de serviços em nuvem. O modelo de SaaS é formado por um grupo de aplicações que são executadas diretamente no ambiente virtual, através de um interface disponibilizada via web (browser, aplicativo, software, etc). Geralmente, são serviços disponibilizados e utilizados por usuários finais, permitindo acesso a serviços como e-mails, conteúdo on demand, serviços por assinatura, etc.
>
> **Exemplo:**
>
> Fonte imagem: Google imagens - https://colaborae.com.br/blog/2015/07/03/saas-paas-e-iaas/
>
> **A imagem abaixo permite esclarecer melhor a divisão de responsabilidades existentes em cada serviço:**
>
> Fonte: https://www.lambda3.com.br/2017/08/iaas-paas-e-saas-qual-a-diferenca/
>
> **Com base no conteúdo, vejamos as afirmativas e as alternativas:**
>
> **Necessidade A:** Fornecer aos desenvolvedores uma plataforma padrão para criar e implantar rapidamente novos microsserviços para a API pública de consulta de débitos, sem que a equipe se preocupe com o gerenciamento de servidores, sistemas operacionais ou runtime de software. - PaaS (Platform as a Service) - Nessa necessidade descrita é citado o seguinte: **"sem que a equipe se preocupe com o gerenciamento de servidores".**** **Ou seja, a equipe quer focar apenas no código (criar e implantar microsserviços) e não quer se preocupar** com servidores, sistemas operacionais ou runtime. O provedor oferece a "plataforma" pronta (como o Heroku ou Google App Engine). Dessa forma, os usuários desenvolvem o código lá e ele executa. Portanto, isso representa uma **Platform as a Service (PaaS).**
>
> **Necessidade B:** Hospedar seu Sistema de Processamento Tributário, que contém dados fiscais confidenciais dos contribuintes. O sistema deve obedecer a rígidas normas de segurança e residência de dados, exigindo controle absoluto sobre o sistema operacional, middleware, máquinas virtuais e quaisquer aplicativos e dados. - IaaS (Infrastructure as a Service) - Nessa necessidade é citado **"controle absoluto sobre o sistema operacional". **Perceba que aqui a questão exige controle absoluto** sobre o sistema operacional, middleware e máquinas virtuais para garantir a segurança de dados sigilosos. No IaaS (Infrastructure as a Service) o provedor entrega o "hardware virtual" (processamento, memória e disco). Nessa situação, a equipe contratante é quem instala e configura o sistema operacional (Windows/Linux), o banco de dados e as regras de segurança.
>
> **Necessidade C:** Utilizar um software de gestão de contratos e licitações baseado na web, pago por usuário/mês, que seja totalmente gerenciado e atualizado por um fornecedor externo especializado. - SaaS (Software as a Service) - Para essa necessidade é citado pela questão: **"pago por usuário/mês"** e** "totalmente gerenciado por um fornecedor". **Ou seja, existe a necessidade de um software pronto, acessado via web e pago por assinatura (usuário/mês), onde tudo é gerenciado pelo fornecedor. **Nessa situação, a equipe contratante é o usuário final. Não instala nada, apenas usa o serviço (ex: Office 365, Salesforce ou um software de gestão web). Portanto, isso representa um ****SaaS (Software as a Service****).**
>
> **Logo, a alternativa correta é representada pela LETRA B, que apresenta PaaS – IaaS – SaaS.**
>
> Fonte:
>
> - SCHULZE, Bruno et al. Computação em nuvem. 2011. Disponível em: https://livroaberto.ibict.br/bitstream/1/861/1/COMPUTA%C3%87%C3%83O%2 0EM%20NUVEM.pdf
>
> - https://www.ibm.com/br-pt/cloud/learn/paas
>
> - https://adentrocloud.com.br/conheca-a-importancia-do-iaas-para-as-empresas/
>
> - https://adentrocloud.com.br/conheca-a-importancia-do-iaas-para-as-empresas/
>
> - https://www.docusign.com.br/blog/tipos-de-cloud-computing
>
> - https://www.dell.com/pt-br/dt/learn/cloud/private-cloud-vs-public-cloud.htm
>
> - https://azure.microsoft.com/pt-br/overview/what-are-private-public-hybridclouds/#benefits
>
> - https://www.redhat.com/pt-br/topics/cloud-computing/public-cloud-vs-privatecloud-and-hybrid-cloud
>
> - https://www.ipsense.com.br/blog/voce-sabe-a-diferenca-entre-nuvempublicaprivada-e-hibrida-entenda/
>
> - https://colaborae.com.br/blog/2015/07/03/saas-paas-e-iaas
>
> - https://www.platon.com.br/blog/conheca-as-diferencas-entre-iaas-paas-e-saas-e-qual-modelo-ideal-para-o-seu-negocio/

### Q19 · #3565108 · FCC Auditor Governamental (CGE PI) 2025 · acertou

Em um parecer elaborado por um Auditor Governamental sobre um edital de uma Secretaria da Fazenda (SEFAZ) para contratação de um serviço em nuvem, constou a descrição dos modelos oferecidos pelos provedores, tais como:

I.** fornece toda a pilha de aplicativos, oferecendo um aplicativo baseado na nuvem que os Analistas podem acessar e usar. Os produtos são totalmente gerenciados pelo provedor de serviços e estão prontos para uso, incluindo todas as atualizações, correções de bugs e manutenção geral.

II.** fornece e gerencia todos os recursos de hardware** e software** para desenvolver aplicativos pela nuvem. Os desenvolvedores e as equipes de operações de TI podem usá-la para desenvolver, executar e gerenciar aplicativos sem precisar criar e manter a infraestrutura ou a plataforma por conta própria.

III.** fornece recursos de infraestrutura sob demanda às organizações por meio da nuvem, como computação, armazenamento, rede e virtualização. Os Analistas da SEFAZ não precisam gerenciar, manter ou atualizar a própria infraestrutura de data center, mas são responsáveis pelo sistema operacional, middleware, máquinas virtuais e quaisquer aplicativos ou dados.

Os modelos de nuvem constantes do parecer correspondem, **correta **e respectivamente, a:

- **A)** ** IaaS, PaaS e CaaS.
- **B)** ** SaaS, PaaS e IaaS. ✅ ← marcou
- **C)** ** PaaS, IaaS e SaaS.
- **D)** ** CaaS, SaaS e IaaS.
- **E)** ** PaaS, SaaS e IaaS.

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: Letra B**
>
> Direto na ferida, vamos classificar as afirmações:
>
> **I. fornece toda a pilha de aplicativos, oferecendo um aplicativo baseado na nuvem que os Analistas podem acessar e usar. Os produtos são totalmente gerenciados pelo provedor de serviços e estão prontos para uso, incluindo todas as atualizações, correções de bugs e manutenção geral.**
>
> **SaaS (Software as a service)** é um serviço em nuvem que permite o acesso a aplicativos baseado em nuvem. Nesse tipo de modelo de nuvem, o cliente contrata um produto ou serviço, porém não precisa se preocupar em absolutamente nada com a infraestrutura, ou seja, o consumidor compra uma aplicação, por exemplo, o Google Documentos, e pode acessá-lo sem se preocuperar em como o é o funcionamento.
>
> **
>
> II. fornece e gerencia todos os recursos de hardware e software para desenvolver aplicativos pela nuvem. Os desenvolvedores e as equipes de operações de TI podem usá-la para desenvolver, executar e gerenciar aplicativos sem precisar criar e manter a infraestrutura ou a plataforma por conta própria.**
>
> **PaaS (Platform as a Service)** é um serviço em nuvem que permite o desenvolvimento, implantação e execução de aplicações em nuvem. Nesse tipo de modelo em nuvem, o órgão lidará , no máximo, com o gerenciamento do banco de dados e com o ambiente para criar nossas aplicações, todo o restante são vocês, empresa contratada, que são os responsáveis, sem se preocupar com a infraestrutura.
>
> **
>
> III. fornece recursos de infraestrutura sob demanda às organizações por meio da nuvem, como computação, armazenamento, rede e virtualização. Os Analistas da SEFAZ não precisam gerenciar, manter ou atualizar a própria infraestrutura de data center, mas são responsáveis pelo sistema operacional, middleware, máquinas virtuais e quaisquer aplicativos ou dados.**
>
> **IaaS (Infrastructure as a Service)** é um serviço em nuvem em que o usuário deve controlar tudo, ou seja, o usuário deve controlar servidores, rede, armazenamento e outros, para construir seu ambiente de análise e exploração de dados, podendo incorporar sistemas operacionais e aplicativos.
>
> Portanto, as afirmações I, II e III falam, respectivamente, sobre **SaaS**, **PaaS **e **IaaS**, assim, o gabarito é **LETRA B**. Por fim, o **CaaS (Container as a Service)** é uma ferramenta utilizada para auxiliar no gerenciamento e implantação de aplicações utilizando contêineres.

### Q20 · #3076952 · CEBRASPE (CESPE) Analista de Tecnologia da Informação (TCE AC) 2024 · acertou

Acerca de computação em nuvem, julgue o seguinte item.

Na infraestrutura como serviço (IaaS), a camada de virtualização é responsável por permitir o compartilhamento de determinados recursos de hardware entre várias máquinas virtuais diferentes.

- **A)** Certo ✅ ← marcou
- **B)** Errado

Gabarito: **A**

### Q21 · #3173385 · CEBRASPE (CESPE) Auditor de Controle Externo (TC DF) 2024 · acertou

A respeito de computação em nuvem, julgue o item a seguir.

No modelo PaaS, o sistema operacional é um dos recursos computacionais que são necessariamente controlados pelo usuário.

- **A)** Certo
- **B)** Errado ✅ ← marcou

Gabarito: **B**

### Q22 · #2876871 · CEBRASPE (CESPE) Analista de Planejamento e Orçamento (MPO) 2024 · acertou

No que se refere à computação em nuvem, julgue o item subsecutivo.

No modelo PaaS (platform as a service), o usuário gerencia as aplicações e os dados, e o provedor gerencia os servidores, runtime, middleware, o armazenamento e networking.

- **A)** Certo ✅ ← marcou
- **B)** Errado

Gabarito: **A**

### Q23 · #3052940 · FGV Auditor de Controle Externo (TCE-PA) 2024 · errou

Uma empresa possui uma aplicação corporativa em software, onde seus funcionários executam projetos e trocam informações. A equipe de Tecnologia da Informação (TI) desta empresa contratou um serviço de computação em nuvem, e migrou esta aplicação de seu datacenter corporativo para aquele ambiente disponível na internet.

Depois disso, a equipe de TI deixou de se preocupar com os ativos e serviços de infraestrutura necessários à operação daquele software, como servidores, switches, roteadores, energia elétrica, refrigeração, conexão com internet etc. Entretanto, manteve a necessidade da instalação de máquinas virtuais, sistemas operacionais, customização do software, gerenciamento de permissões de usuários etc. para operação da aplicação corporativa no novo ambiente.

Assinale a opção que apresenta o tipo de computação em nuvem contratado pela empresa para o novo modelo de operação do software em questão.

- **A)** IaaS (Infrastructure as a Service). ✅
- **B)** DaaS (Datacenter as a Service).
- **C)** PaaS (Platform as a Service). ← marcou
- **D)** CaaS (Computer as a Service).
- **E)** SaaS (Software as a Service).

Gabarito: **A**

### Q24 · #2589540 · CEBRASPE (CESPE) Analista Fazendário Municipal (Pref Fortaleza) 2023 · acertou

Julgue o item a seguir, relacionado a conceitos de nuvem computacional e suas tipologias.

O modelo PaaS (Platform as a Service), que é um conjunto de serviços de nuvem que organiza um ambiente para o desenvolvimento de aplicativos, permite que novas soluções sejam desenvolvidas, sendo necessário apenas configurar os itens de infraestrutura.

- **A)** Certo
- **B)** Errado ✅ ← marcou

Gabarito: **B**

### Q25 · #2589560 · CEBRASPE (CESPE) Analista Fazendário Municipal (Pref Fortaleza) 2023 · errou

No que se refere a componentes da arquitetura em nuvem, julgue o item subsecutivo.

Uma zona de disponibilidade é composta por um conjunto de datacenters que não são compartilhados com outras zonas de disponibilidade.

- **A)** Certo ✅
- **B)** Errado ← marcou

Gabarito: **A**

## Modelagem Dimensional (6)

### Q6 · #3558078 · FCC Analista do Tesouro Estadual (SEFAZ PI) 2025 · acertou

Um benefício específico da modelagem multidimensional para órgãos de controle governamental é a

- **A)** maior transparência e auditoria sobre os gastos públicos. ✅ ← marcou
- **B)** eliminação de fraudes em processos administrativos.
- **C)** melhoria na execução de transações bancárias públicas.
- **D)** agilidade na execução de processos jurídicos.
- **E)** redução no tempo de cadastro de novos servidores públicos.

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: Letra A**
>
> Vamos partir do princípio que a modelagem multidimensional é um processo que auxilia a organização na análise do negócio. Como estamos diante de órgãos de controle governamental, significa que utilizaremos a modelagem multidimensional para analiasr gastos públicos, licitações, contratos, dentre tantas outras coisas. Tendo esta ideia inicial em mente, podemos analisar as alternativas em busca da opção correta.
>
> **a)  maior transparência e auditoria sobre os gastos públicos.**
>
> **CORRETO**
>
> A modelagem multidimensional organiza as informações em tabelas de fato e dimensão. No primeiro tipo temos as métricas do negócio, os números. Já no segundo tipo temos a descrição referente aos dados da primeira tabela.
>
> De posse destas informações, o órgão de controle pode observar como andam os gastos públicos, auditando-os e também trazendo maior transparência à população do que está acontecendo.
>
> **b)  eliminação de fraudes em processos administrativos.**
>
> **ERRADO**
>
> Por mais eficiente que o órgão de controle possa ser, o simples fato de utilizar modelagem multidimensional não consegue eliminar as fraudes existentes em processos administrativos.
>
> **c)  melhoria na execução de transações bancárias públicas.**
>
> **ERRADO**
>
> A modelagem multidimensional é utilizada para analisar o negócio e não ajudar na eficiência de transações bancárias.
>
> **d)  agilidade na execução de processos jurídicos.**
>
> **ERRADO**
>
> Por meio da modelagem multidimensional é possível fazer o cruzamento de diversos tipos de dados relacionados ao negócio, no entanto, isso, por si só, não permite maior agilidade na execução de processos.
>
> **e)  redução no tempo de cadastro de novos servidores públicos.**
>
> **ERRADO**
>
> O cadastro de novos servidores é uma tarefa bastante básica de banco de dados por exemplo.

### Q7 · #3639432 · CEBRASPE (CESPE) Auditor Fiscal Tributário (SEFAZ SE) 2025 · acertou

Acerca do conceito e da aplicação da modelagem dimensional, assinale a opção **correta**.

- **A)** O objetivo da modelagem dimensional é substituir o uso de chaves primárias e estrangeiras, de modo que apenas identificadores textuais sejam utilizados para relacionar tabelas.
- **B)** A modelagem dimensional é um método de organização de dados em tabelas normalizadas utilizado para se evitarem redundâncias e minimizar a duplicidade de registros, sendo mais adequado para sistemas transacionais (OLTP).
- **C)** Na modelagem dimensional, cada dimensão deve ser armazenada em formato de documento JSON para maior flexibilidade no esquema.
- **D)** A modelagem dimensional organiza os dados em estruturas multidimensionais, geralmente compostas por tabelas-fato e tabelas-dimensão, otimizando consultas analíticas e sumarizações históricas. ✅ ← marcou
- **E)** A modelagem dimensional elimina a necessidade de índices no banco de dados, pois o desempenho de consulta é garantido pela estrutura de tabelas-estrela.

Gabarito: **D**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA D.**
>
> De forma geral, os data warehouses e demais formas de armazenamento analítico são modelados para oferecer características de visões conceituais multidimensionais. Esses modelos multidimensionais visam aproveitar os relacionamentos inerentes nos dados para organizá-los em estruturas multidimensionais, denominadas **cubos de dados**. Os esquemas multidimensionais são amplamente utilizados em sistemas **OLAP** (Online Analytical Processing - Processamento Analítico em Tempo Real), que são otimizados para consultas complexas e análise de grandes volumes de dados históricos.
>
> O esquema em estrela é basicamente constituído por uma tabela de fatos que possui uma única tabela para cada uma das dimensões. Por sua vez, o esquema floco de neve é uma variação do esquema anterior onde as tabelas dimensões possuem uma organização em hierarquia normalizada.
>
> Nesse modelo dimensional, são utilizados dois tipos principais de tabelas: t**abela de fato **e** tabelas de dimensões**.
>
> Mais especificamente:
>
>  **Tabela de Fatos:**
>
>  As tabelas de fatos armazenam dados quantitativos e mensuráveis, geralmente provenientes de transações de negócios ou eventos. Elas representam os números e métricas essenciais que os analistas desejam analisar. Exemplos de dados armazenados em tabelas de fatos incluem vendas, receitas, quantidade de produtos vendidos, despesas, etc.
>  As tabelas de fatos têm chaves estrangeiras que se relacionam com as chaves primárias das tabelas de dimensões, proporcionando um vínculo entre os dados quantitativos e os detalhes descritivos nas tabelas de dimensões.
>  Essas tabelas normalmente contêm medidas numéricas e fatos que são analisados com frequência e agregados.
>
>  **Tabelas de Dimensões:**
>
>  As tabelas de dimensões contêm informações descritivas e contextuais relacionadas aos dados armazenados nas tabelas de fatos.
>  Exemplos de dimensões incluem tempo, localização, categoria de produtos, clientes, etc.
>  Tabelas de dimensões normalmente possuem chaves primárias associadas às chaves estrangeiras nas tabelas de fatos, estabelecendo assim a relação entre os dados quantitativos e os contextos descritivos.
>  As tabelas de dimensões facilitam a navegação e filtragem dos dados, permitindo que os analistas compreendam melhor o contexto em que as medidas foram registradas.
>
> Vejamos o exemplo abaixo da modelagem de um esquema estrela, que é o mais comum em sistemas desse gênero:
>
> Modelo dimensional do esquema estrela
>
> Abaixo é possível visualizar a representação de um modelo estrela real:
>
> O esquema em estrela** é composto por uma tabela de fatos central**, que se conecta diretamente a uma tabela única para cada dimensão**. O nome deriva da sua representação gráfica: a tabela de fatos ocupa o centro, enquanto as tabelas de dimensões se distribuem ao redor, lembrando os pontos de uma estrela.
>
> Nesse modelo, cada dimensão é representada por uma única tabela, o que simplifica as consultas** e reduz a quantidade de junções necessárias. Entretanto, essa estrutura apresenta maior redundância de dados** e menor normalização** em comparação a outros modelos. Como consequência, o esquema estrela tende a oferecer melhor desempenho** em consultas do que o esquema floco de neve, justamente pela menor complexidade das junções** entre a tabela fato e as tabelas de dimensões.
>
> **Com base no conceito, vejamos as alternativas:**
>
> **a) **O objetivo da modelagem dimensional é substituir o uso de chaves primárias e estrangeiras, de modo que apenas identificadores textuais sejam utilizados para relacionar tabelas. - ERRADA - A modelagem dimensional **não substitui** o uso de chaves primárias e estrangeiras. Pelo contrário, ela **utiliza essas chaves** para relacionar tabelas-fato com tabelas-dimensão.
>
> **b) **A modelagem dimensional é um método de organização de dados em tabelas normalizadas utilizado para se evitarem redundâncias e minimizar a duplicidade de registros, sendo mais adequado para sistemas transacionais (OLTP). - ERRADA - A descrição se refere à **modelagem relacional normalizada**, que é geralmente utilizada em sistemas **transacionais (OLTP)**. A modelagem dimensional, por sua vez, é voltada para **sistemas analíticos (OLAP)**.
>
> **c) **Na modelagem dimensional, cada dimensão deve ser armazenada em formato de documento JSON para maior flexibilidade no esquema. - CORRETA - O uso de documentos JSON** não faz parte da modelagem dimensional tradicional. A modelagem dimensional é geralmente relacional e tabular.
>
> **d) **A modelagem dimensional organiza os dados em estruturas multidimensionais, geralmente compostas por tabelas-fato e tabelas-dimensão, otimizando consultas analíticas e sumarizações históricas. - CORRETA  - Conforme explicado acima, a modelagem dimensional é usada em data warehouses e sistemas OLAP, estruturando os dados em **tabelas-fato** (com medidas quantitativas) e **tabelas-dimensão** (com atributos descritivos), facilitando as análises e agregações.
>
> Ou seja, seu objetivo principal é facilitar consultas analíticas e relatórios**, organizando os dados de forma intuitiva e de alto desempenho. A combinação dessas tabelas forma estruturas como estrela (star schema)** ou floco de neve (snowflake schema)**, permitindo consultas rápidas e agregações eficientes**.
>
> **e) **A modelagem dimensional elimina a necessidade de índices no banco de dados, pois o desempenho de consulta é garantido pela estrutura de tabelas-estrela. - ERRADA - A modelagem dimensional **não elimina a necessidade de índices**. Índices continuam sendo importantes para melhorar o desempenho das consultas, mesmo em esquemas estrela ou floco de neve.
>
> Fonte:
>
> - https://aws.amazon.com/what-is/data-mart/
>
> - INMON, William H. What is a data warehouse. Prism Tech Topic, v. 1, n. 1, p. 1-5, 1995.
>
> - INMON, William H. The data warehouse and data mining. Communications of the ACM, v. 39, n. 11, p. 49-51, 1996.
>
> - KIMBALL, Ralph; ROSS, Margy. The data warehouse toolkit: the completeguide to dimensional modeling. John Wiley & Sons, 2011
>
> - Elmasri, Ramez. Sistemas de banco de dados / Ramez Elmasri e Shamkant B. Navathe ; tradução Daniel Vieira ; revisão técnica Enzo Seraphim e Thatyana de Faria Piola Seraphim. -- 6. ed. -- São Paulo : Pearson Addison Wesley, 2011.

### Q8 · #3565102 · FCC Auditor Governamental (CGE PI) 2025 · acertou

O papel das tabelas de fato e das tabelas de dimensões na modelagem dimensional é que

- **A)** as tabelas de fato armazenam métricas e eventos, enquanto as tabelas de dimensão contêm atributos descritivos para análise detalhada. ✅ ← marcou
- **B)** as tabelas de fato armazenam apenas dados históricos, enquanto as tabelas de dimensao registram transações em tempo real.
- **C)** as tabelas de dimensões são responsáveis por calcular métricas, enquanto as tabelas de fato são usadas apenas para organização de dados operacionais.
- **D)** as tabelas de fato e as tabelas de dimensões são conceitos aplicados na modelagem transacional enquanto não for modelado um banco dimensional.
- **E)** as tabelas de fato e as tabelas de dimensões são substituídas por tabelas de valores discretos e tabelas de consultas relacionais diretas nos bancos transacionais.

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: Letra A**
>
> Na modelagem multidimensional temos dois tipos de elementos básicos: Tabelas de Fato e Tabelas de Dimensões. Uma tabela de fato é a principal tabela e conecta-se às dimensões.
>
> Nas tabelas de fato são armazenadas as métricas e as chaves estrangerias. As métricas são todas as coisas que a empresa quer mensurar, medir ou calcular, em outras palavras, pode-se dizer que é a parte que envolve “dinheiro”, por exemplo.
>
> Quando se falar uma tabela vendas ela pode ser uma tabela de fato. As chaves estrangeiras, por sua vez, fazem as ligações às dimensões. Portanto, as tabelas de fato são aquelas que trazem dados quantitativos, que são os dados que fornecem as informações sobre quantidades.
>
> Nas tabelas de dimensão estão contidos os fatos que ocorreram, ou seja, as tabelas dimensões são aquelas que irão trazer a descrição dos dados que nascem nas tabelas de fato, são as que trazem os atributos, os quais nos trazem os dados qualitativos. Por exemplo, quem foi o vendedor que fez a venda e para qual cliente foi feita.
>
> Feita esta introdução, vamos analisar as alternativas.
>
> **a)  as tabelas de fato armazenam métricas e eventos, enquanto as tabelas de dimensão contêm atributos descritivos para análise detalhada.**
>
> **CORRETO**
>
> Conforme vimos, nas tabelas de fato temos os dados, ou seja, temos as métricas que representam o desempenho do negócio. Em outras palavras, o que está sendo analisado. Já nas tabelas dimensão, temos as descrições desses dados, ou seja, os atributos descritivos do que está sendo analisado.
>
> **b)  as tabelas de fato armazenam apenas dados históricos, enquanto as tabelas de dimensao registram transações em tempo real.**
>
> **ERRADO**
>
> As tabelas de fato armazenam os dados sobre determinado dado, ou seja, são todas as coisas que a empresa quer mensurar, medir ou calcular e não só dados históricos. Ademais, as tabelas de dimensão trazem informações sobre estes dados, mas não são utilizadas para registrar transações em tempo real.
>
> **c)  as tabelas de dimensões são responsáveis por calcular métricas, enquanto as tabelas de fato são usadas apenas para organização de dados operacionais.**
>
> **ERRADO**
>
> Nesta alternativa tivemos inversão de conceitos entre as tabelas.
>
> **d)  as tabelas de fato e as tabelas de dimensões são conceitos aplicados na modelagem transacional enquanto não for modelado um banco dimensional.**
>
> **ERRADO**
>
> As tabelas de fato e de dimensão são utilizadas na modelagem dimensional e não na modelagem transacional. Este tipo de modelagem, tais como sistemas OLTP, são utilizadas na organização dos dados visando maximizar a velocidade de escrita das informações.
>
> **e)  as tabelas de fato e as tabelas de dimensões são substituídas por tabelas de valores discretos e tabelas de consultas relacionais diretas nos bancos transacionais.**
>
> **ERRADO**
>
> As tabelas de fato e de dimensão são utilizadas na modelagem dimensional, já as tabelas de valores discretos e tabelas de consultas são utilizadas em bancos transacionais, em suma, são conceitos distintos e um não susbtitui o outro.
>
> **Referência:** Elmasri, Ramez - Sistemas de banco de dados — 7. ed. — São Paulo : Pearson Education do Brasil

### Q9 · #2716686 · CEBRASPE (CESPE) Auditor de Controle Externo (TC DF) 2023 · acertou

No que se refere a Big Data, data lake, business intelligence e data warehousing, julgue o item seguinte.

Em data warehouses, atributos na tabela de fatos classificados como atributos de medida armazenam informações quantitativas que podem ser agregadas.

- **A)** Certo ✅ ← marcou
- **B)** Errado

Gabarito: **A**

### Q10 · #2271546 · CEBRASPE (CESPE) Analista de Planejamento e Orçamento (SEPLAN RR) 2023 · errou

Julgue o próximo item a respeito do conceito de data warehousing.

O esquema em estrela é uma abordagem adotada por data warehouses relacionais e composta por tabela de fatos, várias tabelas de dimensão e chaves estrangeiras da tabela de fatos para as tabelas de dimensão.

- **A)** Certo ✅
- **B)** Errado ← marcou

Gabarito: **A**

> [!quote]- Comentário do TEC
> **CORRETO.**
>
> O esquema em estrela é uma técnica utilizada para organizar os dados em data warehouses relacionais, composta por uma tabela central (tabela de fatos) que armazena os dados medidos ou mensuráveis e várias tabelas auxiliares (tabelas de dimensão) que fornecem informações adicionais sobre esses dados. As tabelas auxiliares são relacionadas à tabela central por meio de chaves estrangeiras, permitindo a análise e agregação dos dados de diversas formas. A estrutura em estrela é projetada para facilitar e rápido realizar consultas e análises em grandes volumes de dados, além de proporcionar boa desempenho e escalabilidade. Segundo a Microsoft:
>
> O **esquema em estrela** é uma abordagem de modelagem madura amplamente adotada por data warehouses relacionais. Ele requer que os modeladores classifiquem suas tabelas de modelo como dimensão ou fato.
>
> **Fonte:** Star schema - Microsoft Ppower BI Docs
>
> **GABARITO: CERTO.**

### Q11 · #2579736 · VUNESP Analista de Políticas Públicas e Gestão Governamental (Pref SP) 2023 · acertou

Sobre conceitos, modelagem e técnicas relacionados ao uso de Business Intelligence (BI) nas organizações, assinale a alternativa **correta**.

- **A)** O uso do modelo Floco de Neve, em relação ao modelo Estrela para o mesmo conjunto de dados traz como benefício a redução do espaço em disco utilizado pelo Data Warehouse. ✅ ← marcou
- **B)** A consulta de dados no modelo Estrela é mais complexa do que no Floco de Neve em razão de todas as tabelas dimensão possuírem chave estrangeira para a tabela fato.
- **C)** Nas dimensões do cubo OLAP, emprega-se o uso de operadores dimensionais Drill Up para aumento e Drill Down para diminuição do detalhamento dos dados.
- **D)** OLTP é o nome do processo de extração dos dados de fontes externas para o Data Warehouse, transformando suas tabelas e informações em dimensões e fatos.
- **E)** O modelo Estrela usa dados normalizados e possui maior facilidade em análise de dimensões.

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: Letra A**
>
> Partindo do princípio que o Business Inteligence é um modelo conceitual para a tomada de decisões e é composto de diversas ferrementas e técnicas, vamos analisar as alternativas sob estás óticas.
>
> **a)  O uso do modelo Floco de Neve, em relação ao modelo Estrela para o mesmo conjunto de dados traz como benefício a redução do espaço em disco utilizado pelo Data Warehouse.**
>
> **CORRETO**
>
> Nos modelos dimensionais para Data Warehouse (DW) existem dois modelos muito utilizados: Estrela e Floco de Neve. A alternativa está abordando uma, e somente, uma diferença entre os modelos sem considerar as demais.
>
> O modelo Floco de Neve tem como premissa principal a redução de espaços de armazenamento, no entanto traz maior complexidade ao modelo. O modelo Estrela, por sua vez, disperdiça espaço em disco, pois repete informações, ou seja, consome maior espaço de armazenamento devido duplicação de dados ao longo das tabelas.
>
> Portanto, ao compararmos os dois modelos apenas baseando em espaço de armazenamento, o modelo Floco de Neve possui vantagem sobre o modelo em Estrela. Portanto, afirmativa correta.
>
> **b)  A consulta de dados no modelo Estrela é mais complexa do que no Floco de Neve em razão de todas as tabelas dimensão possuírem chave estrangeira para a tabela fato.**
>
> **ERRADO**
>
> O modelo Floco de Neve, devido acrescentar mais tabelas ao modelo, torna a consulta mais complexa se comparado ao modelo Estrela. Isso nos mostra que a alternativa inverteu os conceitos
>
> **c)  Nas dimensões do cubo OLAP, emprega-se o uso de operadores dimensionais Drill Up para aumento e Drill Down para diminuição do detalhamento dos dados.**
>
> **ERRADO**
>
> O OLAP possui operações que permitem navegar pelos níveis hierarárquicos dos dados. Duas delas são conhecidas como Drill Down (ou Roll Down) e Drill UP (ou Roll Up). A primeira permite aumentar os níveis de detalhes de uma dimensão, a segunda, diminuir. Portanto, em nossa alternativa há inversão de conceitos sobre as operações.
>
> **d)  OLTP é o nome do processo de extração dos dados de fontes externas para o Data Warehouse, transformando suas tabelas e informações em dimensões e fatos.**
>
> **ERRADO**
>
> O conceito narrado neste alternativa é referente ao ELT (Extract Transform and Load), que é a extração de dados de diversas fontes de dados para um DW.
>
> **e)  O modelo Estrela usa dados normalizados e possui maior facilidade em análise de dimensões.**
>
> **ERRADO**
>
> Sobre a modelagem de dados dimensionais, se falar em dados normalizados estamos diante do modelo Floco de Neve, pois o modelo Estrela lida com dados não normalizados. No entanto, com relação a análise de dimensões, o modelo Estrela ganha vantagem sobre o modelo Floco de Neves, pois este é mais complexo e aquele, mais simples.
>
> **Referência:** Business intelligence: um enfoque gerencial para a inteligência do negócio / Efraim Turban …[et al.]

## OLAP e suas diferenças com OLTP (6)

### Q12 · #3846461 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · acertou

Uma base tributária de uma SEFAZ é analisada por meio de um cubo OLAP de arrecadação de ISS, com as seguintes dimensões: Ano, Município, Atividade econômica, Regime tributário e Contribuinte. Em uma reunião, um analista parte de uma visão agregada da arrecadação anual por município, em seguida, navega para uma visão mensal e depois para uma visão por contribuinte dentro de um município específico, mantendo as demais dimensões fixas. Do ponto de vista conceitual em OLAP, essa sequência de operações é um exemplo de

- **A)** Roll-up sobre a dimensão Município, detalhando contribuinte em um município, ano e mês específicos.
- **B)** Slice na dimensão Regime tributário, fixando um único valor dessa dimensão.
- **C)** Drill-down nas hierarquias das dimensões Tempo e Contribuinte, detalhando de ano para mês e depois para contribuinte em um município específico. ✅ ← marcou
- **D)** Dice nas dimensões Município e Atividade econômica, selecionando subconjuntos específicos em cada uma.
- **E)** Pivot entre as dimensões Ano e Município, apenas alterando linhas e colunas do relatório em um município específico.

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito: Letra C**
>
> Nesta questão, precisamos utilizar uma operação OLAP que permite realizar uma análise saindo do "maior" e caminhando até o "menor" elemento. Dentro da estrutura OLAP temos cinco operações: **roll-up**, **drill-down**, **slice**, **dice **e **pivot**:
>
> **Roll up **→ esta operação combina as células de um cubo de forma a generalizar os dados (por exemplo, semanal para trimestral para anual).
>
> **Drill-down** → Níveis cada vez maiores de detalhes são revelados
>
> **Slice **→ que é uma operação de projeção efetuada nas dimensões. Essa funcionalidade é utilizada para selecionar os dados de um cubo com diversas dimensões em uma única dimensão.
>
> **Dice **→ que é uma operação de projeção efetuada nas dimensões. Essa funcionalidade é utilizada para extrair de um cubo original um subcubo de duas ou mais dimensões.
>
> **Pivot (Giro)** → é uma operação que consiste em tabular os dados de forma cruzada, ou rotacionada, permitindo, assim, uma nova forma de visualização dos dados.
>
> Observe que o analista segue o seguinte caminho: arrecadação anual por município, em seguida, navega para uma visão mensal e depois para uma visão por contribuinte dentro de um município específico. Isso nos mostra que ele parte do geral para o específico, ou seja, ele utiliza a operação de Drill-Down.
>
> Portanto,** o gabarito é LETRA C.**
>
> As demais alternativas estão erradas, pois tratam de outras operações que não são aplicáveis ao caso pedido.
>
> **Referência:** Elmasri, Ramez - Sistemas de banco de dados — 7. ed. — São Paulo : Pearson Education do Brasil

### Q13 · #3258727 · FGV Auditor de Controle Externo (TCE RR) 2025 · acertou

Você, como analista de dados do TCE-RR, pode ser incumbido de utilizar um cubo OLAP para avaliar as auditorias do tribunal pelas dimensões cidade, tempo e custo.

Considere que a análise possua a seguinte cadeia de ações: filtro para apenas considerar o último ano, detalhamento de ano para mês e agregação de mês para trimestre.

A sequência de ações OLAP será:

- **A)** Slice, Drill Down e Roll Up. ✅ ← marcou
- **B)** Slice Down, Roll Across e Drill Up.
- **C)** Slice, Dice e Roll Up.
- **D)** Dice, Drill Down e Roll Up.
- **E)** Dice, Drill Through e Drill Across.

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA A.**
>
> OLAP (Online Analytical Processing) é uma tecnologia utilizada para análise multidimensional de dados, permitindo que gestores, analistas e auditores explorem grandes volumes de informações de forma rápida e intuitiva. Diferentemente dos sistemas transacionais (OLTP), que são voltados ao registro operacional do dia a dia, o OLAP tem como objetivo apoiar a tomada de decisão, possibilitando análises históricas, comparações, tendências e identificação de padrões.
>
> Os dados em um ambiente OLAP normalmente são organizados em um **cubo multidimensional**, composto por medidas e dimensões. As medidas representam os valores que serão analisados, como custo, quantidade de auditorias ou arrecadação. Já as dimensões representam as perspectivas de análise, como tempo, cidade, órgão auditado ou tipo de auditoria. Por meio dessas dimensões, o usuário pode visualizar os mesmos dados sob diferentes ângulos.
>
> O mapa mental abaixo ajuda a entender as principais operações:
>
> De forma geral, essas operações são:
>
> a {
>  text-decoration: none;
>  color: #464feb;
> }
> tr th, tr td {
>  border: 1px solid #e6e6e6;
> }
> tr th {
>  background-color: #f5f5f5;
> }
>
>  **Slice**  - A operação **Slice** consiste em selecionar um único valor de uma dimensão, produzindo uma "fatia" do cubo. Por exemplo, em uma análise de vendas, pode-se selecionar apenas os dados referentes ao ano de 2025. Nesse caso, todos os registros dos demais anos são temporariamente desconsiderados, permitindo que a análise fique concentrada apenas no período escolhido.
>  **Dice** - A operação **Dice** aplica filtros em múltiplas dimensões simultaneamente, criando um subconjunto dos dados, frequentemente chamado de **subcubo**. Por exemplo, uma empresa pode desejar analisar apenas as vendas de notebooks realizadas na região Sul durante o ano de 2025. Como há restrições em mais de uma dimensão (produto, região e tempo), caracteriza-se uma operação de Dice.
>  **Drill Down** - O **Drill Down** permite aumentar o nível de detalhamento das informações. Em uma análise temporal, pode-se navegar de Ano para Trimestre, de Trimestre para Mês e de Mês para Dia. Por exemplo, ao observar que as vendas de um determinado ano foram elevadas, o analista pode utilizar o Drill Down para descobrir quais meses contribuíram mais para esse resultado.
>  **Roll Up - **O movimento inverso é chamado de **Roll Up**. Nessa operação, os dados são agregados em níveis mais altos da hierarquia, tornando a visão mais resumida. Por exemplo, dados de vendas diárias podem ser consolidados em vendas mensais, e posteriormente em vendas anuais. Essa operação é bastante utilizada na elaboração de relatórios gerenciais, nos quais o foco está em tendências gerais e não em detalhes específicos.
>  **Pivot** - Outra operação importante é o **Pivot** (ou Rotate), que altera a forma de visualização dos dados sem modificar seu conteúdo. Por exemplo, uma tabela que apresenta as vendas por produto nas linhas e os meses nas colunas pode ser reorganizada para exibir os meses nas linhas e os produtos nas colunas. Essa mudança de perspectiva facilita a identificação de padrões e comparações.
>  **Drill Through - **O **Drill Through** permite sair da visão agregada do cubo e acessar os registros detalhados que deram origem a determinado resultado. Imagine que um relatório mostre um faturamento total de R$ 500.000 em um mês. Com o Drill Through, é possível visualizar todas as vendas individuais que compõem esse valor agregado.
>  **Drill Across** - Por fim, o **Drill Across** possibilita cruzar informações provenientes de diferentes cubos ou tabelas de fatos relacionadas. Por exemplo, uma empresa pode comparar dados de vendas com dados de estoque para verificar se os produtos mais vendidos possuem níveis adequados de reposição. Essa operação amplia a capacidade analítica ao combinar diferentes fontes de informação.
>
> Em resumo, as operações OLAP permitem que o usuário filtre dados (**Slice**), crie subconjuntos multidimensionais (**Dice**), aumente o nível de detalhe (**Drill Down**), agregue informações (**Roll Up**), altere a perspectiva de visualização (**Pivot**), acesse registros detalhados (**Drill Through**) e combine informações de diferentes conjuntos de dados (**Drill Across**). Essas funcionalidades tornam o OLAP uma das principais tecnologias de apoio à análise de dados e à tomada de decisões.
>
> **Com base no conceito, vamos avaliar a questão:**
>
> A questão apresenta três operações OLAP (Online Analytical Processing) utilizadas na análise multidimensional de dados. Vamos entender cada uma delas considerando um cubo OLAP com as dimensões cidade, tempo e custo.
>
> O cubo original e suas dimensões são possíveis visualizar abaixo:
>
> **1º - Slice (fatiamento) - **A operação Slice seleciona um valor específico de uma dimensão do cubo OLAP, produzindo uma fatia dos dados. No exemplo, queremos considerar apenas as auditorias realizadas no último ano.
>
>  Dimensão utilizada: Tempo.
>
>  Operação: Slice.
>
>  Resultado: somente os dados referentes ao ano selecionado.
>
> **2º - Drill Down (detalhamento) - **A operação Drill Down permite navegar de um nível mais agregado para outro mais detalhado, aumentando a granularidade da análise. No exemplo, queremos visualizar os dados que estavam agrupados por ano, agora separados por mês.
>
>  Antes: total de custos das auditorias por ano.
>
>  Depois: total de custos das auditorias por mês.
>
>  Operação: Drill Down.
>
> **3º - Roll Up (agregação) - **A operação Roll Up realiza o processo inverso do Drill Down: navega de um nível detalhado para outro mais agregado, reduzindo a granularidade dos dados. No exemplo, queremos agrupar os dados mensais por trimestre.
>
>  Antes: custos das auditorias por mês.
>
>  Depois: custos das auditorias por trimestre.
>
>  Operação: Roll Up.
>
> Ou seja, em resumo, nós precisamos executar os seguintes passos: Slice, Drill Down e Roll Up.
>
> **Portanto, a resposta correta é representada pela alternativa de LETRA A, que cita as operações Slice, Drill Down e Roll Up.**

### Q14 · #3663365 · CEBRASPE (CESPE) Auditor Público Externo (TCE-RS) 2025 · errou

Julgue o próximo item, relativos a data warehouse, ETL e OLAP.

No OLAP, a operação de decomposição é utilizada para a criação de uma exibição bidimensional do cubo.

- **A)** Certo ✅
- **B)** Errado ← marcou

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: CERTO**
>
> Esta questão cobra conhecimento sobre as operações OLAP, sobretudo, a operação de **decomposição** (**slice/dice**). Esta operação é utilizada para selecionar dados nas dimensões de um cubo, criando uma projeção destas dimensões.
>
> Portanto, por meio da operação de **decomposição** temos a criação de uma exibição em duas dimensões de um cubo OLAP.
>
> **Os engenheiros de dados usam a operação de decomposição para criar uma exibição bidimensional do cubo OLAP**. Por exemplo, um cubo MOLAP classifica os dados de acordo com produtos, cidades e meses. Ao decompor o cubo, os engenheiros de dados podem criar uma tabela com aparência de planilha que consiste em produtos e cidades para um mês específico.
>
> Portanto, estamos diante de um item **CORRETO**.
>
> **Referência:** O que é OLAP (processamento analítico online)?

### Q15 · #3052805 · FGV Auditor de Controle Externo (TCE-PA) 2024 · acertou

Assinale a opção que apresenta exemplos de aplicações ou usos que usam o processamento em lote (batch) predominantemente.

- **A)** Sistemas de detecção de fraudes.
- **B)** Sistemas de busca de textos em vários documentos. ✅ ← marcou
- **C)** Sistemas de financeiros de bolsas de valores (trading).
- **D)** Sistemas de manufatura.
- **E)** Sistemas militares e de inteligência.

Gabarito: **B**

### Q16 · #3041192 · CEBRASPE (CESPE) Auditor Fiscal de Tributos Municipais (Pref Mossoró) 2024 · acertou

Julgue o próximo item, a respeito de modelagem de dados.

São exemplos das principais operações que podem ser realizadas em um modelo OLAP: Roll-down, Drill-up, Peach e Push-up.

- **A)** Certo
- **B)** Errado ✅ ← marcou

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: ERRADO.**
>
> **Usualmente, ferramentas OLAP oferecem métodos que permitem manipular as informações e detalhes dinamicamente. De maneira geral, as ferramentas OLAP são desenvolvidas visando facilitar a análise de dados em um ambiente multidimensional, como um data warehouse. Através das ferramentas OLAP e de seus recursos avançados é possível navegar, consultar e manipular dados em diferentes níveis de granularidade. **
>
> Esses repositórios (Data warehouses) são projetados, em geral, para proporcionar visões conceituais multidimensionais dos dados. Esses modelos multidimensionais aproveitam os relacionamentos intrínsecos entre os dados para organizá-los em matrizes multidimensionais, chamadas cubos de dados. Devido a forma como são definidos, os cubos de dados permitem que diferentes operações sejam realizadas sobre os dados, possibilitando diversas formas diferentes de visualização.
>
> **Dentre os principais métodos oferecidos por essas ferramentas, que possibilitam realizar operações na análise dos dados em diferentes perspectivas e níveis de detalhe, estão:**
>
>  **DRILL-DOWN e ROLL-UP - **A função **DRILL-DOWN **fornece um aumento no nível de detalhe dos dados, diminuindo com isso a granularidade da informação, ou seja, são demonstrados níveis crescentes de detalhes. A operação influencia na agilidade de acesso e volume de dados.
>
>  Ou seja, faz o oposto do roll-up, detalhando dados ao descer na hierarquia de uma dimensão. Por exemplo, detalhando dados de anos para meses. Vejamos abaixo um exemplo de uso das operações:
>
>  Fonte: HOKAMA, Daniele Del Bianco et al. A modelagem de dados no ambiente Data Warehouse. **São Paulo**, v. 32, 2004.
>
>  Por sua vez, a função que fornece informações de um nível mais baixo de agregação para um nível mais alto é a operação **ROLL-UP**, que realiza a operação contrária ao drill Down, aumentando a granularidade e com isso reduzindo o nível de detalhe dos dados.
>
>  **PIVOT (PIVOTING) - **Operação que reorganiza os dados de modo a visualizar a informação sob diferentes perspectivas, realizando uma tabulação cruzada. Mais especificamente, alterar a forma como visualizamos os dados em um cubo é feito de maneira simples usando uma técnica chamada pivô (ou rotação). Com essa técnica, é como se estivéssemos girando o cubo de dados para exibir uma orientação diferente dos seus eixos. Por exemplo, você pode girar o cubo para mostrar as receitas de vendas regionais em linhas, os totais de receita por trimestre fiscal em colunas e os produtos da empresa como a terceira dimensão.
>
>  Dessa forma, essa técnica é semelhante a ter uma tabela de vendas regionais separada para cada produto, onde cada tabela exibe as vendas trimestrais desse produto, região por região. Vejamos um exemplo abaixo:
>
>  **SLICE **e** DICE -  **Os métodos 'slice and dice' são comumente descritos juntos. De forma geral, são operações com objetivo de modificar a posição de um dado, alternando linhas e colunas com objetivo de melhorar a experiência de uso dos utilizadores e alternar a visão (ou girar) do cubo se tiver necessidade. Ou seja, é possível selecionar as informações de uma única dimensão do cubo e caso necessário extrair outro cubo do original através de um método de seleção em mais dimensões.
>
>  Contudo, mais especificamente, a operação 'dice' permite extrair um subcubo do cubo original executando uma operação de seleção em duas ou mais dimensões. Nesse contexto, enquanto o slice permite o corte para um valor fixo em uma dimensão, o dice permite a seleção de faixas de valores dentro de mais dimensões.
>
>  Portanto, a operação Dice é realizada através da **seleção de dois ou mais valores de dimensões**, de modo a formar um **subcubo **de informações. Abaixo podemos ver um exemplo:
>
>  Vamos considerar o cubo abaixo, contendo **Cidades**, **Veículos **e **épocas do ano**:
>
>  Podemos realizar a operação de 'dice' através da seleção/projeção de um novo cubo (subcubo) contendo os seguintes dados: retornar a quantidade de veículos** Trem **e **Bicicleta**, nas cidades de **Santos **e** São Paulo**, durante as estações do ano de** Primavera **e** Outono**. Obtendo:
>
>  Dessa forma, a operação **dice **representa a resposta correta, pois através da operação **dice **é possível selecionar um subcubo ao especificar valores para mais de uma dimensão. É usado quando se deseja filtrar os dados com base em múltiplas condições de diferentes dimensões. Nesse contexto, Bianca quer analisar processos apenas do ano de 2024 e da Comarca de Corumbá. Isso significa que ela precisa filtrar os dados para essas duas condições específicas:
>
>  **Ano = 2024**
>  **Comarca = Corumbá**
>
>  Para filtrar os dados com base nessas duas condições específicas (ano de 2024 e Comarca de Corumbá), Bianca deve usar a operação **dice**, que permite selecionar um subcubo com base em múltiplas condições de filtro.
>
>  Por sua vez, a operação **slice **seleciona uma única fatia do cubo de dados ao fixar um valor em uma dimensão específica, reduzindo a dimensionalidade do cubo. Por exemplo, em um modelo de vendas que contém três dimensões: produtos, datas e lojas poderíamos selecionar todos os produtos de todas as lojas mas de um determinado ano específico.
>
>  Mais especificamente, a operação slice permite fixar em um valor específico de uma das dimensões, obtendo, assim, uma fatia do cubo de dados. Ou seja, através do método é possível selecionar os dados de uma das dimensões de um cubo permanecendo em uma tabulação cruzada (agrupamento dos registros na tabela resultado com base nessa seleção através de combinações de valores das dimensões restantes, podendo considerar o resultado uma fatia), possibilitando que esses dados do resultado sejam manipulados para exibição em outros níveis de detalhamento.
>
>  Considerando o cubo abaixo, contendo **Cidades**, **Veículos **e **épocas do ano**:
>
>  Podemos realizar uma operação de slice na dimensão **época do ano **= “**Primavera**”:
>
>  Obtendo como resultado:
>
>  **É possível ver que através do processo de slice obtivemos uma fatia do cubo de dados. Algumas fontes citam essa fatia como um novo cubo. No entanto, para o contexto apresentado, o conceito de fatia está mais correto. Portanto, a operação slice permite selecionar os dados de uma das dimensões de um cubo e caso necessário extrair através de um método de seleção.**
>
> **Portanto, a afirmativa está ERRADA, pois as operações mais utilizadas pelas ferramentas de análise de dados são, geralmente: ROLL-UP, DRILL-DOWN, PIVOTING, SLICE e DICE. Operações citadas pela questão, como: Roll-down, Peach e Push-up não existem. Vale ressaltar que os termos ROLL-UP e DRILL-UP são utilizados para descrever a mesma operação, dependendo do autor ou fonte.**

### Q17 · #3975952 · FCC Auditor Fiscal da Receita Estadual (SEFAZ GO) 2026 · acertou

Tendo em vista uma Secretaria Estadual que analisa o ICMS por contribuinte, período fiscal e região, e que precisa permitir aos auditores comparar no menor tempo possível valores consolidados e detalhados entre níveis temporais (ano → mês → dia), a operação de OLAP que atende ao requisito apresentado é a

- **A)** utilização de roll-up na dimensão região, agregando de postos fiscais para o nível estadual.
- **B)** criação de visão materializada relacional, substituindo navegação multidimensional por SQL agregado.
- **C)** execução de drill-down na dimensão tempo, navegando de agregações anuais para mensais e diárias. ✅ ← marcou
- **D)** aplicação de slice na dimensão contribuinte, parametrizando o cubo a um único CNPJ para inspeção individual.
- **E)** realização de dice aplicando filtros simultâneos de período e tipo de operação, preservando a granularidade.

Gabarito: **C**

## Otimização (Tuning) em Banco de Dados (5)

### Q1 · #3517897 · FURB Auditor Fiscal de Tributos Municipais de Florianópolis 2025 · errou

Considere as seguintes assertivas sobre técnicas de otimização e projeto de bancos de dados e marque V, para as verdadeiras, e F, para as falsas:

(__) A desnormalização do esquema de banco de dados é uma técnica que busca eliminar toda e qualquer redundância, garantindo a maior consistência possível dos dados.

(__) A operação de junção (JOIN) é reconhecida como uma das operações que potencialmente mais consomem tempo no processamento de consultas.

(__) Em um otimizador de consulta baseado em custo, o sistema estima e compara os custos de diferentes estratégias de execução para escolher a mais eficiente.

(__) A criação de índices em atributos que não são usados em cláusulas de junção ou seleção melhora o desempenho das consultas, pois permite que todos os caminhos de acesso à tabela sejam otimizados igualmente.

A alternativa que apresenta a sequência correta é:

- **A)** F − V − F − V. ← marcou
- **B)** F − F − V − F.
- **C)** V − V − F − F.
- **D)** F − V − V − F. ✅
- **E)** V − F − V − V.

Gabarito: **D**

> [!quote]- Comentário do TEC
> O examinador, nessa questão, elaborou uma mescla de conceitos fundamentais de desempenho de bancos de dados. Esses conceitos separam o projeto lógico (normalização) do projeto físico (índices e otimização baseada em custo), e o desempenho precisa ser tratado considerando essa separação, tendo em vista que cada decisão de desempenho possui um trade-off (custo vs. benefício) na rotina de administração de bancos de dados.
>
> **Vamos à análise individual de cada afirmativa para construirmos a sequência correta.**
>
> **( F ) A ~~desnormalização ~~do esquema de banco de dados é uma técnica que busca eliminar toda e qualquer redundância, garantindo a maior consistência possível dos dados.**
>
> **Falso. **A afirmativa descreve a Normalização. A Desnormalização é o contrário: é o ato deliberado e consciente de introduzir redundância no banco de dados (quebrando propositalmente regras da 2FN ou 3FN) para agilizar o tempo de leitura, evitando cruzamentos de tabelas pesados. A desnormalização sacrifica parte da consistência e do espaço em disco em troca de velocidade de leitura.
>
> **( V ) A operação de junção (JOIN) é reconhecida como uma das operações que potencialmente mais consomem tempo no processamento de consultas. **
>
> **Verdadeiro.** Na teoria relacional, a junção deriva do produto cartesiano. Cruzar uma tabela de 1 milhão de clientes com uma tabela de 10 milhões de pedidos exige uma alocação absurda de memória RAM (operações de Hash ou Sort-Merge) e múltiplas leituras no disco. É, historicamente, o maior gargalo de processamento analítico de um SGBD.
>
> **( V ) Em um otimizador de consulta baseado em custo, o sistema estima e compara os custos de diferentes estratégias de execução para escolher a mais eficiente. **
>
> **Verdadeiro. **O Otimizador Baseado em Custo (CBO - Cost-Based Optimizer) é o "cérebro" do SGBD. Antes de executar um comando, ele gera dezenas de árvores de execução possíveis (ex: "E se eu ler o índice primeiro?", "E se eu varrer a tabela inteira?"). Ele consulta as estatísticas do banco, calcula o custo de CPU e I/O de cada caminho, e escolhe a rota mais barata (o plano de execução ideal) antes de acionar os dados reais.
>
> **( F ) A criação de índices em atributos que não são usados em cláusulas de junção ou seleção melhora o desempenho das consultas, pois permite que todos os caminhos de acesso à tabela sejam otimizados igualmente. **
>
> **Falso.** Criar um índice em uma coluna que nunca aparece no WHERE, no JOIN ou no ORDER BY não traz absolutamente nenhum benefício de leitura, pois o otimizador nunca usará essa estrutura. Pior do que isso: todo índice inútil gera um peso drástico na gravação. Cada vez que a tabela sofrer um INSERT, UPDATE ou DELETE, o banco perderá tempo atualizando essa estrutura de índice morta à toa.
>
> **A sequência correta resultante é: F – V – V – F.**
>
> **Gabarito: Alternativa D.**
>
> Bons estudos.
>
> Referências:
>
> 1. ELMASRI, Ramez; NAVATHE, Shamkant B. Sistemas de banco de dados. 6. ed. São Paulo: Pearson Addison Wesley, 2011.
>
> 2. SILBERSCHATZ, Abraham; KORTH, Henry F.; SUDARSHAN, S. Sistema de banco de dados. 6. ed. Rio de Janeiro: Elsevier, 2012.

### Q2 · #3518004 · FURB Auditor Fiscal de Tributos Municipais de Florianópolis 2025 · acertou

Em um sistema de banco de dados relacional, que gerencia uma tabela com milhões de registros, é necessário otimizar consultas em uma coluna textual (VARCHAR(100)) que armazena nomes de produtos. A consulta mais comum utiliza o padrão LIKE 'prefixo%' para buscar produtos que começam com um prefixo específico, como SELECT * FROM produtos WHERE nome_produto LIKE 'eletr%';. Além disso, a tabela possui alta cardinalidade (muitos valores distintos) e é frequentemente atualizada com inserções e alterações. Considerando os diferentes tipos de índices disponíveis e suas características, assinale a alternativa que apresenta o tipo de índice mais eficiente para otimizar essas consultas, levando em conta tanto a performance de leitura quanto o impacto em operações de escrita:

- **A)** Índice B-tree. ✅ ← marcou
- **B)** Índice full-text.
- **C)** Índice hash.
- **D)** Índice bitmap.
- **E)** Índice espacial.

Gabarito: **A**

> [!quote]- Comentário do TEC
> Essa questão é sobre ajuste de desempenho físico (tuning) de bancos de dados. Precisamos trabalhar com estruturas de indexação aqui, selecionando o algoritmo correto com base no padrão da consulta (LIKE com o coringa no final) e no perfil da tabela (com alta cardinalidade e muitas atualizações).
>
> Meu temido auditor fiscal, quando você escreve LIKE 'eletr%', o banco de dados entende isso como uma busca de intervalo (Range Query)**. É como se você estivesse pedindo: "Traga-me todas as palavras que sejam maiores ou iguais a 'eletr' e menores que 'elets'". Para que o banco consiga resolver isso rapidamente, ele precisa de uma estrutura de índice que mantenha as palavras **ordenadas alfabeticamente.**
>
> Já a "alta cardinalidade" significa que existem muitos valores diferentes na coluna (quase não há repetição). Além disso, a tabela sofre muitas inserções. O índice escolhido precisa ser ágil para encontrar um valor único em um milhão e, ao mesmo tempo, não travar o banco de dados inteiro quando um registro for alterado.
>
> Tabelinha comparando os índices de cada alternativa:
>
>  **Tipo de Índice**
>  **Funcionamento (Estrutura Lógica)**
>  **Cardinalidade Ideal**
>  **Melhor Cenário de Aplicação**
>
>  **B-Tree (Árvore B/B+)**
>  Estrutura hierárquica balanceada que ordena fisicamente os dados. A busca desce da raiz para as folhas de forma logarítmica, garantindo tempo de resposta previsível.
>  Alta Cardinalidade (Muitos valores únicos, como IDs, CPFs, Nomes).
>  Buscas de igualdade (=) e de intervalo (BETWEEN, <, >, LIKE 'prefixo%'). Excelente equilíbrio para sistemas transacionais (OLTP).
>
>  **Hash**
>  Aplica uma função hash (algoritmo de espalhamento) que calcula o endereço físico direto do dado com base na chave. Não mantém a ordenação lógica dos dados.
>  Alta Cardinalidade (Excelente para valores únicos +** **distintos).
>  Buscas exclusivas de igualdade exata (WHERE id = 10). Inútil para qualquer consulta de intervalo.
>
>  **Bitmap**
>  Cria vetores (mapas) de bits (0 e 1) para cada valor possível da coluna. O SGBD usa álgebra booleana (AND, OR) super rápida para cruzar esses mapas na memória.
>  Baixa Cardinalidade (Poucos valores distintos, como 'Sexo', 'Estado Civil', 'UF').
>  Ambientes de Data Warehouse (OLAP) e consultas complexas de BI que cruzam múltiplos filtros. Causa travamentos se houver muitos INSERTs/UPDATEs.
>
>  **Full-Text**
>  Quebra longos blocos de texto em tokens (palavras isoladas), ignorando artigos e preposições (stop words), criando um catálogo invertido de frequência de palavras.
>  Lida com grande volume vocabular, mas não segue a métrica relacional.
>  Buscas linguísticas complexas dentro de documentos, artigos ou descrições longas (ex: "encontre textos que contenham 'banco' perto de 'dados'").
>
>  **Espacial (Árvore R)**
>  Usa retângulos delimitadores (Bounding Boxes) para agrupar pontos num espaço bidimensional ou tridimensional.
>  Focado na dispersão geométrica, lida bem com um número infinito de coordenadas.
>  Sistemas de Informação Geográfica (GIS). Ideal para consultas como "encontre todos os clientes num raio de 5km deste ponto".
>
>  Falou em intervalo** (BETWEEN, >, <) ou ordenação** (ORDER BY) = B-Tree**.
>
>  Falou em igualdade absoluta** em tabelas gigantes = Hash**.
>
>  Falou em baixa cardinalidade** com consultas complexas (apenas leitura) = Bitmap**.
>
> **Feita essa revisão, vamos à análise e categorização das alternativas.**
>
> **a) Índice B-tree. **
>
> **Correta.** A Árvore-B (ou B+) mantém os dados perfeitamente ordenados. Ao procurar LIKE 'eletr%', o SGBD navega rapidamente pela árvore até encontrar o primeiro registro que começa com "eletr" e, a partir dali, apenas lê os blocos sequencialmente até a letra mudar para "elets", momento em que interrompe a busca. Além disso, a Árvore-B lida muito bem com alta cardinalidade e possui um custo logarítmico (custo baixo) para inserções e atualizações, equilibrando perfeitamente a balança de leitura/escrita.
>
> **b) Índice full-text. **
>
> **Incorreta.** Índices Full-Text são pesados e projetados para analisar documentos inteiros, quebrando parágrafos em tokens (palavras isoladas) para responder a perguntas como "esse texto contém a palavra X?". Para uma coluna curta de 100 caracteres buscando apenas um prefixo exato, o Full-Text traria uma forte sobrecarga de gravação, sem necessidade nenhuma, durante os constantes INSERTs e UPDATEs mencionados no enunciado.
>
> **c) Índice hash. **
>
> **Incorreta. **Como vimos em questões anteriores, a função hash destrói a ordem lógica dos dados para espalhá-los no disco. Ela só serve para buscar igualdades perfeitas (ex: WHERE nome_produto = 'TV 50 Polegadas'). O operador LIKE 'eletr%' falharia completamente no índice Hash e obrigaria o banco a fazer uma varredura completa na tabela (Table Scan).
>
> **d) Índice bitmap. **
>
> **❌ Incorreta.** Índices Bitmap entregam o oposto do que o cenário pede. Eles **são bons em colunas de baixa cardinalidade** (como Sexo, Estado Civil, ou Status "Ativo/Inativo") e em ambientes de Data Warehouse onde os dados são apenas lidos (OLAP). Em uma tabela de alta cardinalidade e com muitas atualizações (OLTP), o Bitmap geraria arquivos gigantescos e sofreria travamentos catastróficos, pois a atualização de um único bit bloqueia múltiplos registros simultaneamente.
>
> **e) Índice espacial. **
>
> **Incorreta.** Índices espaciais (como a Árvore R) são algoritmos matemáticos desenhados exclusivamente para dados geométricos e geográficos (coordenadas GPS, polígonos, cálculo de áreas e distâncias). Não têm qualquer utilidade para texto.
>
> **Gabarito: Alternativa A.**
>
> Bons estudos.
>
> Referências:
>
> 1. ELMASRI, Ramez; NAVATHE, Shamkant B. Sistemas de banco de dados. 6. ed. São Paulo: Pearson Addison Wesley, 2011.
>
> 2. SILBERSCHATZ, Abraham; KORTH, Henry F.; SUDARSHAN, S. Sistema de banco de dados. 6. ed. Rio de Janeiro: Elsevier, 2012.

### Q3 · #3639429 · CEBRASPE (CESPE) Auditor Fiscal Tributário (SEFAZ SE) 2025 · acertou

Com base nos conceitos relacionados aos índices em bancos de dados relacionais, assinale a opção **correta**.

- **A)** A presença de índices acelera qualquer operação no banco de dados, inclusive inserções e atualizações, sem causar impactos negativos de desempenho.
- **B)** Índices compostos permitem a indexação de mais de uma coluna, sendo particularmente úteis quando as consultas filtram dados por múltiplos campos, mas a ordem das colunas no índice influencia seu uso pelo otimizador de consultas. ✅ ← marcou
- **C)** Por sua baixa necessidade de manutenção, os índices bitmap são indicados para sistemas transacionais (OLTP) com alta taxa de atualizações e inserções.
- **D)** Em um banco de dados relacional, podem ser criados até quatro índices clusterizados em uma mesma tabela, desde que esta possua menos que 128 TB de tamanho.
- **E)** Um índice não clusterizado mantém uma cópia ordenada dos dados da tabela junto aos dados originais, duplicando o armazenamento e permitindo acesso direto sem pesquisa adicional.

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA B.**
>
> Se consultas são frequentes, a criação de **índices** pode melhorar significativamente a performance das buscas. Índices ajudam a reduzir o tempo necessário para localizar os dados, evitando a necessidade de escanear a tabela inteira (**full table scan**).
>
> Mais especificamente, os **índices **(index(es) em inglês) de um banco de dados, ou indexar um banco de dados, significa que estamos classificando os registros e disponibilizando uma estrutura adicional capaz de auxiliar na recuperação das informações, com o objetivo de tornar mais rápido o acesso aos dados. De forma geral, os bancos de dados são armazenados fisicamente como arquivos de registros, que em geral ficam em discos magnéticos. Para a sua organização, os bancos de dados utilizam estruturas de dados auxiliares, chamadas índices para aumento de desempenho.
>
> Essas estruturas costumam ser conhecidas como estruturas físicas de arquivo de banco de dados e estão no nível físico da arquitetura de três esquemas. Portanto, através do uso de índices é possível melhorar o desempenho do banco, pois um índice permite que o servidor de banco de dados localize e recupere linhas específicas muito mais rapidamente do aconteceria caso não tivesse um índice.
>
> Embora seja um ótimo aliado para melhoria no desempenho de consultas, é importante salientar que os índices também adicionam sobrecarga ao sistema de banco de dados como um todo. Tal sobrecarga pode ocorrer de diversas maneiras, como por exemplo nos processos de inserção, atualização e exclusão de dados, além de gerar um alto custo de armazenamento. Dessa forma, devem ser utilizados com cuidado.
>
> Ou seja, ainda que os índices geralmente melhorem o desempenho** de muitas consultas, principalmente aquelas que fazem buscas por colunas específicas, filtragens (****WHERE**), junções (****JOIN**) ou ordenações (****ORDER BY**),** isso não é sempre verdade para todos os casos.**
>
> Algumas situações onde os índices não apresentam melhora são:
>
>  **Consultas que retornam a maioria dos registros - **Se uma consulta recupera 90% das linhas de uma tabela, o SGBD pode ignorar o índice e fazer uma varredura completa, pois seria mais custoso acessar o índice **e depois** a tabela.
>  **Tabelas pequenas - **Em tabelas com poucas linhas, o custo de ler o índice pode ser maior que o de varrer a tabela diretamente.
>  **Operações de escrita (INSERT, UPDATE, DELETE) - **Como já citado acima, os índices adicionais **aumentam o overhead** em operações de modificação, pois o SGBD precisa atualizar não apenas os dados, mas também todos os índices associados.
>  **Índices mal projetados - **Índices em colunas pouco utilizadas geralmente podem não trazer benefícios. Além disso, colunas com baixa cardinalidade/seletividade, como por exemplo uma coluna "sexo" com apenas 2 valores, precisam receber índices adequados, como índices Bitmap, que trazem benefícios em situações assim. Qualquer outro índice utilizado nessa situação pode prejudicar o desempenhos das consultas.
>
> **Ou seja, índices são estruturas que melhoram a velocidade das consultas, especialmente em tabelas grandes. Ao não criar um índice, a consulta, que poderia se beneficiar dele, pode ter de realizar uma varredura completa na tabela (full table scan), resultando em um aumento significativo no tempo de resposta.**
>
> **Com base no conceito, vejamos as alternativas:**
>
> **a) **A presença de índices acelera qualquer operação no banco de dados, inclusive inserções e atualizações, sem causar impactos negativos de desempenho. - ERRADA - Os índices** realmente têm o propósito de acelerar o desempenho das consultas (SELECT)**, desde que sejam criados de forma adequada**, considerando os atributos corretos** e o tipo de acesso mais frequente** às tabelas. No entanto, a presença de índices pode degradar o desempenho** de operações de inserção, atualização e exclusão** de registros, pois o SGBD precisa atualizar os índices** sempre que os dados associados sofrem modificações.
>
> Essa característica se manifesta de forma mais perceptível em índices que influenciam a organização física dos dados**, como os índices clusterizados**. Nesse tipo de índice, a ordem física das linhas na tabela** segue a ordem das chaves do índice**, o que torna as buscas por intervalos muito eficientes, mas implica custos adicionais** quando há inserções ou alterações que exigem a reordenação dos registros**.
>
> Já os índices não clusterizados** mantêm uma estrutura separada da tabela**, armazenando apenas as chaves ordenadas** e ponteiros** (endereços físicos ou lógicos) que indicam onde os dados estão localizados. Isso reduz o impacto direto na estrutura física da tabela, mas ainda requer manutenção a cada modificação.
>
> Em resumo, os índices devem ser usados de forma estratégica**: são essenciais para melhorar o tempo de resposta das consultas**, mas o excesso de índices** ou a criação inadequada** pode causar sobrecarga no desempenho geral do banco de dados**, especialmente em sistemas com alta taxa de transações (OLTP).
>
> **b) **Índices compostos permitem a indexação de mais de uma coluna, sendo particularmente úteis quando as consultas filtram dados por múltiplos campos, mas a ordem das colunas no índice influencia seu uso pelo otimizador de consultas. - CORRETA - Um índice composto (ou multicoluna)** é criado sobre duas ou mais colunas de uma tabela. Ele é especialmente útil quando as consultas usam filtros combinados** em mais de um campo. Por exemplo, poderíamos criar um índice em uma tabela de "pedidos" em campos de consultas chamadas "id_cliente" e "data_pedido", conforme o comando abaixo:
>
> **CREATE INDEX idx_cliente_pedido ON pedidos (id_cliente, data_pedido);**
>
> Esse índice é eficiente e ideal para encontrar clientes e datas em uma mesma consulta. Ou seja, poderíamos por exemplo utilizar o seguinte comando:
>
> **SELECT * FROM pedidos WHERE id_cliente = 10 AND data_pedido > '2025-01-01';**
>
> **Essa consulta seria beneficiada pelo índice criado, pois utiliza os dados de "id_cliente" e também de "data_pedido".**
>
> **c) **Por sua baixa necessidade de manutenção, os índices bitmap são indicados para sistemas transacionais (OLTP) com alta taxa de atualizações e inserções. - ERRADA - **Os índices do tipo Bitmap são frequentemente utilizados em consultas que lidam com conjuntos de valores ou colunas com baixa variedade (cardinalidade) de valores**,** perdendo geralmente a eficiência quando o conjunto de valores se torna muito extenso.** **Ou seja, em dados do tipo sim/não, masculino/feminino/neutro, etc., esse tipo de índice é muito útil.** Além disso, a atualização de um índice de bitmap pode ser considerada relativamente ineficiente.
>
> Para essa tarefa, um índice bitmap usa uma estrutura de dados baseada em arrays de bits que permite representar informações sobre os dados na coluna indexada. Cada bit no array corresponde a um valor específico da coluna, indicando se esse valor está presente ou ausente em uma linha de dados associada. Ou seja, esse tipo de índice utiliza estruturas de dados baseadas em arrays de bits para determinar se um valor específico está presente ou ausente em uma linha de dados e responde a consultas realizando operações lógicas bitwise (bit a bit) nesses arrays.
>
> Índices do tipo bitmap não são suportados por todos os SGBDs. Abaixo é possível ver uma representação do seu uso:
>
> **Estrutura de um índice de bitmap para os campos CEP e Sexo (Fonte: Navathe)**
>
> Em um índice B-Tree padrão, uma entrada de índice geralmente aponta para uma única linha. Já em um índice de bitmap, o SGBD armazena um bitmap para cada chave de índice. Ou seja, em um índice de bitmap, cada chave de índice armazena ponteiros para diversas linhas. A indexação completa de uma tabela grande com um índice de árvore B tradicional pode ser extremamente custosa em termos de espaço ocupado porque os índices podem ser várias vezes maiores que os dados da tabela. **Por sua vez, os índices de bitmap normalmente são apenas uma fração do tamanho dos dados indexados na tabela. **Dessa forma, os índices de bitmap são projetados principalmente para data warehouses ou ambientes nos quais as consultas fazem referência a muitas colunas de maneira ad hoc.
>
> Além disso, essa característica facilita o uso de funções de agregação, como COUNT, SUM, etc. Por exemplo, as operações lógicas bitwise, que são operações que permitem manipular informações em notação binária, são executadas considerando os valores armazenados em nível de bits. Para tanto, vamos imaginar uma entidade contendo dados que descrevem clientes:
>
> Clientes(id: integer, nome: string, sexo: boolean, dependente:boolean)
>
> O valor do campo sexo é um inteiro que pode apresentar apenas dois valores, 111 e 110. Essas colunas com poucos valores possíveis são chamadas de esparsas. Podemos explorar a característica esparsa para construir um novo tipo de índice que acelera bastante as consultas nessas colunas. A ideia é então armazenar valores de colunas esparsas como uma sequência de bits, um para cada valor possível. Nessa situação, um valor de sexo é 111 para representar masculino e um valor 110 para representar feminino. Se considerarmos os valores de sexo de todas as linhas na tabela Clientes, é possível tratar isso como uma coleção de dois vetores de bits, um contendo o valor associado M(asculino) e o outro, o valor associado F(eminino).
>
> Cada vetor de bits tem um bit por linha da tabela Clientes, indicando se o valor nessa linha é o valor associado ao vetor de bits. Dessa forma, a coleção de vetores de bits de uma coluna é chamada de índice de mapa de bits para essa coluna. Além disso, é possível ainda representar a existência ou não de dependentes por parte de cada cliente (independente do número de dependentes, apenas saber se existem ou não). O cliente tendo um dependente terá o valor de dependente representado por 011, caso contrário será representado por 001. Abaixo é possível ver um simples exemplo de uma instância da tabela Clientes citada:
>
> **Essa simples estrutura apresenta duas importantes características dos índices bitmaps sobre demais índices, como os índices de hashing e de árvore tradicionais. Em primeiro lugar, é possível realizar operações de bit de maneira eficiente para responder consultas. Por exemplo, considere a consulta “Quantos clientes masculinos possuem dependentes?”. Para isso, seria possível obter o primeiro vetor de bits de sexo e executar uma operação AND em nível de bits com segundo vetor de bits de dependentes, obtendo um vetor de bits que tenha 011 como resultado para cada cliente masculino com dependentes. Além disso, em segundo lugar, é possível perceber que os índices de mapa de bits podem ser muito mais compactos do que um índice de árvore B+ tradicionais, permitindo utilizar técnicas de compactação para representação dos dados.**
>
> Portanto, um índice bitmap é altamente eficiente para colunas com um número relativamente baixo de valores distintos. Ele é particularmente útil em ambientes de armazenamento de dados com baixa atividade de declarações DML e é eficiente para consultas que utilizam a função COUNT() e outras operações de agregação.
>
> Logo, índices bitmap** são eficientes em ambientes de leitura intensiva** (como OLAP**, Data Warehouses), mas não são indicados para OLTP**, pois possuem alto custo de atualização**.
>
> **d) **Em um banco de dados relacional, podem ser criados até quatro índices clusterizados em uma mesma tabela, desde que esta possua menos que 128 TB de tamanho. - ERRADA - Muitos SGBDs permitem a criação de um tipo de índice ajustável chamado de **índice clusterizado **(**Clustered Index, ou índices de agrupamento, ou índices agrupados**). De maneira geral, diferentes SGBDs utilizam diferentes termos para se referir a uma estrutura de **índice clusterizado**. Os índices clusterizados ordenam os dados, classificando e armazenando todas as linhas da tabela (ou view) com base nos valores de chave, **incluindo dessa forma, essas colunas na definição de índice.**
>
> Assim, pode existir apenas um índice clusterizado por tabela, pois as linhas podem ser classificadas apenas em uma única ordem. Isto é, nos índices clusterizados, os valores existentes na coluna podem ser agrupados em conjuntos de dados de pesquisa, facilitando a busca na área de índices da tabela e melhorando o desempenho em consultas por intervalo.** Para isso, os índices são dispostos na mesma ordem física das linhas da tabela e geralmente na mesma estrutura física, sem a utilização de ponteiros (contudo essa característica pode variar a depender do SGBD e do autor).** Dessa forma, a única forma de manter as linhas de dados de uma tabela armazenadas na ordem de classificação é quando a tabela contém um índice clusterizado.
>
> Mais especificamente, segundo alguns autores e SGBDs, esses índices de agrupamento são arquivos ordenados que contêm dois campos: o primeiro campo é do mesmo tipo que o campo de agrupamento do arquivo de dados, e o segundo campo é um ponteiro para um bloco de disco. Há uma entrada no índice de agrupamento para cada valor distinto no campo de agrupamento, e cada entrada contém o valor e um ponteiro para o primeiro bloco no arquivo de dados que possui um registro com aquele valor no campo de agrupamento.** Aqui vale ressaltar que, nesse tipo de estrutura, a inserção e exclusão de registro causam problemas no desempenho das operações, pois os registros de dados estão fisicamente ordenados e precisam ser reordenados a cada manipulação. **A figura abaixo ilustra um exemplo disso:
>
> Fonte: Navathe
>
> **Para resolver esses problemas com inserção, exclusão e atualização, alguns SGBDs reservam um bloco inteiro (ou um conjunto de blocos contínuos) para cada valor no campo de agrupamento. Todos os registros com aquele valor são armazenados nesse bloco (ou conjunto de blocos). Isso simplifica as operações de inserção e exclusão. **A figura abaixo demonstra esse esquema:
>
> Os índices de agrupamento são ideais para consultas que envolvem intervalos de valores. No entanto, as operações de inserção, exclusão e atualização podem impor uma sobrecarga ao sistema, embora essa carga possa ser gerenciada.
>
> Esse impacto ocorre porque, em bancos de dados, cada operação de inserção, atualização ou exclusão em uma tabela com múltiplos índices exige que todas as estruturas de índice associadas sejam atualizadas para refletir as alterações nos dados. Isso se deve ao fato de que os índices são mantidos pelo Sistema Gerenciador de Banco de Dados (SGBD) como árvores ou listas ordenadas que apontam para as linhas da tabela principal onde os dados estão armazenados.
>
> Quando os dados na tabela principal são modificados, os índices precisam ser atualizados para manter a correspondência adequada. Assim, quanto maior o número de índices em uma tabela, maior será o esforço necessário para atualizá-los. Como consequência, operações de escrita, como inserções, atualizações e exclusões, tendem a se tornar mais lentas, já que é necessário modificar não apenas os dados da tabela principal, mas também todos os índices vinculados a ela. Um exemplo clássico de índice que apresenta essa característica é o índice clusterizado.
>
> Portanto, uma tabela só pode ter um índice clusterizado**, pois ele define a ordem física dos dados** no armazenamento.
>
> **e) **Um índice não clusterizado mantém uma cópia ordenada dos dados da tabela junto aos dados originais, duplicando o armazenamento e permitindo acesso direto sem pesquisa adicional. - ERRADA - Os índices não clusterizados** são estruturas criadas pelo banco de dados com o objetivo de melhorar o desempenho das consultas**, facilitando a recuperação de informações específicas** sem a necessidade de percorrer toda a tabela.
>
> Diferentemente dos índices clusterizados**, os non-clustered indexes** não mantêm a ordenação física dos dados** na tabela. Em vez disso, eles criam uma estrutura de dados separada** que contém as chaves do índice** e ponteiros** (endereços físicos ou lógicos) que indicam onde cada registro correspondente está armazenado na tabela. Dessa forma, os dados e o índice são armazenados em locais distintos**.
>
> Como consequência, os dados no disco permanecem em ordem aleatória**, enquanto o índice atua como um mapa** que permite localizar rapidamente as linhas desejadas. Essa separação implica que a recuperação de dados** por meio de um índice não clusterizado pode exigir mais operações de leitura** (busca adicional entre o índice e os dados reais), tornando o acesso um pouco mais custoso** quando comparado ao índice clusterizado.
>
> Por outro lado, essa característica traz vantagens em operações de inserção e atualização**, pois o banco de dados não precisa reorganizar fisicamente os registros** em disco sempre que novos dados são adicionados ou modificados. Assim, os índices não clusterizados** proporcionam maior flexibilidade e menor custo de manutenção**, sendo amplamente utilizados em sistemas que realizam muitas atualizações ou inserções**, mas que ainda exigem consultas rápidas e seletivas**.
>
> Em resumo, o índice não clusterizado oferece um equilíbrio entre desempenho de leitura e eficiência de escrita**, atuando como uma estrutura auxiliar essencial para otimizar o acesso a dados em bancos relacionais de grande porte**.
>
> Portanto, um índice não clusterizado** armazena apenas as chaves ordenadas e ponteiros** para os registros na tabela, não duplica os dados** nem contém uma cópia completa.
>
> Fonte:
>
> - **Ramarkrishnan, Raghu. Sistemas de gerenciamento de banco de dados [recurso eletrônico] / Raghu Ramarkrishnan, Johannes Gehrke ; tradução: Célia Taniwake. – 3. ed. – Dados eletrônicos. – Porto Alegre : AMGH, 2011.
>
> - Silberschatz, Abraham. Database system concepts / Abraham Silberschatz. — 6th ed.**
>
> **- Introdução a sistemas de banco de dados / C. J. Date ; tradução de Daniel Vieira. – Rio de Janeiro: Elsevier, 2003.**
>
> **- HEUSER, Carlos Alberto. Projeto de banco de dados: Volume 4 da Série Livros didáticos informática UFRGS. Bookman Editora, 2009.**
>
> **- Sistemas de banco de dados - Ramez Elmasri e Shamkant B. Navathe - 6. ed. - - São Paulo : Pearson Addison Wesley, 2011.**
>
> **- https://learn.microsoft.com/en-us/sql/relational-databases/indexes/create-nonclustered-indexes?view=sql-server-ver16**
>
> **- https://learn.microsoft.com/en-us/sql/relational-databases/indexes/create-unique-indexes?view=sql-server-ver16**
>
> **- https://learn.microsoft.com/en-us/sql/relational-databases/indexes/clustered-and-nonclustered-indexes-described?view=sql-server-ver16**
>
> **- https://docs.oracle.com/cd/E11882_01/server.112/e40540/indexiot.htm#CNCPT721**

### Q4 · #3251620 · FGV Analista Administrativo (TCE-RR) 2025 · acertou

No contexto de otimização de desempenho de consultas em bancos de dados, algumas métricas ajudam a entender melhor o comportamento das consultas e a realizar ajustes necessários para melhorar o desempenho do banco de dados.

Avalie se as seguintes métricas de desempenho devem ser acompanhadas:

**I**. Duração da execução da consulta: essa métrica mede quanto tempo uma consulta leva para ser concluída, permitindo identificar consultas que podem precisar de otimização.

**II**. Tempo de carregamento de dados versus tempo de processamento: comparar o tempo gasto para carregar os dados com o tempo gasto em processamento ajuda a identificar gargalos na pipeline de dados.

**III**. Contagem de consultas concorrentes: é vital monitorar o número de conexões simultâneas para evitar a sobrecarga do banco de dados, o que pode afetar a performance dos usuários.

**IV**. Utilização de recursos: mede a utilização de recursos como memória, CPU, I/O e rede para identificar padrões que podem indicar problemas ou oportunidades de otimização.

As métricas de desempenho que devem de fato ser acompanhadas são

- **A)** **II, III e IV**, apenas.
- **B)** **I e IV**, apenas.
- **C)** **III e IV**, apenas.
- **D)** **I, III e IV**, apenas.
- **E)** **I, II, III e IV**. ✅ ← marcou

Gabarito: **E**

> [!quote]- Comentário do TEC
> **Gabarito: LETRA E.**
>
> **I**. Duração da execução da consulta: essa métrica mede quanto tempo uma consulta leva para ser concluída, permitindo identificar consultas que podem precisar de otimização. - CORRETA - De fato, o tempo da execução de uma consulta permite medir e identificar consultas que estão demorando mais do que o esperado. Isso pode indicar a necessidade de otimizações e revisão como a reescrita de consultas, a criação de índices, junções ineficientes, filtros mal construídos, ajustes de configuração do SGBD, etc.
>
> ~~**a) ** **II, III e IV**, apenas.~~
>
> **b) ** **I e IV**, apenas.
>
> ~~**c) ** **III e IV**, apenas.~~
>
> **d) ** **I, III e IV**, apenas.
>
> **e) ** **I, II, III e IV**.
>
> **II**. Tempo de carregamento de dados versus tempo de processamento: comparar o tempo gasto para carregar os dados com o tempo gasto em processamento ajuda a identificar gargalos na pipeline de dados. - CORRETA - Realmente, a comparação de tempo de carregamento de dados e o tempo de processamento dos dados auxilia na identificação de possíveis gargalos no tempo de leitura dos dados do disco/memória (I/O) ou no processamento interno da consulta. Isso é crucial em sistemas com grandes volumes de dados e pipelines complexos. Por exemplo, se o carregamento de dados for lento, pode ser necessário otimizar o acesso ao armazenamento ou também à rede. Por sua vez, se o processamento for lento, pode ser necessário revisar a lógica da consulta, a estrutura do banco de dados, escalabilidade do servidor (vertical e horizontal), etc.
>
> ~~**a) ** **II, III e IV**, apenas.~~
>
> ~~**b) ** **I e IV**, apenas.~~
>
> ~~**c) ** **III e IV**, apenas.~~
>
> ~~**d) ** **I, III e IV**, apenas.~~
>
> **e) ** **I, II, III e IV**.
>
> **III**. Contagem de consultas concorrentes: é vital monitorar o número de conexões simultâneas para evitar a sobrecarga do banco de dados, o que pode afetar a performance dos usuários. - CORRETA - De fato, realizar o monitoramento do número de conexões simultâneas em um servidor de banco de dados é crucial para evitar a sobrecarga do banco de dados. Um número excessivo de consultas concorrentes pode levar à contenção de recursos, como bloqueios e deadlocks, afetando negativamente o desempenho. Algumas formas de contornar isso é ampliar a disponibilidade do sistema, através da replicação do servidor. Além disso, técnicas como particionamento (segundos alguns autores pode ser chamado também de sharding ou fragmentação). Ademais, além da escalabilidade horizontal (citada nos exemplos), pode-se recorrer também a escalabilidade vertical, através da inclusão de mais recursos de hardware.
>
> ~~**a) ** **II, III e IV**, apenas.~~
>
> ~~**b) ** **I e IV**, apenas.~~
>
> ~~**c) ** **III e IV**, apenas.~~
>
> ~~**d) ** **I, III e IV**, apenas.~~
>
> **e) ** **I, II, III e IV**.
>
> **IV**. Utilização de recursos: mede a utilização de recursos como memória, CPU, I/O e rede para identificar padrões que podem indicar problemas ou oportunidades de otimização. - CORRETA - Essa é outra métrica essencial que deve ser sempre verificada. De maneira geral, medir a utilização de recursos como memória, CPU, I/O e rede é importante a fim de identificar padrões que podem indicar problemas nos servidores, e consequentemente pode gerar oportunidades de otimização. Por exemplo, um alto uso de CPU pode indicar consultas mal otimizadas, enquanto um alto uso de I/O pode sugerir a necessidade de melhorias no armazenamento ou na indexação dos dados. Ademais, um alto consumo de memória RAM com muitos processos realizando SWAP ou utilizando memória virtual (como paginação), pode indicar sobrecarga do sistema com muitos processos e consultas concorrentes disputando os mesmos recursos, o que leva a um uso elevado de memória e ao acionamento da memória virtual.
>
> ~~**a) ** **II, III e IV**, apenas.~~
>
> ~~**b) ** **I e IV**, apenas.~~
>
> ~~**c) ** **III e IV**, apenas.~~
>
> ~~**d) ** **I, III e IV**, apenas.~~
>
> **e) ** **I, II, III e IV**.
>
> **Fonte: **
>
> **- Cougo, Paulo Sérgio. Modelagem conceitual e projeto de bancos de dados /Paulo Cougo. - Rio de Janeiro: Elsevier, 1997.
>
> - Machado, Felipe Nery Rodrigues. Projeto de Banco de Dados: uma visão prática / Felipe Nery Rodrigues Machado, Mauricio Pereira de Abreu. -- São Paulo : Erica, 1996. **
>
> **- Fernandes, Lúcio Alves. Uma linguagem de modelagem e uma ferramenta CASE para apoiar o projeto lógico de banco de dados relacionais / Lúcio Alves Fernandes . – 2017. **
>
> **- Sistemas de banco de dados - Ramez Elmasri e Shamkant B. Navathe - 6. ed. - - São Paulo : Pearson Addison Wesley, 2011. **
>
> **- Introdução a sistemas de banco de dados / C. J. Date ; tradução de Daniel Vieira. – Rio de Janeiro: Elsevier, 2003. **
>
> **- Projeto de banco de dados - Carlos Alberto Heuser - Instituto de informática UFRGS - 5ª Edição - 2011. - Modelagem de Dados Conceitual: construindo pontes entre dados e negócios **

### Q5 · #2792736 · FGV Auditor de Contas Públicas (CGE PB) 2024 · acertou

O desempenho e a otimização de consultas em bancos de dados, além dos cuidados básicos necessários, depende da indexação, uma vez que normalmente há uma enorme área de armazenagem.

O índice mais utilizado, e usualmente adotado por default em gerenciadores de bancos de dados relacionais, é conhecido genericamente como:

- **A)** B-tree; ✅ ← marcou
- **B)** Cluster;
- **C)** Bitmap;
- **D)** Tabela Hash;
- **E)** Árvore binária.

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Resposta correta é LETRA A. Vejamos:**
>
> **a) ** B-tree - RESPOSTA CORRETA - O índice B-Tree é uma estrutura de dados que permite a busca eficiente de registros em uma tabela. Dessa forma, é hoje utilizada como padrão na maioria dos SGBDs relacionais, conforme é possível avaliar nos manuais de usuário. Segundo Navathe:
>
> As B-trees se tornaram uma estrutura padrão comumente aceita para a geração de índices por demanda na maioria dos SGBDs relacionais.
>
> Fonte: Navathe, página 424
>
> **Para quem tem interesse em conhecer o conceito em detalhes, vejamos abaixo.**
>
> Nesse contexto vamos entender primeiramente o que é uma árvore (serve como explicação também para a alternativa de LETRA E). Uma árvore é uma estrutura de dados hierárquica composta por uma raiz, galhos e folhas. Ela começa em um ponto central (a raiz) e se divide em diferentes caminhos (galhos) que levam aos dados desejados (folhas). Isso é útil porque permite usar a técnica de "dividir e conquistar". Com base em certos critérios, é possível organizar os dados em grupos de forma que se pode selecionar esses grupos de maneira estruturada, ignorando as partes que não são relevantes. Existem muitos tipos de árvores, cada uma com características específicas para diferentes necessidades.
>
> Uma lista é como uma árvore que cresce em uma única direção, o que significa que não tem a vantagem de excluir itens que não são de interesse. Em uma árvore simples, não é possível que um nó indique para um nível anterior ou que um nó tenha mais de uma conexão para outro nó. A árvore mais comum na computação é a árvore binária, onde cada nó está conectado a no máximo dois outros nós. Os valores maiores ou iguais ao do nó atual vão para um lado, enquanto os menores vão para o outro. Isso permite que, a cada análise, se elimine uma grande parte dos dados a serem considerados. Se a árvore estiver equilibrada, a cada passo elimina-se metade dos dados restantes. Isso significa que, mesmo com bilhões de dados, é possível encontrar o que se quer em poucos passos. Quanto mais dados houver, maior será a eficiência da árvore.
>
> Ele é organizado de forma hierárquica, com os registros armazenados nas folhas da árvore. O índice B-Tree é utilizado para otimizar consultas que envolvem valores de chaves próximas. Além disso, ele é especialmente útil para buscas em intervalos, como “maior que” ou “menor que” uma determinada chave. É um tipo de índice baseado em árvores binárias (chamadas por alguns autores de árvores de pesquisa), contudo possui diferenças importantes. Abaixo é possível ver um exemplo de árvore binária:
>
> As árvores binárias, em seu conceito clássico, não permitem um controle e gerenciamento dos dados. Dessa forma, é possível a árvore pender mais para um lado e no caso extremo a árvore ser uma lista sequencial, fato geralmente relacionado a inserção e exclusão de dados da estrutura sem a execução de algoritmos de balanceamento. Por exemplo, a imagem abaixo demonstra uma árvore desbalanceada, formando "uma quase lista":
>
> Nesse contexto, surgem as árvores B-trees. A árvore B (B-Tree) é uma estrutura de dados balanceada que organiza seus nós, sejam eles galhos ou folhas, em grupos frequentemente chamados de clusters ou páginas. Esse balanceamento garante que a complexidade das operações de leitura e escrita seja O(log2 N) mesmo no pior caso. Isso ocorre porque a árvore mantém poucos níveis e a maioria dos nós tem dois filhos, evitando que a árvore se desequilibre para um lado. A busca e as atualizações em uma árvore B são muito rápidas e mantêm os dados ordenados, ao contrário das estruturas baseadas em hash, que podem oferecer desempenho ligeiramente melhor na maioria dos casos, mas sem manter uma ordem ou classificação dos dados. Além disso, a árvore B facilita a duplicidade de chaves, enquanto as estruturas de hash podem ter dificuldades ou não permitir duplicidades, dependendo da implementação.
>
> Agrupar vários dados em um nó permite buscas mais eficazes, mesmo com tamanhos de dados e números de nós variáveis, além de reduzir a necessidade de rebalanceamento. Essa estrutura também se adapta bem à organização de memória e disco dos computadores, proporcionando melhor localidade para os dados. Embora o rebalanceamento da árvore B, quando necessário, não seja trivial, ele é essencial para manter a eficiência da estrutura. A árvore B pode não ser a mais eficiente em termos de consumo de espaço, mas a perda de espaço costuma ser pequena na maioria das implementações. Uma boa implementação da árvore B tem complexidade logarítmica para inserção em qualquer posição, remoção (individual ou em blocos), atualização (que combina inserção e remoção) e busca individual ou sequencial em qualquer parte da árvore, inclusive de forma reversa. No entanto, ela não costuma manter a ordem de inserção sem técnicas adicionais.
>
> **Em uma estrutura binária simples podemos colocar 1 milhão de nós em no máximo 19 / 20 níveis, portanto mesmo existindo 1 milhão de registros, com no máximo 20 consultas chegamos ao resultado necessário, desde que a árvore esteja devidamente balanceada. Essa característica é possível devido a sua complexidade O(log2 N) (Lembrando que a complexidade nessa situação considera a base logarítmica de base 2).**
>
> Por tudo isto é a estrutura ideal para organizar bancos de dados, principalmente os índices, ainda que a tabela de dados não deixe de ser um índice. Não que ela não tenha defeitos, mas em geral as vantagens desta estrutura compensam as desvantagens, até porque as opções que não as trazem são bem piores. Essencialmente não há como obter melhor resultado. Dá para fazer algumas otimizações para reduzir o número de níveis, porque cada nível certamente é uma leitura em armazenamento de massa que é mais lenta que memória.
>
> **b) Cluster** - RESPOSTA ERRADA - A alternativa pode estar se referindo a índices clusterizados (ou índices de agrupamento, clusterized indexes, clustering indexes, etc). Esse tipo de índice determina a ordem física dos dados em uma tabela com base em uma coluna ou conjunto de colunas. Conforme alguns autores, entre eles Navathe, essa(s) coluna(s) devem ser não-chave, diferenciando do conceito de índices primários. Contudo alguns autores e SGBDs, como o SQL Server, consideram um índice clusterizado um tipo de estrutura baseada na chave primária da tabela. Um índice de cluster clássico, por ser de único nível (não multinível como as árvores), pode ser considerado uma estrutura hash, pois apresenta uma estrutura de chave-valor para os blocos de dados.
>
> **c) Bitmap - RESPOSTA ERRADA - **Índices bitmap são bastante utilizados, mas não estão disponíveis em todos SGBDs. Esse tipo de índice é eficiente para colunas com baixo cardinalidade, ou seja, com poucos valores distintos (como colunas booleanas ou de status). Contudo não são ideais para a maioria dos cenários, especialmente em tabelas com muitas atualizações.
>
> **d) Tabela Hash - RESPOSTA ERRADA -** Índices baseados em hashing são ótimos para buscas de igualdade, contudo podem apresentar certa limitação para buscas por intervalo (como "maior que" ou "menor que"), o que os torna menos versáteis que B-trees. Além disso, é um tipo de índice muito utilizado em bancos de dados baseados em chave-valor in-memory (em memória), como o Redis, que utilizam estruturas hash para oferecer ótimo desempenho.
>
> **e) Árvore binária - RESPOSTA ERRADA -** Árvores binárias são uma estrutura de dados fundamental, conforme descrito na alternativa de LETRA A. Contudo, estruturas em árvores são simples estruturas que não possuem algoritmos avançados que permitem a rápida manipulação e o balanceamento da estrutura. Dessa forma as árvores binárias são uma generalização das B-trees que não suportam operações avançadas sobre os dados.
