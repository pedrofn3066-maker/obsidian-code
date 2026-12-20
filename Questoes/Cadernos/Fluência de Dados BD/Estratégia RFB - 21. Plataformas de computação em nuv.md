---
tipo: caderno-estrategia
data: 2026-12-20
idCaderno: 996695065
caderno: "Estratégia RFB · 21. Plataformas de computação em nuv"
materia: Fluência de Dados BD
questoes: 3
banca: "FGV"
bancas: {"FGV": 3}
ano_min: 2023
ano_max: 2024
fiscal_pct: 0
fonte: "inbox/RFB/Fluencia-Dados/md/21. Plataformas de computação em nuv.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 21. Plataformas de computação em nuv]]"
---
# Caderno — Estratégia RFB · 21. Plataformas de computação em nuv

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/21. Plataformas de computação em nuv.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 3. No mapa de headings: 3.

## Cloud Computing (Computação em Nuvem) (2)

### Q1 · #7272141843 · FGV STN 2024 · sem resposta

*STN* · p. 44

A estratégia de gestão de infraestrutura em tecnologia da
informação que busca a flexibilidade operacional por meio do uso combinado de
diferentes serviços de nuvem pública, como Amazon Web Services (AWS), Microsoft
Azure e Google Cloud Platform, permitindo que uma organização se beneficie das
características únicas de cada serviço, conforme suas necessidades específicas, é
conhecida como

- **A)** Infraestrutura Hiperconvergente (HCI).
- **B)** Multi Cloud. ✅
- **C)** Híbrida.
- **D)** Edge.
- **E)** Privada.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. HCI integra computação, armazenamento e rede em uma solução única (geralmente
> on-premises), não é a estratégia de combinar provedores de nuvem pública distintos.
> (b) Correto. Multi Cloud é o uso combinado de múltiplas nuvens públicas (ex.: AWS, Azure,
> GCP) para aproveitar características específicas de cada serviço conforme a necessidade.
> (c) Errado. Nuvem híbrida combina ambientes de nuvem (pública) com infraestrutura
> privada/on-premises; não descreve, por si, o uso de vários provedores públicos diferentes.
> (d) Errado. Edge computing foca processamento próximo à origem dos dados (borda),
> reduzindo latência; não é uma estratégia de múltiplas nuvens públicas.
> (e) Errado. Nuvem privada é dedicada a uma organização, com maior controle e isolamento;
> não envolve a combinação de diferentes nuvens públicas.

### Q2 · #7484595957 · FGV DATAPREV 2024 · sem resposta

*DATAPREV* · p. 45

Uma equipe de implantação de serviços em nuvem está
utilizando o Microsoft Azure para implantar serviços de nuvem para uma empresa
pública. No momento, eles estão organizando o que se chama no Azure de Grupo de
Recursos, que é um

- **A)** banco de dados que funciona como um repositório distribuído dos serviços configurados pelo Azure.
- **B)** um contêiner lógico que associa vários recursos para que possam ser gerenciados como uma única entidade, com base no ciclo de vida e na segurança. ✅
- **C)** conjunto de aplicações que automatizam a tomada de decisões dentro dos serviços distribuídos pela plataforma.
- **D)** elemento associado aos mecanismos de governança dos dados controlados pela plataforma Azure.
- **E)** conjunto de máquinas físicas vistas como uma entidade virtual no sistema do Azure.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. Grupo de Recursos não é banco de dados/repositório distribuído; é uma estrutura de
> organização e gerenciamento de recursos no Azure.
> (b) Correto. É um contêiner lógico que agrupa recursos relacionados para gestão unificada,
> alinhando ciclo de vida, controle de acesso e políticas de segurança.
> (c) Errado. Não se trata de aplicações de automação/decisão; o foco do Grupo de Recursos é
> agrupar e administrar recursos, não executar lógica de decisão.
> (d) Errado. Embora se relacione à governança (RBAC, políticas), o Grupo de Recursos não é
> “um elemento” de governança de dados, e sim de organização de recursos.
> (e) Errado. Não é conjunto de máquinas físicas; o Grupo de Recursos é uma abstração lógica
> para agrupar recursos (VMs, redes, storage etc.) sob a mesma gestão.

## Serviços de Big Data na nuvem (1)

### Q3 · #7391958284 · FGV RFB 2023 · sem resposta

*RFB* · p. 48

As principais plataformas de computação em nuvem, como
Amazon Web Services (AWS), Microsoft Azure e Google Cloud Platform (GCP),
oferecem soluções de Big Data para ajudar as empresas a coletar, armazenar,
processar e analisar grandes quantidades de dados.
As opções a seguir apresentam conjuntos de serviços que estão diretamente relacionados
a soluções de Big Data oferecidas pelas plataformas de computação em nuvem elencadas
acima, à exceção de uma. Assinale-a.

- **A)** Armazenamento de dados: AWS S3, Azure Blob Storage e Google Cloud Storage.
- **B)** Processamento de dados: AWS EMR, Azure HDInsight e Google Cloud DataProc.
- **C)** Análise de Dados: AWS Athena, Azure Data Lake Analytics e Google BigQuery.
- **D)** Streaming de Dados: AWS Kinesis, Azure Stream Analytics e Google Cloud Pub/Sub.
- **E)** Aplicações: AWS Elastic Beanstalk, Azure App Service e Google App Engine. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> (a) Errado. S3/Blob/Cloud Storage são serviços de armazenamento de objetos, base típica para
> Data Lakes e ingestão de grandes volumes de dados em soluções de Big Data.
> (b) Errado. EMR/HDInsight/DataProc são serviços gerenciados para processamento distribuído
> (Hadoop/Spark), diretamente associados a pipelines e workloads de Big Data.
> (c) Errado. Athena/Data Lake Analytics/BigQuery suportam consulta e análise em larga escala
> (SQL/analytics), atendendo ao objetivo de explorar grandes conjuntos de dados.
> (d) Errado. Kinesis/Stream Analytics/Pub/Sub são voltados a ingestão e processamento de
> eventos em tempo real, componente clássico de arquiteturas de Big Data.
> (e) Correto. Elastic Beanstalk/App Service/App Engine são plataformas de deploy de aplicações
> (PaaS) de uso geral, não um conjunto diretamente focado em serviços de Big Data.

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]] | #7272141843 | página |
| 2 | [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]] | #7484595957 | página |
| 3 | [[P2 - Fluência de Dados BD#Serviços de Big Data na nuvem]] | #7391958284 | curadoria |
