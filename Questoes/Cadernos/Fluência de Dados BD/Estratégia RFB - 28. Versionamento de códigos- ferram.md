---
tipo: caderno-estrategia
data: 2026-12-13
idCaderno: 946128813
caderno: "Estratégia RFB · 28. Versionamento de códigos- ferram"
materia: Fluência de Dados BD
questoes: 13
banca: "FGV"
bancas: {"FGV": 13}
ano_min: 2022
ano_max: 2024
fiscal_pct: 15
fonte: "inbox/RFB/Fluencia-Dados/md/28. Versionamento de códigos- ferram.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 28. Versionamento de códigos- ferram]]"
---
# Caderno — Estratégia RFB · 28. Versionamento de códigos- ferram

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/28. Versionamento de códigos- ferram.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 13. No mapa de headings: 12.

## Git: estados, comandos, branches e reversão (8)

### Q1 · #4001301594 · FGV Auditor Fiscal da Receita Estadual - Tecnologia da Informação (SEFAZ MG) 2023 · sem resposta

*Secretaria de Estado da Fazenda de Minas Gerais* · p. 16

O comando git que deve ser usado para descartar commits que foram feitos apenas localmente e traz o repositório local para
o estado do último push do repositório remoto é o

- **A)** git reset. ✅
- **B)** git revert.
- **C)** git clean.
- **D)** git stash.
- **E)** git discard. 28. Versionamento de códigos ferramentas e comandos

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Quando queremos destacar commits locais e retornar a um estado anterior, o comando aplicado é o git reset.
> (Gabarito: Letra A)
> Cherry Pick
> O cherry-pick é usado para pegar um commit específico e aplicá-lo em uma outra branch
> diferente. Podemos, com isso, mover um commit de uma branch para outra, fazendo uma
> movimentação dinâmica.
> Isso é útil, por exemplo, quando criamos uma branch nova para correção de bug. Após
> implementarmos todas as necessidades, podemos jogar essa correção para dentro do branch
> principal, incorporando-o a eventuais mudanças que ocorreram no main.
> A sintaxe do comando é:
> Aqui, temos de estar na branch que queremos adicionar o commit, e no <commit-hash>
> passamos o hash do commit que queremos que se incorpore à branch atual.
> Por exemplo, imagine a situação abaixo:
> Podemos implementar C4 no commit C6. Para isso, basta garantirmos que  ponteiro está
> apontando para o branch que queremos implementar e usar o comando:
> Comandos Avançados
> git cherry-pick <commit-hash>
> 28. Versionamento de códigos ferramentas e comandos
>
> Com isso, criaremos o um novo commit dentro do branch onde implementamos o comando.
> #VamosPraticar#
> (FUNDATEC/IFC/2023) Em relação ao comando “cherry-pick” da ferramenta de
> versionamento GIT, analise as assertivas abaixo, assinalando V, se verdadeiras, ou F, se
> falsas:
> ( ) Realiza o clone de um repositório.
> ( ) Permite selecionar commits específicos para trazer a sua branch desejada.
> ( ) Pode causar commits duplicados.
> ( ) Libera a edição do hash de um commit.
> A ordem correta de preenchimento dos parênteses, de cima para baixo, é:
> a. V – V – F – V.
> b. F – V – V – F.
> c. F – V – F – F.
> d. F – V – V – V.
> e. V – F – V – F.
> Comentários:
> Vamos lá, analisar cada afirmativa.
> ( ) Realiza o clone de um repositório.
> FALSO. Não temos essa funcionalidade com o cherry-pick. O clone é feito a partir do
> comando git clone.
> ( ) Permite selecionar commits específicos para trazer a sua branch desejada.
> VERDADEIRO. Podemos selecionar um ou mais commits específicos e trazê-los para a
> branch que desejarmos.
> ( ) Pode causar commits duplicados.
> 28. Versionamento de códigos ferramentas e comandos
>
> VERDADEIRO. Esse é um dos pontos negativos do cherry-pick, que podem aumentar o
> tamanho do repositório.
> ( ) Libera a edição do hash de um commit.
> FALSO. O hash é o identificador único de um commit – não temos como alterá-lo a
> partir do cherry-pick.
> Portanto, temos F – V – V – F. (Gabarito: Letra B)
> #VamosPraticar#
> Trabalhando com Repositórios Remotos
> […]

