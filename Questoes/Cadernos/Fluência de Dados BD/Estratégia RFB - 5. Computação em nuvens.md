---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 966382568
caderno: "Estratégia RFB · 5. Computação em nuvens"
materia: Fluência de Dados BD
questoes: 14
banca: "FGV"
bancas: {"FGV": 14}
ano_min: 2014
ano_max: 2022
fiscal_pct: 29
fonte: "inbox/RFB/Fluencia-Dados/md/5. Computação em nuvens.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 5. Computação em nuvens]]"
---
# Caderno — Estratégia RFB · 5. Computação em nuvens

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/5. Computação em nuvens.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 14. No mapa de headings: 14.

## Modelos de serviço: quem gerencia o quê (8)

### Q1 · #1540306130 · FGV Analista em Tecnologia da Informação - Suporte e Infraestrutura (BANESTES) 2018 · sem resposta

*Banco do Estado do Espírito Santo* · p. 22

Organizações têm buscado diminuir os custos de TI transferindo seus ambientes computacionais, tais como servidores,
máquinas virtuais e bancos de dados, para provedores de computação em nuvem.

A modalidade de computação em nuvem em que o provedor de cloud é responsável por disponibilizar esses ambientes
computacionais, e a organização contratante continua responsável por cuidar de toda configuração, instalação e manutenção
desses ambientes, é denominada:

- **A)** IaaS; ✅
- **B)** PaaS;
- **C)** SaaS;
- **D)** SECaaS;
- **E)** Xen.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos a solução nas alternativas
> A letra A está correta.
> Correto. A IaaS (Infrastructure as a Service) é a modalidade em que o provedor oferece infraestrutura básica como
> servidores, máquinas virtuais, redes e armazenamento, enquanto a organização contratante gerencia o sistema
> operacional, aplicações e configurações;
> A letra B está incorreta.
> Errado. PaaS (Platform as a Service) fornece uma plataforma pronta para desenvolvimento, com menos controle da
> organização sobre o ambiente;
> A letra C está incorreta.
> Errado. SaaS (Software as a Service) oferece softwares prontos para uso, sem necessidade de instalação ou
> manutenção por parte do usuário;
> A letra D está incorreta.
> Errado. SECaaS (Security as a Service) é uma modalidade voltada à oferta de soluções de segurança na nuvem, como
> antivírus e firewalls;
> A letra E está incorreta.
> Errado. Xen é um hipervisor, não uma modalidade de computação em nuvem (Letra A).
> PaaS (Platform as a Service)
> Capacidade oferecida pelo provedor para o desenvolvimento de aplicativos que serão
> executados e disponibilizados na nuvem. A plataforma na nuvem oferece um modelo de
> computação, armazenamento e comunicação para os aplicativos. Em outras palavras, ela
> oferece uma plataforma de alto nível de integração para implementar e testar aplicações na
> nuvem. Exemplo: Google AppEngine e Microsoft Azure.
>
> O usuário  não administra  ou controla a infraestrutura subjacente, incluindo rede, servidores,
> sistemas operacionais ou armazenamento. No entanto, ele controla as aplicações implantadas e
> configurações das aplicações hospedadas nesta infraestrutura. Assim sendo,  PaaS  fornece
> linguagens de programação e ambientes de desenvolvimento para as aplicações,  auxiliando a
> implementação de sistemas de software.
> Vamos entender isso melhor? Saca só! Eu já fui programador, o que significa que eu utilizava
> diversas ferramentas que me auxiliavam no desenvolvimento de software. Como assim? Galera,
> todo software (aplicativo de celular, sistema operacional, etc) é, na verdade, um conjunto de
> códigos escritos por um programador. Para escrever esse código e executá-lo, são necessários
> diversas ferramentas, ambientes, linguagens de programação, entre outros.
> Uma alternativa interessante seria instalar tudo isso em meu computador. No entanto, a nuvem
> permite que eu contrate um serviço que me entrega tudo isso prontinho para ser usado sem
> que eu precise me preocupar em nada com a instalação dessas ferramentas. Em outras
> […]

