### Q1

> [!question]- Q1 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Banco NoSQL para vínculos entre empresas e sócios
> Considerando uma investigação de fraude fiscal em que a Receita Estadual precisa modelar relações entre empresas, sócios, operações, notas fiscais e intermediários, com consultas profundas de vizinhança e caminhos entre entidades, o tipo de banco NoSQL que atende ao cenário descrito é
>
> (A) banco colunar distribuído voltado a agregações massivas, priorizando scans por coluna para métricas.
> (B) <mark style="background:#affad1">banco de grafos com nós, relacionamentos e propriedades, com consultas orientadas a padrões e caminhos.</mark>
> (C) banco chave-valor com acesso por chave única, priorizando leitura de valores completos e mantendo registros autônomos.
> (D) banco orientado a documentos com desnormalização hierárquica, mantendo vinculação com acesso controlado.
> (E) cache em memória para respostas de baixa latência, mantendo dados efêmeros com expiração configurável.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** <mark style="background:#fff88f">Banco de grafos: nós, arestas e propriedades, com consultas de vizinhança e de caminhos entre entidades</mark>, o desenho para redes de fraude. **(A)** colunar serve a agregações; **(C)** chave-valor acessa por chave única; **(D)** documentos agrupam hierarquias sem navegar relações profundas; **(E)** cache não modela relações.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#NoSQL]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:467`

### Q2

> [!question]- Q2 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — PMBOK 7: Sistema de Entrega de Valor
> Considerando um projeto estratégico em uma Secretaria Estadual para implementação de um sistema analítico de cruzamento de dados, sujeito a mudanças frequentes de diretrizes políticas, atuação de órgãos de controle externo e dependência de bases federais, e considerando o Sistema de Entrega de Valor Organizacional do PMBOK® 7ª edição, a interpretação sobre a relação entre o projeto e a organização é a
>
> (A) <mark style="background:#affad1">integração do projeto a um sistema contínuo de criação de valor, sendo simultaneamente influenciado e influenciando a estratégia e a governança organizacional.</mark>
> (B) dependência do patrocínio executivo concentrada na autorização inicial do projeto, com alinhamento estratégico tratado como atividade pontual em cada etapa do projeto.
> (C) atuação do projeto como estrutura temporária, preservando autonomia técnica frente às mudanças organizacionais.
> (D) condução do projeto sob lógica operacional, em função da natureza contínua dos sistemas fiscais.
> (E) priorização da estabilidade metodológica para mitigar impactos de interferências institucionais externas.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** No PMBOK 7, o projeto está <mark style="background:#fff88f">inserido num sistema de entrega de valor, em que influencia e é influenciado pela estratégia e pela governança</mark>. As demais isolam o projeto (autonomia, patrocínio pontual, lógica operacional ou estabilidade metodológica).
>
> > [!info] 🔗 Na matéria
> > — lacuna: gerenciamento de projetos (PMBOK) não está no cofre
> > **Fonte:** resolução própria

### Q3

> [!question]- Q3 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Orquestração de pipelines: DAG
> Considerando uma Secretaria Estadual que integra periodicamente NF-e, CT-e e declarações eletrônicas de múltiplos legados, exigindo reprocessamento auditável, controle explícito de dependências e rastreabilidade temporal das execuções, a característica de uma solução de orquestração de pipelines que atende ao requisito apresentado é a
>
> (A) substituição da orquestração por mensageria assíncrona, delegando consistência às aplicações consumidoras.
> (B) execução paralela das tarefas para maximizar throughput, delegando ordenação à infraestrutura de cluster.
> (C) execução de cargas por agendamento fixo, tratando cada job de maneira autônoma e desacoplada.
> (D) <mark style="background:#affad1">definição de fluxos como um Directed Acyclic Graph, com dependências e estados explícitos, retries controlados e reexecução idempotente.</mark>
> (E) centralização das transformações no banco transacional de arrecadação para reduzir latência de ponta a ponta durante o pipeline de entrega e integração contínuas.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** <mark style="background:#fff88f">Fluxo como DAG (grafo acíclico dirigido): dependências e estados explícitos, retries controlados e reexecução idempotente</mark> dão auditoria e rastreabilidade (modelo de ferramentas como o Airflow). **(C)** jobs autônomos não controlam dependências; **(A)** e **(B)** abrem mão de ordenação e consistência; **(E)** sobrecarrega o banco transacional.
>
> > [!info] 🔗 Na matéria
> > — lacuna: orquestração de pipelines (DAG): a nota de Dados só traz ETL × API
> > **Fonte:** resolução própria

### Q4

> [!question]- Q4 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — OLAP: drill-down na dimensão tempo
> Tendo em vista uma Secretaria Estadual que analisa o ICMS por contribuinte, período fiscal e região, e que precisa permitir aos auditores comparar no menor tempo possível valores consolidados e detalhados entre níveis temporais (ano → mês → dia), a operação de OLAP que atende ao requisito apresentado é a
>
> (A) utilização de roll-up na dimensão região, agregando de postos fiscais para o nível estadual.
> (B) criação de visão materializada relacional, substituindo navegação multidimensional por SQL agregado.
> (C) <mark style="background:#affad1">execução de drill-down na dimensão tempo, navegando de agregações anuais para mensais e diárias.</mark>
> (D) aplicação de slice na dimensão contribuinte, parametrizando o cubo a um único CNPJ para inspeção individual.
> (E) realização de dice aplicando filtros simultâneos de período e tipo de operação, preservando a granularidade.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** <mark style="background:#fff88f">Drill-down aumenta o detalhe dentro de uma dimensão: ano → mês → dia</mark>. **(A)** roll-up é o caminho inverso e na dimensão região; **(D)** slice fixa um valor de uma dimensão; **(E)** dice filtra subcubos; **(B)** troca a navegação multidimensional por SQL.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados BD#- OLAP e suas diferenças com OLTP]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados BD.md:211`

### Q5

> [!question]- Q5 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Cadastros divergentes: enriquecimento semântico auditável
> Diante da integração de cadastros de contribuintes provenientes de múltiplos sistemas fiscais, sujeitos a divergências semânticas em relação à Classificação Nacional de Atividades Econômicas (CNAE), abreviações e classificações internas, e visando garantir rastreabilidade para auditoria e reprocessamento, a técnica de pré-processamento adequada ao cenário apresentado é
>
> (A) a remoção de registros divergentes para reduzir ruído, aplicando regra de survivorship para definição do registro mestre.
> (B) a compressão de dados históricos antes das validações para reduzir volume de processamento.
> (C) a padronização sintática (caixa, acentos, máscara) de campos textuais antes da carga analítica.
> (D) a deduplicação baseada nas chaves primárias dos sistemas de origem, mantendo divergências irreconciliáveis.
> (E) <mark style="background:#affad1">o enriquecimento semântico com dicionários de referência e regras de correspondência versionadas e auditáveis.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** A divergência é **semântica** (CNAE, abreviações), e a exigência é rastreabilidade: <mark style="background:#fff88f">enriquecimento com dicionários de referência e regras versionadas e auditáveis</mark>. **(C)** só resolve forma, não significado; **(A)** descarta registros e perde rastro; **(D)** chaves de origem não reconciliam sistemas; **(B)** compressão não trata semântica.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]] — vizinho · enriquecimento como fase do KDD
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:293`

### Q6

> [!question]- Q6 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Data lake: schema-on-read
> Observando um órgão estadual que integra NF-e, EFD/SPED, logs de sistemas, dados semiestruturados de convênios e arquivos em múltiplos formatos, preservando os dados no formato original para usos analíticos futuros, a característica arquitetural que define um data lake no cenário descrito é
>
> (A) a organização em modelos dimensionais para consultas OLAP tradicionais, gerando consistência nas operações analíticas.
> (B) a consolidação prévia em data marts temáticos como condição para permitir exploração analítica posterior.
> (C) a exigência de schema rígido definido antes da ingestão, garantindo consistência semântica no carregamento.
> (D) a aplicação do processo de ETL completo antes do armazenamento, assegurando consumo imediato por cubos OLAP.
> (E) <mark style="background:#affad1">o armazenamento de dados brutos em múltiplos formatos, aplicando o conceito de schema-on-read no momento da análise.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** <mark style="background:#fff88f">Data lake guarda dados brutos em vários formatos e aplica o esquema só na leitura (schema-on-read)</mark>. **(A)**, **(B)** e **(D)** descrevem data warehouse e data marts (modelo dimensional, ETL antes da carga); **(C)** é o schema-on-write.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Fluência de Dados CD#Data Lake]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Fluência de Dados CD.md:586`

### Q7

> [!question]- Q7 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — PyTorch: grafo dinâmico
> Considerando uma equipe de ciência de dados da Secretaria da Economia Estadual que prototipa redes neurais em Python e precisa depurar o fluxo de gradientes durante experimentos com dados fiscais, ajustando dinamicamente o caminho computacional conforme condições em tempo de execução, a característica do PyTorch que atende diretamente ao cenário descrito é
>
> (A) <mark style="background:#affad1">a construção do grafo computacional de forma dinâmica durante a execução (define-by-run), integrada ao autograd.</mark>
> (B) a necessidade de elaborar mecanismos para desativar gradientes em partes do modelo durante inferência.
> (C) a definição prévia de um grafo completo antes da execução do treinamento.
> (D) o treinamento baseado em APIs declarativas, com fluxo de execução definido declarativamente.
> (E) a execução realizada em CPU visando a reprodutibilidade dos gradientes em auditoria.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** O PyTorch monta o grafo **durante a execução** (<mark style="background:#fff88f">define-by-run</mark>) com o autograd, o que permite depurar e alterar o caminho conforme as condições. **(C)** e **(D)** descrevem grafo estático/declarativo; **(B)** e **(E)** não são o recurso pedido.
>
> > [!info] 🔗 Na matéria
> > — lacuna: frameworks de aprendizado de máquina (PyTorch) não estão no cofre
> > **Fonte:** resolução própria

### Q8

> [!question]- Q8 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Validação de previsões com partição temporal
> Face a validação de modelos que preveem arrecadação mensal de ICMS para planejamento orçamentário, com risco de uso indevido de informação futura e necessidade de estimar desempenho sob condições operacionais reais, o critério de avaliação que atende ao requisito apresentado é a
>
> (A) maximização do R2 ajustado calculado sobre a série histórica disponível.
> (B) comparação visual dos gráficos de previsto em contrapartida ao observado como critério decisório principal.
> (C) seleção do modelo com menor número de parâmetros, com foco na simplicidade estrutural.
> (D) <mark style="background:#affad1">utilização de validação fora da amostra com particionamento temporal que preserva a ordem cronológica (ex.: rolling origin).</mark>
> (E) minimização do erro médio no conjunto de treino para evitar instabilidade em dados recentes.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** Série temporal exige <mark style="background:#fff88f">validação fora da amostra respeitando a ordem cronológica (rolling origin)</mark>, o que evita vazamento de informação futura. **(A)** e **(E)** medem ajuste dentro da amostra; **(B)** é subjetivo; **(C)** simplicidade não é critério de validação.
>
> > [!info] 🔗 Na matéria
> > — lacuna: validação de modelos de previsão não está no cofre
> > **Fonte:** resolução própria

### Q9

> [!question]- Q9 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Scrum sob controle externo: Sprint Review
> Uma Secretaria Estadual é submetida a forte fiscalização de órgãos de auditoria externa, com exigência simultânea de conformidade legal, previsibilidade institucional e entrega incremental de software. Adotando Scrum alinhado ao Guia de Prática Ágil do PMI, o mecanismo que permite conciliar governança formal e adaptação contínua sem descaracterizar o framework é a
>
> (A) substituição do Product Owner por um colegiado jurídico-fiscal responsável por decisões de produto e por avaliação de compliance e legalidade.
> (B) formalização contratual das metas da Sprint como compromissos regulatórios imutáveis.
> (C) <mark style="background:#affad1">utilização da Sprint Review como fórum institucional de inspeção do incremento e de evidências de conformidade para auditorias externas.</mark>
> (D) criação de um comitê permanente de validação normativa com poder deliberativo sobre o Sprint Backlog com reuniões semanais para tratar do andamento dos projetos.
> (E) ampliação do Sprint Planning para aprovação prévia de hipóteses regulatórias futuras.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** <mark style="background:#fff88f">A Sprint Review é o evento de inspeção do incremento</mark> e comporta apresentar evidências de conformidade sem mudar os papéis do Scrum. **(A)** retira o Product Owner; **(B)** torna a meta da Sprint imutável, contra a adaptação; **(D)** dá ao comitê poder sobre o Sprint Backlog (do time); **(E)** desloca decisões regulatórias futuras para o Planning.
>
> > [!info] 🔗 Na matéria
> > — lacuna: métodos ágeis (Scrum) não estão no cofre
> > **Fonte:** resolução própria

### Q10

> [!question]- Q10 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Clusterização hierárquica aglomerativa (Ward)
> Uma Secretaria Estadual analisa contribuintes do ICMS com variáveis numéricas contínuas padronizadas (faturamento, variação intermensal, frequência de retificações e uso de créditos), sem conhecimento prévio do número de grupos, e deseja obter uma estrutura hierárquica interpretável para priorização de auditorias. A combinação técnica que atende ao cenário descrito é
>
> (A) o emprego de k-medoids com distância Manhattan para produzir um dendrograma de risco fiscal.
> (B) <mark style="background:#affad1">a utilização de clusterização hierárquica aglomerativa com método de Ward e distância euclidiana ao quadrado.</mark>
> (C) a aplicação de K-means com distância euclidiana, com definição prévia do número de grupos e segmentação plana dos contribuintes.
> (D) a utilização de clusterização hierárquica divisiva com distância do cosseno para variáveis contínuas padronizadas.
> (E) a adoção de DBSCAN com métrica de correlação de Pearson para identificar grupos por densidade.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** Estrutura hierárquica (dendrograma) sem número de grupos prévio: <mark style="background:#fff88f">clusterização hierárquica aglomerativa, com Ward e distância euclidiana ao quadrado</mark>, par típico para variáveis contínuas padronizadas. **(A)** e **(C)** são particionais (planas); **(D)** cosseno não é o par adequado a variáveis contínuas padronizadas; **(E)** DBSCAN é por densidade e não gera hierarquia.
>
> > [!info] 🔗 Na matéria
> > — lacuna: clusterização não está no cofre
> > **Fonte:** resolução própria

### Q11

> [!question]- Q11 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Regressão logística multinomial
> Um sistema de triagem de um órgão estadual classifica contribuintes em "regular", "indício" e "alto risco" com base em múltiplos indicadores fiscais, com categorias sem ordenação assumida e necessidade de probabilidades por classe. O modelo de regressão logística multinomial estimado no cenário descrito é
>
> (A) a estimação de uma probabilidade agregada para o conjunto de classes, obtida por regressão linear dos indicadores fiscais e aplicada às três categorias.
> (B) um modelo que impõe ordem natural entre classes (regular < indício < alto risco) por construção dos coeficientes.
> (C) <mark style="background:#affad1">a probabilidade de cada classe em relação a uma categoria de referência, através do uso de funções logísticas por classe e normalização.</mark>
> (D) um escore contínuo de risco, proporcional linearmente aos indicadores fiscais, aplicável às três classes.
> (E) um conjunto de regressões lineares autônomas, uma por classe, assumindo resíduos aproximadamente normais.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** Na logística multinomial <mark style="background:#fff88f">cada classe tem seu preditor logístico em relação a uma categoria de referência, normalizados (softmax) para somar 1</mark>, sem ordem pressuposta. **(B)** é o modelo ordinal; **(A)**, **(D)** e **(E)** descrevem regressões lineares.
>
> > [!info] 🔗 Na matéria
> > — lacuna: regressão logística multinomial não está no cofre
> > **Fonte:** resolução própria

### Q12

> [!question]- Q12 · Tecnologia da Informação · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Binomial negativa e sobredispersão
> Uma Secretaria Estadual que modela o número mensal de autos de infração por contribuinte, observou variância condicional sistematicamente maior que a média após controle por covariáveis, optando por substituir Poisson por binomial negativa. A diferença estrutural que justifica essa escolha no cenário descrito consiste no fato de que a regressão binomial negativa
>
> (A) remove a necessidade de independência entre contribuintes ao estimar a função de verossimilhança.
> (B) <mark style="background:#affad1">introduz um parâmetro adicional de dispersão que permite variância condicional maior que a média.</mark>
> (C) impõe um limite superior previamente definido para a contagem, compatível com o teto operacional de autuações.
> (D) substitui a função de ligação logarítmica por ligação identidade para estabilizar a variância.
> (E) passa a assumir distribuição normal condicional para a contagem quando há muitos contribuintes.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** Poisson impõe variância = média; a binomial negativa <mark style="background:#fff88f">acrescenta um parâmetro de dispersão e admite variância maior que a média (sobredispersão)</mark>. **(A)** a independência continua; **(C)** não limita a contagem; **(D)** mantém a ligação logarítmica; **(E)** não assume normalidade.
>
> > [!info] 🔗 Na matéria
> > — lacuna: modelos de contagem (Poisson e binomial negativa) não estão no cofre
> > **Fonte:** resolução própria

### Q13

> [!question]- Q13 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Planejamento: documentação da estratégia global
> De acordo com as Normas Brasileiras de Contabilidade (NBC TAs), o planejamento de uma auditoria consiste em um processo dinâmico e contínuo, que pressupõe adequado nível de conhecimento sobre as atividades, os fatores econômicos, a legislação aplicável e as práticas operacionais da entidade e o nível geral de competência de sua administração. Sobre o planejamento da auditoria:
>
> (A) Deve ter início com a definição de estratégia global para o trabalho, o desenvolvimento do plano de auditoria e da matriz de riscos que devem ser elaborados e aprovados pela alta administração.
> (B) <mark style="background:#affad1">A documentação da estratégia global de auditoria é o registro das decisões-chave consideradas necessárias para planejar adequadamente a auditoria e comunicar temas importantes à equipe de trabalho.</mark>
> (C) É inflexível, sem alterações durante sua execução.
> (D) O auditor deve determinar previamente o nível de materialidade para análise das demonstrações contábeis como um todo e, também, para classes mais específicas de transações e saldos contábeis, que deverão ser observados, sem alterações, até o final da execução da auditoria.
> (E) A materialidade determinada no planejamento da auditoria estabelece um valor abaixo do qual as distorções serão avaliadas como não relevantes, independentemente de seu contexto.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** <mark style="background:#fff88f">A estratégia global documenta as decisões-chave do planejamento e comunica os temas importantes à equipe</mark> (NBC TA 300). **(A)** estratégia, plano e matriz são do auditor, não "aprovados pela alta administração"; **(C)** o planejamento é contínuo e pode ser alterado; **(D)** a materialidade é revisada se surgir informação nova; **(E)** distorção abaixo do valor ainda pode ser relevante pela natureza e circunstâncias.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Planejamento de Auditoria Independente;]] — vizinho · a nota traz o item A3 do planejamento; a documentação da estratégia global não está
> > **Fonte:** cofre `MATERIAS/P1 - Auditoria.md:126` (NBC TA 300, A3); revisão da materialidade: resolução própria (NBC TA 320)

### Q14

> [!question]- Q14 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — NBC TA 240: fatores de risco de fraude
> A NBC TA 240 (R1) discorre sobre a responsabilidade do auditor em relação à fraude, no contexto da auditoria das demonstrações contábeis. Em relação à fraude:
>
> (A) São procedimentos de auditoria para detectar fraudes: (I) revisar estimativas contábeis em busca de resultados tendenciosos; (II) avaliar a justificativa de negócio das operações (ou a ausência dela), pois podem ter sido realizadas para gerar informações contábeis fraudulentas ou para ocultar a apropriação indevida de ativos; e (III) fazer testes gerais de amostragem, na confiança da documentação preparada e apresentada pelo auditado.
> (B) Para a prevenção definitiva de fraudes na escrita contábil, o auditor deve implementar controles internos rígidos e realizar auditorias periódicas, as quais, ao promoverem uma cultura de integridade e canais de denúncia, eliminam o risco de detecção e garantem que a administração não possa burlar os registros contábeis.
> (C) No âmbito da segurança razoável, a manutenção do ceticismo profissional permite ao auditor considerar a eficácia dos procedimentos de detecção de erros como garantia de eficácia na detecção de fraudes, exceto nos casos em que houver evidência explícita de conluio por parte da alta administração.
> (D) <mark style="background:#affad1">São considerados fatores de risco para a ocorrência de fraude: (I) alta rotatividade da alta administração, do departamento jurídico ou dos responsáveis pela governança; (II) sistemas de contabilidade e informações ineficazes; e (III) prática, pela administração, de se comprometer com analistas, credores e outras partes no cumprimento de projeções agressivas.</mark>
> (E) São consideradas formas de fraude: (I) a adoção de práticas de elisão fiscal visando à otimização da carga tributária; (II) o reconhecimento antecipado de receitas decorrente de falha involuntária no processamento de dados do sistema contábil; e (III) a baixa de ativos obsoletos que não possuam mais valor de mercado para a entidade.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** Os três são **fatores de risco** listados na NBC TA 240: <mark style="background:#fff88f">rotatividade da alta administração, sistemas de informação ineficazes e pressão por projeções agressivas</mark>. **(A)** o item III confia na documentação do auditado, contrariando o ceticismo; **(B)** o auditor não previne nem "elimina" o risco, e não implementa controles do auditado; **(C)** erro e fraude não se equivalem; **(E)** elisão lícita, falha involuntária e baixa de ativo obsoleto não são fraude.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Fraude e Erro;]] — vizinho · a nota só traz o triângulo da fraude; os fatores de risco da NBC TA 240 não estão
> > **Fonte:** resolução própria (NBC TA 240); cofre `MATERIAS/P1 - Auditoria.md:315`