### Q2 · #4001245803 · FGV Analista Judiciário - Área Administrativa - Tecnologia da Informação (Poder Judiciário da União) 2022 · sem resposta

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 21

O comando que pode ser executado na ferramenta de versionamento Git para exibir a lista dos arquivos alterados no
diretório de trabalho local é

- **A)** git fetch
- **B)** git gc
- **C)** git status ✅
- **D)** git prune
- **E)** git remote

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> Questão tranquila – para exibirmos a lista de arquivos alterados no repositório local, precisamos verificar o estado
> deles. Dessa forma, rodamos o comando git status. (Gabarito: Letra C)
> Bisect
> O  git bisect  é um comando focado em encontrar commits específicos que tenham introduzido
> determinado bug no projeto. Ele usa uma busca binária para localizar o commit responsável,
> reduzindo – e muito – o número de verificações necessárias para localizar o erro.
> Como é um comando interativo, ele funciona de uma forma um pouco diferente:
> Iniciamos o bisect com o comando  git bisect start ;
> Apontamos para um commit ruim, com bugs, com  git bisect bad <nome> ;
> Apontamos para um commit bom, sem bugs, com  git bisect good <nome> ;
> O Git apresentará resultados, e você informa a ele se o commit é o responsável por
> introduzir o bug
> Finalizamos o comando com  git bisect reset ;
> Um exmplo:

### Q3 · #4001888337 · FGV Analista Legislativo - Informática Legislativa (CD) 2023 · sem resposta

*Câmara dos Deputados* · p. 22

Marcos trabalha em uma equipe de desenvolvimento de software  que utiliza o Git como plataforma de gestão de
configuração.
Um membro da equipe, no entanto, fez um commit que  introduziu, de maneira não intencional, um código
com comportamento errático.
Assinale a opção que indica o comando do Git que Marcos  utilizou para fazer uma pesquisa binária para descobrir
qual commit, no histórico do seu projeto, introduziu esse problema.

- **A)** bisect. ✅
- **B)** fetch. 28. Versionamento de códigos ferramentas e comandos
- **C)** find.
- **D)** locate.
- **E)** rebase.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> O comando usado para fazer uma busca binária e encontrar um bug nos commits é chamado de git bisect. (Gabarito:
> Letra A)
> Grep
> Assim como em várias outras ferramentas de CLI, o git grep funciona pesquisando algum
> arquivo específico no repositório Git. Ele funciona de forma similar ao grep do Unix, mas
> adaptado para o ambiente do Git.
> A sintaxe básica é simples:
> Dentro as opções, podemos definir:
> -i ou --ignore-case  → ignora diferença entre maiúsculas e minúsculas
> -w ou --word-regexp → procura apenas por palavras inteiras que correspondam ao padrão
> -e ou --extended-regexp → permite usar expressões regulares estendidas
> --all-match → exibe apenas arquivos que correspondam a todos os padrões
> Digamos que foi incluído um arquivo que trocou a palavra “length” por “lenght” (um erro bem
> comum, diga-se de passagem rs). Podemos pesquisar a palavra errada com o grep da seguinte
> forma:
> Stash
> git grep [opções] <padrão>
> 28. Versionamento de códigos ferramentas e comandos
>
> Usamos o comando  git stash  para armazenar temporariamente as alterações locais que ainda
> não foram commitadas, permitindo que você as remova da sua área de trabalho sem perder
> alterações. Isso é útil quando você precisa alternar entre tarefas e não pode ficar esperando o
> commit.
> A sintaxe base é:
> Dentre as opções, temos:
> list → lista todas as stashes armazenadas
> apply → aplica a última stash armazenada
> pop → aplica a última stash armazenada e a remova da lista de stashes
> drop → remove uma stash específica da lista
> clear → limpa todas as stashes armazenadas

### Q4 · #4001424555 · FGV Analista Judiciário - Área Administrativa - Especialidade: Análise de Sistemas - Web Designer (TJ SE) 2023 · sem resposta

*Tribunal de Justiça do Estado de Sergipe* · p. 29