### Q2 · #1796375605 · FGV Analista Técnico - Tecnologia (MP BA) 2017 · sem resposta

*Ministério Público do Estado da Bahia* · p. 24

Uma organização precisa lançar rapidamente sua própria aplicação, que será desenvolvida em uma linguagem de
programação de domínio público.
Para isso considera adotar um ambiente baseado na nuvem no qual seja possível desenvolver, testar, executar e gerenciar a
aplicação, porém, delegando ao fornecedor da plataforma a responsabilidade de cuidar de toda a configuração necessária
para o uso, como instalação de servidor de aplicação, sistema operacional, certificados, firewalls, e de atualizar e manter a
infraestrutura.

Nesse contexto, o ambiente de computação em nuvem mais adequado é:

- **A)** IaaS;
- **B)** PaaS; ✅
- **C)** SaaS;
- **D)** MaaS;
- **E)** On premises.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Vamos a solução nas alternativas
>
> A letra A está incorreta.
> Errado. IaaS (Infrastructure as a Service) exige que o cliente cuide da instalação de sistema operacional, servidor de
> aplicação e demais configurações;
> A letra B está correta.
> Correto. PaaS (Platform as a Service) fornece um ambiente pronto para o desenvolvimento, teste e execução de
> aplicações, com toda a infraestrutura e configurações gerenciadas pelo provedor, permitindo que o cliente foque
> apenas na aplicação;
> A letra C está incorreta.
> Errado. SaaS (Software as a Service) oferece softwares prontos, sem permitir desenvolvimento personalizado pelo
> cliente;
> A letra D está incorreta.
> Errado. MaaS (Monitoring as a Service) refere-se a serviços de monitoramento, não ao desenvolvimento e execução de
> aplicações;
> A letra E está incorreta.
> Errado. On premises é o modelo tradicional, com toda a infraestrutura mantida localmente pela própria organização,
> sem uso da nuvem (Letra B).
> SaaS (Software as a Service)
> Aplicativos de interesse para uma grande quantidade de clientes passam a ser hospedados na
> nuvem como uma alternativa ao processamento local. Os aplicativos são oferecidos como
> serviços por provedores e acessados pelos clientes por aplicações como navegadores. Todo o
> controle e gerenciamento de rede, sistemas operacionais, servidores e armazenamento é feito
> pelo provedor de serviço. Exemplo: Google Apps, SalesForce, Google Drive, OneDrive, iCloud,
> etc.
> Beleza! Eu não preciso comprar equipamentos, porque eu posso utilizar aqueles que estão na
> nuvem. Eu também não preciso comprar e instalar plataformas de desenvolvimento de software
> porque elas também já estão na nuvem. No entanto, eu ainda preciso o software? Não, hoje em
> dia nem isso é mais necessário. Eu estou escrevendo essa aula no Microsoft Word que está
> instalado na minha máquina, porém eu poderia utilizar o Microsoft Word Online.
> Vejam que maneiro! Os softwares estão virando um serviço que você pode acessar e utilizar
> por meio de um navegador web. Você não precisa se preocupar com a instalação, não precisa
> se preocupar com vírus, nada disso... você só acessa e utiliza! O software fica hospedado em
> um servidor. Dessa forma, não é necessário instalar o aplicativo na máquina local, basta o
> usuário ter um navegador instalado, por exemplo, para acessar o software.
>
> Vamos fazer um resumo bacana sobre os três modelos de serviço que nós vimos até agora!
> Para entender melhor a computação em nuvem, pode-se tentar identificar os papéis
> […]

### Q3 · #4001243840 · FGV Analista de Informática Legislativa - Especialidade Análise de Sistemas (SF) 2022 · sem resposta

*Senado Federal* · p. 68