### Q15

> [!question]- Q15 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Testes de controle e testes substantivos
> Sobre os testes e procedimentos realizados durante uma auditoria:
>
> (A) O procedimento substantivo de revisão analítica procura identificar e validar os registros mediante os procedimentos de auditoria, buscando a evidência que suporte a fundamentação do registro.
> (B) Os testes substantivos de detalhes são avaliações das informações feitas por meio de estudo das relações e tendências plausíveis entre dados financeiros e não financeiros para identificar anomalias (ex.: comparar faturamento com despesas).
> (C) <mark style="background:#affad1">Os testes de controle e os testes substantivos são procedimentos complementares de auditoria, não excludentes entre si, uma vez que os testes de controle influenciam a extensão dos testes substantivos.</mark>
> (D) Os testes de controle visam à obtenção de evidências quanto a suficiência, exatidão e validação dos dados produzidos pelos sistemas de informações da entidade.
> (E) O procedimento substantivo visa à obtenção de razoável segurança de que os procedimentos de controle interno estabelecidos pela administração estão em efetivo funcionamento e cumprimento.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** <mark style="background:#fff88f">Testes de controle e testes substantivos se complementam (abordagem combinada): a confiança nos controles reduz a extensão dos substantivos</mark>. **(B)** descreve a revisão analítica, não os testes de detalhes; **(A)** descreve testes de detalhes; **(D)** e **(E)** trocam a finalidade: quem verifica o funcionamento dos controles é o teste de controle.
>
> > [!warning] ⚠️ Pegadinha da banca
> > As alternativas (A), (B), (D) e (E) trocam os nomes dos procedimentos entre si.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Testes e Procedimentos em Auditoria;]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P1 - Auditoria.md:265`

### Q16

> [!question]- Q16 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Evidência de auditoria: cumulativa, fontes diferentes, adequação
> A evidência em auditoria compreende as informações utilizadas pelo auditor para chegar às conclusões em que se fundamentam a sua opinião. Com base nas Normas Brasileiras de Contabilidade (NBC TA), considere as afirmações a seguir:
> I. A evidência de auditoria possui natureza cumulativa e é obtida principalmente por meio dos procedimentos realizados durante o curso do trabalho, sendo indispensável para fundamentar a opinião e o relatório do auditor.
> II. O ceticismo profissional exige que o auditor mantenha uma postura alerta, entendendo-se que se obtém maior segurança quando as evidências são consistentes e provenientes de fontes ou naturezas diferentes do que quando consideradas individualmente.
> III. A suficiência e a adequação são medidas interdependentes, em que a adequação se refere exclusivamente à quantidade de evidências obtidas de fontes externas e de especialistas para garantir que o erro seja minimizado.
> Está correto o que se afirma APENAS em
>
> (A) <mark style="background:#affad1">I e II.</mark>
> (B) III.
> (C) I.
> (D) I e III.
> (E) II e III.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda) · **Marquei:** 🟥 C (TEC #3975968)
>
> > [!success] ✅ Resposta — A
> > **(A)** I e II estão certos; <mark style="background:#fff88f">o III erra ao dizer que adequação é quantidade</mark>. Adequação é **qualidade** (relevância e confiabilidade); suficiência é **quantidade** (NBC TA 500). I é quase literal do item A5; II repete o A12 depois do "entendendo-se".
>
> > [!warning] ⚠️ Pegadinha da banca
> > O erro do item III é a palavra "exclusivamente" e a troca de "qualidade" por "quantidade".
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Evidência em Auditoria;]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (NBC TA 500); erro anterior em `Erradas/ERRO AUDITORIA.md:81`

### Q17

> [!question]- Q17 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — NF-e e NFC-e: NFA-e
> Em relação à Nota Fiscal Eletrônica - NF-e e à Nota Fiscal do Consumidor Eletrônica - NFC-e:
>
> (A) O DANFE é um tipo de nota fiscal impressa em papel, usada para consulta da NF-e, pois contém a chave de acesso da NF-e, que permite ao detentor desse documento confirmar, através das páginas da Secretaria de Fazenda Estadual ou da Receita Federal do Brasil (RFB), a efetiva existência de uma NF-e que tenha tido seu uso regularmente autorizado.
> (B) Considera-se Nota Fiscal de Consumidor Eletrônica - NFC-e o documento emitido e armazenado eletronicamente, que pode ser substituído pela Nota Fiscal de Venda a Consumidor - modelo 2 - impressa ou pelo Cupom Fiscal emitido por equipamento Emissor de Cupom Fiscal (ECF).
> (C) Foram desenvolvidas de forma integrada, pelas Secretarias de Fazenda dos Estados e dos Municípios e pelo Ministério de Orçamento e Gestão, a partir da assinatura do Protocolo ENAT 03/2005 (27/08/2005), que atribui ao Encontro Nacional de Coordenadores e Administradores Tributários Estaduais (ENCAT) a coordenação e a responsabilidade pelo desenvolvimento e implantação do Projeto NF-e.
> (D) O Projeto NF-e teve como objetivo a implantação de um modelo nacional de documento fiscal eletrônico, identificado pelo modelo 55, visando a substituir a sistemática de emissão do documento fiscal em papel, no caso as notas fiscais modelos 1 e 1A, com validade jurídica garantida pela assinatura digital do Fisco Estadual, simplificando as obrigações acessórias dos contribuintes.
> (E) <mark style="background:#affad1">Na hipótese de a NF-e ser emitida por sistema eletrônico disponibilizado pelas administrações tributárias das unidades federadas em seus correspondentes endereços eletrônicos, contendo a assinatura digital da respectiva administração tributária, passa a receber a denominação de Nota Fiscal Avulsa eletrônica - NFA-e, modelo 55.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** <mark style="background:#fff88f">NF-e emitida em sistema da administração tributária, com a assinatura digital dela, é a NFA-e, modelo 55</mark> (Ajuste SINIEF 07/05). **(A)** o DANFE não é nota fiscal: é documento auxiliar para consulta; **(D)** a validade jurídica vem da assinatura digital do **emitente**, não do Fisco; **(B)** o NFC-e substitui, e não "pode ser substituído"; **(C)** troca os entes: o Protocolo ENAT 03/2005 foi firmado pelas Fazendas estaduais e pela Receita Federal, não por Municípios nem pelo Ministério do Orçamento e Gestão.
>
> > [!warning] ⚠️ Pegadinha da banca
> > O DANFE é "nota impressa" (A) e a assinatura é "do Fisco" (D): troca de quem assina e do que o documento é.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#3. AJUSTE SINIEF Nº 07/2005 — NF-e]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P1 - Auditoria.md:801`

### Q18

> [!question]- Q18 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Eventos do destinatário da NF-e
> São considerados eventos registrados pelo destinatário com respeito às informações registradas em uma Nota Fiscal Eletrônica - NF-e:
>
> (A) Carta de Correção eletrônica; Cancelamento da NF-e; e EPEC - Evento Prévio de Emissão em Contingência.
> (B) Confirmação da Operação pelo Destinatário; Operação não Realizada, reconhecendo sua participação na operação descrita na NF-e, mas declarando que a operação não ocorreu ou não se efetivou como informado nesta NF-e; e Registro de Passagem da NF-e no Posto Fiscal.
> (C) Desconhecimento da Operação declarando que a operação descrita da NF-e não foi por ele solicitada; Manifestação do destinatário reconhecendo sua participação na operação descrita na NF-e, mas declarando que a operação não ocorreu ou não se efetivou como informado nesta NF-e; e Carta de Correção Eletrônica.
> (D) <mark style="background:#affad1">Confirmação da operação de que ocorreu exatamente como informado na NF-e; Desconhecimento da Operação declarando que a operação descrita da NF-e não foi por ele solicitada; e Ciência da Operação confirmando a existência de NF-e em que esteja envolvido.</mark>
> (E) Confirmação da operação de que ocorreu exatamente como informado na NF-e; Registro de Passagem da NF-e no Posto Fiscal; e EPEC - Evento Prévio de Emissão em Contingência.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** Os eventos do destinatário (Manifestação do Destinatário) são <mark style="background:#fff88f">Ciência, Confirmação, Desconhecimento e Operação não Realizada</mark>. **(A)** e **(E)** misturam eventos do emitente (Carta de Correção, Cancelamento, EPEC) ou do Fisco (Registro de Passagem); **(B)** inclui o Registro de Passagem; **(C)** inclui Carta de Correção.
>
> > [!info] 🔗 Na matéria
> > — lacuna: eventos da NF-e (manifestação do destinatário): a nota só traz a NFA-e
> > **Fonte:** resolução própria (Ajuste SINIEF 07/05)

### Q19

> [!question]- Q19 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Amostragem: julgamento profissional
> A amostragem é a aplicação de procedimentos em menos de 100% dos itens da população relevante para a auditoria. Sobre a definição e os métodos de seleção da amostragem:
>
> (A) A eficiência da auditoria pode ser melhorada se o auditor estratificar a população, dividindo-a em subpopulações distintas que tenham características similares, com o fim de reduzir a variabilidade dos itens de cada estrato e, portanto, permitir que o tamanho da amostra seja reduzido sem aumentar o risco de amostragem. Os resultados dos procedimentos de auditoria aplicados a uma amostra de itens dentro de um estrato podem ser projetados para toda a população.
> (B) A seleção sistemática é aquela realizada com base em valores, na qual o tamanho, a seleção e a avaliação da amostra resultam em uma conclusão em valores monetários.
> (C) <mark style="background:#affad1">A seleção de amostras por meio do julgamento profissional (ou amostragem não estatística) é uma técnica de auditoria e pesquisa em que o auditor utiliza sua experiência, conhecimento do negócio e ceticismo profissional para selecionar itens específicos que considera mais relevantes, arriscados ou representativos para análise.</mark>
> (D) O tamanho da amostra deve ser determinado sempre mediante aplicação de fórmula com base em estatística.
> (E) Ao definir uma amostra, o auditor deve considerar a finalidade do procedimento de auditoria, sem necessariamente observar características da população da qual será retirada a amostra, pois é o tamanho da amostra que vai reduzir o risco desta amostragem a um nível mínimo aceitável.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** <mark style="background:#fff88f">Seleção por julgamento é a amostragem não estatística: o auditor escolhe itens por experiência e risco</mark>. **(A)** os resultados de um estrato só se projetam para o próprio estrato; **(B)** a seleção por valores é a amostragem em unidades monetárias; **(D)** o tamanho pode ser determinado por julgamento; **(E)** é preciso considerar as características da população.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Amostragem em Auditoria;]] — vizinho · o item A7 (características da população) só toca a alternativa (E)
> > **Fonte:** resolução própria (NBC TA 530); cofre `MATERIAS/P1 - Auditoria.md:335`

### Q20

> [!question]- Q20 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — EFD-ICMS/IPI (Decreto 6.022/2007)
> Sobre a Escrituração Fiscal Digital - EFD-ICMS/IPI, integrante do projeto SPED a que se refere o Decreto nº 6.022/2007:
>
> (A) O arquivo digital da EFD-ICMS/IPI será gerado pelo contribuinte de acordo com as especificações do leiaute definido pela legislação e conterá a totalidade das informações econômico-fiscais e contábeis correspondentes ao período, exceto as situações de exceção na tributação, tais como isenção, imunidade, não-incidência, diferimento ou suspensão.
> (B) <mark style="background:#affad1">São sujeitas à informação aquelas relativas às entradas e saídas de mercadorias, contendo quantidade, descrição e valores de mercadorias, matérias-primas, produtos intermediários, materiais de embalagem, produtos manufaturados e produtos em fabricação, em posse ou pertencentes ao estabelecimento do contribuinte declarante, ou fora do estabelecimento e em poder de terceiros e de terceiros de posse do informante.</mark>
> (C) O contribuinte deve gerar e manter uma EFD-ICMS/IPI única para todos os estabelecimentos (matriz e filiais), devendo esta conter todas as informações referentes aos períodos de apuração do(s) imposto(s).
> (D) A EFD-ICMS-IPI busca promover a integração dos fiscos estaduais e federal mediante a padronização, racionalização e compartilhamento das informações fiscais digitais, bem como integrar todo o processo relativo à escrituração fiscal, com a substituição do atual documentário em meio físico (papel) por documento eletrônico com validade jurídica para todos os fins, sendo que as informações municipais devem ser remetidas ao fisco estadual pertinente para tratamento dos dados e posterior remessa.
> (E) Os arquivos da EFD-ICMS/IPI têm periodicidade anual e devem apresentar informações relativas ao ano anterior ou fração, ainda que as apurações dos impostos (ICMS e IPI) sejam efetuadas em períodos mensais, segundo a legislação de cada imposto.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** O Ajuste SINIEF 02/09 inclui no que se informa as entradas e saídas, inclusive estoques (inventário), em posse do contribuinte ou de terceiros: <mark style="background:#fff88f">totalidade das informações de entradas, saídas e estoques, dentro e fora do estabelecimento</mark>. **(A)** a EFD contém também as situações de isenção, imunidade etc.; **(C)** a EFD é por estabelecimento; **(D)** as informações municipais não são remetidas ao fisco estadual; **(E)** a periodicidade é mensal.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#1. DECRETO Nº 6.022/2007]] — vizinho · conceito de SPED; a regra decisiva é a da EFD (Ajuste SINIEF 02/09)
> > [[P1 - Auditoria#2. AJUSTE SINIEF Nº 02/2009 — EFD]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (Ajuste SINIEF 02/09); cofre `MATERIAS/P1 - Auditoria.md:516`, `:569`

### Q21

> [!question]- Q21 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Prática adequada às normas contábeis: competência
> É considerada prática adequada às normas brasileiras e à contabilidade:
>
> (A) O diferimento proposital de receitas já realizadas para o período seguinte é uma técnica legítima de suavização de resultados (income smoothing) para evitar flutuações de mercado.
> (B) <mark style="background:#affad1">O registro de uma receita de venda ocorrida em dezembro, cujo efetivo ingresso do numerário no caixa ocorrerá apenas em janeiro, respeita o regime de competência e a tempestividade da informação.</mark>
> (C) A omissão da escrituração de pagamentos efetuados no final do exercício é um procedimento aceitável para ajustar o fluxo de caixa, desde que as notas fiscais sejam registradas no período subsequente.
> (D) A manutenção de obrigações já liquidadas no passivo é uma prática de conservadorismo contábil que visa proteger o patrimônio líquido contra distribuições excessivas de dividendos.
> (E) O reconhecimento de receitas de vendas cujos riscos e benefícios ainda não foram transferidos ao comprador é permitido quando há garantia verbal de recebimento futuro por parte da administração.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** <mark style="background:#fff88f">Pelo regime de competência, a receita é reconhecida quando ocorre a venda, e não quando o dinheiro entra</mark>. As demais descrevem manipulação: **(A)** suavização de resultados, **(C)** omissão de pagamentos, **(D)** passivo já liquidado, **(E)** receita antes de transferir riscos e benefícios.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Contabilidade Geral#Escrituração, partidas dobradas, fatos contábeis]] — vizinho · regime de competência
> > **Fonte:** resolução própria (CPC 00)

### Q22

> [!question]- Q22 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Distorção decorrente de fraude
> As imprecisões, irregularidades ou distorções constatadas durante uma auditoria em Demonstrações Contábeis podem ser decorrentes de fraude ou erro. Trata-se de distorção decorrente de fraude a
>
> (A) <mark style="background:#affad1">omissão deliberada de valor ou divulgação, incluindo divulgações inadequadas ou incompletas de relatórios financeiros, conforme aplicável.</mark>
> (B) super avaliação dos estoques decorrente de falha não intencional nos cálculos de custo médio.
> (C) estimativa contábil incorreta decorrente da falta de atenção aos fatos ou de interpretação errada dos fatos.
> (D) falta de registro contábil dos passivos a curto prazo, decorrente de informação errada repassada pelas fontes de informação.
> (E) imprecisão na coleta ou no processamento de dados usados na elaboração das demonstrações contábeis.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** O que separa fraude de erro é a **intenção**: <mark style="background:#fff88f">omissão deliberada de valor ou divulgação</mark> é fraude. **(B)**, **(C)**, **(D)** e **(E)** descrevem falhas não intencionais (erro).
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Fraude e Erro;]] — vizinho · a nota só traz o triângulo da fraude; fraude × erro pela intenção não está
> > **Fonte:** resolução própria (NBC TA 240); cofre `MATERIAS/P1 - Auditoria.md:315`

### Q23

> [!question]- Q23 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Auditoria do ativo circulante: fontes externas independentes
> O Ativo Circulante, nas Demonstrações Contábeis, são os bens e direitos que uma empresa espera converter em dinheiro ou consumir no curto prazo (geralmente até 12 meses), como caixa e equivalentes de caixa; contas a receber; estoques e aplicações financeiras de liquidez imediata. Sobre a auditoria nesse grupo de contas:
>
> (A) A existência de ativos de alta liquidez e fácil conversibilidade, como grandes quantias em espécie ou joias, é irrelevante para a avaliação do risco de fraude, uma vez que o controle interno sobre ativos físicos é considerado absoluto e imune a pressões ou oportunidades de apropriação indevida.
> (B) A ausência de conciliações completas ou o atraso tempestivo na conferência de ativos não possui correlação com riscos de apropriação indevida, devendo o auditor interpretar tais falhas meramente como deficiências operacionais de fluxo de trabalho que não afetam a segurança razoável das demonstrações financeiras.
> (C) <mark style="background:#affad1">É mais confiável quando é obtida de fontes independentes externas à entidade; assim, para confirmação de saldos bancários, os extratos bancários apresentados pela empresa devem ser confirmados junto às instituições financeiras, utilizando-se o procedimento chamado circularização bancária.</mark>
> (D) A realização de visitas programadas ao almoxarifado para contagem dos itens em estoque é exemplo de possível procedimento a ser realizado para lidar com risco de distorção em contas de ativo.
> (E) O objetivo primordial da auditoria no ativo circulante é verificar a propriedade jurídica dos ativos, sendo que a avaliação da valoração de estoques e a análise da realizabilidade de contas a receber são responsabilidades exclusivas da perícia contábil, não integrando o escopo dos testes de saldos do auditor.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** <mark style="background:#fff88f">Evidência obtida de fonte externa independente é mais confiável</mark>; por isso o saldo bancário se confirma junto ao banco (circularização), e não apenas pelo extrato da empresa. **(A)** ativos líquidos aumentam o risco de apropriação; **(B)** falta de conciliação se correlaciona com risco; **(E)** valoração e realizabilidade integram o teste de saldos do auditor.
>
> > [!warning] ⚠️ Pegadinha da banca
> > A (D) também parece plausível, mas fala em visitas "programadas"; a norma recomenda surpresa quando há risco de fraude. (padrão de 1 prova, não confirmado)
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Evidência em Auditoria;]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P1 - Auditoria.md:309`; resolução própria (NBC TA 500 e 505)

### Q24

> [!question]- Q24 · Auditoria · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Auditoria de contas de resultado: corte
> A auditoria em contas de resultado tem por objetivo obter evidência apropriada e suficiente de que as receitas e despesas foram reconhecidas de acordo com as normas contábeis aplicáveis. São procedimentos de auditoria em contas de resultado:
>
> (A) <mark style="background:#affad1">Indagações junto ao pessoal de vendas, marketing ou jurídico sobre termos não usuais em remessas próximas ao fim do período, constituindo procedimentos válidos para identificar cláusulas de reversão ou direitos de devolução que afetem o corte (cut-off ou competência) das receitas.</mark>
> (B) Teste de movimentação física (entradas e saídas) de estoques de matérias-primas e mercadorias, procedimento principal e suficiente para garantir a fidedignidade do saldo da conta de Receita de Vendas apresentada na demonstração do resultado.
> (C) Revisão analítica, que compara receitas atuais com orçamentos e períodos anteriores, constituindo prova de auditoria exaustiva que supre a necessidade de testes de detalhes em contas com variações atípicas inferiores à materialidade planejada.
> (D) Realização de testes em transações eletrônicas para obter segurança absoluta de que os controles do sistema impediram a ocorrência de quaisquer distorções relevantes ou atos intencionais de fraude no ciclo de receitas.
> (E) Aplicação de técnicas automatizadas (CAATs) para análise de 100% das transações de resultado, permitindo ao auditor emitir uma opinião de asseguração direta, dispensando o julgamento profissional sobre a natureza de movimentos atípicos detectados.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** <mark style="background:#fff88f">Indagar sobre termos não usuais perto do fim do período identifica cláusulas de reversão ou devolução que afetam o corte da receita</mark>. **(B)**, **(C)**, **(D)** e **(E)** usam termos absolutos ("principal e suficiente", "exaustiva", "segurança absoluta", "dispensando o julgamento"), incompatíveis com a auditoria, que dá segurança razoável.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Testes em Áreas Específicas das Demonstrações Contábeis;]] — vizinho · auditoria das contas de resultado (objetivos)
> > **Fonte:** resolução própria (NBC TA 240 e 330); cofre `MATERIAS/P1 - Auditoria.md:466`

### Q25

> [!question]- Q25 · Contabilidade Avançada · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Imóvel a prazo: ajuste a valor presente
> Em 31/12/2022, a empresa Incubadora S.A. adquiriu um imóvel que foi pago da seguinte forma: entrada, no valor de R$ 1.000.000; parcela de R$ 2.240.000, para ser paga em 31/12/2023; parcela de R$ 3.010.560, para ser paga em 31/12/2024. Os seguintes gastos adicionais foram pagos à vista pela empresa: impostos e taxas para registro do imóvel: R$ 100.000; reformas estruturais para deixar o imóvel em condições de uso: R$ 400.000. Incubadora S.A. reconheceu
>
> (A) um ganho de R$ 700.000 no resultado do ano de 2023.
> (B) uma despesa de depreciação de R$ 98.000 nos anos de 2023 e 2024.
> (C) um ativo no valor de R$ 6.750.560, em 31/12/2022.
> (D) <mark style="background:#affad1">um ativo no valor de R$ 5.900.000, em 31/12/2022.</mark>
> (E) um ativo no valor de R$ 5.400.000, em 31/12/2022.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** O custo é o preço à vista, ou seja, o **valor presente** das parcelas. A taxa implícita é 12% (2.240.000 / 1,12 = 2.000.000 e 3.010.560 / 1,12² = 2.400.000). <mark style="background:#fff88f">Ativo = 1.000.000 + 2.000.000 + 2.400.000 + 100.000 (registro) + 400.000 (reformas) = 5.900.000</mark>. **(C)** soma as parcelas sem ajuste; **(E)** esquece registro e reformas; **(A)** e **(B)** não decorrem da compra.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Ajuste a Valor Presente (CPC 12); e]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta); cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:310`