Carlos está resolvendo um conflito de merge em um projeto que utiliza a ferramenta de versionamento Git. A fim de elucidar
o conflito, Carlos recorreu ao comando git capaz de exibir cada linha de um determinado arquivo junto a informações do
último commit que modificou a linha, incluindo o autor do commit.

Carlos recorreu ao comando git:

- **A)** log;
- **B)** tag;
- **C)** diff;
- **D)** stash;
- **E)** blame. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> O comando responsável por mostrar quem modificou cada linha de um código, usado para apontar o “culpado”,
> digamos assim, é o git blame. (Gabarito: Letra E)

### Q6 · #4001574578 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade: Tecnologia da Informação - Desenvolvimento de 2024 · sem resposta

*Tribunal de Justiça do Estado do Amapá* · p. 39

A analista Cátia criou o branch tarefa10 em um repositório Git local. Logo após, Cátia alternou o branch de trabalho atual
para o branch recém-criado, tarefa10. Estando no branch local tarefa10, Cátia precisou renomear o branch para t10_concluida,
com um único comando da ferramenta git.

Para renomear o branch de trabalho atual com um único comando, Cátia executou no repositório Git local o comando do
git:

- **A)** mv t10_concluida;
- **B)** reset t10_concluida;
- **C)** rebase t10_concluida;
- **D)** branch -m t10_concluida; ✅
- **E)** checkout -b t10_concluida.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> O comando correto é o git branch -m t10_concluida. Ele é a maneira correta de renomear o branch atual no Git. Ele
> renomeia o branch sem alterar seu conteúdo ou histórico. Como o enunciado exige renomear o branch atual com um
> único comando, essa alternativa é a correta.
> Gabarito: Letra D

### Q7 · #4001379328 · FGV Analista - Perfil Tecnológico (BB) 2023 · sem resposta

*BB Tecnologia e Serviços* · p. 39

GIT é uma ferramenta utilizada para fazer controles de versões de projetos e seus arquivos.
Assinale a opção que apresenta os três possíveis estados em que os arquivos recém-criados ainda não foram submetidos a
um snapshot.
28. Versionamento de códigos ferramentas e comandos

- **A)** commited, saved e shared.
- **B)** commited, modified e staged. ✅
- **C)** consolidated, shared e logged.
- **D)** consolidated, persisted e shared.
- **E)** consolidated, confirmed e logged.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Temos três estados nos arquivos:
>
> Modified – arquivos foram modificados, e ainda não adicionados à staging area
>
> Staged – arquivos foram adicionados à staging area, por meio do comando git add
>
> Commited – alterações foram confirmadas e incorporadas ao repositório
>
> Portanto, correta a letra B.
> Gabarito: Letra B

### Q8 · #4001094088 · FGV Técnico Judiciário - Informática (TJ TO) 2022 · sem resposta

*Tribunal de Justiça do Estado do Tocantins* · p. 47

O técnico em informática José está desenvolvendo o software TJTOPlugin com o apoio da ferramenta de versionamento Git.
José criou o branch local pluginConnector e efetuou alguns commits neste branch, mas não replicou os commits em um
repositório remoto.

A fim de replicar os commits e criar o branch pluginConnector no repositório remoto origin, utilizando um único comando
no terminal de comandos do sistema operacional, José deve executar o comando git com os argumentos:

- **A)** mv pluginConnector origin;
- **B)** diff pluginConnector origin;
- **C)** merge origin/pluginConnector;
- **D)** push origin pluginConnector; ✅
- **E)** remote add origin pluginConnector.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> Para replicarmos o que criamos localmente no repositório remoto, precisamos “empurrar” o conteúdo para ele – para
> isso, usamos o comando push. O comando completo ficará git push origin pluginConnector
>
> Gabarito: Letra D

### Q9 · #4001247769 · FGV Técnico Judiciário - Área Apoio Especializado - Especialidade: Tecnologia da Informação (Poder Judiciário da 2022 · sem resposta

*Tribunal Regional do Trabalho do Maranhão (16ª Região)* · p. 48

Na ferramenta de versionamento Git, um branch de nome feature_n é criado ao executar o comando