Nos últimos anos, a adoção de ambientes em nuvem cresceu expressivamente. Modelos de serviço em nuvem facilitam a
criação de soluções tecnológicas modernas de maneiras diferentes.

A seguir, estão listadas algumas características de um desses modelos.

I. O provedor de nuvem fica responsável pelo gerenciamento da infraestrutura de servidores, sistemas operacionais,
atualizações e outras tarefas administrativas.

II. Acessível pela internet por meio do navegador web.

III. Permite equipes de desenvolvimento colaborarem em todo o ciclo de vida de um aplicativo, incluindo codificação,
integração, teste, entrega, implantação e feedback.

As características descritas referem-se a

- **A)** IAC.
- **B)** TaaS.
- **C)** SaaS.
- **D)** IaaS.
- **E)** PaaS. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (I) Essa característica serviria a qualquer modelo de serviço; (II) Essa característica também serviria a qualquer modelo
> de serviço; (III) Essa característica menciona colaboração no ciclo de vida de um aplicativo, desde codificação,
>
> integração, teste, entrega, implantação, etc – todas essas são características de plataformas de desenvolvimento de
> software, logo se referem ao PaaS.
> Gabarito: Letra E
> A letra A está incorreta.
> Errado. IAC (Infrastructure as Code) refere-se a um processo de gerenciamento de infraestrutura por meio de scripts,
> não a um modelo de serviço em nuvem;
> A letra B está incorreta.
> Errado. TaaS (Testing as a Service) está relacionado à realização de testes automatizados em ambientes de nuvem, mas
> não abrange todas as características descritas nos itens;
> A letra C está incorreta.
> Errado. SaaS (Software as a Service) envolve a entrega de software via nuvem, mas não inclui o ciclo completo de
> desenvolvimento e gerenciamento de infraestrutura;
> A letra D está incorreta.
> Errado. IaaS (Infrastructure as a Service) oferece infraestrutura de TI (servidores, redes), mas não cobre diretamente as
> atividades de desenvolvimento e implantação de software mencionadas;
> A letra E está correta.
> Correto. PaaS (Platform as a Service) oferece uma plataforma completa para desenvolvimento, incluindo
> gerenciamento de infraestrutura, sistemas operacionais e ferramentas para colaboração em todo o ciclo de vida de
> desenvolvimento de software.
> Gabarito: Letra E

### Q4 · #4001165283 · FGV Analista de Tecnologia da Informação da Fazenda Estadual (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 69

O desenvolvimento e a disponibilização de serviços na nuvem é uma prática muito comum.
Sobre uma plataforma de streaming de filmes que cobra por assinatura, assinale a opção que indica o modelo de serviço
recebido do provedor de nuvem e o que é entregue pelo desenvolvedor ao usuário final.

- **A)** Recebe SaaS e entrega PaaS.
- **B)** Recebe SaaS e entrega IaaS.
- **C)** Recebe PaaS e entrega SaaS. ✅
- **D)** Recebe PaaS e entrega IaaS.
- **E)** Recebe IaaS e entrega IaaS.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> O provedor de nuvem entrega um PaaS, dado que oferece uma plataforma para hospedagem de um software em
> nuvem. Já o usuário final recebe do desenvolvedor um SaaS, dado que ele recebe um software hospedado em nuvem.
> Em outras palavras, o desenvolvedor recebe um PaaS do provedor de nuvem e entrega um SaaS para o usuário final.
> Gabarito: Letra C

### Q6 · #4001165262 · FGV Analista de Tecnologia da Informação da Fazenda Estadual (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 71

Existem alguns benefícios na adoção de nuvens privadas em relação às nuvens públicas.

Assinale a opção que descreve apenas benefícios de uma nuvem privada.