### Q26

> [!question]- Q26 · Contabilidade Avançada · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Debêntures com ágio e custo de transação (taxa efetiva)
> A empresa Sem Disponível S.A. fez uma captação de recursos por meio da emissão de debêntures, com as seguintes características: data da emissão 31/12/2023; valor da emissão R$ 40.000.000; taxa de juros contratada 10% ao ano (juros compostos); prazo de vencimento 15 anos; forma de pagamento: parcelas anuais iguais; valor das parcelas anuais R$ 5.258.951. Para a emissão e colocação das debêntures no mercado, a empresa incorreu em custos de transação no valor total de R$ 416.000 que foram pagos na data da emissão. Tendo em vista que havia uma expectativa de queda nas taxas de juros para os próximos anos, houve uma grande demanda pelas debêntures emitidas e a empresa conseguiu obter um valor superior ao desejado, vendendo-as por R$ 42.800.000. Como consequência, a taxa de custo efetivo da operação foi 9% ao ano (juros compostos). O impacto no resultado do ano de 2024 e o valor contábil líquido apresentado no Balanço Patrimonial de 31/12/2024 da empresa Sem Disponível S.A., decorrentes exclusivamente das debêntures emitidas, foram, em reais,
>
> (A) 4.016.000 e 41.557.049
> (B) 4.268.000 e 41.809.049
> (C) 3.958.400 e 38.283.449
> (D) 4.696.000 e 42.237.049
> (E) <mark style="background:#affad1">3.814.560 e 40.939.609</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** Registro inicial líquido de custos: 42.800.000 − 416.000 = 42.384.000. <mark style="background:#fff88f">Despesa de 2024 = 42.384.000 × 9% = 3.814.560</mark> (taxa efetiva sobre o valor líquido). Saldo = 42.384.000 + 3.814.560 − 5.258.951 (parcela paga) = 40.939.609.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Debêntures]] — marcado (callout `Prova anterior`)
> > [[P2 - Contabilidade Avançada e de Custos#- Empréstimos;]] — vizinho · valor contábil líquido × taxa efetiva
> > **Fonte:** resolução própria (conta); cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:944`

### Q27

> [!question]- Q27 · Contabilidade Avançada · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Ativos financeiros: resultado do período
> Uma empresa aplicou, no dia 01/12/2024, o valor total de R$ 1.200.000 em ativos financeiros. As aplicações e os respectivos valores foram classificados pela empresa da seguinte forma: R$ 600.000 são mensurados ao custo amortizado; R$ 450.000 são mensurados ao valor justo por meio de outros resultados abrangentes; R$ 150.000 são mensurados ao valor justo por meio do resultado. A taxa de juros contratada foi 1% ao mês para todos os títulos e os valores justos dos títulos, em 31/12/2024, eram os seguintes: títulos mensurados ao custo amortizado = R$ 612.000; títulos mensurados ao valor justo por meio de outros resultados abrangentes = R$ 459.000; títulos mensurados ao valor justo por meio do resultado = R$ 153.000. O valor registrado pela empresa na Demonstração do Resultado de 2024, referente exclusivamente às aplicações financeiras apresentadas, foi, em reais,
>
> (A) <mark style="background:#affad1">13.500</mark>
> (B) 18.000
> (C) 12.000
> (D) 24.000
> (E) 16.500
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Custo amortizado: só os juros, 600.000 × 1% = 6.000. Valor justo por OCI: os **juros** (450.000 × 1% = 4.500) vão ao resultado e o restante da variação (4.500) vai ao OCI. Valor justo por resultado: toda a variação, 3.000. <mark style="background:#fff88f">Resultado = 6.000 + 4.500 + 3.000 = 13.500</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Instrumentos Financeiros (CPC 48);]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta); cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:734`

### Q28

> [!question]- Q28 · Contabilidade Avançada · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — DVA: valor adicionado e parcela do pessoal
> A empresa Vendas Baratas S.A. apresentou a seguinte Demonstração do Resultado para o ano de 2024, com os valores expressos em reais.
>
> | Demonstração do Resultado – 01/01/2024 a 31/12/2024 | R$ |
> | --- | --- |
> | Receita Bruta de Vendas | 960.000 |
> | (–) Impostos sobre vendas | (220.000) |
> | (=) Receita Líquida | 740.000 |
> | (–) Custo das Mercadorias Vendidas | (300.000) |
> | (=) Lucro Bruto | 440.000 |
> | (–) Despesas operacionais: Salários | (40.000) |
> | INSS sobre salários (parcela da empresa) | (8.000) |
> | FGTS sobre salários | (3.200) |
> | Depreciação | (70.000) |
> | (=) Lucro antes do IR e CSLL | (318.800) |
> | (–) Despesa com IR e CSLL | (70.800) |
> | (=) Lucro Líquido | 248.000 |
>
> O valor dos tributos recuperáveis, referentes exclusivamente aos produtos que foram vendidos em 2024, era R$ 54.000. O valor adicionado gerado pela empresa e a parcela deste valor adicionado destinado a pessoal foram, em 2024, respectivamente e em reais,
>
> (A) 536.000 e 40.000
> (B) 606.000 e 51.200
> (C) <mark style="background:#affad1">536.000 e 43.200</mark>
> (D) 606.000 e 40.000
> (E) 590.000 e 43.200
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** Valor adicionado bruto = receita 960.000 − insumos (CMV 300.000 + tributos recuperáveis 54.000) = 606.000; menos depreciação 70.000: **valor adicionado líquido gerado = 536.000**. Na distribuição, <mark style="background:#fff88f">Pessoal = salários + FGTS = 43.200</mark> (o INSS patronal vai para "impostos, taxas e contribuições"). Fecha: 43.200 + governo (166.000 + 8.000 + 70.800) + lucro 248.000 = 536.000.
>
> > [!warning] ⚠️ Pegadinha da banca
> > **(B)** e **(D)** param no valor adicionado *bruto* (606.000); **(A)** e **(D)** tiram o FGTS do pessoal.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Demonstração do Valor Adicionado (CPC 09);]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta); cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:2101`

### Q29

> [!question]- Q29 · Contabilidade Avançada · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Venda a prazo em moeda estrangeira
> No dia 08/12/2024, uma empresa realizou uma venda a prazo, no valor total foi US$ 600.000, para um cliente no exterior. As cotações do dólar, em várias datas durante o mês de dezembro de 2024, foram as seguintes: 08/12/2024: R$ 5,20; 15/12/2024: R$ 5,25; 20/12/2024: R$ 5,28; 31/12/2024: R$ 5,50; média em 12/2024: R$ 5,30. O efeito no resultado de 2024 da empresa, exclusivamente em decorrência dessa transação, foi reconhecer uma receita de vendas, em reais, no valor de
>
> (A) <mark style="background:#affad1">R$ 3.120.000 e uma receita de variação cambial de R$ 180.000.</mark>
> (B) R$ 3.150.000 e uma receita de variação cambial de R$ 150.000.
> (C) R$ 3.120.000, apenas.
> (D) R$ 3.300.000, apenas.
> (E) R$ 3.180.000, apenas.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Receita pela cotação da data da transação: 600.000 × 5,20 = 3.120.000. O saldo a receber em dólar é reavaliado no fim do ano: <mark style="background:#fff88f">600.000 × (5,50 − 5,20) = 180.000 de receita de variação cambial</mark>. **(D)** usa a cotação de 31/12 para a receita; **(B)** e **(E)** usam cotações intermediárias.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Ajustes de Conversão de Câmbio (CPC 02);]] — vizinho · transações em moeda estrangeira (L1348)
> > **Fonte:** resolução própria (conta); cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:1348`

### Q30

> [!question]- Q30 · Contabilidade Avançada · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Arrendamento com opção de compra (CPC 06)
> Uma empresa realizou um contrato de arrendamento para a utilização de um equipamento, nas seguintes condições: data do contrato 30/11/2024; prazo do contrato 60 meses; periodicidade das parcelas: pagamentos mensais que se vencem sempre no último dia de cada mês; valor das parcelas mensais R$ 88.488,02. A empresa pretende adquirir o equipamento no final do prazo do contrato e, para isto, terá que pagar adicionalmente o valor de R$ 40.000,00 junto com a última parcela mensal. A empresa tem como política utilizar este tipo de equipamento por 8 anos, adota o método das quotas constantes para o cálculo da depreciação, e consegue vendê-lo no mercado secundário por R$ 1.120.000,00 no final da vida útil. A vida útil do equipamento, para fins fiscais, é 10 anos. A taxa implícita de juros do contrato de arrendamento é 1% ao mês e, na data de início do contrato, o valor justo do equipamento é R$ 3.900.000,00 e o valor presente das parcelas R$ 4.000.000,00. Os valores do saldo contábil do ativo em 31/12/2024 e o impacto total no resultado do ano de 2024 da empresa, exclusivamente em relação ao contrato realizado, foram, respectivamente e em reais:
>
> (A) 3.859.375,00 e 40.625,00
> (B) <mark style="background:#affad1">3.970.000,00 e 70.000,00</mark>
> (C) Zero (0,00) e 88.488,02
> (D) 3.859.375,00 e 79.625,00
> (E) 3.970.000,00 e 30.000,00
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** O ativo de direito de uso entra pelo valor presente das parcelas, 4.000.000. Como a empresa pretende comprar o bem, <mark style="background:#fff88f">deprecia pela vida útil econômica (8 anos), não pelo prazo do contrato</mark>: (4.000.000 − 1.120.000) / 96 meses = 30.000 por mês, e em dezembro/2024 só um mês. Ativo = 4.000.000 − 30.000 = 3.970.000. Juros do mês sobre o passivo = 4.000.000 × 1% = 40.000. Impacto no resultado = 30.000 + 40.000 = 70.000.
>
> > [!info] 🔗 Na matéria
> > — lacuna: Arrendamento (CPC 06): heading sem conteúdo
> > **Fonte:** resolução própria (conta; CPC 06)

### Q31