- **A)** git commit -m feature_n
- **B)** git checkout -b feature_n ✅
- **C)** git remote -v feature_n
- **D)** git push origin feature_n
- **E)** git tag 1.1.0 feature_n

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> Para criar um branch, usualmente usamos o comando git branch feature_n. Alternativamente, podemos dar um
> checkout e, no mesmo comando, criar um branch, com o comando git checkout-b feature_n. A direita -b vem de --
> build, ou construir.
> Gabarito: Letra B

## GitFlow, Trunk-Based Development e GitHub (1)

### Q5 · #4001243988 · FGV Analista de Informática Legislativa - Especialidade Análise de Sistemas (SF) 2022 · sem resposta

*Senado Federal* · p. 31

O gitflow é recomendado para projetos que utilizam versionamento semântico.
Assim sendo, ele propõe o uso dos branches master e develop para linha contínua de projeto, além de branches de suporte,
que são do tipo

- **A)** feature, hotfix ou release. ✅
- **B)** feature, test ou release.
- **C)** implement, fix ou release.
- **D)** hotfix, fix ou release.
- **E)** release, package ou test.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> O GitFlow propõe, além das branches master e develop, 3 branches de suporte – feature, hotfix e release. Portanto,
> correta a letra A. (Gabarito: Letra A)
> Trunk-based development
> Trunk-based Development (TBD) é uma estratégia de ramificação em que todos os
> desenvolvedores trabalham em uma única branch principal (chamada de trunk, main ou master).
> A ideia central é simples: em vez de criar branches de longa duração como no Git Flow, os
> desenvolvedores fazem commits frequentes e pequenos diretamente na branch principal —
> ou criam branches de curtíssima duração (geralmente com vida útil de poucas horas a, no
> máximo, um ou dois dias).
> "Mas professor, e se o código quebrar?" Excelente pergunta! Inclusive, para quem está
> acostumado com o Git Flow, a premissa do Trunk-based development parece ser um antipadrão
> de programação.
> No TBD, a premissa é que o código na branch principal deve estar sempre em estado
> implantável (deployable). Para garantir isso, o modelo se apoia fortemente em práticas de
> integração contínua (CI) e entrega contínua (CD), com testes automatizados rodando a cada
> commit.
> As principais características do Trunk-based development são:
> Olhe só: as feature flags (ou feature toggles) são um conceito-chave aqui. Em vez de manter
> uma funcionalidade em desenvolvimento isolada em uma branch separada (como a feature
> branch do Git Flow), o código é integrado na branch principal mesmo que incompleto, mas fica
> desativado por uma flag de configuração. Quando a funcionalidade estiver pronta, basta ativar a
> flag — sem precisar fazer merge de uma branch de longa duração.
> Característica
> Descrição
> Branch principal única Todo o trabalho converge para o trunk (main/master)
> Branches de curta duração Quando existem, duram horas ou poucos dias — nunca semanas
> Commits pequenos e
> frequentes
> Cada commit representa uma mudança incremental e testável
> Integração contínua
> obrigatória
> Testes automatizados validam cada integração
> Feature flags Funcionalidades incompletas são ocultadas por flags em vez de
> isoladas em branches
> 28. Versionamento de códigos ferramentas e comandos
>
> Git Flow vs. Trunk-based development
> É interessante contrastar o Trunk-based development com o Git Flow, pois eles são opostos em
> diversos aspectos: enquanto o Git Flow usa múltiplas branches de longa duração, o TBD
> concentra tudo na branch principal.
> Empresas como Google, Facebook e Netflix adotam variações do Trunk-based development
> […]

## GitLab CI/CD: pipeline, executores, artifacts × cache e merge (3)

### Q10 · #4001784099 · FGV Técnico Judiciário - Área Apoio Especializado - Desenvolvimento de Sistemas de Informação (Poder Judiciário 2024 · sem resposta

*Tribunal Regional Federal (1ª Região)* · p. 57

Considere o seguinte arquivo .gitlab-ci.yml, que define um pipeline no GitLab CI/CD:
O pipeline do GitLab CI/CD descrito acima:

- **A)** não será executado, pois um job não pode ter o mesmo nome de um stage;
- **B)** não será executado, pois a palavra-chave workflow é inválida;
- **C)** será executado apenas no clique do botão Run Pipeline na interface do GitLab e nos eventos de push de branches ou de tags; ✅
- **D)** será executado apenas nos acionamentos via API do GitLab, e nos eventos de push de branches, mas não nos de tags;
- **E)** será executado apenas nos acionamentos via WebHooks registrados no GitLab, e nos eventos de push de branches, mas não nos de tags.

Gabarito: **C**

> [!quote]- Comentário do professor (Estratégia)
> O trecho workflow → rules contém as seguintes regras:
>
> rules:
> 28. Versionamento de códigos ferramentas e comandos
>
>
> if: $CI_PIPELINE_SOURCE == "web"
>
> if: $CI_PIPELINE_SOURCE == "push"
>
> Isso significa que o pipeline será executado quando a origem do pipeline for:
>
> "web" → quando acionado manualmente pelo botão "Run Pipeline" na interface do GitLab.
>
> "push" → quando um push é realizado (pode ser para branches ou tags).
> Portanto, correta a letra C. (Gabarito: Letra C)
> Também é possível que sejam definidas dependências entre diferentes jobs, com a diretiva
> needs. O comportamento padrão é a leitura sequencial das instruções do YAML, mas essa
> diretiva permite que alteremos a execução para que dependências sejam executadas antes do
> seu respectivo estágio começar, ou após a execução de um job anterior.
> Também temos outras diretivas importantes que ajudam a configurar os jobs. Vamos reunir
> todas numa tabela-resumo.
> 28. Versionamento de códigos ferramentas e comandos
>
> Scripts
> Os scripts definem os comandos que serão executados em um ambiente de CI/CD, como
> compilação, testes, deploys e outras tarefas automatizadas. No arquivo .gitlab-ci.yml, cada job
> pode conter um bloco script, onde os comandos são escritos da mesma forma que seriam
> executados em um terminal.
> Runners
> Diretiva
> Descrição
> parallel
> Permite executar múltiplas instâncias de um mesmo job simultaneamente,
> delimitando um limite máximo para instâncias concorrentes.
> only
> Define as condições em que um job deve ser executado com base na branch, tags
> ou eventos do pipeline.
> except
> Define as condições em que um job não deve ser executado, evitando rodar em
> branches ou eventos específicos.
> rules
> Substitui only e except, permitindo definir regras mais flexíveis para a execução de
> jobs, baseadas em expressões condicionais.
> needs
> Define dependências entre jobs, permitindo que um job seja executado antes do
> estágio ao qual pertence, se necessário.
> retry
> Especifica o número de vezes que um job pode ser reexecutado automaticamente
> em caso de falha.
> allow_failure Permite que um job falhe sem interromper o pipeline, útil para verificações
> opcionais como linting ou testes experimentais.
> when
> Controla o momento da execução do job. Pode ser configurado como on_success,
> on_failure, always, manual, entre outros.
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> 28. Versionamento de códigos ferramentas e comandos
>
> Os runners são responsáveis por executar os jobs definidos nos pipelines. Eles atuam como
> […]

### Q11 · #4001789969 · FGV Analista Judiciário - Área Apoio Especializado - Especialidade: Tecnologia da Informação (Poder Judiciário da 2024 · sem resposta

*Tribunal Regional Federal (1ª Região)* · p. 61

O analista Maicon deve configurar um novo runner, chamado RunM, no GitLab CI/CD do TRF1. Os jobs executados no
RunM devem ser capazes de interagir de forma plena com um dispositivo externo conectado fisicamente ao host do runner.
O escalonamento do RunM pelo GitLab deve ser fixo, e não automático. Maicon deve escolher o executor de runner do
GitLab que exige a menor quantidade de customização necessária para a execução de RunM.

O executor de runner que Maicon deve escolher é:

- **A)** shell; ✅
- **B)** docker;
- **C)** parallels;
- **D)** instance;
- **E)** virtualbox.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Maicon precisa configurar um runner no GitLab CI/CD que interaja plenamente com um dispositivo externo
> conectado fisicamente ao host. Além disso, o escalonamento deve ser fixo, e não automático, e a solução escolhida
> deve exigir o mínimo de customização possível.
>
> Vamos analisar as alternativas considerando os requisitos:
> A letra A está correta.
> Certo. O executor shell é a melhor opção, pois executa os jobs diretamente no sistema operacional do host, sem
> isolamento adicional. Isso permite acesso direto a dispositivos conectados fisicamente, sem necessidade de
> configuração extra.
> A letra B está incorreta.
> Errado. O executor docker executa jobs em contêineres isolados, o que dificulta a interação direta com dispositivos
> externos conectados ao host.
> A letra C está incorreta.
> Errado. O executor parallels é utilizado para rodar máquinas virtuais macOS dentro do ambiente do runner, não sendo
> adequado para interação direta com hardware externo.
> A letra D está incorreta.
> Errado. O executor instance não é uma opção válida no GitLab CI/CD.
> A letra E está incorreta.
> 28. Versionamento de códigos ferramentas e comandos
>
> Errado. O executor virtualbox roda jobs dentro de máquinas virtuais, o que cria uma camada de isolamento que
> dificulta o acesso direto a dispositivos externos conectados ao host.
> Variables
> As variáveis, ou variables, permitem armazenar valores configuráveis, como credenciais,
> configurações de ambiente e parâmetros personalizados para os jobs. No GitLab CI/CD, as
> variáveis podem ser definidas de diferentes formas e acessadas diretamente nos scripts do
> .gitlab-ci.yml.
> Temos alguns tipos diferentes de variáveis, e diferentes locais onde elas são configuradas. As
> variáveis do arquivo de configuração, que são declaradas diretamente no .gitlab-ci.yml para
> cada pipeline, se tornam globais para cada pipeline.
> Temos também variáveis de ambiente do GitLab, que são um conjunto de variáveis pré-
> definidas, que podem ser usadas diretamente dentro dos scripts. Alguns exemplos incluem:
> Artifacts
> Variável
> Descrição
> $CI_COMMIT_SHA
> Hash do commit que acionou o pipeline.
> $CI_COMMIT_BRANCH
> Nome da branch do commit atual.
> $CI_PIPELINE_ID
> ID único do pipeline atual.
> $CI_JOB_ID
> ID do job em execução.
> $CI_PROJECT_NAME
> Nome do repositório GitLab.
> $CI_COMMIT_TAG
> Nome da tag, se o commit for uma tag.
> 28. Versionamento de códigos ferramentas e comandos
>
> Os artifacts são arquivos gerados por um job que podem ser armazenados e utilizados por
> […]

### Q12 · #4001469805 · FGV Agente da Fiscalização - TI (TCE SP) 2023 · sem resposta

*Tribunal de Contas do Estado de São Paulo* · p. 66

A analista Jéssica administra o Gitlab do TCE SP. Jéssica atribuiu ao projeto TCEMóvel a estratégia de merge na qual, após
feito o merge, o hash do último commit do branch de destino torna-se idêntico ao hash do último commit do branch de
origem. A estratégia escolhida por Jéssica visa preservar a quantidade e a linearidade do histórico de commits, exigindo,
porém, que o branch de origem esteja atualizado em relação ao destino para a efetuação do merge.

Jéssica atribuiu para o TCEMóvel a estratégia de merge:

- **A)** merge commit;
- **B)** three-way merge;
- **C)** squash and merge;
- **D)** fast-forward merge; ✅
- **E)** semi-linear merge commit.

Gabarito: **D**