- **A)** Melhor nível de serviço, em oposição às diversas equipes especializadas que operam nas nuvens públicas.
- **B)** Melhor controle e estabilidade, em oposição ao compartilhamento de recursos inerente às nuvens públicas. ✅
- **C)** Melhor contingenciamento, em oposição às nuvens públicas, que possuem Data Centers distribuídos no mundo todo.
- **D)** Menor custo de administração, em oposição aos altos custos iniciais dos serviços das nuvens públicas.
- **E)** Rápida atualização no menu de serviços, em oposição à escassez de serviços das nuvens públicas.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado. Nuvens privadas realmente possuem melhor nível de serviço, mas nuvens públicas não possuem equipes
> especializadas e, sim, genéricas – quem possui equipes especializadas são as nuvens privadas;
> A letra B está correta.
> Correto. Nuvens privadas apresentam melhor controle e estabilidade, dado que não são compartilhadas com outros
> clientes;
> A letra C está incorreta.
> Errado. Nuvens públicas possuem melhor contingenciamento, dado que os centros de dados são distribuídos em todo
> mundo;
> A letra D está incorreta.
> Errado. Nuvens privadas possuem maior custo de administração, dado que os custos são distribuídos por vários
> clientes;
> A letra E está incorreta.
> Errado. Não há escassez de serviços em nuvens públicas.

### Q7 · #4001165255 · FGV Analista de Tecnologia da Informação da Fazenda Estadual (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 71

O provisionamento de serviços em nuvem divide-se basicamente em: IaaS – Infraestrutura como Serviço, PaaS – Plataforma
como Serviço e SaaS – Software como Serviço.
Assinale a opção que indica o modelo de serviço que dá mais autonomia de gerenciamento do ambiente ao cliente.

- **A)** SaaS, porque o cliente é capaz de gerenciar o sistema operacional do serviço.
- **B)** PaaS, porque o cliente é capaz de gerenciar a virtualização do serviço.
- **C)** IaaS, porque o cliente é capaz de gerenciar o sistema operacional, os dados e a aplicação do serviço. ✅
- **D)** SaaS, porque o cliente é capaz de gerenciar a unidade de armazenamento do serviço.
- **E)** SaaS, porque o cliente é capaz de gerenciar a virtualização do serviço.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Em vermelho, temos aquilo que é gerenciado pelo provedor de nuvem e, em verde, temos aquilo que é gerenciado
> pelo cliente. Note que o IaaS (Infrastructure as a Service) é o modelo que dá mais autonomia ao cliente, que pode
> gerenciar sistema operacional, middleware, ambiente de execução, dados e aplicações.
> Gabarito: Letra C

### Q8 · #4001069471 · FGV Analista Judiciário - Área Apoio Especializado - Suporte em Tecnologia da Informação (TJDFT) 2022 · sem resposta

*Tribunal de Justiça do Distrito Federal e dos Territórios* · p. 72

O órgão XPTO do Poder Judiciário está implementando tecnologia em nuvem para prover serviços para outros órgãos. Os
serviços ofertados consistirão em um ambiente no qual os clientes receberão máquinas virtuais, com suas áreas de
armazenamento definidas (storage) e as interfaces de rede de acordo com os ambientes (produtivos ou não produtivos), nas
quais poderão instalar os sistemas operacionais e suas aplicações para disponibilizarem serviços para seus clientes.

De acordo com a NIST SP 800-145, o modelo de serviço de nuvem implementado pelo órgão XPTO é o:

- **A)** infrastructure as a service; ✅
- **B)** on-demand self-service;
- **C)** software as a service;
- **D)** platform as a service;
- **E)** measured service.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> De acordo com o enunciado, os serviços ofertados consistirão em um ambiente no qual os clientes receberão
> máquinas virtuais, com suas áreas de armazenamento definidas (storage) e as interfaces de rede de acordo com os
> ambientes nas quais poderão instalar os sistemas operacionais e suas aplicações. Vamos lembrar da nossa figurinha
> básica...
>
> Note que é a Infrastructure as a Service (IaaS) que gerencia storage (armazenamento), virtualização (máquinas
> virtuais) que permite aos usuários instalarem seus sistemas operacionais e aplicações. Lembrando que em verde é
> gerenciado pelo usuário e, em vermelho, é gerenciado pela infraestrutura como serviço.
> Gabarito: Letra A