> [!question]- Q31 · Contabilidade Avançada · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Investimento em controlada: ágio, MEP e dividendos
> A empresa Desenvolvendo S.A. apresentava, no Balanço Patrimonial de 31/12/2023, o Patrimônio Líquido contabilizado pelo valor de R$ 50.000.000, sendo que o valor justo líquido dos seus ativos e passivos, nessa data, era R$ 60.000.000. A diferença entre esse valor justo e o valor contábil se refere a um terreno adquirido em 2015. A empresa Totalmente Desenvolvida S.A. adquiriu, nessa mesma data, 40% das ações da empresa Desenvolvendo S.A. pagando R$ 28.000.000 e passando a deter o seu controle. No ano de 2024, a empresa Desenvolvendo S.A. apurou o lucro líquido de R$ 10.000.000 e propôs a distribuição de dividendos no valor de R$ 4.000.000. Nas demonstrações contábeis individuais da empresa Totalmente Desenvolvida S.A., o valor apresentado no grupo Investimentos do Ativo não circulante, no Balanço Patrimonial de 31/12/2024, e o valor do resultado evidenciado na Demonstração do Resultado de 2024, decorrente exclusivamente do investimento efetuado na empresa Desenvolvendo S.A., foram, respectivamente e em reais,
>
> (A) 32.000.000 e 6.000.000
> (B) 22.400.000 e 1.600.000
> (C) 28.000.000 e 10.000.000
> (D) <mark style="background:#affad1">32.000.000 e 4.000.000</mark>
> (E) 24.000.000 e 2.400.000
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** Nas demonstrações individuais, a controlada se avalia pelo MEP, e o investimento inclui ágio e mais-valia na conta única: custo 28.000.000. <mark style="background:#fff88f">Equivalência = 40% × 10.000.000 = 4.000.000</mark> (a mais-valia do terreno só amortiza quando o terreno for realizado). Dividendo apenas **proposto** não reduz o investimento até ser declarado. Investimento = 28.000.000 + 4.000.000 = 32.000.000.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Investimentos MEP (CPC 18);]] — vizinho · a nota não traz o ágio dentro do investimento nem o dividendo apenas proposto
> > [[P2 - Contabilidade Avançada e de Custos#- Goodwill]] — vizinho · ágio no investimento
> > **Fonte:** resolução própria (conta); cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:1776`

### Q32

> [!question]- Q32 · Contabilidade Avançada · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — DFC pelo método indireto: caixa das operações
> Os Balanços Patrimoniais da empresa Cosméticos Masculinos S.A., publicados em 31/12/2023 e 31/12/2024 são apresentados a seguir:
>
> | Ativo | 31/12/2023 | 31/12/2024 |
> | --- | --- | --- |
> | Ativo circulante | 4.752.000 | 10.476.000 |
> | Caixa e Equivalentes de Caixa | 360.000 | 3.492.000 |
> | Valores a Receber de Clientes | 2.016.000 | 3.528.000 |
> | (−) Perdas Estimadas com Clientes | – | (72.000) |
> | Estoques | 2.376.000 | 3.528.000 |
> | Ativo não circulante | 5.184.000 | 6.048.000 |
> | Investimentos: Participações Societárias | 504.000 | 1.296.000 |
> | Imobilizado: Veículos | 3.024.000 | 4.752.000 |
> | Imobilizado: Terrenos | 1.656.000 | – |
> | TOTAL DO ATIVO | 9.936.000 | 16.524.000 |
>
> | Passivo (cabeçalho impresso "31/12/2022") | 31/12/2023 | 31/12/2024 |
> | --- | --- | --- |
> | Passivo circulante | 5.616.000 | 9.511.028 |
> | Fornecedores | 2.376.000 | 2.354.400 |
> | Dividendos a Pagar | – | 68.948 |
> | IRPJ e CSSL a pagar | – | 103.680 |
> | Empréstimos | 3.240.000 | 6.984.000 |
> | Passivo não circulante | – | 720.000 |
> | Provisão Riscos Ambiental | – | 720.000 |
> | Patrimônio Líquido | 4.320.000 | 6.292.972 |
> | Capital | 3.600.000 | 5.400.000 |
> | Reservas de Lucros | 720.000 | 892.972 |
> | TOTAL DO PASSIVO + PL | 9.936.000 | 16.524.000 |
>
> Demonstração do Resultado de 2024: Receitas de Vendas 14.688.000; (−) Custo dos Produtos Vendidos (9.360.000); (=) Resultado com Mercadorias 5.328.000; (−) Despesas Operacionais: Depreciação (432.000), Despesa com Provisão (720.000), Perdas Estimadas com Clientes (72.000), Outras despesas operacionais (3.614.400), total (4.838.400); (+) Outras Receitas e Despesas: Resultado de Equivalência Patrimonial 216.000, Despesas Financeiras (864.000), Lucro na Venda de Terrenos 504.000; (=) Resultado antes dos impostos 345.600; (−) IRPJ e CSSL (103.680); (=) Resultado Líquido 241.920. Informações adicionais de 2024: a empresa não efetuou qualquer pagamento relacionado com os empréstimos e juros; não vendeu participações societárias nem veículos; o aumento de Capital ocorreu com a emissão de novas ações.
>
> O valor correspondente ao Caixa gerado nas Atividades Operacionais no ano de 2024 da empresa Cosméticos Masculinos S.A. foi, em reais:
>
> (A) 1.044.000 (negativo).
> (B) <mark style="background:#affad1">972.000 (negativo).</mark>
> (C) 1.731.600 (positivo).
> (D) 2.217.600 (positivo).
> (E) 468.000 (negativo).
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** Método indireto, partindo do lucro líquido de 241.920: + depreciação 432.000 + provisão 720.000 + perdas estimadas 72.000 − equivalência 216.000 − lucro na venda de terrenos 504.000 (vai para investimento) + despesas financeiras 864.000 (juros não pagos, vão para financiamento) = 1.609.920. Variações do giro: clientes −1.512.000; estoques −1.152.000; fornecedores −21.600; IRPJ a pagar +103.680. <mark style="background:#fff88f">Caixa das operações = 1.609.920 − 2.581.920 = −972.000 (negativo)</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#- Demonstração de Fluxo de Caixa (CPC 03)]] — vizinho · panorama da DFC; o método indireto está em Método direto × indireto
> > [[P2 - Contabilidade Avançada e de Custos#Método direto × indireto]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta, conferida em Python); cofre `MATERIAS/P2 - Contabilidade Avançada e de Custos.md:2322`

### Q33

> [!question]- Q33 · Contabilidade de Custos · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Custeio por absorção: custo unitário
> (Informações das questões 33 e 34: uma empresa fabrica e vende um único produto; em julho de 2025 produziu integralmente 2.000 unidades. Custos e despesas variáveis: mão de obra direta R$ 24 por unidade; matéria-prima R$ 48 por unidade; despesas variáveis R$ 12 por unidade. Custos e despesas fixas: custos fixos diretos R$ 24.000; custos fixos indiretos R$ 72.000; despesas fixas R$ 48.000.) Se a empresa adota o método de custeio por absorção, o custo unitário da produção no mês de julho de 2025 foi, em reais,
>
> (A) 144
> (B) 132
> (C) 72
> (D) 156
> (E) <mark style="background:#affad1">120</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** Absorção inclui **todos** os custos de produção (variáveis e fixos) e exclui despesas: MOD 24 + MP 48 = 72 por unidade; fixos (24.000 + 72.000) / 2.000 = 48. <mark style="background:#fff88f">Custo unitário = 72 + 48 = 120</mark>. **(A)** soma a despesa variável (12) e outras; **(C)** é só o variável.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#Custeio por Absorção: Caso Geral sem Departamentalização]] — vizinho · o heading só tem o tracker, sem texto
> > **Fonte:** resolução própria (conta)

### Q34

> [!question]- Q34 · Contabilidade de Custos · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Ponto de equilíbrio contábil
> (Informações das questões 33 e 34, acima.) O preço unitário de venda praticado pela empresa é R$ 800, os impostos sobre a venda correspondem a 20% e a empresa paga comissões de venda de 7%. Tanto os impostos sobre a venda como as comissões de venda são calculados sobre o preço de venda. O ponto de equilíbrio contábil da empresa, em quantidade de unidades vendidas, é:
>
> (A) 201
> (B) 259
> (C) <mark style="background:#affad1">288</mark>
> (D) 192
> (E) 218
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** Margem de contribuição unitária = 800 − 160 (impostos) − 56 (comissão) − 84 (MOD 24 + MP 48 + despesa variável 12) = 500. Custos e despesas fixos = 24.000 + 72.000 + 48.000 = 144.000. <mark style="background:#fff88f">PE = 144.000 / 500 = 288 unidades</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#Ponto de Equilíbrio]] — vizinho · o heading só traz o arredondamento do ponto de equilíbrio
> > **Fonte:** resolução própria (conta)

### Q35

> [!question]- Q35 · Contabilidade de Custos · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — ABC: custo total de pesquisa de mercado
> Uma empresa de marketing oferece dois tipos de serviços aos seus clientes: pesquisa de mercado e divulgação de produtos. Os custos diretos e o preço cobrado para cada tipo de serviço são os seguintes: pesquisa de mercado, custos diretos R$ 10.000 por projeto e preço R$ 40.000 por projeto; divulgação de produtos, custos diretos R$ 62.400 por produto/ano e preço R$ 144.000 por produto/ano. Os custos indiretos anuais da empresa totalizaram R$ 1.060.000 e foram referentes às seguintes atividades: estudo de novos mercados R$ 100.000 por ano; análise jurídica R$ 200.000 por ano; entrega de relatórios R$ 760.000 por ano. Os direcionadores de custos anuais dessas atividades e os percentuais consumidos por cada tipo de serviço foram:
>
> | Direcionador | Pesquisa de mercado | Divulgação de produtos |
> | --- | --- | --- |
> | Tempo de estudo de novos mercados (horas) | 60% | 40% |
> | Número de lotes de análise jurídica | 30% | 70% |
> | Preparação e entrega de relatórios | 20% | 80% |
>
> No ano de 2024, a empresa desenvolveu 10 projetos de pesquisa de mercado e prestou 20 serviços de divulgação de produtos no ano. Se a empresa adota o Custeio Baseado em Atividades (ABC), o custo total do serviço pesquisa de mercado no ano de 2024 foi, em reais:
>
> (A) <mark style="background:#affad1">372.000</mark>
> (B) 272.000
> (C) 100.000
> (D) 630.000
> (E) 282.000
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Custos diretos: 10 × 10.000 = 100.000. Indiretos pelos direcionadores: 60% × 100.000 = 60.000; 30% × 200.000 = 60.000; 20% × 760.000 = 152.000 (total 272.000). <mark style="background:#fff88f">Custo total = 100.000 + 272.000 = 372.000</mark>. **(B)** esquece os diretos.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#Custeio Baseado em Atividades (ABC)]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta)

### Q36

> [!question]- Q36 · Contabilidade de Custos · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — ABC: lucro bruto da divulgação de produtos
> (Informações das questões 35 e 36, acima.) Se a empresa adota o Custeio Baseado em Atividades (ABC), o lucro bruto apurado em 2024, exclusivamente para o serviço divulgação de produtos, foi, em reais:
>
> (A) 2.029.600
> (B) 2.092.000
> (C) 1.632.000
> (D) 1.102.000
> (E) <mark style="background:#affad1">844.000</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** Receita = 20 × 144.000 = 2.880.000. Custos diretos = 20 × 62.400 = 1.248.000. Indiretos: 40% × 100.000 + 70% × 200.000 + 80% × 760.000 = 40.000 + 140.000 + 608.000 = 788.000. <mark style="background:#fff88f">Lucro bruto = 2.880.000 − 1.248.000 − 788.000 = 844.000</mark>.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Contabilidade Avançada e de Custos#Custeio Baseado em Atividades (ABC)]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta)

### Q37

> [!question]- Q37 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — ISS, ICMS e súmulas vinculantes
> De acordo com as disciplinas estabelecidas na Constituição Federal, nas Leis Complementares nº 87, de 13 de setembro de 1996, e nº 116, de 31 de julho de 2003, bem como com o entendimento consagrado em Súmulas Vinculantes, em matéria tributária, editadas pelo Supremo Tribunal Federal
>
> (A) a realização da pintura de quadro, feita por encomenda, para celebrar o aniversário de funcionamento de uma empresa, está sujeita ao ICMS, desde que a tela, as tintas e o desenho a ser pintado sejam fornecidos pelo encomendante da obra.
> (B) na prestação de serviços de transporte, de Goiânia para Brasília, não incide nem ISS, nem ICMS, pois o Distrito Federal não é Estado, nem é dividido em Municípios, por expressa determinação constitucional (art. 32, caput, da Constituição Federal).
> (C) a prestação de serviço de recauchutagem de pneus de caminhões está sujeita à incidência do ICMS apenas quando o material aplicado representar mais de 70% do custo do serviço prestado.
> (D) <mark style="background:#affad1">a locação de veículo automotor não está sujeita à incidência do ISS, mas a prestação de serviço de transporte com início e término dentro do Município de Aparecida de Goiânia/GO está sujeita a esse imposto.</mark>
> (E) na confecção de uniformes para os funcionários da empresa de restaurantes "Baratão de Goiás", com tecido, botões, zíperes e linha fornecidos pela empresa de restaurantes, incide o ISS sobre o serviço de alfaiataria e costura, e o ICMS sobre os materiais fornecidos pela empresa de restaurantes, na data da saída desses itens da empresa de restaurantes.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** <mark style="background:#fff88f">SV 31: é inconstitucional o ISS sobre locação de bens móveis</mark>; já o transporte dentro de um só Município é serviço da lista da LC 116 (item 16), sujeito ao ISS. **(B)** o transporte intermunicipal para o DF é tributado pelo ICMS (o DF tem as competências estaduais); **(A)** a pintura por encomenda com material do encomendante é serviço (ISS); **(C)** a recauchutagem é serviço da lista (item 14.04), e o "70% do custo" é invenção; **(E)** o material do tomador não gera ICMS na prestação de serviço de costura.
>
> > [!quote]- 📜 Texto literal — Súmula Vinculante 31 (STF)
> > É inconstitucional a incidência do Imposto sobre Serviços de Qualquer Natureza - ISS sobre operações de locação de bens móveis.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#2. Imposto sobre Serviços - ISS]] — vizinho · a SV 31 só está na wiki
> > [[Sumulas Vinculantes - Direito Tributario]] — vizinho · SV 31
> > **Fonte:** wiki `wiki/concepts/Sumulas Vinculantes - Direito Tributario.md:36`; cofre `MATERIAS/P2 - Direito Tributário.md:4272`; demais pontos: resolução própria (LC 116, itens 14.04 e 16)

### Q38

> [!question]- Q38 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Moratória (art. 154 CTN), denúncia espontânea e lançamento
> Em 2025, foram proferidas decisões definitivas em processos administrativos tributários decorrentes de lançamentos de ofício do ICMS, feitos em nome de empresa contribuinte daquele Estado, acusando-a de duas práticas infracionais, a saber: I. falta de pagamento do ICMS, por erro deliberado na aplicação da alíquota, pois simulou-se a realização de operações que tinham alíquotas inferiores às das operações efetivamente realizadas (decisão definitiva proferida em maio de 2025); e II. falta de emissão de documentos fiscais, relativamente a operações e prestações tributadas (decisão definitiva proferida em outubro de 2025). Em ambos os casos, houve aplicação das penalidades correspondentes, bem como a exigência do ICMS devido em relação a cada uma delas. As referidas decisões mantiveram as respectivas exigências fiscais, nos exatos termos dos lançamentos de ofício efetuados. Em maio de 2025, a referida empresa apresentou à Secretaria da Fazenda daquele Estado denúncia espontânea de infrações relativas ao creditamento do ICMS. Todavia, essa empresa não pôde efetuar o pagamento do crédito tributário devido, relativamente ao objeto da denúncia, por não ter a menor ideia do quantum devido. Por causa disso, ao apresentar sua autodenúncia, a empresa solicitou que a autoridade fiscal arbitrasse o montante do crédito tributário a ser depositado por ela. O arbitramento foi feito em junho de 2025, o depósito foi efetuado em julho do mesmo ano, mas o valor desse crédito tributário só se tornou definitivamente constituído em novembro de 2025. Em setembro de 2025, o referido Estado promulgou lei específica, concedendo moratória de caráter individual para as infrações de falta de pagamento do ICMS, por erro na aplicação da alíquota, e de caráter geral, para as infrações de creditamento indevido e de falta de emissão de documento fiscal. De acordo com o Código Tributário Nacional,
>
> (A) as infrações objeto de denúncia espontânea só são alcançadas pela moratória, quando a moratória tiver sido concedida em caráter individual.
> (B) tanto a infração referente à falta de emissão de documento fiscal como a infração referente à falta de pagamento do imposto, por erro na aplicação da alíquota, poderão beneficiar-se da moratória.
> (C) não podem beneficiar-se de moratória os créditos tributários que tenham sido objeto de denúncia espontânea.
> (D) a moratória concedida alcançará tanto as infrações descritas, que foram objeto de lançamento de ofício, seguido de processo administrativo tributário, como aquelas objeto de denúncia espontânea.
> (E) <mark style="background:#affad1">a moratória concedida não alcançará as infrações que foram objeto de lançamento de ofício, seguido de processo administrativo tributário, nem aquelas objeto de denúncia espontânea.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** Art. 154: <mark style="background:#fff88f">a moratória abrange os créditos definitivamente constituídos à data da lei ou com lançamento já iniciado por ato notificado, e não aproveita dolo, fraude ou simulação</mark> (parágrafo único). A infração I tem simulação, então fica de fora. A II só teve a decisão definitiva em outubro, depois da lei de setembro, e a denúncia espontânea só se tornou definitivamente constituída em novembro, também depois. **(A)**, **(C)** e **(D)** erram sobre a denúncia espontânea; **(B)** inclui a infração I, com simulação.
>
> > [!quote]- 📜 Texto literal — art. 154, CTN
> > Art. 154 Salvo disposição de lei em contrário, a moratória somente abrange os créditos definitivamente constituídos à data da lei ou do despacho que a conceder, ou cujo lançamento já tenha sido iniciado àquela data por ato regularmente notificado ao sujeito passivo.
> > Parágrafo único. A moratória não aproveita aos casos de dolo, fraude ou simulação do sujeito passivo ou do terceiro em benefício daquele.
>
> > [!warning] ⚠️ Gabarito × resolução
> > O enunciado é ambíguo: pelo art. 154, a infração II também seria alcançada se o lançamento de ofício já tivesse sido iniciado e notificado antes da lei de setembro (a questão não diz a data do lançamento). O gabarito E só fecha na leitura estrita de "definitivamente constituído". Há recurso público pedindo a anulação.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Moratória (arts. 152 a 155)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:1522`; recurso público https://concursos.estrategia.com/portal/concurso-sefaz-go-2026-recursos-gabarito-prova-objetiva/

### Q39

> [!question]- Q39 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Simples Nacional: sócio no exterior e transporte de passageiros
> Rafael e Alexandre, irmãos, nasceram, viveram e constituíram família, sempre na mesma cidade ribeirinha, localizada na divisa entre dois Estados da Região Centro-Oeste do Brasil. Em 2020, esses irmãos foram trabalhar fora do país, mas, em fevereiro de 2025, pensaram em retornar à sua cidade natal, onde desejavam abrir, em sociedade, uma empresa de pequeno porte, dedicada ao transporte intramunicipal, intermunicipal e interestadual de passageiros, nas modalidades fluvial ou rodoviária. Com base nos fatos acima narrados e na disciplina estabelecida na Lei Complementar nº 123, de 14 de dezembro de 2006, esses irmãos, após abrir sua empresa e ter atendido às demais exigências legais, poderão prestar os serviços de transporte acima mencionados, bem como recolher os impostos e as contribuições na forma do Simples Nacional, como empresa de pequeno porte,
>
> (A) depois de terem transferido os domicílios de ambos para o Brasil, e desde que a empresa preste os serviços de transporte, interestadual e intermunicipal, na modalidade rodoviária.
> (B) se pelo menos um dos irmãos transferir seu domicílio para o Brasil, e se a empresa só prestar serviço de transporte intermunicipal entre Municípios de um mesmo Estado.
> (C) <mark style="background:#affad1">depois de terem transferido os domicílios de ambos para o Brasil, e se a empresa prestar serviço de transporte intramunicipal de passageiros.</mark>
> (D) se pelo menos um dos irmãos transferir seu domicílio para o Brasil, e se a empresa não prestar serviço de transporte intramunicipal de passageiros.
> (E) se a empresa prestar o serviço de transporte interestadual e intermunicipal, na modalidade rodoviária.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** Primeiro, o Simples veda empresa com sócio **domiciliado no exterior**, então os **dois** precisam transferir o domicílio. Depois, <mark style="background:#fff88f">o transporte intermunicipal e interestadual de passageiros é vedado, salvo na modalidade fluvial ou com características de transporte urbano ou metropolitano</mark>; o intramunicipal é permitido. **(A)** e **(E)** mantêm o rodoviário intermunicipal/interestadual, vedado; **(B)** e **(D)** exigem só um dos sócios.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Das Vedações da LC 123: quem fica fora do tratamento diferenciado (art. 3º, §§4º a 6º da LC nº 123/2006)]] — vizinho · as vedações da LC 123 em geral; o inciso do sócio no exterior e o transporte estão no heading dos Tributos e Contribuições
> > [[P2 - Direito Tributário#Dos Tributos e Contribuições (arts. 12 a 41 da LC nº 123/2006)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:2912` (sócio no exterior) e `:2895` (transporte)

### Q40

> [!question]- Q40 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Decadência: art. 150, §4º × art. 173, I
> Durante os trabalhos de fiscalização realizados em contribuinte do ICMS, em maio de 2025, a autoridade fiscal apurou as seguintes infrações, todas elas cometidas pelo contribuinte, em 06 de fevereiro de 2020, uma quinta-feira, relativamente a operações tributadas não incluídas na substituição tributária, com retenção antecipada do imposto:
> I. venda de mercadoria, sem a necessária emissão da respectiva Nota Fiscal e, consequentemente, sem a sua escrituração a débito, sem o cômputo do valor do imposto na apuração do saldo do período e, por fim, sem o seu pagamento, sendo que, no período, apurou-se saldo devedor de ICMS.
> II. emissão de Nota Fiscal com valor da operação subfaturado, pois essa operação, formalizada entre contribuintes, foi comprovadamente realizada por valor três vezes superior àquele que constou do documento fiscal emitido, sendo que o ICMS devido foi calculado sobre o valor constante da Nota Fiscal.
> III. emissão de Nota Fiscal com erro na determinação da base de cálculo, pois o contribuinte, por mera desinformação, não atentou para o fato de que, na data em que a operação foi realizada, já havia terminado o prazo que a lei estadual havia concedido para a aplicação de redução de base de cálculo do ICMS em tais operações; o valor do imposto, embora calculado a menos, foi, todavia, devidamente escriturado, apurado e pago.
> Tendo em vista as informações acima e as regras do Código Tributário Nacional referentes ao lançamento do imposto e à extinção do crédito tributário, verifica-se que, ao concluir sua fiscalização, em maio de 2025, a autoridade fiscal poderia efetuar o lançamento de ofício em relação às situações descritas APENAS em
>
> (A) II e III.
> (B) III.
> (C) I.
> (D) <mark style="background:#affad1">I e II.</mark>
> (E) I e III.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** Fato gerador em 06/02/2020. O ICMS é lançado por homologação: com pagamento antecipado e **sem dolo**, vale o art. 150, §4º (5 anos do fato gerador, até 06/02/2025). Na **III** (erro, valor devidamente escriturado e pago a menor), a decadência já ocorreu em maio de 2025. Na **I** não houve pagamento nenhum, e na **II** há simulação (valor três vezes superior): aplica-se o art. 173, I, com prazo de 01/01/2021 a 31/12/2025, e o lançamento ainda é possível. <mark style="background:#fff88f">Sem pagamento ou com dolo, fraude ou simulação, conta-se pelo art. 173, I, não pelo 150, §4º</mark>.
>
> > [!warning] ⚠️ Pegadinha da banca
> > Os três itens têm o mesmo fato gerador; o que muda a regra é o pagamento antecipado e o dolo.
>
> > [!quote]- 📜 Texto literal — art. 150, § 4º, CTN
> > § 4º Se a lei não fixar prazo à homologação, será ele de 5 (cinco) anos, a contar da ocorrência do fato gerador; expirado esse prazo sem que a Fazenda Pública se tenha pronunciado, considera-se homologado o lançamento e definitivamente extinto o crédito, salvo se comprovada a ocorrência de dolo, fraude ou simulação.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Decadência e prescrição (arts. 173 e 174)]] — marcado (callout `Prova anterior`)
> > [[P2 - Direito Tributário#Lançamento]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:1435` e `:1756`; o caso "sem pagamento → 173, I": resolução própria (STJ, REsp 973.733/SC)

### Q41

> [!question]- Q41 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — ICMS: manutenção de crédito, estorno e saldo credor
> Determinada empresa, localizada na Região Centro-Oeste do Brasil, realizou diversas operações de circulação de mercadoria, no exercício de 2025, dentre as quais se destacam as seguintes:
> I. exportações de mercadorias para o exterior, com manutenção do crédito do ICMS pelas suas aquisições, no montante de R$ 50.000,00;
> II. aquisições de mercadorias dentro do Estado, pelo valor de R$ 100.000,00, com crédito de R$ 19.000,00, e posterior revenda de todas elas, em operações interestaduais entre contribuintes, pelo valor de R$ 130.000,00, com débito de R$ 15.600,00;
> III. operações de saída de mercadorias com isenção do ICMS, no valor de R$ 60.000,00, com direito à manutenção de crédito autorizada pela legislação, sendo que essas mercadorias foram adquiridas de contribuintes do imposto, por R$ 40.000,00, em operações interestaduais, com crédito de ICMS no montante de R$ 2.800,00.
> Com base nas informações acima e nas disciplinas estabelecidas pela Constituição Federal de 1988 e pela Lei Complementar nº 87, de 13 de setembro de 1996, esse contribuinte
>
> (A) deverá estornar o valor de R$ 2.800,00, referido no item III, porque, nos casos de saída de mercadoria com isenção, a legislação só poderia autorizar a manutenção do crédito do imposto, se esse valor tivesse sido objeto de débito, pelo remetente da mercadoria, em favor do mesmo Estado em que ocorre a subsequente saída isenta, o que não é o caso.
> (B) <mark style="background:#affad1">poderá manter, em sua escrita fiscal, valores de créditos maiores do que os valores de débitos, conforme ocorre no item II, pois esse procedimento está de acordo com as regras constitucionais e legais referentes à não cumulatividade do ICMS.</mark>
> (C) deverá proceder ao estorno da importância de R$ 3.400,00, referentes às operações descritas no item II, pois não se trata de operações de saída de mercadorias não tributadas, nem isentas.
> (D) não poderá manter o crédito de R$ 2.800,00, referido no item III, mesmo com legislação permitindo essa manutenção, pois essa manutenção só é facultada em casos de operações de saída com não incidência do imposto, mas não com isenção.
> (E) não poderá manter o crédito do ICMS referido no item I, porque a finalidade do creditamento do imposto é compensar os créditos pelas aquisições de mercadorias, com os subsequentes débitos pelas operações de saídas dessas mesmas mercadorias; desse modo, se não houver débito pelas saídas, não pode ser mantido o crédito pelas entradas, pois não há risco de cumulatividade do ICMS, quando não há saída tributada.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** No item II o crédito (19.000) é maior que o débito (15.600): <mark style="background:#fff88f">saldo credor é consequência normal da não cumulatividade e pode ser mantido na escrita</mark>. **(E)** a CF garante o aproveitamento do crédito na exportação (art. 155, §2º, X, a); **(D)** a LC 87 permite a lei autorizar a manutenção também na isenção; **(A)** a "condição de débito no mesmo Estado" é invenção; **(C)** o item II é saída tributada, sem estorno.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#Vedações ao crédito, estorno e manutenção de crédito]] — vizinho · estorno e exportação (alternativa E); o saldo credor da alternativa B não está nessa nota
> > **Fonte:** cofre `tag arquivo-sefaz-ba: MATERIAS/P2 - Legislação Tributária Estadual (BA).md:1403` (e `:89`, CF art. 155, §2º, XII, f)

### Q42

> [!question]- Q42 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Progressividade do ITCD
> De acordo com a Constituição Federal, a progressividade do ITCD será estabelecida levando-se em conta
>
> (A) tanto o valor total da herança deixada, como o grau de parentesco entre o autor da herança e o legatário.
> (B) a condição de herdeiro legal ou de herdeiro testamentário, exceto nas situações em que o autor da herança não tenha deixado herdeiros legais.
> (C) o grau de parentesco entre o doador e o donatário.
> (D) o valor total da herança deixada aos herdeiros legais.
> (E) <mark style="background:#affad1">o valor do quinhão recebido pelo herdeiro.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** A CF (art. 155, §1º, na redação da EC 132) manda o ITCMD ser progressivo em razão do **valor da transmissão**; o STF (RE 562.045) entende que a alíquota se gradua pelo **valor do quinhão** recebido por cada herdeiro, e não pelo monte total nem pelo parentesco. **(A)**, **(C)** e **(D)** usam parentesco ou monte total; **(B)** inventa o critério da natureza do herdeiro.
>
> > [!info] 🔗 Na matéria
> > Alíquotas (art. 9º) (nota da Bahia, arquivada) — vizinho · progressividade do ITCMD (L844)
> > **Fonte:** cofre `tag arquivo-sefaz-ba: MATERIAS/P2 - Legislação Tributária Estadual (BA).md:844`; "quinhão": resolução própria (RE 562.045/RS)

### Q43

> [!question]- Q43 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — ICMS-Circulação Única: natureza pelo fato gerador
> Determinado Estado brasileiro decidiu instituir, em 2024, por meio de lei ordinária, o ICMS-Circulação Única, que seria um imposto relacionado à propriedade de relógios de pulso de luxo, de ponteiros motorizados que fazem movimento circular, de fabricação estrangeira, de marcas e modelos específicos, constantes de relação publicada em Diário Oficial, sendo que o fato gerador desse imposto seria a propriedade do relógio, no dia 1º de janeiro de cada exercício. De acordo com a Constituição Federal e com o Código Tributário Nacional, o
>
> (A) <mark style="background:#affad1">referido Estado não poderia criar esse imposto, pois o fato de ele ser denominado ICMS-Circulação Única não reflete a verdadeira natureza jurídica desse tributo, pois o seu fato gerador evidencia que se trata de imposto sobre a propriedade de relógios de pulso.</mark>
> (B) referido Estado poderia criar esse imposto, até que fosse promulgada lei complementar federal a respeito dessa matéria, pois ele representa um desdobramento do próprio ICMS, que é imposto de competência estadual.
> (C) referido Estado poderia criar esse imposto, com esses contornos jurídicos, desde que fosse por meio de lei complementar, e não por meio de lei ordinária.
> (D) ICMS-Circulação Única poderia ser instituído pelo referido Estado, pois a tributação dos referidos relógios de pulso mantém paralelismo com a tributação de veículos automotores, que sofrem a incidência do ICMS, na saída da montadora ou na importação do exterior, e que, posteriormente, sofrem a incidência anual do IPVA.
> (E) referido Estado poderia criar esse imposto, por lei ordinária, pois, além de ele representar desdobramento da atribuição de competência para instituir o ICMS, o fato de ele incidir uma só vez, por exercício, impediria que ele fosse cumulativo.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Art. 4º, CTN: <mark style="background:#fff88f">a natureza jurídica do tributo é determinada pelo fato gerador, sendo irrelevante a denominação</mark>. O fato gerador é a **propriedade** de relógio, que não está entre os impostos estaduais (a propriedade de veículos automotores, IPVA, é exceção expressa). **(B)**, **(C)** e **(E)** tratam como desdobramento do ICMS, o que o nome não faz; **(D)** o paralelismo com o IPVA não vale: o IPVA tem previsão constitucional própria.
>
> > [!quote]- 📜 Texto literal — art. 4º, CTN
> > Art. 4º A natureza jurídica específica do tributo é determinada pelo fato gerador da respectiva obrigação, sendo irrelevantes para qualificá-la:
>
> > [!info] 🔗 Na matéria
> > [[P2 - Direito Tributário#Conceito de Tributo;]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Direito Tributário.md:82`

### Q44

> [!question]- Q44 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Crime material tributário: lançamento definitivo (SV 24)
> De acordo com o inciso VII do § 4º do art. 1º da Lei Complementar nº 105, de 10 de janeiro de 2001, a quebra de sigilo sobre informações referentes a contribuinte poderá ser decretada, quando necessária para apuração de ocorrência de qualquer ilícito, em qualquer fase do inquérito ou do processo judicial, em relação a diversos crimes, inclusive em relação àqueles contra a ordem tributária, cabendo ao Fisco prestar as informações necessárias. Por sua vez, a Súmula Vinculante nº 24, do Supremo Tribunal Federal, considera que o crime material contra a ordem tributária não está tipificado, antes do lançamento definitivo do tributo. Na vigência dessa norma e desse entendimento, determinada autoridade fiscal estadual, em 14 de abril de 2025, lavrou termo de início de fiscalização no estabelecimento da empresa "JJ & ZZ", contribuinte do ICMS, fixando um prazo de 60 dias para a conclusão dos trabalhos, cujo término ocorreu em 13 de junho de 2025. Antes desse término, porém, em 11 de junho de 2025, em decorrência das infrações apuradas, a autoridade fiscal promoveu a lavratura do instrumento de lançamento de ofício, exigindo o ICMS considerado devido e impondo a penalidade cabível, mas a empresa só foi notificada dessa lavratura no dia 17 de junho de 2025. Em 25 de junho de 2025, a empresa apresentou impugnação ao lançamento efetuado, dando início ao respectivo processo administrativo tributário. Em 25 de novembro de 2025, tornou-se definitiva a decisão proferida no citado processo, mantendo integralmente as exigências feitas no instrumento de lançamento. Em 04 de fevereiro de 2026, o débito fiscal foi inscrito em dívida ativa estadual, porque a empresa não pagou a importância devida. As infrações identificadas pela autoridade fiscal configuram, no entender desta autoridade, crime contra a ordem tributária. Considerando as informações acima, as regras do CTN aplicáveis ao caso, as normas da Lei Complementar nº 105, de 10 de janeiro de 2001, bem como o entendimento expresso na Súmula Vinculante nº 24, do Supremo Tribunal Federal, a referida tipificação do crime ocorreu em
>
> (A) <mark style="background:#affad1">25 de novembro de 2025.</mark>
> (B) 04 de fevereiro de 2026.
> (C) 16 de junho de 2025.
> (D) 11 de junho de 2025.
> (E) 17 de junho de 2025.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Pela **SV 24**, o crime material só se tipifica com o **lançamento definitivo**, isto é, quando se encerra a discussão administrativa: <mark style="background:#fff88f">a decisão administrativa definitiva de 25/11/2025</mark>. **(D)** é a data da lavratura; **(E)** da notificação; **(C)** não corresponde a ato do enunciado; **(B)** a inscrição em dívida ativa é posterior e não é o marco.
>
> > [!warning] ⚠️ Pegadinha da banca
> > O lançamento "existe" desde a lavratura e a notificação, mas só é **definitivo** após o contencioso administrativo; a banca põe datas de ato (11 e 17/06) e de inscrição (04/02/2026) como iscas.
>
> > [!quote]- 📜 Texto literal — Súmula Vinculante 24 (STF)
> > Não se tipifica crime material contra a ordem tributária, previsto no art. 1º, incisos I a IV, da Lei 8.137/90, antes do lançamento definitivo do tributo.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Penal#Crimes dos particulares (arts. 1º e 2º da Lei 8.137 de 1990)]] — marcado (callout `Prova anterior`)
> > [[Sumulas Vinculantes - Direito Tributario]] — vizinho · SV 24
> > [[P2 - Direito Tributário#Sigilo bancário e acesso do Fisco (LC 105/2001)]] — vizinho · o § 4º da LC 105 (inquérito e processo); a regra decisiva é a SV 24 (wiki)
> > **Fonte:** cofre `MATERIAS/P1 - Penal.md` (heading acima; o trecho está no callout `Prova anterior` da nota, com a SV 24 do STF); wiki `wiki/concepts/Sumulas Vinculantes - Direito Tributario.md:30`; `tag arquivo-sefaz-ba: MATERIAS/P2 - Legislação Tributária Estadual (BA).md:498`

### Q45

> [!question]- Q45 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Não confisco e multas por sonegação
> A Constituição Federal de 1988, no inciso IV do caput do seu art. 150, consagra o denominado princípio do não confisco. De acordo com essa regra constitucional, é vedado à União, aos Estados, ao Distrito Federal e aos Municípios utilizar
>
> (A) imposto com efeito de confisco, mas essa regra também alcança as penalidades pecuniárias, porque o Superior Tribunal de Justiça classifica as penalidades como sendo impostos sancionatórios.
> (B) imposto com efeito de confisco, sendo que o Senado Federal vedou a aplicação dessa regra às penalidades pecuniárias por sonegação de imposto, até que venha a ser editada lei complementar federal sobre essa matéria.
> (C) <mark style="background:#affad1">tributo com efeito de confisco, sendo que o Supremo Tribunal Federal estendeu a aplicação dessa regra também às penalidades pecuniárias por sonegação de imposto.</mark>
> (D) imposto com efeito de confisco, sendo que o Superior Tribunal de Justiça vedou a aplicação dessa regra às penalidades pecuniárias por sonegação de imposto.
> (E) tributo com efeito de confisco, mas essa regra também alcança as penalidades pecuniárias, porque o Supremo Tribunal Federal classifica as penalidades como uma das modalidades de tributo.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** O art. 150, IV veda utilizar **tributo** com efeito de confisco, e <mark style="background:#fff88f">o STF estendeu a vedação às multas, inclusive às de sonegação</mark>, sem classificá-las como tributo. **(A)**, **(B)** e **(D)** dizem "imposto" (a CF diz "tributo") e atribuem a outro órgão (STJ, Senado) a solução; **(E)** acerta o alcance mas erra o motivo: multa não é tributo (art. 3º, CTN).
>
> > [!info] 🔗 Na matéria
> > [[P1 - Direito Constitucional#Limitações do Poder de Tributar (arts. 150 a 152 da CF/1988)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P1 - Direito Constitucional.md:3053`

### Q46

> [!question]- Q46 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — LC 192/2022: ICMS monofásico sobre combustíveis
> A LC nº 192/2022 define os combustíveis sobre os quais o ICMS incidirá uma única vez, nos termos do artigo 155, § 2º, XII, h, c/c §§ 4º e 5º da Constituição Federal, e dá outras providências. Segundo a referida Lei Complementar,
>
> (A) aos incentivos e favores fiscais, relativos ao ICMS, nas operações com os combustíveis de que trata esta Lei, inclusive nos casos de isenção ou redução de base de cálculo, não se aplica o disposto na Lei Complementar nº 24/1975.
> (B) considera-se ocorrido o fato gerador do ICMS, incidente uma única vez, nos termos desta Lei, no momento da extração, fabricação ou importação, o que ocorrer primeiro.
> (C) as alíquotas do ICMS serão definidas mediante lei ordinária estadual e poderão ser diferenciadas por produto, por origem dos insumos e por impacto ao meio ambiente.
> (D) <mark style="background:#affad1">nas operações com os combustíveis derivados de petróleo, o ICMS caberá ao Estado onde ocorrer o consumo, não se aplicando a regra de não incidência do imposto nas operações interestaduais, prevista na alínea b do inciso X do § 2º do art. 155 da Constituição Federal.</mark>
> (E) dentre os combustíveis sobre os quais o ICMS incidirá uma única vez encontram-se: o gás liquefeito de petróleo (GLP), ainda que derivado do gás natural, o álcool etílico hidratado combustível e o carvão mineral.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** Na incidência única (art. 155, §4º, I, CF), <mark style="background:#fff88f">o ICMS é do Estado onde ocorre o consumo, e não vale a não incidência das operações interestaduais com combustíveis (art. 155, §2º, X, b)</mark>. As demais não consegui conferir no texto da LC 192 (fora do cofre); a (D) é a única que coincide com a CF.
>
> > [!warning] ⚠️ Gabarito × resolução
> > A LC 192/2022 não está no cofre; resolução apoiada no art. 155 da CF e no gabarito preliminar. Não conferi o texto da LC.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#- ICMS na CF/88 e leis complementares nacionais: combustíveis (LC 192/2022)]] — vizinho · heading vazio
> > — lacuna: LC 192/2022
> > **Fonte:** gabarito preliminar; cofre `MATERIAS/P1 - Direito Constitucional.md:3132` (CF, art. 155, §2º, X)

### Q47

> [!question]- Q47 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — LC 87/96: quem é contribuinte do ICMS
> A LC nº 87/1996 dispõe sobre o ICMS e dá outras providências. Segundo a referida Lei, para fins de ICMS, o contribuinte é
>
> (A) <mark style="background:#affad1">qualquer pessoa, física ou jurídica, que realize, com habitualidade ou em volume que caracterize intuito comercial, operações de circulação de mercadoria ou prestações de serviços de transporte interestadual e intermunicipal e de comunicação, ainda que as operações e as prestações se iniciem no exterior.</mark>
> (B) a pessoa jurídica, ou entidade não personalizada, que realize, com habitualidade mensal ou em volume suficiente para configurar atividade empresarial, operações de circulação de bem ou mercadoria, ou ainda prestações de serviços de transporte ou de comunicação, cujo local de ocorrência do fato gerador seja no Brasil.
> (C) o consumidor destinatário do bem, mercadoria ou serviço, na hipótese de o remetente ou o prestador não ser contribuinte, ou ser optante pelo Regime do Simples Nacional.
> (D) qualquer pessoa ou entidade sem personalidade, que seja indicada em norma jurídica estadual ou distrital, como obrigada a pagar o imposto.
> (E) a pessoa física que adquira mercadoria ou bem, penhorado, apreendido ou abandonado, em leilão realizado pela Justiça ou pela administração pública.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** É a redação literal do **art. 4º, caput, da LC 87**: <mark style="background:#fff88f">qualquer pessoa, física ou jurídica, que realize, com habitualidade ou em volume que caracterize intuito comercial, operações de circulação de mercadoria ou prestações de transporte interestadual e intermunicipal e de comunicação</mark>. **(B)** restringe a pessoa jurídica e inventa "habitualidade mensal"; **(C)** o consumidor só é contribuinte nas hipóteses do §1º; **(D)** é a definição de responsável; **(E)** o arrematante é contribuinte só no caso do §1º, V, sem a condição restritiva.
>
> > [!warning] ⚠️ Pegadinha da banca
> > A errada (B) troca "habitualidade ou intuito comercial" por "habitualidade mensal" e restringe a pessoa jurídica.
>
> > [!quote]- 📜 Texto literal — art. 4º, LC 87/1996
> > Art. 4º Contribuinte é qualquer pessoa, física ou jurídica, que realize, com habitualidade ou em volume que caracterize intuito comercial, operações de circulação de mercadoria ou prestações de serviços de transporte interestadual e intermunicipal e de comunicação, ainda que as operações e as prestações se iniciem no exterior.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#- Lei Complementar nº 87/96]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `tag arquivo-sefaz-ba: MATERIAS/P2 - Legislação Tributária Estadual (BA).md:120`

### Q48

> [!question]- Q48 · Direito Tributário · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — LC 24/75: convênios de ICMS
> A LC nº 24/1975 dispõe sobre os convênios para a concessão de isenções do imposto sobre operações relativas à circulação de mercadorias e dá outras providências. Segundo esta Lei,
>
> (A) considerar-se-á rejeitado o convênio que não for expressamente ratificado por decreto do Poder Executivo de todos os 26 Estados e do Distrito Federal, ou, nos casos de proposta de revogação de convênio anterior, pelo Poder Executivo de, no mínimo, metade mais uma das Unidades da Federação.
> (B) os convênios celebrados na forma e condições previstas definirão as condições gerais em que os Entes competentes poderão conceder, unilateralmente, anistia, remissão, transação, moratória, isenção, redução de base de cálculo, crédito outorgado e outros benefícios referentes ao ICMS.
> (C) os convênios ratificados na forma prevista na referida Lei obrigam todas as Unidades da Federação, exceto as que, regularmente convocadas, tenham decidido não enviar representantes para a reunião.
> (D) a inobservância de seus dispositivos pelo Chefe do Poder Executivo acarretará a perda de mandato e a inelegibilidade por 8 anos.
> (E) <mark style="background:#affad1">os convênios celebrados podem dispor que a aplicação de qualquer de suas cláusulas seja limitada a uma ou a algumas Unidades da Federação.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** É o texto da LC 24: <mark style="background:#fff88f">os convênios podem dispor que a aplicação de qualquer de suas cláusulas seja limitada a uma ou a algumas Unidades da Federação</mark>. **(A)** a ratificação pode ser expressa **ou tácita** (art. 4º, §2º); **(B)** "unilateralmente" contraria o convênio, e a concessão exige decisão unânime (art. 2º, §2º); **(C)** os convênios obrigam todas as UFs, inclusive as que, convocadas, não se fizeram representar (art. 7º); **(D)** as sanções da LC 24 são fiscais (nulidade do ato, ineficácia do crédito), não perda de mandato.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#- Lei Complementar nº 24/75]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `tag arquivo-sefaz-ba: MATERIAS/P2 - Legislação Tributária Estadual (BA).md:407`

### Q49

> [!question]- Q49 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Art. 149-B: mesmas regras para IBS e CBS
> No âmbito da Reforma Tributária prevista na EC nº 132/2023, relativamente ao IBS e CBS, por determinação constitucional expressa, tais tributos observarão as mesmas regras em relação a
>
> (A) regimes específicos, diferenciados ou favorecidos de tributação e cobrança dos valores devidos informados pelo sujeito passivo.
> (B) <mark style="background:#affad1">fatos geradores, bases de cálculo, hipóteses de não incidência e imunidades.</mark>
> (C) regras de creditamento, regras de não cumulatividade e regras de prazo de pagamento e de parcelamento do tributo.
> (D) hipóteses de incidência, hipóteses de não incidência, competência e procedimento de fiscalização.
> (E) sujeitos passivos, prazo de pagamento e julgamento no contencioso tributário administrativo e judicial.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** O art. 149-B lista as regras comuns: <mark style="background:#fff88f">fatos geradores, bases de cálculo, não incidência e sujeitos passivos; imunidades; regimes específicos, diferenciados ou favorecidos; não cumulatividade e creditamento</mark>. **(B)** é a única que só traz itens dessa lista. **(A)** acrescenta "cobrança dos valores devidos"; **(C)**, **(D)** e **(E)** acrescentam prazo de pagamento, parcelamento, competência, fiscalização ou contencioso, que a lista não contém.
>
> > [!warning] ⚠️ Pegadinha da banca
> > As erradas misturam itens certos do 149-B com itens que ele não traz (prazo de pagamento, parcelamento, fiscalização, contencioso).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Contribuições e Administração Pública (arts. 149-A, 149-B e 149-C)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:312`

### Q50

> [!question]- Q50 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — LC 214: conceito de fornecimento
> Para fins de incidência do IBS e CBS, nos termos da LC nº 214/2025, considera-se fornecimento
>
> (A) indireto aquele em que o fabricante vende o produto ao atacadista, e este o vende ao comerciante varejista, que, finalmente, o vende ao consumidor final não contribuinte dos referidos tributos.
> (B) a entrega efetiva de coisa móvel, que configure a tradição e a transferência da titularidade de coisa imóvel, ou bem imaterial, pela anotação no registro competente; não se aplicando o termo para direito ou prestação de serviço.
> (C) <mark style="background:#affad1">a entrega ou disponibilização de bem material; a instituição, transferência, cessão, concessão, licenciamento ou disponibilização de bem imaterial, inclusive direito; e a prestação ou disponibilização de serviço.</mark>
> (D) o ato de dar ou entregar algo a alguém, quando quem dá ou entrega é contribuinte dos tributos citados ou transportador, e quem recebe não é contribuinte.
> (E) de diferentes bens e de serviços, relativamente a uma mesma operação, quando os diferentes bens e serviços entregues nessa operação têm códigos distintos no registro de estoque gerencial e contábil, mas idênticos códigos fiscais.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** Fornecimento é <mark style="background:#fff88f">entrega ou disponibilização de bem material; instituição, transferência, cessão, concessão, licenciamento ou disponibilização de bem imaterial, inclusive direito; e prestação ou disponibilização de serviço</mark> (art. 3º, II). As demais criam conceitos (cadeia de venda, só imóvel, só dar a quem não é contribuinte) que a lei não traz.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Neutralidade e definições (LC 214, arts. 2º e 3º)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:563`

### Q51

> [!question]- Q51 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Momento do fato gerador do IBS e da CBS
> Para fins de incidência do IBS e CBS, nos termos da LC nº 214/2025, considera-se ocorrido o fato gerador do IBS e da CBS no momento
>
> (A) do fornecimento, nas operações com bens ou com serviços, ainda que de execução continuada, mas não no caso de execução fracionada.
> (B) do pagamento ou depósito do preço, na hipótese de aquisições de bens em leilão judicial.
> (C) do fornecimento, nas operações com bens ou com serviços, exceto no caso de execução continuada ou fracionada.
> (D) <mark style="background:#affad1">do fornecimento, nas operações com bens ou com serviços, ainda que de execução continuada ou fracionada.</mark>
> (E) da aquisição do bem, na hipótese de aquisições de bens pela administração pública direta, por autarquias e por fundações públicas.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** Art. 10: <mark style="background:#fff88f">o fato gerador ocorre no momento do fornecimento, ainda que de execução continuada ou fracionada</mark>. **(A)** e **(C)** excluem a execução fracionada ou continuada; **(E)** nas compras da administração direta o fato gerador é o **pagamento** (§2º); **(B)** no leilão judicial o marco é o da licitação, não o pagamento ou depósito do preço.
>
> > [!warning] ⚠️ Pegadinha da banca
> > Três alternativas começam igual ("do fornecimento") e divergem só no fecho: "ainda que" (certa) × "exceto" ou "mas não" (erradas).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Momento de ocorrência do fato gerador (art. 10)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:723` e `:725`

### Q52

> [!question]- Q52 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — IBS/CBS nas compras públicas (art. 149-C)
> No âmbito da Reforma Tributária prevista na EC nº 132/2023, segundo a Constituição Federal, o produto da arrecadação do IBS e da CBS, incidentes sobre operações contratadas pela administração pública direta, por autarquias e por fundações públicas, inclusive suas importações,
>
> (A) <mark style="background:#affad1">será integralmente destinado ao ente federativo contratante, mediante redução a zero das alíquotas dos tributos devidos aos demais entes e equivalente elevação da alíquota do tributo devido ao ente contratante, observado o disposto em lei complementar.</mark>
> (B) deve ser remetido ao Fundo de Desenvolvimento Nacional, para os fins estabelecidos na norma que instituiu o referido fundo.
> (C) será destinado integralmente ao Município da localização do órgão adquirente, atendendo ao princípio do destino, aplicável a ambos os tributos.
> (D) deve ser compartilhado pela União e pelo Estado de localização do destinatário, que, por sua vez, deve remeter 25% de sua fração ao Município do destino.
> (E) deve ser utilizado como crédito presumido pelo fornecedor, que, em contrapartida, deve reduzir 75% do montante, no preço do bem ou serviço fornecido à administração pública.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Art. 149-C: <mark style="background:#fff88f">o produto vai integralmente ao ente contratante, com redução a zero das alíquotas dos demais entes e elevação equivalente da alíquota do contratante</mark>. **(B)**, **(C)**, **(D)** e **(E)** inventam destino (fundo, sempre Município, partilha 25%) ou mecanismo de crédito presumido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Contribuições e Administração Pública (arts. 149-A, 149-B e 149-C)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:325`

### Q53

> [!question]- Q53 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Comitê Gestor: retenção do saldo credor e cashback
> Segundo a Constituição Federal, para fins de distribuição do produto da arrecadação do IBS, o Comitê Gestor do Imposto sobre Bens e Serviços
>
> (A) remeterá de ofício o montante equivalente ao saldo acumulado de créditos do imposto não compensados pelos contribuintes, aos contribuintes, aos responsáveis ou aos titulares, no prazo de três dias após encerrado o período da apuração.
> (B) <mark style="background:#affad1">reterá montante equivalente ao saldo acumulado de créditos do imposto não compensados pelos contribuintes e não ressarcidos ao final de cada período de apuração, e o equivalente aos valores decorrentes das hipóteses de devolução do imposto a pessoas físicas, com o objetivo de reduzir as desigualdades de renda.</mark>
> (C) fará o cálculo e distribuirá o produto da arrecadação do imposto, vedada qualquer dedução ou retenção, ao ente federativo de destino das operações sujeitas ao imposto.
> (D) tem competência para elaborar e publicar as regras sobre distribuição do produto da arrecadação do imposto, disciplinando, entre outros aspectos, os critérios, a sua forma de cálculo e o tratamento em caso de inadimplência.
> (E) disporá sobre os critérios para a definição do destino da operação, que poderá ser, inclusive, o local da venda, e que receberá todo o valor referente ao imposto arrecadado, vedadas deduções ou retenções.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** Art. 156-A, §4º: <mark style="background:#fff88f">o Comitê Gestor retém o saldo acumulado de créditos não compensados nem ressarcidos e os valores da devolução do imposto a pessoas físicas (cashback)</mark>, e distribui o restante ao ente de destino. **(C)** e **(E)** vedam deduções, mas há retenção; **(A)** o prazo de três dias é invenção; **(D)** as regras de distribuição estão na lei complementar, não são editadas pelo Comitê.
>
> > [!quote]- 📜 Texto literal — art. 156-A, § 4º, CF/1988 (texto da nota)
> > I - reterá montante equivalente ao saldo acumulado de créditos do imposto não compensados pelos contribuintes e não ressarcidos ao final de cada período de apuração e aos valores decorrentes do cumprimento do § 5º, VIII (cashback);
> > II - distribuirá o produto da arrecadação do imposto, deduzida a retenção do inciso I, ao ente federativo de destino das operações que não tenham gerado creditamento.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Comitê Gestor do IBS: distribuição do produto da arrecadação (**GURUJA**)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:550`

### Q54

> [!question]- Q54 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Fundo Nacional de Desenvolvimento Regional (FNDR)
> Segundo a Constituição Federal, na redação dada pela EC nº 132/2023, o Fundo Nacional de Desenvolvimento Regional,
>
> (A) <mark style="background:#affad1">tem o objetivo de reduzir as desigualdades regionais e sociais, mediante a entrega de recursos da União aos Estados e ao Distrito Federal para, entre outros, promover ações com vistas ao desenvolvimento científico e tecnológico e à inovação.</mark>
> (B) tem como objetivo mediato o desenvolvimento regional, e como objetivos imediatos, entre outros, a redução da miséria absoluta, da mortalidade infantil e da criminalidade regionais.
> (C) tem como objetivo reduzir a miséria e a pobreza nacional, mediante, entre outras ações, o fomento das atividades produtivas, com elevado potencial de geração de lucros e ganhos.
> (D) deve financiar e fomentar o cinema e a arte regional, para, entre outros objetivos, estimular o turismo interno e internacional, e a venda de produtos rústicos e artesanais, feitos na região.
> (E) deve financiar, diretamente, investidores e empresários, nacionais ou estrangeiros, que apresentem projetos de investimentos, a serem implantados em regiões pobres e menos desenvolvidas, a fim de compensar os elevados custos de operar na região.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Art. 159-A: <mark style="background:#fff88f">o FNDR visa reduzir as desigualdades regionais e sociais, com recursos da União aos Estados e ao DF</mark> para estudos, projetos e obras de infraestrutura, fomento a atividades produtivas de emprego e renda e desenvolvimento científico, tecnológico e inovação. **(C)** troca "emprego e renda" por "lucros e ganhos"; **(B)**, **(D)** e **(E)** inventam objetivos ou financiam investidores diretamente.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Repartição das receitas tributárias (arts. 158 a 162)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:486`

### Q55

> [!question]- Q55 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — LC 214: modalidades de pagamento
> A LC nº 214/2025 estabelece as modalidades de pagamento de IBS e CBS. Dentre as modalidades previstas na referida lei, encontra-se
>
> (A) o lançamento a débito, em saldo de tributos federais a ressarcir, ou de ICMS, de qualquer Estado, a restituir, inclusive a título de ressarcimento de ICMS-ST do contribuinte, para pagar IBS e CBS.
> (B) <mark style="background:#affad1">o recolhimento, pelo adquirente, por opção deste, que será exercida exclusivamente mediante o recolhimento do IBS e da CBS incidentes sobre a operação.</mark>
> (C) a compensação com créditos de IBS, CBS, ICMS, ISS, IPI e COFINS, apropriados pelo contribuinte, sujeito passivo do tributo.
> (D) o pagamento por sujeito passivo de IBS e CBS, que não seja o contribuinte, nem o vendedor ou o adquirente na operação, nem o responsável pelo valor devido, mas esteja usando saldo credor dos tributos para liquidar débitos de terceiros, mediante transferência vinculada de saldo credor.
> (E) a averbação em garantia, prestada por prestadores de serviços de pagamento eletrônico ou instituições operadoras de sistemas de pagamentos, para pagamento dividido de múltiplos contribuintes em conjunto.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** Art. 27, IV e art. 36: <mark style="background:#fff88f">o adquirente do regime regular pode recolher o IBS e a CBS da operação, e essa opção se exerce exclusivamente pelo recolhimento</mark>. **(C)** a compensação é com créditos de IBS e CBS, não de ICMS, ISS, IPI ou COFINS; **(A)**, **(D)** e **(E)** criam modalidades que o art. 27 não traz (créditos de outros tributos, terceiro com transferência de saldo, averbação em garantia).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Modalidades de extinção dos débitos (arts. 27 e 28)]] — marcado (callout `Prova anterior`)
> > [[P2 - Reforma Tributária#Recolhimento pelo adquirente e pelo responsável (arts. 36 e 37)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:907` e `:986`

### Q56

> [!question]- Q56 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — LC 214: fato gerador na importação
> A LC nº 214/2025 define os fatos geradores do IBS e da CBS na importação, bem como as suas características. Conforme a referida lei,
>
> (A) na importação de serviço ou de bem imaterial, inclusive direitos, considera-se ocorrido o fato gerador do IBS e da CBS no momento do pagamento da compra, seja em dólares americanos ou em moeda nacional.
> (B) na importação de serviço ou de bem imaterial, inclusive direitos, o contribuinte do IBS e da CBS, nas aquisições feitas por adquirente não contribuinte dos tributos, será o fornecedor no exterior; no caso de omissão, o responsável será o agente financeiro que viabilizar o pagamento da compra.
> (C) <mark style="background:#affad1">considera-se importação de serviço ou de bem imaterial, inclusive direitos, o fornecimento realizado por residente ou domiciliado no exterior, cujo consumo ocorra no País, ainda que o fornecimento seja realizado no exterior.</mark>
> (D) na importação de bens materiais, a base de cálculo do IBS e da CBS é o valor aduaneiro, excluídos os valores do Imposto de Importação, Imposto Seletivo, ICMS, ISS, PIS, COFINS e IPI, e dos próprios IBS e CBS.
> (E) na importação de bens materiais, é contribuinte do IBS e da CBS apenas a pessoa física definida nos termos do Código Civil que seja o importador ou o adquirente da mercadoria entrepostada.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** Art. 64: <mark style="background:#fff88f">é importação o fornecimento por residente ou domiciliado no exterior cujo consumo ocorra no País, ainda que realizado no exterior</mark>. **(A)** o fato gerador segue o art. 10, não o pagamento; **(B)** o contribuinte é o adquirente (art. 64, §5º); **(D)** a base inclui o II e o IS (só IPI, ICMS e ISS ficam fora); **(E)** o importador pode ser pessoa física ou jurídica (art. 72).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Importações: incidência e bens imateriais e serviços (arts. 63 e 64)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:1146`; base de cálculo: `:1156`

### Q57

> [!question]- Q57 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Local da operação: retirada na loja e entrega em casa
> Antônio, residente em Goiânia/GO, foi até a cidade de Goiás/GO, também conhecida como "Goiás Velha", para fazer compras de produtos de consumo doméstico, para sua residência, na loja de Bernardo, seu amigo de longa data. Escolheu as mercadorias, passou no caixa, pagou as compras e as colocou em seu carro, para levar para casa. Chegando em casa, percebeu que faltaram alguns itens que esqueceu de comprar. Ligou ao amigo Bernardo, que informou que tinha os itens e que poderia fazer a entrega na casa de Antônio, no dia seguinte, sem cobrar o frete. Antônio aceitou a gentileza, e fez a segunda compra, finalizando sua lista de compras da semana. Para fins de incidência do IBS e CBS, nos termos da LC nº 214/2025, em vista dos fatos descritos, considera-se local da operação,
>
> (A) em ambos os casos, o endereço da residência de Antônio, pois ambos os tributos adotam o princípio de destino.
> (B) na primeira compra, para o IBS, o endereço da loja de Bernardo, e para a CBS, o endereço da residência de Antônio; na segunda compra, o endereço da loja de Bernardo, para IBS e CBS.
> (C) nas duas compras, no caso do IBS, o endereço da residência de Antônio, pois o IBS adota o princípio de destino, e no caso da CBS, o endereço da loja de Bernardo, pois este tributo adota o princípio da origem.
> (D) em ambos os casos, o endereço da loja de Bernardo, pois ambos os tributos adotam o princípio de origem.
> (E) <mark style="background:#affad1">na primeira compra, o endereço da loja de Bernardo e, na segunda compra, o endereço da residência de Antônio.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** Bem móvel material: <mark style="background:#fff88f">local da entrega ou disponibilização ao destinatário</mark>. Na 1ª compra, a entrega ocorre na loja (Antônio retira): local = loja de Bernardo. Na 2ª, a operação é **não presencial** (entrega em casa): o local é o destino final indicado pelo adquirente, a residência de Antônio. **(A)** e **(D)** tratam as duas igual; **(B)** e **(C)** separam IBS e CBS, que têm a mesma regra de local.
>
> > [!quote]- 📜 Texto literal — art. 11, I, LC 214/2025 (texto da nota)
> > I. Bem móvel material — entrega ou disponibilização ao destinatário
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Local da operação (art. 11)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:752` (inciso I) e `:769` (§1º, I, operação não presencial)

### Q58

> [!question]- Q58 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Base de cálculo do IBS e da CBS (por fora)
> Carlos, gerente de vendas da empresa Vende Muito Ltda., vendeu para Daniela 10 unidades do produto P1, pelo valor de mil reais cada, totalizando dez mil reais, e deu um desconto, de quantidade, de 20%, cobrando apenas 8 mil reais pela venda, como constou no documento fiscal emitido. Neste valor estão incluídos ICMS, no montante de 960 reais, e PIS/COFINS, no montante de 400 reais. O IBS incide pela alíquota de 15% e a CBS pela alíquota de 10%, também já incluídos no valor total cobrado de Daniela. Considerando o disposto na LC nº 214/2025, os valores das Bases de Cálculo do IBS e da CBS serão, respectivamente, de
>
> (A) R$ 7.513,04 e R$ 7.854,55
> (B) R$ 6.400,00 e R$ 6.400,00
> (C) <mark style="background:#affad1">R$ 5.312,00 e R$ 5.312,00</mark>
> (D) R$ 5.773,91 e R$ 6.036,36
> (E) R$ 8.640,00 e R$ 8.640,00
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** O desconto de quantidade é incondicional (já está no valor de 8.000). De 2026 a 2032 **ICMS e PIS/COFINS ficam fora** da base, e o IBS e a CBS também (cálculo "por fora"): 8.000 − 960 − 400 = 6.640; <mark style="background:#fff88f">base = 6.640 / (1 + 0,15 + 0,10) = 5.312,00 para os dois tributos</mark>. **(B)** só tira ICMS e PIS/COFINS do 8.000 sem tirar IBS/CBS (6.640 ≠ 6.400 também); **(A)** e **(D)** dividem por alíquotas separadas; **(E)** soma de volta o desconto.
>
> > [!warning] ⚠️ Pegadinha da banca
> > A base é a mesma para IBS e CBS (valor da operação sem os dois tributos); "alíquota 15% e 10%" não vira duas bases diferentes.
>
> > [!quote]- 📜 Texto literal — art. 12, § 2º, LC 214/2025 (texto da nota)
> > § 2º — não integram: IBS e CBS incidentes; IPI; descontos incondicionais; reembolsos por conta e ordem de terceiros (documento em nome do terceiro); de 1º/1/2026 a 31/12/2032, o montante dos tributos dos arts. 155, II, 156, III, 195, I, "b" e IV, e do PIS/Pasep (art. 239); a COSIP (art. 149-A).
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Base de cálculo: complementos (arts. 12 e 13)]] — marcado (callout `Prova anterior`)
> > **Fonte:** resolução própria (conta, conferida em Python); cofre `MATERIAS/P2 - Reforma Tributária.md:780`

### Q59

> [!question]- Q59 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Não contribuintes que podem optar pelo regime regular
> A LC nº 214/2025 identifica tanto as pessoas e entidades que são contribuintes do IBS e da CBS, como as que não são contribuintes, exceto no caso de importarem algo diretamente do exterior. Todavia, dentre os listados como não contribuintes, alguns podem optar por serem contribuintes, pelo regime regular, como é o caso, por exemplo,
>
> (A) do condomínio em imóvel urbano indiviso, com uma casa residencial, formado em decorrência de inventário e partilha, após a morte do proprietário anterior.
> (B) do transportador autônomo de pessoas, na modalidade táxi ou aplicativo.
> (C) da entidade ou unidade de natureza econômico-contábil, sem fins lucrativos, que presta serviços de planos de assistência à saúde, sob a modalidade de autogestão.
> (D) <mark style="background:#affad1">da sociedade em conta de participação, sem personalidade jurídica.</mark>
> (E) do consórcio de venda de veículos, com ou sem sorteio, e do consórcio de venda de casas populares.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** O art. 26, §1º, deixa optar pelo regime regular as entidades sem personalidade dos incisos I a III: <mark style="background:#fff88f">condomínio edilício, consórcio (art. 278 da Lei 6.404) e sociedade em conta de participação</mark>, além do nanoempreendedor, do produtor rural e do transportador autônomo **de carga**. **(A)** não é condomínio edilício; **(B)** o autônomo de carga pode optar, não o de pessoas; **(C)** a autogestão de saúde é não contribuinte e passa a contribuinte só se descumprir o art. 14 do CTN; **(E)** o consórcio do art. 26 é o empresarial (Lei 6.404), não o de venda de bens a consumidores.
>
> > [!warning] ⚠️ Pegadinha da banca
> > "Consórcio" aparece na (E), mas o do art. 26 é o consórcio de empresas (Lei 6.404, art. 278), não o consórcio de consumidores.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Não contribuintes (art. 26)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:889` e `:890`

### Q60

> [!question]- Q60 · Reforma Tributária · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Exportação de serviço: consumo no exterior
> O IBS e a CBS não incidem sobre as exportações de bens e de serviços para o exterior, por determinação constitucional. Conforme a LC nº 214/2015 (sic),
>
> (A) a imunidade do IBS e da CBS sobre a exportação de bens materiais somente se aplica às exportações, ou operações análogas, com saída efetiva do bem do território nacional.
> (B) <mark style="background:#affad1">considera-se exportação de serviço ou de bem imaterial, inclusive direitos, o fornecimento para residente ou domiciliado no exterior e consumo no exterior.</mark>
> (C) no fornecimento de bens materiais com o fim específico de exportação, destinado a empresa comercial exportadora, não incide o IBS e a CBS, pois tal operação se encontra albergada pela imunidade constitucional destes tributos.
> (D) na hipótese de serviço ou de bem imaterial, inclusive direitos, considera-se efetuada a exportação para o exterior no momento em que o adquirente, localizado no exterior, paga o preço da aquisição realizada, ainda que, para isto, utilize moeda nacional ou instituição financeira nacional.
> (E) na hipótese de haver fornecimento de serviços ou de bens imateriais, inclusive direitos, concomitantemente no território nacional e no exterior, o fornecimento, como um todo, será considerado exportação.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** Art. 80: <mark style="background:#fff88f">é exportação de serviço ou bem imaterial o fornecimento para residente ou domiciliado no exterior e consumo no exterior</mark>. **(A)** a imunidade alcança também bens sem saída do território (art. 81); **(C)** a venda a comercial exportadora é **suspensão** (art. 82), não imunidade; **(D)** o momento não é o do pagamento; **(E)** só a parcela executada ou consumida no exterior é exportação.
>
> > [!warning] ⚠️ Pegadinha da banca
> > (C) troca "suspensão" por "imunidade"; (E) estende ao todo o que só vale para a parcela no exterior.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Exportações (arts. 79 a 83)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P2 - Reforma Tributária.md:1165` (arts. 79 e 80), `:1168` (art. 81) e `:1170` (art. 82)

### Q61

> [!question]- Q61 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — CTEG: definições de ICMS (ativo imobilizado e animais)
> (Questões 61 a 69 baseiam-se na Lei nº 11.651, de 26 de dezembro de 1991, que institui o Código Tributário do Estado de Goiás, doravante denominado CTEG.) Segundo o CTEG, relativamente ao ICMS, para os efeitos da legislação tributária,
>
> (A) considera-se saída deste Estado, em operação interestadual, a mercadoria encontrada em trânsito sem destino conhecido, em situação fiscal irregular, aplicável, no caso, a alíquota fixada pelo Senado.
> (B) considera-se operação de circulação de mercadorias os fatos econômicos, juridicamente revelados pela lei tributária, limitados às etapas de compra e venda, de bens e serviços, inclusive de direitos, com o objetivo de lucro.
> (C) são relevantes, para caracterizar a operação como industrialização, o processo utilizado para obtenção do produto, a localização e as condições das instalações e dos equipamentos empregados.
> (D) <mark style="background:#affad1">não se consideram bens do ativo imobilizado os reprodutores, as matrizes e os demais animais, inclusive aves, de cria ou de trabalho na atividade agrícola.</mark>
> (E) considera-se mercadoria qualquer bem móvel ou imóvel, novo ou usado, inclusive produtos naturais, semoventes e energia elétrica, extraído, gerado, produzido ou adquirido com qualquer objetivo.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** Pelo gabarito preliminar, o CTEG exclui do ativo imobilizado os reprodutores, matrizes e demais animais de cria ou de trabalho. O texto do CTEG não foi conferido (a cópia que consegui abrir era antiga e truncada).
>
> > [!warning] ⚠️ Gabarito × resolução
> > Resposta pelo gabarito preliminar. Mercadoria é bem **móvel** (a alternativa E acrescenta "ou imóvel"), o que é regra geral de ICMS, mas o restante não foi lido na lei.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#Incidência do ICMS — hipóteses]] — vizinho · incidência do ICMS (nota da Bahia)
> > — lacuna: Código Tributário do Estado de Goiás (Lei 11.651/1991)
> > **Fonte:** gabarito preliminar

### Q62

> [!question]- Q62 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — CTEG: momento do fato gerador do ICMS
> Segundo o CTEG, considera-se ocorrido o fato gerador do ICMS, no momento
>
> (A) da verificação da existência de mercadoria a vender, em estabelecimento de contribuinte localizado em território goiano, ainda não vendida e sem destinatário certo.
> (B) da entrega da mercadoria ou bem exportado ao exterior, ocorrida após o desembaraço aduaneiro.
> (C) <mark style="background:#affad1">da constatação de que não ocorreu a efetiva saída do Estado de Goiás da mercadoria que tenha adentrado, com documentação fiscal indicando como destino outra unidade da Federação.</mark>
> (D) da verificação da ocorrência de furto, roubo ou deterioração de mercadoria ou serviço no estabelecimento de contribuinte localizado no Estado.
> (E) do uso, do consumo, da integração ao ativo imobilizado ou da revenda, relativamente à mercadoria adquirida, em período anterior, para a respectiva finalidade, proveniente de fornecedor localizado no Estado.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** Pelo gabarito preliminar, o fato gerador se dá quando se constata que a mercadoria que entrou em Goiás com documento para outra UF não saiu do Estado. O texto do CTEG não foi conferido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#Fato gerador — momento da ocorrência]] — vizinho · momento do fato gerador do ICMS (nota da Bahia)
> > — lacuna: Código Tributário do Estado de Goiás (art. 13)
> > **Fonte:** gabarito preliminar

### Q63

> [!question]- Q63 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — CTEG: ICMS incide também na entrada interestadual para uso e consumo
> Segundo o CTEG, o ICMS incide, também,
>
> (A) <mark style="background:#affad1">na entrada, no território goiano, de mercadoria ou bem oriundos de outro Estado, adquiridos por contribuinte e destinados ao seu uso, consumo final ou à integração ao seu ativo imobilizado.</mark>
> (B) na saída de mercadoria, destinada à empresa comercial exportadora, inclusive tradings, localizada em outro Estado, ainda que realizada com o fim específico de exportação para o exterior.
> (C) na saída decorrente de alienação de mercadorias integradas ao ativo imobilizado do contribuinte.
> (D) na saída interna de mercadoria destinada à industrialização ou outros tratamentos, tais como beneficiamento, classificação, imunização, embalagem, secagem, acasalamento, engorda e criação; mesmo que o produto ou seu resultante retorne ao estabelecimento de origem.
> (E) na prestação de serviços de transporte, com início no território do Estado e término no território de outro Estado, no Brasil, ainda que vinculada a operações de exportação de mercadorias para o exterior.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Pelo gabarito preliminar, o CTEG tributa a entrada de mercadoria de outro Estado para uso, consumo ou ativo imobilizado do contribuinte (diferencial de alíquotas). O texto do CTEG não foi conferido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#Alíquotas interestaduais e DIFAL (EC 87/2015 e LC 190/2022)]] — vizinho · DIFAL (nota da Bahia)
> > — lacuna: Código Tributário do Estado de Goiás
> > **Fonte:** gabarito preliminar

### Q64

> [!question]- Q64 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — CTEG: benefícios fiscais de ICMS
> O CTEG tem um Capítulo que trata dos benefícios fiscais no âmbito do ICMS. Segundo o referido Código,
>
> (A) a concessão de benefício fiscal dispensa o sujeito passivo do cumprimento das obrigações acessórias previstas na legislação tributária, nos casos de isenção, imunidade e não incidência.
> (B) nas operações interestaduais com mercadorias destinadas à comercialização, adquiridas por contribuinte optante pelo Simples Nacional, apenas nos casos de adquirente classificado como MEI, nos termos da LC nº 123/2006, podem ser considerados os benefícios fiscais goianos, de que trata o referido Capítulo, observado o disposto em regulamento.
> (C) os benefícios fiscais, com base no ICMS, são exclusivamente os previstos no referido Capítulo, e serão concedidos ou revogados apenas mediante lei ordinária estadual específica, observado o disposto na Lei de Responsabilidade Fiscal.
> (D) <mark style="background:#affad1">entende-se como benefício fiscal de ICMS o subsídio concedido pelo Estado, na forma de renúncia total ou parcial de sua receita decorrente do imposto, relacionado com incentivo em futuras operações ou prestações nas atividades por ele estimuladas.</mark>
> (E) os benefícios fiscais do ICMS no Estado são os seguintes: as imunidades, as não incidências, as isenções, as reduções de alíquota, os créditos prêmio, as dispensas de pagamento e os destaques de impostos em valores maiores do que os impostos cobrados nas operações interestaduais.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** Pelo gabarito preliminar, é a definição do CTEG: subsídio de renúncia de receita relacionado a incentivo em futuras operações das atividades estimuladas. O texto não foi conferido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#Benefícios fiscais estaduais, LC 24/75, CONFAZ e guerra fiscal]] — vizinho · benefícios fiscais e LC 24 (nota da Bahia)
> > — lacuna: Código Tributário do Estado de Goiás (benefícios fiscais)
> > **Fonte:** gabarito preliminar

### Q65

> [!question]- Q65 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — CTEG: substituição tributária e restituição
> O CTEG tem um Capítulo que trata da sujeição passiva no âmbito do ICMS. Neste Capítulo, o Código dispõe sobre as disposições gerais na sujeição passiva por substituição tributária, e prevê que:
>
> (A) o regulamento deve dispor que a complementação ou a restituição de quaisquer valores de ICMS ST sejam efetivadas apenas sob a forma de ressarcimento escritural ou de débito escritural complementar, sem o prévio exame da autoridade administrativa, por conta e risco do contribuinte substituto.
> (B) formulado o pedido de restituição e não havendo deliberação no prazo de sessenta dias, o contribuinte substituído poderá se creditar, em sua escrita fiscal, do valor objeto do pedido, devidamente atualizado segundo os mesmos critérios aplicáveis ao tributo.
> (C) no interesse da Administração Fazendária, o Governador do Estado pode determinar que, em relação a quaisquer mercadorias e serviços sujeitos ao ICMS, não se aplique o regime de substituição tributária, desde que seja a partir do exercício seguinte e observada a noventena.
> (D) na hipótese de decisão contrária irrecorrível quanto a pedido de restituição de valor relativo a ICMS-ST, após o sujeito passivo ter se auto restituído, antes da resposta, o contribuinte substituído, no prazo de cinco dias da notificação, procederá ao recolhimento bancário do valor, atualizado, com taxa Selic e multa de 5% do valor restituído.
> (E) <mark style="background:#affad1">fica assegurada, nos termos do disposto em regulamento, a complementação ou a restituição do valor do imposto pago a menor ou a maior por força da substituição tributária, caso ocorram eventuais diferenças entre a base de cálculo presumida e a base de cálculo da operação efetivamente realizada.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** Pelo gabarito preliminar, o CTEG assegura a complementação ou a restituição do imposto pago a menor ou a maior por diferença entre a base presumida e a real, nos termos do regulamento (regra do art. 150, §7º, CF e do art. 10 da LC 87). O texto do CTEG não foi conferido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#ST — base presumida, MVA, ressarcimento e restituição]] — vizinho · restituição na ST (nota da Bahia)
> > — lacuna: Código Tributário do Estado de Goiás (sujeição passiva por ST)
> > **Fonte:** gabarito preliminar; CF art. 150, §7º

### Q66

> [!question]- Q66 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — CTEG: presunção de operação não registrada
> Segundo o CTEG, presume-se decorrente de operação ou prestação tributada pelo ICMS e não registrada, o valor apurado, em procedimento fiscal, correspondente
>
> (A) ao valor do gasto, declarado a maior como despesa, neste ou em outro Estado, divergente do valor informado pela administradora de "shopping center", que recebeu o valor.
> (B) <mark style="background:#affad1">a valores creditados em conta de depósito mantida junto a instituição financeira, em relação aos quais o titular da conta, regularmente notificado a prestar informações, não comprove, mediante documentação hábil e idônea, a origem dos recursos.</mark>
> (C) ao déficit ou superávit financeiro existente no confronto das disponibilidades no início do período, acrescido dos ingressos de numerários e deduzidos dos desembolsos, sem considerar os valores de saldo, inicial ou final.
> (D) à diferença entre o valor adicionado multiplicado pelo custo de aquisição de mercadorias tributadas e a receita auferida pelo contribuinte, desde que usado o índice de valor adicionado previsto pela legislação tributária para o respectivo período.
> (E) à diferença entre o valor de custo de aquisição de mercadorias isentas, não-tributadas ou sujeitas à substituição tributária, e o valor da receita, auferida pelo contribuinte, pela respectiva venda.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** Pelo gabarito preliminar, <mark style="background:#fff88f">a presunção recai sobre os valores creditados em conta de depósito cuja origem o titular, regularmente notificado, não comprova com documentação hábil e idônea</mark>. É a presunção típica de omissão de receitas; o texto do CTEG não foi conferido.
>
> > [!info] 🔗 Na matéria
> > [[P1 - Auditoria#- Testes em Áreas Específicas das Demonstrações Contábeis;]] — vizinho · presunção de omissão de receitas (L405)
> > — lacuna: Código Tributário do Estado de Goiás (presunções)
> > **Fonte:** gabarito preliminar; cofre `MATERIAS/P1 - Auditoria.md:405`

### Q67

> [!question]- Q67 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — CTEG: alíquotas do ICMS
> Segundo o CTEG, as alíquotas do ICMS são de
>
> (A) 12% no caso de operação que se tenha iniciado no exterior, inclusive quando da arrematação de mercadorias e bens importados apreendidos ou abandonados; e 7% no caso de entrada interestadual destinada a uso, consumo final ou integração ao ativo imobilizado, de mercadoria recebida de fornecedor, contribuinte, localizado em outro Estado.
> (B) 19% nas operações internas; 12% nas operações interestaduais; e 13% nas operações internacionais, com quaisquer mercadorias.
> (C) <mark style="background:#affad1">19% nas operações internas, como regra, excetuadas as hipóteses distintas previstas na legislação; 7% nas operações internas realizadas com insumo agropecuário, observado o disposto no Regulamento; e 4% na prestação de transporte aéreo interestadual de carga.</mark>
> (D) 12% nas operações internas com ovo, leite em estado natural, pasteurizado ou esterilizado; 25% nas operações internas com energia elétrica, para o consumo residencial e em estabelecimento de produtor rural; e 7% na prestação de transporte rodoviário interestadual de carga.
> (E) 7% nas operações internas com açúcar, arroz, café, farinhas de mandioca, de milho e de trigo; 12% nas operações interestaduais; e 23% nas operações internas com álcool carburante, querosene de avião e carvão vegetal.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** Pelo gabarito preliminar, é a combinação do CTEG: 19% como regra interna, 7% para insumo agropecuário e 4% no transporte aéreo interestadual de carga.
>
> > [!warning] ⚠️ Gabarito × resolução
> > A cópia do CTEG que abri (desatualizada) trazia 17% como alíquota interna geral e outros percentuais; não a usei como lastro. Falta conferir na versão vigente.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#Alíquotas internas por mercadoria e serviço]] — vizinho · alíquotas internas (nota da Bahia)
> > — lacuna: Código Tributário do Estado de Goiás (alíquotas)
> > **Fonte:** gabarito preliminar

### Q68

> [!question]- Q68 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — CTEG: estorno de crédito
> Conforme o CTEG, o contribuinte de ICMS deverá efetuar o estorno do ICMS que tiver se creditado, referente ao serviço tomado, à mercadoria ou ao bem entrados no estabelecimento, quando
>
> (A) ocorra algum dos eventos previstos para isto na legislação, e deve fazê-lo até o último dia do terceiro mês seguinte à ocorrência do evento.
> (B) a saída subsequente estiver amparada por isenção, não-incidência ou redução de base de cálculo, nos casos em que a legislação tributária permita a manutenção do crédito correspondente à entrada e ao serviço utilizado.
> (C) <mark style="background:#affad1">a conta mercadoria apresentar prejuízo, na proporção do que se verificar no final de cada exercício ou no encerramento das atividades do estabelecimento.</mark>
> (D) a mercadoria recebida for objeto de subsequente saída interestadual ou internacional, sem pagamento do ICMS, por isenção ou não tributação.
> (E) forem integrados, usados ou consumidos em processo de produção ou industrialização, de produtos cuja venda seja tributada pelo ICMS.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** Pelo gabarito preliminar, o CTEG manda estornar quando a conta mercadoria apresenta prejuízo, na proporção verificada no fim do exercício ou no encerramento das atividades. **(E)** é a hipótese de crédito (insumo de produto tributado), não de estorno; **(B)** contradiz a ressalva da manutenção autorizada. O texto do CTEG não foi conferido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#Vedações ao crédito, estorno e manutenção de crédito]] — vizinho · estorno e manutenção de crédito (nota da Bahia)
> > — lacuna: Código Tributário do Estado de Goiás (estorno)
> > **Fonte:** gabarito preliminar

### Q69

> [!question]- Q69 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — CTEG: penalidades ao infrator do ICMS
> O CTEG prevê que aos infratores da legislação tributária do ICMS podem ser cominadas as seguintes penas:
>
> (A) <mark style="background:#affad1">proibição de transacionar com os órgãos da administração pública estadual.</mark>
> (B) obrigatoriedade de pagamento ou de parcelamento dos débitos existentes, para apropriação de crédito em relação à mercadoria entrada ou serviço tomado.
> (C) vedação à emissão e utilização de documento fiscal.
> (D) aplicação de adicional de irregularidade, de 25%, sobre o montante de imposto a pagar, durante o período de 12 meses.
> (E) exigência de recolhimento do imposto a ser destacado em documento fiscal de saída, por meio de PIX identificado, e de informar a chave de identificação da transação bancária, em campo próprio, em cada documento fiscal emitido.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Pelo gabarito preliminar, entre as penas do CTEG consta a proibição de transacionar com os órgãos da administração pública estadual. O texto não foi conferido.
>
> > [!info] 🔗 Na matéria
> > Infrações e multas — tabela de penalidades (nota da Bahia, arquivada) — vizinho · penalidades (nota da Bahia)
> > — lacuna: Código Tributário do Estado de Goiás (penalidades)
> > **Fonte:** gabarito preliminar

### Q70

> [!question]- Q70 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Decreto 4.852: EFD
> O Decreto nº 4.852, de 29 de dezembro de 1997, que regulamenta a Lei nº 11.651, de 26 de dezembro de 1991, que instituiu o CTEG, trata da Escrituração Fiscal Digital (EFD). Segundo o referido Decreto,
>
> (A) a recepção do arquivo digital da EFD é centralizada no ambiente estadual do SPED, administrado pela Secretaria da Fazenda, e o recibo de entrega, com número de identificação, será gerado antes do aceite do arquivo transmitido, pois são atos distintos e autônomos.
> (B) <mark style="background:#affad1">a EFD compõe-se da totalidade das informações, em meio digital, necessárias à apuração do imposto referente à operação e prestação praticada pelo contribuinte do ICMS ou IPI, bem como outras de interesse da Administração Tributária e da Secretaria da Receita Federal do Brasil (RFB).</mark>
> (C) a EFD não é obrigatória para o contribuinte do ICMS localizado no Estado, mas o contribuinte pode optar por utilizá-la, de forma irretratável, mediante requerimento dirigido à Secretaria da Fazenda.
> (D) para os estabelecimentos de contribuintes do ICMS localizados no Estado, fica atribuído o perfil "G", devendo o arquivo digital da EFD ser elaborado de acordo com o leiaute definido em Ato COTEPE.
> (E) o contribuinte deve armazenar o arquivo digital da EFD na nuvem, por sua conta e risco, observando os requisitos de segurança, autenticidade, integridade e validade jurídica, pelo prazo decadencial de 10 anos.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** Pelo gabarito preliminar, <mark style="background:#fff88f">a EFD é a totalidade das informações em meio digital necessárias à apuração do imposto e de interesse do fisco e da RFB</mark>, definição que acompanha o Ajuste SINIEF 02/09. O texto do Decreto 4.852 não foi conferido.
>
> > [!info] 🔗 Na matéria
> > Escrituração fiscal digital, SPED e arquivos eletrônicos (nota da Bahia, arquivada) — vizinho · EFD (nota da Bahia)
> > [[P1 - Auditoria#2. AJUSTE SINIEF Nº 02/2009 — EFD]] — vizinho · EFD nacional
> > — lacuna: Decreto 4.852/1997 (RCTE-GO)
> > **Fonte:** gabarito preliminar

### Q71

> [!question]- Q71 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Decreto 4.852: poderes do Fisco
> O Decreto nº 4.852, de 29 de dezembro de 1997, que regulamenta a Lei nº 11.651, de 26 de dezembro de 1991, que instituiu o CTEG, trata das atribuições e competências do Fisco Estadual. Segundo o referido Decreto,
>
> (A) considera-se como recusa ou embaraço à fiscalização o não atendimento, por parte do contribuinte, de notificação para apresentar livros, documentos, veículos ou pessoas, ou a demora superior a 24 horas em fazê-lo.
> (B) o Fisco Estadual deve apreender mercadorias, documentos e outros objetos, com a finalidade de garantir o crédito tributário e evitar a execução frustrada por ausência de bens do devedor.
> (C) o Fisco Estadual deve exigir, mediante notificação, o estorno de crédito, sem aplicação de penalidade, nos casos em que o contribuinte não tenha procedido ao estorno exigido pela legislação tributária, desde que não tenha havido omissão do pagamento do imposto.
> (D) <mark style="background:#affad1">o Fisco Estadual pode exigir a apresentação de mercadoria, livro, documento, programa, arquivo magnético e outros objetos de interesse da fiscalização, mediante notificação.</mark>
> (E) no caso de mercadoria apreendida pelo Fisco, se ela não for reclamada no prazo de 30 dias, será doada ou descartada como lixo, se não utilizada pela Administração Estadual, no interesse da coletividade.
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** Pelo gabarito preliminar, o Fisco pode exigir, mediante notificação, a apresentação de mercadoria, livro, documento, programa, arquivo magnético e outros objetos. O texto do Decreto não foi conferido.
>
> > [!info] 🔗 Na matéria
> > Fiscalização: termo de início, apreensão de mercadorias, poderes e deveres (nota da Bahia, arquivada) — vizinho · poderes do Fisco (nota da Bahia)
> > — lacuna: Decreto 4.852/1997 (RCTE-GO)
> > **Fonte:** gabarito preliminar

### Q72

> [!question]- Q72 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — LC 104/2013 (GO): garantias do contribuinte
> A Lei Complementar nº 104, de 09 de outubro de 2013, institui o Código de Direitos, Garantias e Obrigações do Contribuinte no Estado de Goiás. Conforme este Código, são garantias do contribuinte, entre outras,
>
> (A) <mark style="background:#affad1">a faculdade de corrigir obrigação tributária, principal e/ou acessória, antes de iniciado o procedimento fiscal visando apurar a sua prática, o que impedirá a aplicação de sanção pelo ilícito previamente retificado.</mark>
> (B) obter decisões administrativo-tributárias de boa qualidade, em tempo razoável, sem custos, devidamente fundamentadas, tanto sob o aspecto fático como jurídico, sob pena de ter seu pedido aprovado pela Administração por decurso de prazo ou por preclusão do Fisco.
> (C) ter assegurados, no processo administrativo-fiscal, o contraditório, a ampla defesa e, especialmente, o julgamento em triplo grau, sendo as instâncias recursais organizadas em colegiado, no qual terão assento representantes do Fisco e da sociedade civil.
> (D) não ser impedido de contratar com a Administração Pública, direta ou indireta, no caso de débito tributário de qualquer tipo, em qualquer fase de processo administrativo ou judicial.
> (E) ver observado pelo Fisco o princípio da não-cumulatividade do ICMS, exceto no caso de lavratura de auto de infração, que importa, direta ou indiretamente, naturalmente na perda, total ou parcialmente, dos créditos de ICMS do período.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Pelo gabarito preliminar, a garantia é a de corrigir a obrigação antes de iniciado o procedimento fiscal, sem sanção pelo ilícito retificado (efeito parecido com a denúncia espontânea do art. 138 do CTN). O texto da LC 104 não foi conferido.
>
> > [!info] 🔗 Na matéria
> > — lacuna: Código de Direitos, Garantias e Obrigações do Contribuinte (LC 104/2013 de Goiás)
> > **Fonte:** gabarito preliminar

### Q73

> [!question]- Q73 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Lei 13.591/2000 (GO): PRODUZIR e FUNPRODUZIR
> A Lei nº 13.591, de 18 de janeiro de 2000, instituiu o Programa de Desenvolvimento Industrial de Goiás (PRODUZIR) e o Fundo de Desenvolvimento de Atividades Industriais (FUNPRODUZIR). Segundo a referida Lei, relativamente ao Fundo de Desenvolvimento de Atividades Industriais (FUNPRODUZIR),
>
> (A) o valor do financiamento a ser concedido pelo FUNPRODUZIR deve ser fixado com base no estudo de viabilidade econômico-financeira do Projeto e será, no máximo, de 82% do valor do ICMS a pagar ao Estado, em cada período mensal de apuração do imposto.
> (B) <mark style="background:#affad1">a contribuição do Estado de Goiás para o Fundo não será superior a 73% da sua quota-parte no montante do ICMS, relativo a operações industriais próprias, que a empresa beneficiária tiver de recolher ao Tesouro Estadual.</mark>
> (C) os recursos do Fundo têm como origem, apenas, as dotações consignadas no orçamento do Estado de Goiás e de Municípios conveniados, e o resultado de aplicações financeiras e de capitais.
> (D) o apoio do FUNPRODUZIR ocorrerá exclusivamente aos empreendimentos sediados ou que venham a se instalar nos territórios de municípios conveniados com o Estado de Goiás, neste Fundo.
> (E) considera-se enquadrado nos benefícios do Fundo o projeto de empreendimento industrial que gere mais de mil empregos diretos contínuos, tenha o selo verde, gere sua própria energia térmica e seja aprovado pela Comissão Executiva do PRODUZIR.
>
> **Gabarito:** 🟩 B (preliminar) · **Minha resolução:** 🟩 B (concorda)
>
> > [!success] ✅ Resposta — B
> > **(B)** Pelo gabarito preliminar, a contribuição do Estado ao Fundo não passa de 73% da sua quota-parte no ICMS industrial próprio recolhido pelo beneficiário. O texto da Lei 13.591 não foi conferido.
>
> > [!info] 🔗 Na matéria
> > — lacuna: PRODUZIR e FUNPRODUZIR (Lei 13.591/2000 de Goiás)
> > **Fonte:** gabarito preliminar

### Q74

> [!question]- Q74 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Decreto 4.852: benefícios fiscais condicionados à regularidade
> O Decreto nº 4.852, de 29 de dezembro de 1997, que regulamenta a Lei nº 11.651, de 26 de dezembro de 1991, que instituiu o CTEG, trata dos benefícios fiscais do ICMS. Segundo o referido Decreto,
>
> (A) denomina-se Crédito de Realocação a operação de crédito por meio da qual a Administração Pública estadual coloca recurso à disposição do contribuinte, com o objetivo de auxiliá-lo na relocalização de complexo industrial no Estado de Goiás.
> (B) o pedido de parcelamento de débito de ICMS implica, desde que deferido, renúncia ao direito de defesa, desistência de impugnação ou de recurso já interposto e encerramento da fase contenciosa, em sede de processo administrativo tributário.
> (C) no caso de isenção de ICMS em saída interna, o benefício fiscal da manutenção do crédito reputa-se concedido no mesmo dispositivo do Regulamento que dispuser sobre a isenção ou redução da base de cálculo, tida por isenção parcial, ainda que não conste no texto de forma expressa.
> (D) a utilização de qualquer benefício fiscal de ICMS não depende de contribuição para o Fundo de Proteção Social do Estado de Goiás – PROTEGE GOIÁS, que, se realizada, é entendida como mera liberalidade do sujeito passivo.
> (E) <mark style="background:#affad1">a utilização dos benefícios fiscais decorrentes de leis estaduais que, sob condições, autorizem suas concessões, é condicionada a que o contribuinte, ou substituto tributário, esteja em dia com suas obrigações tributárias, não tenha crédito tributário inscrito em dívida ativa ou, existindo, esteja com sua exigibilidade suspensa.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** Pelo gabarito preliminar, o uso dos benefícios é condicionado à regularidade do contribuinte (em dia com as obrigações, sem crédito inscrito em dívida ativa ou com exigibilidade suspensa). O texto do Decreto não foi conferido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#Benefícios fiscais estaduais, LC 24/75, CONFAZ e guerra fiscal]] — vizinho · benefícios fiscais (nota da Bahia)
> > — lacuna: Decreto 4.852/1997 (RCTE-GO)
> > **Fonte:** gabarito preliminar

### Q75

> [!question]- Q75 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Decreto 4.852: meios de pagamento e documento fiscal
> O Decreto nº 4.852, de 29 de dezembro de 1997, que regulamenta a Lei nº 11.651, de 26 de dezembro de 1991, que instituiu o CTEG, dispõe sobre o fornecimento de informações por instituições e intermediadores financeiros e de pagamento e por intermediadores de serviços e negócios. Segundo o referido Decreto, a transação ou a intermediação de vendas, de prestação de serviços ou de outros pagamentos efetuada com cartões de débito, de crédito, de loja (private label), transferência de recursos, transações eletrônicas do Sistema de Pagamento Instantâneo e os demais instrumentos de pagamento eletrônico
>
> (A) devem estar integralmente descritos nos documentos fiscais relativos às transações, em campo próprio, vedada a emissão de comprovantes de pagamento em documento apartado, sem regime especial.
> (B) são informações de livre acesso da Administração Tributária, que devem ser fornecidas por instituições e intermediadores financeiros e de pagamento ou estabelecimento similar, integrantes ou não do Sistema de Pagamentos Brasileiro (SPB), desde que devidamente notificados, no curso de fiscalização específica em andamento.
> (C) <mark style="background:#affad1">devem estar vinculados às respectivas emissões de documento fiscal, conforme o disposto na legislação tributária.</mark>
> (D) devem ter sempre comprovante impresso, que indique, no mínimo, dados do vendedor, do comprador, do pagador do preço, recebedor do preço e do terceiro interveniente, que vai emitir o documento fiscal de ICMS.
> (E) devem constar, quando feitos por instituições financeiras, de relação a ser entregue ao Fisco, no mês subsequente, com todas as informações relativas às operações realizadas, indicando quem pagou, quem recebeu, quem emitiu a nota fiscal, os produtos transacionados, valores, datas, impostos federais e estaduais incidentes, conforme leiaute previsto no Ato COTEPE/ICMS.
>
> **Gabarito:** 🟩 C (preliminar) · **Minha resolução:** 🟩 C (concorda)
>
> > [!success] ✅ Resposta — C
> > **(C)** Pelo gabarito preliminar, as transações em meio eletrônico devem estar vinculadas à emissão do documento fiscal. O texto do Decreto não foi conferido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#Obrigações acessórias: documentos fiscais, NF-e, CT-e, MDF-e]] — vizinho · obrigações acessórias (nota da Bahia)
> > — lacuna: Decreto 4.852/1997 (RCTE-GO)
> > **Fonte:** gabarito preliminar

### Q76

> [!question]- Q76 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Decreto 4.852: apuração do ICMS DIFAL-SN
> O Decreto nº 4.852, de 29 de dezembro de 1997, que regulamenta a Lei nº 11.651, de 26 de dezembro de 1991, que instituiu o CTEG, dispõe sobre a apuração e o pagamento do ICMS DIFAL-SN. Segundo o referido Decreto, na apuração e no pagamento do ICMS DIFAL-SN,
>
> (A) o valor devido, a título de ICMS DIFAL-SN, deve ser apurado a cada operação, totalizado semanalmente pelo destinatário e recolhido em banco até o dia 15 do terceiro mês seguinte ao da ocorrência da entrada da mercadoria no estabelecimento.
> (B) o contribuinte deve elaborar o "Demonstrativo Semanal das Aquisições e das Devoluções Interestaduais (DIFAL-SN)", gerar o arquivo digital, anexar o referido arquivo no SPED ICMS GO, sendo que o recibo de transmissão deve ser mantido à disposição do Fisco pelo prazo decadencial.
> (C) devem ser incluídas, também, as operações com mercadorias adquiridas para revenda, por contribuinte franqueado, cujo contrato de franquia contenha cláusula de exclusividade para aquisição de mercadoria junto à empresa franqueadora ou junto à empresa por ela indicada.
> (D) <mark style="background:#affad1">o valor devido corresponde à diferença entre a alíquota interna utilizada neste Estado e a alíquota interestadual aplicável na origem, na aquisição interestadual de mercadoria destinada à comercialização, à produção rural ou à utilização em processo de industrialização como produto intermediário, material de embalagem e material secundário, efetivada por contribuinte optante pelo Simples Nacional.</mark>
> (E) se o contribuinte optar pela utilização do benefício fiscal, o valor do ICMS correspondente à DIFAL-SN deve ser obtido por meio da seguinte fórmula: DIFAL-SN = [V Oper ÷ (1 − AICMS Intra)] × (AICMS Intra − AICMS Inter).
>
> **Gabarito:** 🟩 D (preliminar) · **Minha resolução:** 🟩 D (concorda)
>
> > [!success] ✅ Resposta — D
> > **(D)** Pelo gabarito preliminar, o DIFAL-SN é a diferença entre a alíquota interna de Goiás e a interestadual da origem, nas aquisições do optante pelo Simples para comercialização, produção rural ou industrialização. O texto do Decreto não foi conferido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#Alíquotas interestaduais e DIFAL (EC 87/2015 e LC 190/2022)]] — vizinho · DIFAL (nota da Bahia)
> > — lacuna: Decreto 4.852/1997 (DIFAL-SN)
> > **Fonte:** gabarito preliminar

### Q77

> [!question]- Q77 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Decreto 4.852: substituto tributário
> O Decreto nº 4.852, de 29 de dezembro de 1997, que regulamenta a Lei nº 11.651, de 26 de dezembro de 1991, que instituiu o CTEG, dispõe sobre a substituição tributária do ICMS no Estado. Segundo o referido Decreto, é substituto tributário, assumindo a responsabilidade pelo pagamento do imposto devido na operação interna anterior, o estabelecimento:
>
> (A) industrial, montador de veículo automotor, mediante celebração de termo de acordo de regime especial, relativamente ao imposto devido na aquisição interna de quaisquer insumos, destinados à fabricação do veículo.
> (B) pessoa jurídica, integrante de grupo econômico de grande porte, relativamente ao imposto devido na operação de aquisição interna, de quaisquer mercadorias ou bens.
> (C) industrial, na aquisição de quaisquer produtos, efetuada diretamente ao estabelecimento produtor, ou extrator, inclusive de suas cooperativas, para utilização como matéria-prima em processo industrial.
> (D) comercial, na aquisição efetuada diretamente ao estabelecimento fabricante ou produtor, de mineral, produto vegetal ou animal, em estado natural ou processado.
> (E) <mark style="background:#affad1">comercial que realize exclusivamente operações de saídas interestaduais, não presenciais, destinadas a consumidor final, não contribuinte do ICMS, via internet - e-commerce, sujeitas a regime especial, nas condições previstas na legislação.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟩 E (concorda)
>
> > [!success] ✅ Resposta — E
> > **(E)** Pelo gabarito preliminar, é substituto o estabelecimento comercial que realiza exclusivamente saídas interestaduais não presenciais a consumidor final (e-commerce), sob regime especial. O texto do Decreto não foi conferido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Legislação Tributária Estadual (RS)#Substituição tributária — regras gerais e modalidades]] — vizinho · ST (nota da Bahia)
> > — lacuna: Decreto 4.852/1997 (substituição tributária)
> > **Fonte:** gabarito preliminar

### Q78

> [!question]- Q78 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — Lei 16.469/2009 (GO): revelia e Pedido de Revisão Extraordinária
> Auditor Fiscal da Receita Estadual do Estado de Goiás, que exerce suas atividades em Goiânia/GO, promoveu a lavratura de instrumento de lançamento de ofício do ICMS em nome da empresa "Anjo Forte", localizada em São Miguel do Araguaia/GO, em decorrência da prática de infração que provocou sonegação do imposto. O referido instrumento de lançamento reclamava tributo e penalidade pecuniária para a Fazenda Pública do Estado de Goiás. Como a referida empresa, cujos sócios eram domiciliados em Goiânia, só tinha um estabelecimento e esse estava em situação cadastral irregular, o referido Auditor Fiscal decidiu intimar o sujeito passivo por edital, sem antes tentar qualquer outra forma de intimação, pois a data de término do prazo decadencial estava extremamente próxima. Os sócios da referida empresa só tomaram conhecimento dessa notificação depois de transcorridos dois meses da data do término do prazo para apresentação de sua impugnação, e depois de já reconhecida a ocorrência da revelia pela autoridade competente. De acordo com a Lei estadual nº 16.469, de 19 de janeiro de 2009, o sujeito passivo
>
> (A) <mark style="background:#affad1">poderá apresentar, uma única vez, Pedido de Revisão Extraordinária, solicitando admissão extraordinária de peça defensória, fundamentando suas alegações em prova inequívoca de erro cometido pelo Auditor Fiscal, o qual ocasionou a ineficácia da intimação feita ao sujeito passivo.</mark>
> (B) nada poderá fazer, porque seu estabelecimento estava com sua situação cadastral irregular e porque a intimação por edital é uma das formas regulares de intimação previstas na legislação estadual.
> (C) poderá apresentar, uma única vez, Recurso Voluntário, no prazo de 30 dias úteis, solicitando a reforma da decisão proferida em primeira instância, bem como a apreciação das razões de defesa da empresa autuada.
> (D) poderá apresentar, uma única vez, Pedido de Reconsideração de Juízo de Admissibilidade, dirigido à autoridade preparadora do processo, com base no princípio da equidade, uma vez que não agiu com dolo, fraude ou simulação.
> (E) poderá apresentar, uma única vez, Recurso Voluntário, no prazo de 30 dias, solicitando o retorno dos autos à primeira instância, para que seja reanalisada a declaração de revelia e, uma vez reformulada essa declaração, sejam apreciados os argumentos de defesa do sujeito passivo.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Pelo gabarito preliminar, cabe Pedido de Revisão Extraordinária, uma única vez, com prova inequívoca do erro do Auditor que tornou a intimação ineficaz. O texto da Lei 16.469 não foi conferido.
>
> > [!info] 🔗 Na matéria
> > Processo administrativo fiscal — RPAF/BA e CONSEF (nota da Bahia, arquivada) — vizinho · processo administrativo fiscal (nota da Bahia)
> > — lacuna: Lei 16.469/2009 (PAT de Goiás)
> > **Fonte:** gabarito preliminar

### Q79

> [!question]- Q79 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — IPVA de Goiás sem a isenção dos 15 anos
> O Código Tributário do Estado de Goiás (Lei Estadual nº 11.651, de 26 de dezembro de 1991), em seu art. 94, caput, inciso X, estabelece que é isenta do IPVA a propriedade dos seguintes veículos: ... X – com 15 (quinze) anos ou mais de uso. Considerando a disciplina estabelecida no referido Código Tributário Estadual, relativamente ao IPVA, caso o Estado de Goiás viesse a revogar essa isenção, os proprietários de veículos automotores com 17 anos de uso, contribuintes do IPVA devido ao Estado de Goiás, deveriam pagar esse imposto relativamente a
>
> (A) <mark style="background:#affad1">ônibus particular para transporte de músicos e artistas, jet skis e jatinhos destinados à recreação de seus proprietários, não portadores de qualquer moléstia.</mark>
> (B) veículos automotores terrestres de passeio e aeronaves que prestam serviços de combate a incêndios.
> (C) caminhonetes e motocicletas de 150 cc, com 17 anos de uso.
> (D) todos os veículos com 17 anos de uso.
> (E) tratores e máquinas agrícolas.
>
> **Gabarito:** 🟩 A (preliminar) · **Minha resolução:** 🟩 A (concorda)
>
> > [!success] ✅ Resposta — A
> > **(A)** Pelo gabarito preliminar, <mark style="background:#fff88f">jet skis (embarcações) e jatinhos (aeronaves) de recreação passam a ser tributados</mark>, com ônibus particular de passeio, sem a isenção de idade. Isso acompanha o art. 155, §6º, da CF (EC 132/2023), que alcançou veículos aquáticos e aéreos e manteve fora tratores e máquinas agrícolas (E) e aeronaves de operador de serviços aéreos a terceiros (B). O art. 94 do CTEG não foi conferido.
>
> > [!info] 🔗 Na matéria
> > [[P2 - Reforma Tributária#Impostos dos Estados e DF: ITCMD, energia e telecomunicações, IPVA (art. 155)]] — vizinho · IPVA na CF
> > — lacuna: IPVA de Goiás (art. 94 do CTEG)
> > **Fonte:** gabarito preliminar; cofre `MATERIAS/P2 - Reforma Tributária.md:396`

### Q80

> [!question]- Q80 · Legislação Tributária Estadual (GO) · FCC 2026 (SEFAZ-GO, AFRE, Específicos) — ITCD: empréstimos sem registro e domicílio do doador
> Jorge e Samira, domiciliados em Feira de Santana/BA, eram casados pelo regime da separação consensual de bens e tiveram 3 filhos: Reginaldo, Débora e Francisco, todos eles domiciliados em Goiânia/GO. No ano de 2024, por razões diversas, todos eles solicitaram empréstimos em dinheiro a seu pai e foram atendidos, porque o casal era abastado. Jorge emprestou a seus filhos, as seguintes quantias:
>
> | Mês | Reginaldo | Débora | Francisco |
> | --- | --- | --- | --- |
> | Jan | R$ 200.000,00 |  |  |
> | Fev |  | R$ 60.000,00 |  |
> | Mar | R$ 150.000,00 |  | R$ 90.000,00 |
> | Abr |  | R$ 120.000,00 |  |
> | Mai | R$ 100.000,00 |  |  |
> | Jun |  | R$ 180.000,00 |  |
> | Jul |  |  |  |
> | Ago |  | R$ 240.000,00 |  |
> | Set |  |  | R$ 180.000,00 |
> | Out |  |  | R$ 60.000,00 |
> | Nov | R$ 50.000,00 |  |  |
> | Dez |  |  | R$ 330.000,00 |
>
> De todos os empréstimos feitos, alguns deles foram documentados e registrados de acordo com as exigências legais, comprovando que se tratava realmente de empréstimos. Em relação a outros, faltava o registro do próprio contrato, bem como todas as informações referentes a prazos para devolução dos valores emprestados e referentes às regras de remuneração do valor emprestado e de atualização monetária desses valores. Os contratos carentes dessas informações foram os seguintes: I. Contratos assinados com Reginaldo, nos montantes de R$ 150.000,00 e de R$ 50.000,00. II. Contratos assinados com Débora, nos montantes de R$ 180.000,00 e R$ 240.000,00. III. Contratos assinados com Francisco, nos montantes de R$ 90.000,00 e R$ 60.000,00. Ainda em 2024, Samira faleceu e, em julho desse ano, Jorge mudou-se para a casa de seu filho Reginaldo, com quem pretendia morar o resto de sua vida. De acordo com os dados fornecidos acima e com a disciplina acerca do ITCD, estabelecida no Código Tributário do Estado de Goiás (Lei estadual nº 11.651, de 26 de dezembro de 1991), deveria ser paga ao Estado de Goiás, em 2024, a título de ITCD, por
>
> (A) Débora, a importância total de R$ 9.900,00, na qualidade de responsável.
> (B) Francisco, a importância total de R$ 17.700,00, na qualidade de responsável.
> (C) Débora, a importância total de R$ 9.900,00, na qualidade de contribuinte.
> (D) Reginaldo, a importância total de R$ 13.500,00, na qualidade de contribuinte.
> (E) <mark style="background:#affad1">Francisco, a importância total de R$ 26.100,00, na qualidade de contribuinte.</mark>
>
> **Gabarito:** 🟩 E (preliminar) · **Minha resolução:** 🟥 C (diverge)
>
> > [!success] ✅ Resposta — C
> > **(C)** Empréstimo sem registro e sem prazo nem remuneração é tratado como **doação**. Para bens móveis, o ITCD é do Estado do **domicílio do doador** (CF, art. 155, §1º, III, na redação da EC 132): Jorge era domiciliado na Bahia até julho de 2024 e passou a Goiânia em julho, então só as doações **depois da mudança** são de Goiás: Reginaldo 50.000 (nov), Débora 240.000 (ago), Francisco 60.000 (out). Faixas progressivas por parcela (2% até 25.000; 4% até 200.000; 6% até 600.000, fonte secundária): Reginaldo 500 + 1.000 = 1.500; <mark style="background:#fff88f">Débora 500 + 7.000 + 2.400 = 9.900</mark>; Francisco 500 + 1.400 = 1.900. O donatário é o **contribuinte**. A alternativa (C) coincide com esse resultado.
>
> > [!warning] ⚠️ Gabarito × resolução
> > **Gabarito preliminar E (Francisco, 26.100); minha resolução C (Débora, 9.900).** Não consegui chegar aos 26.100 por nenhuma leitura razoável (nem somando doações sucessivas). A tabela de alíquotas vem de fonte secundária e precisa ser conferida no CTEG (art. 77 e 77-A). Há recurso público pedindo a alteração para C. Falta conferir no gabarito definitivo.
>
> > [!info] 🔗 Na matéria
> > ITD — transmissão causa mortis e doação (COTEB) (nota da Bahia, arquivada) — vizinho · ITD na nota da Bahia
> > [[P1 - Direito Constitucional#Dos Impostos dos Estados e Distrito Federal (art. 155 da CF/1988)]] — vizinho · competência espacial do ITCMD (móvel: domicílio do doador)
> > **Fonte:** cofre `MATERIAS/P1 - Direito Constitucional.md:3138`; internet https://www.itcmd.com.br/go (alíquotas, secundária); recurso público https://concursos.estrategia.com/portal/concurso-sefaz-go-2026-recursos-gabarito-prova-objetiva/