> [!quote]- Comentário do professor (Estratégia)
> A estratégia de merge escolhida pela analista Jéssica garante que, após o merge, o hash do último commit do branch
> de destino seja idêntico ao hash do último commit do branch de origem. Além disso, a estratégia preserva a
> linearidade do histórico e exige que o branch de origem esteja atualizado.
>
> Vamos analisar as alternativas para encontrar a correta.
> A letra A está incorreta.
> Errado. O merge commit cria um novo commit de merge, preservando o histórico completo, mas não mantém a
> linearidade do histórico, já que introduz um commit extra para o merge.
> A letra B está incorreta.
> Errado. O three-way merge é um tipo de merge commit, no qual o Git compara três estados do código (o branch
> base, o branch de origem e o branch de destino) para resolver diferenças. Isso não preserva a linearidade, pois também
> cria um commit de merge.
> A letra C está incorreta.
> Errado. O squash and merge combina todos os commits do branch de origem em um único commit, simplificando o
> histórico, mas não mantém a estrutura original dos commits.
> A letra D está correta.
> Certo. O fast-forward merge mantém a linearidade do histórico porque simplesmente avança o ponteiro do branch de
> destino para o commit do branch de origem, sem criar um commit de merge. Para isso, exige que o branch de origem
> esteja atualizado em relação ao destino, como descrito na questão.
> A letra E está incorreta.
> Errado. O semi-linear merge commit é uma variação que mantém a linearidade, mas ainda pode gerar um commit de
> merge quando necessário.
> 28.2.1 GitLab - Questões Comentadas
> 
> Para assistir ao vídeo correspondente, acesse o LDI.

## (sem heading) (1)

### Q13 · #4001417545 · FGV Analista de Tecnologia da Informação (PGM Niterói/RJ) 2023 · sem resposta ⚠️ figura

*Procuradoria Geral do Município de Niterói (RJ)* · p. 81

A analista Ana configurou o pipeline MainPipe no GitLab CI/CD da PGM de Niterói. O MainPipe possui um único job, o
BuildJob, que automatiza o processo de build da aplicação PGMApp. O build de PGMApp é realizado em um container
Docker e demanda a execução de um banco de dados em outro container Docker. A fim de aproveitar os recursos de
integração do GitLab CI/CD com o Docker, Ana especificou as imagens Docker necessárias ao build diretamente no arquivo
.gitlab-ci.yml do MainPipe, no trecho associado ao BuildJob.

Logo, Ana especificou a imagem Docker para o build e a imagem Docker para o banco de dados, respectivamente, nas
subseções do .gitlab-ci.yml:

- **A)** image e services; ✅
- **B)** image e artifacts;
- **C)** workflow e services;
- **D)** workflow e artifacts;
- **E)** artifacts e workflow.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Ana configurou o pipeline MainPipe no GitLab CI/CD, onde o BuildJob precisa rodar um container Docker para o
> build e um outro container para o banco de dados. No GitLab CI/CD, quando usamos Docker como executor, é
> possível especificar:
>
> A imagem principal do container onde o job será executado, que é feito na seção image.
>
> Imagens adicionais necessárias, como um banco de dados, para auxiliar na execução do job. Essa definição
> acontece no services.
>
> Portanto, temos image e services – correta a letra A.
> Gabarito: Letra A
> 28. Versionamento de códigos ferramentas e comandos

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados BD#Git: estados, comandos, branches e reversão]] | #4001301594 | página |
| 2 | [[P2 - Fluência de Dados BD#Git: estados, comandos, branches e reversão]] | #4001245803 | página |
| 3 | [[P2 - Fluência de Dados BD#Git: estados, comandos, branches e reversão]] | #4001888337 | página |
| 4 | [[P2 - Fluência de Dados BD#Git: estados, comandos, branches e reversão]] | #4001424555 | página |
| 5 | [[P2 - Fluência de Dados BD#GitFlow, Trunk-Based Development e GitHub]] | #4001243988 | página |
| 6 | [[P2 - Fluência de Dados BD#Git: estados, comandos, branches e reversão]] | #4001574578 | página |
| 7 | [[P2 - Fluência de Dados BD#Git: estados, comandos, branches e reversão]] | #4001379328 | página |
| 8 | [[P2 - Fluência de Dados BD#Git: estados, comandos, branches e reversão]] | #4001094088 | página |
| 9 | [[P2 - Fluência de Dados BD#Git: estados, comandos, branches e reversão]] | #4001247769 | página |
| 10 | [[P2 - Fluência de Dados BD#GitLab CI/CD: pipeline, executores, artifacts × cache e merge]] | #4001784099 | página |
| 11 | [[P2 - Fluência de Dados BD#GitLab CI/CD: pipeline, executores, artifacts × cache e merge]] | #4001789969 | página |
| 12 | [[P2 - Fluência de Dados BD#GitLab CI/CD: pipeline, executores, artifacts × cache e merge]] | #4001469805 | página |