### Q10 · #4001392448 · FGV Analista Judiciário - Analista de Sistemas (TJ RO) 2021 · sem resposta

*Tribunal de Justiça do Estado de Rondônia* · p. 74

João é um cientista de dados que iniciou o processo de estudo dos dados de sua empresa com o objetivo de identificar um
diferencial competitivo diante de seus concorrentes. Como resultado, João decidiu implementar um Big Data e hospedá-lo
em um ambiente de nuvem.

Diante das possibilidades dos serviços, considerando os requisitos de escalabilidade e elasticidade, em caso de aumento de
demanda pontual, aliados à tecnologia de Big Data, a alternativa que melhor descreve o tipo de serviço em nuvem a ser
contratado por João é:

- **A)** infraestrutura como serviço (IaaS), que consiste na entrega de funções de computação, incluindo hardware, redes, armazenamento e espaço de Datacenter com base em um modelo de aluguel;
- **B)** plataforma como serviço (PaaS), que oferece um conjunto consistente de serviços que garantem que os desenvolvedores tenham um modo integrado para a criação de aplicativos em nuvem;
- **C)** software como serviço (SaaS), que consiste em um aplicativo de negócios criado e hospedado por um provedor em um modelo de múltiplos usuários;
- **D)** dados como serviço (DaaS), que é um serviço independente de plataforma que permite conexão à nuvem para armazenar e recuperar informações; ✅
- **E)** infraestrutura como código (IaC), que consiste em uma abordagem baseada na agilidade para entregar uma infraestrutura de forma muito mais rápida, com uma codificação objetiva e simples.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Se João deseja hospedar um Big Data para poder realizar consultas e identificar diferenciais competitivos que o
> ajudem na tomada de decisão, então ele precisa contratar um DaaS (Data as a Service). Dessa forma, ele poderá
> utilizar diversos recursos de armazenamento, processamento, recuperação e análise de dados.
> Gabarito: Letra D

## Definição NIST e características essenciais (2)

### Q5 · #4001165274 · FGV Analista de Tecnologia da Informação da Fazenda Estadual (SEFAZ AM) 2022 · sem resposta

*Secretaria de Estado da Fazenda do Amazonas* · p. 70

Assinale a opção que denota apenas elementos que tornaram possível a evolução de serviços em nuvem.

- **A)** Virtualização, Internet, computação escalável. ✅
- **B)** Bancos de dados, Internet, computação escalável.
- **C)** Bancos de dados virtuais, Internet, computação escalável.
- **D)** Internet das Coisas, virtualização, computação escalável.
- **E)** Sistemas de ERP, virtualização, computação escalável.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está correta.
> Correto, todos esses tornaram possível a evolução de serviços em nuvem;
> A letra B está incorreta.
> Errado, não há nenhuma relação direta com bancos de dados;
> A letra C está incorreta.
> Errado, não há nenhuma relação direta com bancos de dados virtuais;
> A letra D está incorreta.
> Errado, não há nenhuma relação direta com Internet das Coisas;
> A letra E está incorreta.
> Errado, não há nenhuma relação direta com Sistemas de ERP.

### Q14 · #2379527236 · FGV Oficial Administrativo (Pref Osasco/SP) 2014 · sem resposta

*Prefeitura de Osasco (SP)* · p. 78

Uma nova tendência surgida nos últimos anos é a “computação em nuvem”. Observe as seguintes afirmativas sobre o uso de
aplicativos por meio dessa modalidade.
I. Permite o uso de computadores locais com configurações de hardware mais simples e econômicas.
II. Permite acesso aos aplicativos por meio de outros computadores.
III. Não requer instalações de software sofisticadas nos computadores de onde é feito o acesso.
IV. O gerenciamento de pastas e arquivos dos aplicativos fica bastante simplificado.
V. Não requer o uso de senhas de acesso.
NÃO está correta a afirmativa:

- **A)** I;
- **B)** II;
- **C)** III;
- **D)** IV;
- **E)** V. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (I) Correto, uma vez que a maioria dos recursos serão disponibilizados pela nuvem, não é necessário ter computadores
> locais com configurações de hardware potentes e caras; (II) Correto, é realmente possível acessar aplicativos por meio
> de diversos computadores, uma vez que o acesso é feito via navegador web; (III) Correto, uma vez que é necessário
> apenas um simples navegador web; (IV) Correto, trata-se de um gerenciamento simples; (V) Errado, é requerido – sim
> – o uso de senhas para que um usuário autorizado se autentique e acesse a nuvem.
> Gabarito: Letra E
> Referências e links deste capítulo
> 1
> 2
> 3
> 4
> 5
> 6
> http://www.instagram.com/professordiegocarvalho
> Também chamado de Centro de Dados (
> Por vezes, é traduzido como Ampla Disponibilidade ou Acesso à Rede Ubíqua.
>  O Sistema Operacional possui uma particularidade: na teoria, ele é considerado como
> parte das responsabilidades do PaaS; na prática, ele é considerado como parte das
> responsabilidades do IaaS (em prova, vale mais a teoria do que a prática).
> http://iCloud.com
> http://www.instagram.com/professordiegocarvalho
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

## Armazenamento em nuvem e ferramentas colaborativas (4)

### Q9 · #4001033524 · FGV Assistente de Informática (MP GO) 2022 · sem resposta

*Ministério Público do Estado de Goiás* · p. 73

Júlia e seus colegas de faculdade estão fazendo um trabalho em grupo e decidiram compartilhar seus arquivos de imagens e
texto na nuvem de modo que cada integrante do grupo possa ver e acessar as atualizações dos outros pela Internet.

Para compartilhar na nuvem os arquivos do trabalho com os colegas do grupo, Júlia deve usar o

- **A)** Dropbox. ✅
- **B)** Pendrive.
- **C)** Mozilla Thunderbird.
- **D)** Windows Explorer.
- **E)** Infraestrutura como Serviço (IaaS).

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está correta.
> Correto, essa é uma das ferramentas mais famosas de compartilhamento em nuvem do mercado;
> A letra B está incorreta.
> Errado, pendrive é um dispositivo de memória flash que permite armazenar arquivos localmente;
> A letra C está incorreta.
> Errado, Mozilla Thunderbird é um software gerenciador de correio eletrônico;
> A letra D está incorreta.
> Errado, Windows Explorer é o gerenciador de arquivos e pastas do Microsoft Windows;
> A letra E está incorreta.
> Errado, IaaS é um modelo de computação em nuvem que fornece recursos de rede, armazenamento, servidores,
> virtualização, entre outros.

### Q11 · #1174401248 · FGV Técnico Legislativo (CM Caruaru/PE) 2015 · sem resposta

*Câmara Municipal de Caruaru (PE)* · p. 75

A computação em nuvem objetiva a utilização de servidores remotos, acessados por meio da Internet, para a realização de
processos computacionais, que antes eram dependentes do hardware de cada usuário.

De modo geral, a computação em nuvem pode ser dividida em duas categorias, caracterizadas a seguir:

I. o processamento de dados está associado a programas que são acessados nos servidores centrais e é, ainda, a forma menos
utilizada de computação em nuvem. Com as ferramentas disponíveis, é possível editar textos, planilhas, apresentações,
tabelas, gráficos e outros documentos sem precisar ter um programa instalado no seu computador; porém, isso traz a

necessidade de ter um navegador e uma conexão à Internet. Os documentos ficam armazenados “em nuvem”, podendo-se
editar um documento no computador pessoal, ou até mesmo por meio de um celular, sem precisar de dispositivos como o
pendrive, por exemplo.

II. o armazenamento de dados é a forma mais utilizada pelos usuários da Internet. Os primeiros serviços de armazenamento
de dados estavam ligados aos servidores online de e-mails. Há necessidade de o usuário criar uma conta em algum servidor e
enviar os seus arquivos. Isso significa que esse usuário precisa identificar quais servidores armazenam o tipo de arquivo que
ele pretende salvar, além de avaliar se o servidor oferece a capacidade de armazenamento de que precisa. A forma de envio
dos arquivos, assim como o tipo de arquivo a ser armazenado, varia de acordo com o conjunto de serviços oferecidos por
cada servidor remoto.

Nesse contexto, dois exemplos de recursos que suportam a computação em nuvem são

- **A)** DataStore e GoogleDocs.
- **B)** DropBox e DataStore.
- **C)** iCloud e DropBox. ✅
- **D)** Thunderbird e iCloud.
- **E)** GoogleDocs e Thunderbird.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado, desconheço ferramenta chamada DataStore;
> A letra B está incorreta.
> Errado, desconheço ferramenta chamada DataStore
> A letra C está correta.
>  Correto, ambas são ferramentas de computação em nuvem;
> A letra D está incorreta.
> Errado, Thunderbird é um cliente de correio eletrônico;
> A letra E está incorreta.
>
> Errado, Thunderbird é um cliente de correio eletrônico
> #VamosPraticar#
> 10.(FGV / DPE-MT – 2015)
> A respeito do armazenamento de dados na nuvem, analise as afirmativas a seguir.
> I. A principal função da nuvem é o armazenamento de dados.
> II. A robustez da conexão à Internet é essencial para o uso da nuvem.
> III. Uma nuvem descartável é indicada para projetos que são realizados uma única vez.
> Assinale:
> a) se somente a afirmativa I estiver correta.
> b) se somente a afirmativa II estiver correta.
> c) se somente a afirmativa III estiver correta.
> d) se somente as afirmativas I e II estiverem corretas.
> e) se somente as afirmativas II e III estiverem corretas.
> Comentários:
> (I) Errado, a principal função de uma nuvem é fornecer serviços sob demanda acessíveis,
> escaláveis, etc; (II) Correto, é realmente necessário ter uma conexão estável de internet; (III)
> Correto, de acordo com a banca. No entanto, acredito ser uma grande viagem... nunca ouvi
> falar em uma nuvem descartável e não acho que esse item faça qualquer sentido lógico.
> #VamosPraticar#

### Q12 · #4001385757 · FGV Assistente Técnico (SEDUC AM) 2014 · sem resposta

*Secretaria de Estado de Educação do Amazonas* · p. 77

Cloud Computing ou Computação em Nuvem é uma tecnologia que permite acesso remoto a softwares e a arquivos de
documentos, músicas, jogos, fotos, vídeos e serviços por meio da Internet. O sistema permite rodar aplicativos e utilitários em
nuvem e guardar os dados do usuário, dispensando o disco rígido do computador.

Assinale a opção que indica três exemplos de serviços atualmente disponíveis de computação em nuvem.

- **A)** Dropbox, iCloud e Android
- **B)** Ubuntu, SkyDrive e Dropbox
- **C)** iCloud, Android e Ubuntu
- **D)** SkyDrive, Dropbox e iCloud ✅
- **E)** Android, Ubuntu e SkyDrive

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> A letra A está incorreta.
> Errado, Android é um sistema operacional móvel;
> A letra B está incorreta.
> Errado, Ubuntu é uma distribuição Linux;
> A letra C está incorreta.
> Errado, Android é um sistema operacional móvel;
> A letra D está correta.
> Correto, todos eles são serviços de computação em nuvem;
> A letra E está incorreta.
> Errado, Android é um sistema operacional móvel e Ubuntu é uma distribuição Linux.

### Q13 · #7352358069 · FGV DPE-MT 2015 · sem resposta

*DPE-MT* · p. 77

A respeito do armazenamento de dados na nuvem, analise as afirmativas a seguir.
I. A principal função da nuvem é o armazenamento de dados.
II. A robustez da conexão à Internet é essencial para o uso da nuvem.
III. Uma nuvem descartável é indicada para projetos que são realizados uma única vez.
Assinale:

- **A)** se somente a afirmativa I estiver correta.
- **B)** se somente a afirmativa II estiver correta.
- **C)** se somente a afirmativa III estiver correta.
- **D)** se somente as afirmativas I e II estiverem corretas. ✅
- **E)** se somente as afirmativas II e III estiverem corretas.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> (I) Errado, a principal função de uma nuvem é fornecer serviços sob demanda acessíveis,
> escaláveis, etc; (II) Correto, é realmente necessário ter uma conexão estável de internet; (III)
> Correto, de acordo com a banca. No entanto, acredito ser uma grande viagem... nunca ouvi
> falar em uma nuvem descartável e não acho que esse item faça qualquer sentido lógico.
> Questão
> 4001385757
> 2014
> FGV
> Secretaria de Estado de Educação do Amazonas
> Assistente Técnico (SEDUC AM)
> Cloud Computing ou Computação em Nuvem é uma tecnologia que permite acesso remoto a softwares e a arquivos de
> documentos, músicas, jogos, fotos, vídeos e serviços por meio da Internet. O sistema permite rodar aplicativos e utilitários em
> nuvem e guardar os dados do usuário, dispensando o disco rígido do computador.
>
> Assinale a opção que indica três exemplos de serviços atualmente disponíveis de computação em nuvem.
> A)
> Dropbox, iCloud e Android
>
> B)
> Ubuntu, SkyDrive e Dropbox
> C)
> iCloud, Android e Ubuntu
> D)
> SkyDrive, Dropbox e iCloud
> E)
> Android, Ubuntu e SkyDrive
> Solução:

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados BD#Modelos de serviço: quem gerencia o quê]] | #1540306130 | página |
| 2 | [[P2 - Fluência de Dados BD#Modelos de serviço: quem gerencia o quê]] | #1796375605 | página |
| 3 | [[P2 - Fluência de Dados BD#Modelos de serviço: quem gerencia o quê]] | #4001243840 | página |
| 4 | [[P2 - Fluência de Dados BD#Modelos de serviço: quem gerencia o quê]] | #4001165283 | página |
| 5 | [[P2 - Fluência de Dados BD#Definição NIST e características essenciais]] | #4001165274 | página |
| 6 | [[P2 - Fluência de Dados BD#Modelos de serviço: quem gerencia o quê]] | #4001165262 | página |
| 7 | [[P2 - Fluência de Dados BD#Modelos de serviço: quem gerencia o quê]] | #4001165255 | página |
| 8 | [[P2 - Fluência de Dados BD#Modelos de serviço: quem gerencia o quê]] | #4001069471 | página |
| 9 | [[P2 - Fluência de Dados BD#Armazenamento em nuvem e ferramentas colaborativas]] | #4001033524 | página |
| 10 | [[P2 - Fluência de Dados BD#Modelos de serviço: quem gerencia o quê]] | #4001392448 | página |
| 11 | [[P2 - Fluência de Dados BD#Armazenamento em nuvem e ferramentas colaborativas]] | #1174401248 | página |
| 12 | [[P2 - Fluência de Dados BD#Armazenamento em nuvem e ferramentas colaborativas]] | #4001385757 | página |
| 13 | [[P2 - Fluência de Dados BD#Armazenamento em nuvem e ferramentas colaborativas]] | #7352358069 | página |
| 14 | [[P2 - Fluência de Dados BD#Definição NIST e características essenciais]] | #2379527236 | página |
