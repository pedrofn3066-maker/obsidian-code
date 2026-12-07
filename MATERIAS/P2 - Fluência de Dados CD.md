---
disciplina: Fluência de Dados CD
bloco: Fluência de Dados
revisado:
prova: I
peso: 2
pontos: 0
origem: CE 2026 (novidade FCC)
prioridade: importante
pontos_rs: 0
peso_rs: 3
prioridade_rs: importante
prova_rs: II
foco: RFB 2023 (FGV) · desde 2026-12-05
---

# Fluência de Dados

## Percentual de cobrança (VINTEUM Fiscal 4.0)

*Fonte: Guia de Estudo Regular Fiscal 4.0 (VINTEUM) — bancas FCC, FGV e CEBRASPE. Mesma tabela vale para as 4 notas "Fluência de Dados" (BD/CD/SGE/SGE-C) — o guia trata como uma disciplina só.*

| Tópico | % |
| --- | --- |
| Linguagem SQL | 14,2% |
| Aprendizado de Máquina (Machine Learning) | 9,9% |
| Big Data | 9,6% |
| Data Warehouse e Data Mart | 7,0% |
| Modelo Relacional | 4,8% |
| Conceitos Iniciais e Gerais de IA | 4,8% |
| Governança de Dados | 4,5% |
| Data Mining | 4,5% |
| LGPD | 4,2% |
| Processamento de Linguagem Natural (IA) | 4,0% |
| Python | 3,5% |
| Ferramentas de BI e Visualização de Dados | 3,2% |
| Fundamentos e Princípios da Ciência de Dados | 3,0% |

## Checklist por importância (VINTEUM)

- [ ] Linguagem SQL [dom:: 3] [peso:: 14.2]
- [ ] Aprendizado de Máquina (Machine Learning) [dom:: 0] [peso:: 9.9]
- [ ] Big Data [dom:: 3] [peso:: 9.6]
- [ ] Data Warehouse e Data Mart [dom:: 4] [peso:: 7.0]
- [ ] Modelo Relacional [dom:: 4] [peso:: 4.8]
- [ ] Conceitos Iniciais e Gerais de IA [dom:: 0] [peso:: 4.8]
- [ ] Governança de Dados [dom:: 0] [peso:: 4.5]
- [ ] Data Mining [dom:: 0] [peso:: 4.5]
- [ ] LGPD [dom:: 0] [peso:: 4.2]
- [ ] Processamento de Linguagem Natural (IA) [dom:: 4] [peso:: 4.0]
- [ ] Python [dom:: 2] [peso:: 3.5]
- [ ] Ferramentas de BI e Visualização de Dados [dom:: 0] [peso:: 3.2]
- [ ] Fundamentos e Princípios da Ciência de Dados [dom:: 4] [peso:: 3.0]

> ****Zero na âncora BA 2019** — disciplina nova, introduzida pela FCC em CE 2026**
> Prioridade: **importante**

A grande novidade dos editais fiscais recentes. Substitui a antiga "Noções de Informática" por algo bem mais próximo do trabalho real de um auditor: análise de dados aplicada à seleção de contribuintes e ao cruzamento de informações fiscais.

Se aparecer no edital baiano, é bloco de vantagem quase total: material escasso, concorrência sem repertório, e conteúdo que dialoga direto com Estatística e Auditoria.
[[ERRO P2 - Fluência de Dados CD]]

---

> [!info]- Como preencher
> Cada `- [ ]` é um tópico. Ajuste `[dom:: N]` de 0 a 5 ao estudar; acrescente `[rev:: AAAA-MM-DD]` para
> o painel te cobrar. Escreva o conteúdo logo abaixo do cabeçalho do tópico, no formato que quiser.



# Bloco A:  Teoria da Informação. Dados Abertos. Ciclo de Vida. Governança. Qualidade de Dados, DMBOK

## - 1 Teoria da Informação: entropia, redundância, ruído, comunicação e valor da informação.
- [ ] status [dom:: 2] [peso:: 3]

## - 2 Dados Abertos: princípios (abertos por padrão, acessíveis, reutilizáveis), transparência governamental e interoperabilidade.
- [x] status [dom:: 1] [peso:: 3] [prova:: 1] ✅ 2026-09-12

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q25 (gab. C · oficial)
> **Trecho usado:** "Reuso e Redistribuição: Dados abertos são disponibilizados de forma a permitir seu uso e redistribuição sem restrições, desde que respeitados os direitos autorais e outras…"
> **Como cobrou:** troca de termo — Características dos dados abertos; a certa é "(C) III, apenas."
> **Lastro:** PDF p. 7 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q25]]

- Segundo a Open Knowledge Foundation - OKFn, “**dados são abertos** quando qualquer pessoa pode livremente usá-los, reutilizá-los e redistribuí-los, estando sujeito a, no máximo, a exigência de creditar a sua autoria e compartilhar pela mesma licença”. Quando os dados são produzidos, coletados ou custodiados por autoridades públicas e disponibilizados em formato aberto, diz-se que são dados abertos governamentais. Ainda segundo a OKFn, dados abertos também são pautados por três leis e oito princípios:

	Em 2007, um grupo de trabalho de 30 pessoas reuniu-se na Califórnia, Estados Unidos da América, para definir os princípios dos Dados Abertos Governamentais. Chegaram num consenso sobre os seguintes 8 princípios:
1. **Completos.** Todos os dados públicos são disponibilizados. Dados são informações eletronicamente gravadas, incluindo, mas não se limitando a, documentos, bancos de dados, transcrições e gravações audiovisuais. Dados públicos são dados que não estão sujeitos a limitações válidas de privacidade, segurança ou controle de acesso, reguladas por estatutos.
2. **Primários.** Os dados são publicados na forma coletada na fonte, **com a mais<span class="cloze-span"> fina granularidade</span> possível, e não de forma agregada ou transformada.**
3. **Atuais.** Os dados são disponibilizados o quão rapidamente seja necessário para preservar o seu valor.
4. **Acessíveis.** Os dados são disponibilizados para o público mais amplo possível e para os propósitos mais variados possíveis.
5. **Processáveis por máquina.** Os dados são **<span class="cloze-span">razoavelmente</span> estruturados para possibilitar o seu processamento automatizado.**
6. **Acesso não discriminatório.** Os dados estão disponíveis a todos, sem que seja necessária identificação ou registro.
7. **Formatos não proprietários.** Os dados estão disponíveis em um formato sobre o qual nenhum ente tenha controle <span class="cloze-span">exclusivo</span>.
8. **Licenças livres.** Os dados não estão sujeitos a restrições por regulações de direitos autorais, marcas, patentes ou segredo industrial. Restrições razoáveis de privacidade, segurança e controle de acesso <span class="cloze-span">podem</span> ser permitidas na forma regulada por estatutos.

	**Descreva as características de dados abertos:** 1)Reuso e redistribuição:; 2)isponibilidade e acesso; 3)articipação universal.
- **Reuso e Redistribuição**: Dados abertos são disponibilizados de forma a permitir seu uso e redistribuição sem restrições, desde que respeitados os direitos autorais e outras leis aplicáveis. Isso significa que qualquer pessoa pode utilizar, modificar e compartilhar os dados abertos sem precisar de autorização prévia ou pagar taxas adicionais.
- **Disponibilidade e Acesso:** Dados abertos devem estar disponíveis de forma <span class="cloze-span">acessível</span> e <span class="cloze-span">fácil</span>, <mark style="background:#fff88f">sem barreiras técnicas ou comerciais </mark>que impeçam o acesso. Isso inclui a disponibilidade de metadados, documentação e formatos de arquivo apropriados para seu uso e reutilização.
- **Participação Universal:** A ideia por trás dos dados abertos é fomentar a colaboração, a inovação e a participação universal na sociedade. Todos devem ter acesso e liberdade para utilizar, compartilhar e contribuir com os dados abertos, independentemente de sua localização, capacidade financeira ou outros fatores. Essa abertura e acessibilidade permitem que todos tenham a chance de aprender, colaborar e construir soluções juntos, independentemente das fronteiras.

>**accessURL → acesso direto ao dado**  
 **landingPage → página explicativa**  
 **contactPoint → contato**  
 **endpointURL → API/serviço**



## -  3 Ciclo de Vida dos Dados: coleta, armazenamento, processamento, compartilhamento, retenção e descarte.
- [x] status [dom:: 1] [peso:: 3] [prova:: 2] ✅ 2026-09-12

 **ILM (Information Lifecycle Management)**, ou **Gestão do Ciclo de Vida da Informação**, é um conjunto de políticas, processos e tecnologias usados para gerenciar as informações (dados) ao longo de todo o seu ciclo de vida – desde a criação até a destruição. O ILM busca garantir que os dados sejam armazenados, acessados e descartados de forma eficiente, segura e em conformidade com regulamentos e políticas organizacionais.

Aqui estão os principais **estágios do ciclo de vida da informação** no ILM:

1. **Criação/Captura:** Dados são criados ou coletados (por exemplo, e-mails, registros financeiros, relatórios).
    
2. **Armazenamento:** Os dados são armazenados de forma eficiente, considerando custo e performance (em armazenamento primário, secundário, nuvem, etc.).
    
3. **Uso/Distribuição:** Os dados são utilizados em operações, decisões, relatórios e análises.
    
4. **Retenção:** Os dados são mantidos conforme <mark style="background:rgba(3, 135, 102, 0.2)">requisitos legais, regulatórios e de negócios</mark>. Aqui entram políticas de compliance e auditoria.
    
5. **Arquivamento:** Dados que não são mais ativos, mas que precisam ser retidos <mark style="background:rgba(240, 200, 0, 0.2)">por motivos legais ou históricos,</mark> são movidos para armazenamento de longo prazo.
    
6. **Exclusão/Descarte:** Quando os dados atingem o fim de sua vida útil e não têm mais valor ou exigências legais, são eliminados de forma segura.
    
Benefícios do ILM:
✅ Redução de custos com armazenamento e backup.  
✅ Maior segurança e conformidade com regulamentações (como LGPD, GDPR, HIPAA).  
✅ Melhor eficiência na gestão da informação.  
✅ Minimização de riscos de vazamento ou perda de dados.

> **O ciclo de vida dos dados é baseado no ciclo de vida do ==produto==. Não deve ser confundido com o ciclo de vida de desenvolvimento de sistemas**. Conceitualmente, o ciclo de vida dos dados é fácil de descrever. Inclui processos que criam ou obtêm dados, aqueles que os movem, transformam e armazenam e permitem que sejam mantidos e compartilhados, e aqueles que os usam ou aplicam, bem como aqueles que os descartam.

==1.4 Transformação dos Dados
A transformação de dados é um processo no qual os dados brutos são modificados ou manipulados de alguma forma para se adequar às necessidades específicas de análise. No contexto de data literacy, a transformação de dados é uma habilidade crucial para trabalhar eficientemente com grandes conjuntos de dados e extrair insights valiosos. Algumas tarefas comuns de transformação de dados incluem:==

| Tarefa                          | Descrição                                                                                                            | Quando Usar                                                                                                                             | Benefícios                                                                                      | Exemplo                                                                               |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| **Anonimização**                | Remoção ou substituição de informações identificáveis para proteger a privacidade.                                   | Usar ao trabalhar com dados <mark style="background:rgba(136, 49, 204, 0.2)">sensíveis</mark> para cumprir regulamentos de privacidade. | Protege a privacidade dos indivíduos, conforme GDPR ou outras leis de proteção de dados.        | Remoção de nomes e endereços de um conjunto de dados de pacientes.                    |
| **Discretização**               | Transformação de variáveis <mark style="background:rgba(240, 200, 0, 0.2)">contínuas</mark> em categorias discretas. | Usar quando variáveis contínuas precisam ser agrupadas em intervalos ou categorias.                                                     | Facilita a análise de dados categóricos e a construção de modelos de classificação.             | Transformação de idades em grupos etários (0-18, 19-35, 36-50, etc.).                 |
| **Normalização**                | Ajuste dos valores das variáveis para um intervalo comum.                                                            | <font color="#366092">Usar quando variáveis têm escalas diferentes e precisam ser comparáveis.</font>                                   | Melhora o desempenho de algoritmos de aprendizado de máquina.                                   | Escalonamento de dados de renda anual para um intervalo de 0 a 1.                     |
| **Padronização**                | <font color="#de7802">Transformação de dados para ter média zero e desvio padrão de um.</font>                       | Usar quando variáveis precisam ter distribuição normal.                                                                                 | Necessário para algoritmos que assumem normalidade dos dados, como PCA.                         | Ajuste de notas de teste para terem média zero e desvio padrão de um.                 |
| **Imputação**                   | Substituição de valores ausentes por estimativas.                                                                    | Usar quando há dados ausentes que precisam ser preenchidos.                                                                             | Mantém a integridade do conjunto de dados, evitando a perda de informações.                     | Preenchimento de valores ausentes de renda com a média da renda conhecida.            |
| **Agregação**                   | Combinação de múltiplas observações em resumos estatísticos.                                                         | Usar para simplificar grandes volumes de dados.                                                                                         | Facilita a visualização e a análise de grandes conjuntos de dados.                              | Cálculo da média mensal de vendas a partir de dados diários.                          |
| **Codificação**                 | Transformação de dados categóricos em formatos numéricos.                                                            | Usar quando variáveis categóricas precisam ser usadas em modelos matemáticos.                                                           | Permite a inclusão de dados categóricos em algoritmos de aprendizado de máquina.                | One-hot encoding de variáveis de gênero (masculino, feminino).                        |
| **Redução de Dimensionalidade** | Simplificação de conjuntos de dados reduzindo o número de variáveis.                                                 | Usar para melhorar a performance e a interpretabilidade de modelos.                                                                     | Reduz a complexidade do modelo, <mark style="background:#fff88f">prevenindo overfitting.</mark> | PCA (Análise de Componentes Principais) para reduzir variáveis de entrada.            |
| **Remoção de Outliers**         | Identificação e eliminação de valores anômalos que distorcem a análise.                                              | Usar quando outliers prejudicam a precisão do modelo ou análise.                                                                        | Melhora a precisão dos modelos e a qualidade da análise.                                        | Remoção de valores de temperatura extremamente altos/baixos que são erros de medição. |
**1.5 Tipos de Dados Ausentes**

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE · Q61 (gab. B · preliminar)
> **Trecho usado:** "Anonimização: Remoção ou substituição de informações identificáveis para proteger a privacidade."
> **Como cobrou:** conceito — a certa é "(B) anonimização de dados, desde que a reversão não possa ser realizada por meios técnicos razoáveis disponíveis"; a (C) chama de pseudonimização o que não permite reidentificação, a (A) é criptografia reversível, a (D) bloqueio e a (E) compartilhamento
> **Lastro:** PDF p. 19 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Específicos)#Q61]]

|Tipo de Dados Ausentes|Características|Métodos Recomendados|Exemplos|
|---|---|---|---|
|**MCAR** _(Missing Completely at Random)_|Dados ausentes não dependem de nenhuma variável observada ou não observada; ausências são aleatórias.|Exclusão de casos, imputação simples.|Dados de sensores falhando **aleatoriamente** em diferentes momentos sem relação com as condições ambientais ou o funcionamento do sensor.|
|**MAR** _(Missing at Random)_|Dados ausentes podem ser explicados por <mark style="background:#fff88f">outras variáveis observadas</mark>; a ausência não é completamente aleatória, mas pode ser prevista com base em outras informações disponíveis.|Imputação múltipla, modelagem estatística que aproveita as relações observadas.|Em um estudo médico, dados ausentes sobre a pressão arterial podem ser **previstos** com base em outras variáveis, como idade ou peso do paciente.|
|**MNAR** _(Missing Not at Random)_|Dados ausentes dependem da própria variável ausente ou de outras variáveis não observadas; as ausências têm um padrão específico.|Modelagem de equações estruturais, métodos bayesianos, modelagem direta do padrão de ausência.|Em um estudo de renda, pessoas com rendas muito altas ou muito baixas podem optar por não reportar seus rendimentos, e essa ausência está **relacionada diretamente ao valor da própria renda**.|

> [!example]- Lupa visual: MCAR × MAR × MNAR na mesma pesquisa de renda
> Exemplo ilustrativo (sem lastro). A pergunta que decide: **outra coluna que eu tenho prevê a falta?** Sim → MAR. Só sorte → MCAR. Só o próprio valor explica → MNAR.
> ![[dados-ausentes.svg]]

**1.6 Atributos dos Dados**

- **Relevância, Cobertura, Profundidade, Custo, História (duração), Frequência, Processamento, Custo de aquisição**: Estes atributos ajudam a avaliar a utilidade, aplicabilidade, custo e qualidade dos dados. São essenciais para entender o valor e as limitações dos dados em diferentes contextos.

| Atributo               | Definição                                                                                       |
| ---------------------- | ----------------------------------------------------------------------------------------------- |
| **Relevância**         | Utilidade de um conjunto de dados para propósitos específicos.                                  |
| **Cobertura**          | Área geográfica abrangida pelo conjunto de dados.                                               |
| **Profundidade**       | Variedade e número de diferentes pontos de dados no conjunto.                                   |
| **Custo de Dados**     | Custo de acesso e processamento do conjunto de dados.                                           |
| **História**           | Alcance histórico do conjunto de dados.                                                         |
| **Frequência**         | Intervalo de tempo entre pontos de dados e frequência de atualização.                           |
| **Processamento**      | <font color="#de7802">Quantidade de correção de erros e rotulagem antes da distribuição</font>. |
| **Custo de aquisição** | Custo de aquisição e verificação dos dados em sua forma original.                               |

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q72 (Específicos), Q76 (Específicos)
> **Q72 (Específicos, gab. D · oficial, definitivo)**
> **Trecho usado:** "Anonimização | Remoção ou substituição de informações identificáveis para proteger a privacidade. | Usar ao trabalhar com dados sensíveis para cumprir regulamentos de privacidade. |"
> **Como cobrou:** conceito — a certa diz: "Definir prazo de retenção alinhado à legislação tributária e, ao final, aplicar anonimização irreversível aos identificadores pessoais, preservando apenas dados anonimizados para análises estatísticas."
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q72]]
> **Q76 (Específicos, gab. E · oficial, definitivo)**
> **Trecho usado:** "Remoção de Outliers | Identificação e eliminação de valores anômalos que distorcem a análise. | Usar quando outliers prejudicam a precisão do modelo ou análise."
> **Como cobrou:** conceito — a certa diz: "padronizar formatos mediante expressões regulares para unificar CNPJ, valores monetários e datas em padrões consistentes, tratamento de dados faltantes através de análise contextual para decidir …"
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q76]]

##  4 Governança de Dados: papéis, políticas, accountability, stewardship e alinhamento estratégico.
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-21

**De acordo com o DAMA DMBOK, a governança de dados tem como objetivo central habilitar a organização a gerenciar seus dados como ativos valiosos, exigindo _accountability_ (responsabilização), controle e regras bem definidas, de forma alinhada aos objetivos do negócio.**
Veja os erros das outras opções:
**A:** A governança não é um programa estritamente tecnológico ou de TI. As responsabilidades são compartilhadas entre a área de tecnologia e as áreas de negócio.  
**B:** A ética na manipulação de dados é um pilar estrutural do gerenciamento de dados que se aplica a todo o seu ciclo de vida, e não apenas a modelos de aprendizado de máquina.  
**C:** A governança exerce autoridade, supervisão e controle. A execução técnica e operacional (como realizar o processo de ETL) cabe a outras áreas de conhecimento, como a Integração de Dados.  
**D:** Os _data stewards_ (mordomos de dados) atuam e são responsáveis diretamente _dentro_ <mark style="background:rgba(255,0,0,0.25)">da área de negócios da organização</mark>, não sendo necessariamente especialistas externos independentes.

#### Governança colegiada

<mark style="background:#fff88f">Governança colegiada</mark>: composta por membros de **várias áreas distintas**, internas e externas à organização, que definem o processo de organização e gerenciamento de dados. Há definição de **diretrizes gerais**, e cada setor cuida das suas particularidades a partir do contexto geral.

Caso da questão: representantes da Coordenadoria de Fiscalização, da Subsecretaria de Arrecadação e da Diretoria de Tecnologia da Informação → governança colegiada.

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q80 (Específicos)
> **Q80 (Específicos, gab. B · oficial, definitivo)**
> **Trecho usado:** "Governança colegiada: composta por membros de várias áreas distintas, internas e externas à organização, que definem o processo de organização e gerenciamento de dados. Há"
> **Como cobrou:** conceito — a certa diz: "colegiada, pois as decisões são tomadas por um comitê com representantes de múltiplas áreas através de consenso e participação coletiva nas definições."
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q80]]

#### Gestor de Dados (Data Steward)

<mark style="background:#fff88f">Gestor de Dados</mark> é o rótulo mais comum para a responsabilidade e a prestação de contas pelos dados e pelos processos que garantem o controle eficaz e o uso dos ativos de dados. Pode ser formalizado por cargos e descrições de trabalho, ou ser uma função menos formal, exercida por pessoas que ajudam a organização a obter valor dos dados. *Custodiante* e *fiduciário* costumam ser sinônimos de quem exerce funções semelhantes.

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Específicos) · Q12 (gab. D · preliminar)
> **Trecho usado:** "Gestor de Dados é o rótulo mais comum para a responsabilidade e a prestação de contas pelos dados e pelos processos que garantem o controle…"
> **Como cobrou:** conceito — a certa é "(D) nomear proprietários de dados nas áreas finalísticas, aprovar a definição corporativa e suas regras de qualidade e acompanhar indicadores de conformidade"
> **Lastro:** PDF p. 6 · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q12]]

- Gerenciam ativos de dados **em nome de outros** e no melhor interesse da organização (McGilvray, 2008).
- Representam os interesses de **todas as partes interessadas** e adotam perspectiva empresarial, para que os dados sejam de alta qualidade e usados com eficácia.
- Os eficazes são responsáveis e prestam contas pelas atividades de governança de dados e dedicam parte do tempo a elas.

Na maioria dos casos, as atividades se concentram em alguns, senão todos, destes aspectos:

1. **<mark style="background:rgba(255,0,0,0.25)">Criar e gerenciar Metadados principais</mark>:** terminologia de negócios, valores de dados válidos e outros metadados críticos. Frequentemente respondem pelo **Glossário de Negócios**, que vira o sistema de registro dos termos de negócio relacionados aos dados.
2. **Documentar regras e padrões:** regras de negócio, padrões de dados e regras de qualidade de dados. As expectativas de dados de alta qualidade costumam ser formuladas como regras baseadas nos processos de negócio que criam ou consomem os dados. Ajudam a garantir consenso sobre elas e uso consistente.
3. **Gerenciar problemas de qualidade de dados:** identificação e resolução de questões relacionadas aos dados, ou facilitação do processo de resolução.
4. **Executar atividades operacionais de governança:** garantir, no dia a dia e projeto a projeto, que as políticas e iniciativas de governança sejam seguidas, e influenciar decisões para que os dados sejam gerenciados de modo a apoiar os objetivos gerais da organização.

#### Engenheiro de dados × cientista de dados

<mark style="background:#fff88f">Engenheiro de dados</mark>: <mark class="prova" style="background:rgba(0,170,170,0.28)">projeta, implementa e mantém</mark> **pipelines de dados**, <mark style="background:rgba(255,0,0,0.25)">processos de integração, mecanismos de armazenamento</mark> e disponibilização de informações (item CORRETO). Desenvolve e otimiza pipelines que movem informações de múltiplas fontes para bancos de dados, data warehouses ou plataformas em nuvem, garantindo dados limpos, confiáveis e acessíveis. Gerencia o processamento em escala (fluxos em tempo real e em lote) para dar suporte a análise, BI e aprendizado de máquina, e cria a infraestrutura que torna possível a análise avançada.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE · Q68 (gab. A · preliminar)
> **Trecho usado:** "Engenheiro de dados: projeta, implementa e mantém pipelines de dados, processos de integração, mecanismos de armazenamento e disponibilização de informações"
> **Como cobrou:** conceito — a certa é "(A) é responsável por projetar, implementar e manter pipelines de dados"; as erradas dão ao engenheiro os papéis do cientista de dados (B), do auditor (C), do gestor financeiro (D) e do analista de visualização (E)
> **Lastro:** PDF p. 20 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Específicos)#Q68]]

⚠️ **Erro que cometi:** confundi com o cientista de dados. **Elaborar modelos estatísticos preditivos e construir algoritmos de aprendizado de máquina para identificar padrões automaticamente** é atribuição do cientista de dados, não do engenheiro.

#### Alfabetização de dados (data literacy)

<mark style="background:#fff88f">Alfabetização de dados</mark>: capacidade de ler, trabalhar, analisar, comunicar e raciocinar com dados de forma eficaz. É entender o que os dados significam, como são criados e como usá-los para fazer as perguntas certas, interpretá-los corretamente e tomar decisões informadas e baseadas em evidências. Traz uma abordagem de <mark style="background:rgba(255,0,0,0.25)">pensar criticamente</mark> sobre os dados e de explicar suas nuances com clareza.

⚠️ **Questão** (origem anotada: Cebraspe, SEFAZ-RN, Inovando RS): o enunciado pedia a técnica que avalia de forma **criteriosa** a fidedignidade das fontes, a integridade metodológica e a neutralidade dos dados → alfabetização de dados. "Criteriosa" remete a **questionamentos críticos**: ler e questionar criticamente os dados permite identificar distorções ou interpretações equivocadas **antes** da tomada de decisão.

#### Governança de dados não se resume à criptografia

⚠️ **Reducionismo do enunciado (item ERRADO):** dizer que a governança de dados é apenas um método com "criptografia segura para o armazenamento de dados" subestima sua amplitude.

- Governança de dados é um conjunto abrangente de práticas, processos, papéis, responsabilidades e métricas para garantir a **qualidade, a privacidade, a integridade e a proteção** dos dados, com atividades como gestão de dados mestres, qualidade de dados e gerenciamento do ciclo de vida.
- Lida com a maneira como os dados são coletados, armazenados, gerenciados, compartilhados e usados na organização.
- A criptografia é uma ferramenta vital contra o acesso não autorizado, mas é **apenas um componente** dessas práticas.

Erro que cometi: não percebi o reducionismo do enunciado.


## - 5 Qualidade de Dados: completude, consistência, acurácia, unicidade, atualidade e integridade.
- [ ] status [dom:: 1] [peso:: 3]

#### Dimensões de qualidade de dados

Item CORRETO: a qualidade de dados é tratada como <mark style="background:#fff88f">disciplina multidimensional</mark>, cujas dimensões (como acurácia, completude, consistência, tempestividade e unicidade) devem ser definidas e medidas com base nos **requisitos e na criticidade do negócio**. Uma dimensão serve para definir resultados da avaliação inicial da qualidade dos dados. São definidas **quatro categorias de dimensões**, e cada uma tem várias dimensões, entre elas as citadas.

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Específicos) · Q14 (gab. C · preliminar)
> **Trecho usado:** "Item CORRETO: a qualidade de dados é tratada como disciplina multidimensional, cujas dimensões (como acurácia, completude, consistência, tempestividade e unicidade) devem ser definidas e medidas…"
> **Como cobrou:** conceito — a certa é "(C) estabelecer regras de validação, correspondência e precedência, homologar dados com as áreas responsáveis, sanear registros e monitorar indicadores de qualidade cadastral"
> **Lastro:** PDF p. 6 · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q14]]

#### Quality by Design (QbD)

<mark style="background:#fff88f">Quality by Design</mark> é uma abordagem **proativa**: incorpora a qualidade desde o início, na concepção e execução dos processos (entrada, captura e transformação dos dados). A ideia é evitar erros antes que aconteçam, em vez de corrigi-los depois.

→ qualidade embutida desde a origem: no projeto, na entrada e na transformação dos dados.

#### Qualidade em modelos de dados

⚠️ A definição de "secundário" **não** é componente principal dos processos de qualidade para modelos de dados. Os principais componentes geralmente incluem:

- **Definição de requisitos:** entender o que o modelo precisa representar e as necessidades dos usuários.
- **Modelagem conceitual:** modelo de alto nível com os conceitos e relacionamentos importantes do domínio de negócio.
- **Modelagem lógica:** transforma o conceitual em modelo mais detalhado, independente de qualquer tecnologia específica de banco de dados.
- **Modelagem física:** mapeia o lógico para um esquema de banco de dados específico, considerando o SGBD utilizado.
- **Normalização:** técnicas para garantir a integridade dos dados e minimizar a redundância.
- **Revisão por pares:** outros especialistas revisam o modelo para identificar erros, inconsistências ou melhorias.
- **Testes:** validar o modelo com dados reais ou simulados para garantir que atenda aos requisitos e funcione como esperado.
- **Documentação:** documentação clara e completa, com diagramas, descrições de entidades e atributos e regras de negócio.

#### Data profiling

<mark style="background:#fff88f">Data profiling</mark> é o processo de criação de perfis de dados para descobrir, entender e classificar os dados, identificando suas características e avaliando a qualidade. Revela se os dados são completos ou exclusivos, detecta erros e padrões atípicos e determina a usabilidade. Com isso, a empresa obtém análises precisas, decisões mais eficazes e economia de recursos.

## - 6 DMBOK: áreas de conhecimento, governança, arquitetura de dados, metadados, qualidade, segurança e master data.
- [ ] status [dom:: 1] [peso:: 3]

As **áreas de conhecimento** descrevem o escopo e o contexto de conjuntos de atividades de gerenciamento de dados; nelas estão embutidos os objetivos e princípios fundamentais do gerenciamento de dados. Como os dados se movem horizontalmente nas organizações, as atividades das áreas **se cruzam entre si** e com outras funções organizacionais.

| Cap. | Área | Escopo |
| --- | --- | --- |
| 3 | **Governança de Dados** | fornece direção e supervisão para o gerenciamento de dados, estabelecendo um sistema de **direitos de decisão** sobre os dados que considera as necessidades da empresa. |
| 4 | **Arquitetura de Dados** | define o modelo para gerenciar ativos de dados, alinhando-se com a estratégia organizacional para estabelecer requisitos de dados estratégicos e designs para atendê-los. |
| 5 | **Modelagem e Projeto de Dados** | processo de descobrir, analisar, representar e comunicar requisitos de dados numa forma precisa chamada modelo de dados. |
| 6 | **Armazenamento de Dados e Operações** | design, implementação e suporte de dados armazenados para maximizar seu valor. As operações dão suporte durante todo o **ciclo de vida dos dados, do planejamento ao descarte**. |
| 7 | **Segurança de Dados** | garante que a privacidade e a confidencialidade sejam mantidas, que os dados não sejam violados e que sejam acessados de forma adequada. |
| 8 | **Integração e Interoperabilidade** | processos de movimentação e consolidação de dados dentro e entre armazenamentos, aplicativos e organizações. |
| 9 | **Gerenciamento de Conteúdo e Documento** | planejamento, implementação e controle do ciclo de vida de dados e informações em mídias não estruturadas, especialmente documentos necessários a requisitos de conformidade legal e regulatória. |
| 10 | **Dados Mestres e de Referência** | <mark style="background:#fff88f">reconciliação e manutenção contínuas de dados compartilhados essenciais</mark>, para permitir o uso consistente em todos os sistemas da versão mais precisa, oportuna e relevante da verdade sobre entidades comerciais essenciais. |
| 11 | **Data Warehousing e Business Intelligence** | planejamento, implementação e controle para gerenciar dados de suporte à decisão e permitir que os trabalhadores do conhecimento obtenham valor dos dados por análise e relatórios. |
| 12 | **Metadados** | planejamento, implementação e controle para permitir acesso a metadados integrados de alta qualidade (definições, modelos, fluxos de dados e outras informações críticas para entender os dados e os sistemas que os criam, mantêm e acessam). |
| 13 | **Qualidade dos Dados** | planejamento e implementação de técnicas de gerenciamento de qualidade para medir, avaliar e melhorar a adequação dos dados para uso na organização. |

⚠️ **Erro que cometi:** não sabia que o *Armazenamento de Dados e Operações* responde pelo suporte ao ciclo de vida dos dados; eu associava isso à governança de dados.


# Bloco B: Data mining, CSV, XML, JSON, CRISP-DM
 **Ténicas de Pré-Processamento:**

**Limpeza dos Dados –** Preenche valores faltantes, suaviza dados ruidosos, identifica ou remove “outliers” e resolve inconsistências.
**Integração –** Dados de origens diferentes devem ser integrados. <mark style="background:rgba(240, 200, 0, 0.2)">Resolver conflitos e redundância</mark>
**Transformação –** Normalização e agregação dos dados.
**Redução -** Tenta reduzir o volume de dados sem provocar grandes alterações no resultado. Compressão de atributos e redução do número de dados.
<mark style="background:rgba(240, 200, 0, 0.2)">Discretização</mark> – Faz parte do processo de redução, mas tem papel importante, especialmente com dados numéricos. <font color="#ff0000">Visa estabelecer valores discretos para variáveis contínuas.</font>
## Data Mining: fases do KDD (Knowledge Discovery in Databases)
- [ ] status [dom:: 2] [peso:: 3] [prova:: 2]

Processo de descoberta de conhecimento em bancos de dados (Navathe), em seis fases:

1. Seleção de dados — escolha de itens ou categorias específicas.
2. Limpeza de dados — correção de dados e tratamento de valores nulos.
3. Enriquecimento — adição de novas informações a partir de fontes externas, integração de dados de origens diferentes ou aplicação de regras de negócio, para melhorar qualidade e relevância dos dados.
4. Transformação/codificação de dados — agregação, discretização ou redução de dimensionalidade.
5. Mineração de dados — <mark class="prova" style="background:rgba(0,170,170,0.28)">identificação de padrões e relacionamentos</mark> (agrupamento, regressão, classificação, associação etc.).
6. Relatório e exibição da informação descoberta — resultados apresentados em listas, gráficos, tabelas etc.

As <mark style="background:rgba(255,0,0,0.25)">quatro primeiras fases</mark> compõem o pré-processamento.

⚠️ Não confundir enriquecimento com fases vizinhas: seleção de amostras pertence à fase de seleção; deduplicação de registros pertence à limpeza; integração de bases diferentes é combinar dados de fontes distintas numa única base; tratamento de valores nulos é técnica de limpeza — nenhuma dessas é enriquecimento.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE · Q70 (gab. A · preliminar) e IBAM 2026 · Guarulhos · Q28 (gab. E · preliminar)
> **Trecho usado:** "Mineração de dados — identificação de padrões e relacionamentos (agrupamento, regressão, classificação, associação etc.)."
> **Q70 (SEFAZ-CE, 2026) — como cobrou:** conceito — a certa é "(A) a identificação de grupos de contribuintes… por técnicas de agrupamento, enquanto tendências e projeções… por métodos estatísticos e modelos aplicados a séries históricas"; as erradas invertem agrupamento e projeção (C e D), exigem classificação supervisionada (B) ou dispensam métodos estatísticos (E)
> **Q28 (Guarulhos, 2026) — como cobrou:** conceito — V/F: o item diz que a mineração "consiste na transferência de grandes volumes de dados brutos entre repositórios, sem a aplicação de algoritmos de descoberta de padrões" e é falso; a certa é "(E) V, F, V, F" (no PDF as alternativas C e E repetem essa sequência).
> **Lastro:** Q70: PDF p. 21 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Específicos)#Q70]] · Q28: PDF p. 11 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q28]]

> [!tip]- Lupa de prova: Mineração de dados: o que ela faz
> **O padrão:** a prova descreve a mineração com o oposto da fase 5 do KDD, tirando dela a descoberta de padrões. (padrão de 1 prova, não confirmado) A FCC 2026 SEFAZ-CE Q70 cobrou o agrupamento (clusterização) de contribuintes em contraste com projeções e tendências.
> **A armadilha:** "transferência de grandes volumes de dados brutos entre repositórios, sem a aplicação de algoritmos de descoberta de padrões" — a fase 5 é identificação de padrões e relacionamentos.
> **Como resolver:** na nota, mineração é a fase 5 e identifica padrões e relacionamentos (agrupamento, regressão, classificação, associação); mover dados entre repositórios não é mineração.


**Complementos do Estratégia** *(Estratégia, Mineração de Dados – Básico, p. 4-25, 79-84)*

| Tipo de dado | Característica |
| --- | --- |
| **Estruturado** | campos fixos (tabela, planilha, banco); depende de um modelo de dados |
| **Semiestruturado** | sem estrutura completa; usa marcadores (*tags*), mas sem rigidez |
| **Não estruturado** | sem modelo de dados; difícil de indexar (imagens, vídeos, sons, textos livres) |

O Estratégia também apresenta o KDD em **cinco fases**: <mark>seleção → pré-processamento → transformação → mineração de dados → interpretação/avaliação</mark>. A lista de seis fases acima (Navathe: seleção, limpeza, enriquecimento, transformação ou codificação, mineração, relatório e exibição) aparece no mesmo PDF. *(p. 83-84)*

| Pré-processamento | Descrição |
| --- | --- |
| Valores ausentes | excluir registros ou imputar valores estimados |
| Dados inconsistentes | corrigir tipo, formato ou domínio (datas inválidas, texto misturado a números) |
| Anomalias (*outliers*) | analisar antes de remover: podem ser erro ou comportamento real raro |
| Classes desbalanceadas | *oversampling*, *undersampling* ou ajuste de pesos |
| Desidentificação | anonimização, pseudonimização e mascaramento (LGPD) |

| Transformação | Descrição |
| --- | --- |
| Redução de dimensionalidade | menos atributos, preservando os relevantes |
| Normalização numérica | escala comum (Min-Max, Z-Score) |
| Discretização | <mark style="background:rgba(255,0,0,0.25)">atributos contínuos viram categorias ou faixas</mark> |
| Agregação | soma, média, contagem; muda a granularidade |

*(p. 81-82)*

## CRISP-DM: as seis fases
- [ ] status [dom:: 2] [peso:: 3] [prova:: 2]

O **CRISP-DM** é um modelo de referência para projetos de mineração de dados. O ciclo é <mark style="background:#fff88f">iterativo</mark>: o resultado de uma fase pode exigir voltar às anteriores. O trabalho não se resume a escolher um algoritmo: envolve entender o problema, coletar e entender os dados, preparar, modelar, avaliar e implantar (Bizu Guruja, Fluência de Dados, 07/10/2026, pp. 1-2).

| Fase | Objetivo |
| --- | --- |
| **Business Understanding** | Compreender objetivos, necessidades, restrições e critérios de sucesso do negócio. |
| **Data Understanding** | Coletar dados iniciais, explorá-los e identificar problemas de qualidade. |
| **Data Preparation** | Selecionar, limpar, integrar e transformar os dados que alimentarão o modelo. |
| **Modeling** | Selecionar técnicas, treinar modelos e ajustar parâmetros. |
| **Evaluation** | Verificar desempenho técnico e aderência aos objetivos do negócio. |
| **Deployment** | Colocar os resultados em uso e planejar operação, acompanhamento e manutenção. |

Mnemônico do bizu: <mark style="background:#fff88f">NEGÓCIO → DADOS → PREPARAÇÃO → MODELAGEM → AVALIAÇÃO → IMPLANTAÇÃO</mark> (p. 2). Visão geral da mineração: DADO → PREPARAÇÃO → MODELO → AVALIAÇÃO → USO; "um bom modelo começa pela compreensão correta do problema e dos dados" (p. 1).

⚠️ **Data Understanding ≠ Data Preparation:** primeiro se **conhece e explora** os dados; depois, quando necessário, se **limpa, seleciona, integra e transforma** (p. 15).

> [!example]- Prova anterior: FCC 2026 · TEC #3846377 (gab. A)
> **Trecho usado:** "Business Understanding → Data Understanding → Modeling → Evaluation → Deployment"
> **Como cobrou:** associação — cinco atividades (definir objetivos de negócio; mapear fontes e avaliar qualidade e completude; selecionar técnicas e estratégia de validação; avaliar métricas alinhadas ao negócio; integrar o score, monitorar e recalibrar) ligadas às fases. Os distratores trocam fases: objetivos de negócio em Data Understanding, fontes e qualidade em Data Preparation, Evaluation e Deployment invertidos, e seleção de técnicas em Data Preparation. O órgão não aparece no bizu.
> **Lastro:** Bizu Guruja, Fluência de Dados, 07/10/2026, pp. 13-15

> [!tip]- Lupa: as seis fases em uma pergunta cada
> **A ideia em uma frase:** cada fase do CRISP-DM responde a uma pergunta diferente sobre o projeto, e a banca troca a pergunta de lugar.
> **O passo a passo:** (1) Qual é o objetivo do negócio? **Business Understanding**. (2) Que dados existem e com que qualidade? **Data Understanding**. (3) Como deixá-los prontos para o modelo? **Data Preparation**. (4) Qual técnica e qual validação? **Modeling**. (5) O desempenho serve ao negócio? **Evaluation**. (6) Como pôr em uso e acompanhar? **Deployment**. Na questão do bizu, "integrar score, monitorar e recalibrar" é Deployment.
> **O erro clássico:** pôr a seleção de técnicas em Data Preparation (é Modeling), mapear fontes e qualidade em Data Preparation (é Data Understanding) ou inverter Evaluation e Deployment.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]] — o KDD também tem seis fases, mas começa na seleção de dados e termina no relatório; o CRISP-DM começa no negócio e termina na implantação.

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q74 (Específicos)
> **Q74 (Específicos, gab. B · oficial, definitivo)**
> **Trecho usado:** "O passo a passo: (1) Qual é o objetivo do negócio? Business Understanding. (2) Que dados existem e com que qualidade? Data Understanding. (3) Como"
> **Como cobrou:** conceito — a certa diz: "Business Understanding."
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q74]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q29 (gab. D · oficial)
> **Trecho usado:** "O CRISP-DM é um modelo de referência para projetos de mineração de dados. O ciclo é iterativo: o resultado de uma fase pode exigir voltar…"
> **Como cobrou:** rol/lista fechada — Fases do CRISP-DM; a certa é "(D) compreensão dos dados – preparação dos dados – avaliação."
> **Lastro:** PDF p. 7 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q29]]

## Mineração de Texto (Text Mining)
- [ ] status [dom:: 2] [peso:: 3]

**Mineração de texto** é a extração automática de informações, padrões ou conhecimento de grandes volumes de **texto não estruturado** (notícias, e-mails, redes sociais, documentos). Usa PLN, aprendizado de máquina e estatística para converter texto bruto em dados estruturados e permitir classificação de documentos, análise de sentimentos, extração de tópicos, resumo automático e reconhecimento de entidades. *(Estratégia, Mineração de Dados – Básico, p. 26-30, 85)*

| Técnica | O que faz |
| --- | --- |
| **Tokenização** | divide o texto em unidades menores (*tokens*), como palavras |
| **Remoção de stopwords** | elimina palavras muito frequentes e de baixo valor semântico (artigos, preposições, pronomes) |
| **Stemming** | reduz a palavra ao **radical** por regras heurísticas (corta sufixos e prefixos), sem garantir forma linguística correta |
| **Lematização** | converte a palavra à forma canônica (**lema**), considerando contexto e classe gramatical; resultado semanticamente mais correto |
| **Lowercasing** | tudo em minúsculas |
| Remoção de pontuação, caracteres especiais e números | reduz ruído e dimensionalidade |
| Correção ortográfica | evita que grafias erradas virem termos distintos |

*(p. 87)*

> [!tip]- Lupa: stemming × lematização
> **A ideia:** os dois reduzem variações de uma palavra a uma forma comum; o stemming corta, a lematização consulta a gramática.
> **Passo a passo:** o stemming aplica regras de corte e pode gerar um radical que não é palavra; a lematização devolve a forma de dicionário, levando em conta a classe gramatical. Exemplo ilustrativo (sem lastro): "estudando", "estudou" e "estudos" viram algo como "estud" no stemming e "estudar" ou "estudo" na lematização.
> **Erro clássico:** dizer que o stemming considera o contexto linguístico. É a lematização que considera.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Processamento de Linguagem Natural e LLMs]]: o PLN é a base técnica da mineração de texto.

## XML
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-12
(https://www.w3schools.com/xml/schema_facets.asp).

XML é uma linguagem de <mark style="background:rgba(240, 200, 0, 0.2)">marcação</mark>, ou seja, utilizarmos para organizar a estrutura de uma página. Quando falamos em estilos em uma página a primeira linguagem que vem à mente é CSS. Também temos uma conhecida como <mark style="background:rgba(255,0,0,0.25)">XSLT para estilar o XML</mark>.

<font color="#1f497d">Pattern Value = "valor padrão"</font>  
Define que só aceitará letras minúsculas do alfabeto entre a e z  
<xs:pattern value="[a-z]"/>  
Define que só aceitará 2 letras maiúsculas do alfabeto entre a e z  
<xs:pattern value="[A-Z][A-Z]"/>  
Define que só aceitará 3 letras minúsculas do alfabeto entre a e z  
<xs:pattern value="[a-z][a-z][a-z]"/>

## JSON
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-12
**JSON**
```
{
   "id":1,
   "nome":"Alexandre Gama",
   "endereco":"R. Qualquer"
}
```
![[Pasted image 20260823151332.png]]

--A alternativa correta é a **C**.
JSON é leve, com sintaxe simples (pares chave-valor), fácil de gerar e interpretar por linguagens de programação (parsing nativo em JavaScript, por exemplo), o que o tornou o formato dominante para APIs REST no transporte de dados entre cliente e servidor.

- Em JSON, quando há múltiplos valores para uma mesma chave, eles devem ser representados como um array >>>entre colchetes [ ] "telefones": [  "(71) 98765-8976","(71) 98756-4678"  ]}}

-**b)**  o XML _Schema_ é adequado para validar tanto a estrulura quanto os valores dos elementos em um documento XML.
**Correta**. O XML Schema é realmente adequado para validar tanto a estrutura quanto os valores dos elementos em um documento XML. Isso porque é possível definir regras de negócio específicas.



# Bloco C: ML e algoritmos

**e)  redução de dimensionalidade**
**ERRADO.** A redução de dimensionalidade visa diminuir o número de variáveis independentes ou características nos dados, sem perder informações importantes. Técnicas como PCA (Principal Component Analysis) ou t-SNE (t-distributed Stochastic Neighbor Embedding) são usadas para transformar dados de alta dimensionalidade em um espaço de dimensões mais baixas. Logo, não resolve diretamente o problema de classificação de imagens de animais, que exige a previsão de um rótulo categórico.

**Gabarito: Certo**
O item está correto e faz uma interpretação perfeita dos coeficientes da equação da reta de regressão linear simples Y=β0​+β1​X.
**Análise da Equação:** Y=30+0,8X
1. **O Coeficiente Linear (Intercepto): 30**
    - Representa o valor de Y quando X=0.
    - No contexto do problema: Se a quantidade de fertilizante (X) for zero, a produção esperada (Y) é de **30 sacas/ha**. A afirmação do item está correta quanto a este ponto.
        
2. **O Coeficiente Angular (Inclinação): 0,8**
    - Representa a taxa de variação de Y em relação a uma unidade de X. Ou seja, para cada 1 kg de fertilizante, a produção aumenta em 0,8 saca.
    - O item propõe um aumento de **10 kg** de fertilizante. Para calcular o impacto, multiplicamos a variação de X pelo coeficiente angular:
        10 kg×0,8 saca/kg=8 sacas
    - Portanto, espera-se um aumento de **8 sacas** na produção. A afirmação também está correta neste ponto


## Detecção de Anomalias: tipos e classificação
- [x] status [dom:: 1] [peso:: 3] [prova:: 1] ✅ 2026-09-12

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q34 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** conceito — Detecção de anomalias como classificação; a certa é "(D) classificação binária – falso negativo – falso positivo."
> **Lastro:** PDF p. 8 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q34]]

Duas categorias de anomalias, por origem: <mark style="background:#fff88f">não intencionais</mark> (desvio da norma por erro ou ruído na coleta — sensor defeituoso, erro humano) e <mark style="background:#fff88f">intencionais</mark> (desvio por ação ou evento real, ex.: pico de vendas em época festiva).

Três subtipos, por escopo (podem ser intencionais ou não intencionais):
- **Pontuais** (outliers globais) — ponto individual muito fora do restante do conjunto. Ex.: saque bancário muito acima do padrão do usuário.
- **Contextuais** — não são outliers isolados, mas destoam dentro de um contexto específico (hora do dia, local). Ex.: pico de consumo de energia ao meio-dia, quando a casa costuma estar vazia.
- **Coletivas** — um conjunto de instâncias que, juntas, destoam da norma, mesmo com cada instância parecendo normal isoladamente. Ex.: aumento simultâneo de tráfego de rede vindo de vários IPs.


### Outliers: identificação e tratamento
- [ ] status [dom:: 1] [peso:: 3]

**Outliers** são observações com comportamento significativamente diferente do padrão predominante; podem representar **erro, evento raro ou informação legítima e relevante** (Bizu Guruja, Fluência de Dados, 07/10/2026, p. 2).

| Técnica | Ideia central |
| --- | --- |
| **Distância de Mahalanobis** | <mark style="background:#fff88f">Considera estrutura de variância e covariância</mark>; útil em dados multivariados. |
| **Modelos probabilísticos** | Podem identificar observações de baixa probabilidade sob o modelo estimado. |
| **Transformações** | <mark style="background:#fff88f">Podem reduzir assimetria e influência de valores extremos</mark>, mas <span class="g-cond">não significam necessariamente</span> "remover definitivamente" outliers (pp. 2-3). |

⚠️ <mark style="background:#fff88f">OUTLIER ≠ ERRO obrigatoriamente.</mark> Primeiro identifique a causa; depois decida se deve **tratar, transformar, manter ou excluir** (p. 3).

> [!tip]- Lupa: o que cada técnica quer dizer na prática
> **Mahalanobis.** Mede "quão longe do normal" um ponto está quando há **várias variáveis juntas** que se relacionam.
> - *Variância* = quanto cada variável se espalha sozinha. *Covariância* = como as variáveis se movem juntas.
> - Exemplo ilustrativo (sem lastro): média do grupo 1,70 m e 70 kg, e altura e peso andam juntos.
>
> | Pessoa | Altura | Peso | Estranho? |
> | --- | --- | --- | --- |
> | A | 1,90 m | 90 kg | **Não**: alto e pesado combina. |
> | B | 1,50 m | 90 kg | **Sim**: baixo e pesado foge do padrão conjunto. |
>
> - Distância euclidiana: A e B ficam quase à mesma distância da média, porque olha cada variável separada.
> - Mahalanobis: A fica perto e B longe, porque desconta a relação entre as variáveis.
> - **Para a prova:** serve para outliers **multivariados**, que só aparecem olhando as variáveis em conjunto; cada valor isolado pode parecer normal.
>
> **Modelos probabilísticos.** Ajusta-se um modelo (ex.: distribuição normal) e marca-se como suspeito o que ele considera muito improvável.
>
> **Transformações.** Aplicar uma função (ex.: logaritmo) para reduzir a influência de valores gigantes. Exemplo ilustrativo (sem lastro): rendas de 2 mil, 3 mil e 5 milhões; com o log, os 5 milhões deixam de dominar a escala. O outlier **continua nos dados**. Pegadinha: dizer que transformar é "remover definitivamente" o outlier está errado.
>
> **Mahalanobis, em figura:**
> ![[mahalanobis.svg]]
>
> **GMM (mistura de gaussianas), em figura:** modelo probabilístico que ajusta vários "sinos"; o que cai onde a densidade é quase zero é suspeito. O item da FGV (TCE-PI 2025) que diz "GMM só considera gaussianas" foi dado como verdadeiro pelo TEC, **sem fonte confirmada no cofre**.
> ![[gmm-outliers.svg]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Detecção de Anomalias: tipos e classificação]] — as anomalias pontuais, contextuais e coletivas; aqui entram as técnicas e a regra de decidir pela causa. O quadro de transformação do Bloco A tem a linha "Remoção de Outliers".

## Espaço Latente
- [x] status [dom:: 3] [peso:: 3] ✅ 2026-09-12

Representação abstrata e compactada dos dados, usada por algoritmos de aprendizado de máquina em vez das informações brutas e de alta dimensionalidade (ex.: cada pixel de uma imagem) — foca nas características essenciais, descobrindo padrões e relações ocultas.

## LSTM (Long Short-Term Memory)
- [x] status [dom:: 3] [peso:: 3] ✅ 2026-09-12

Arquitetura de rede neural recorrente (RNN) que retém valores por intervalos arbitrários — adequada para classificar, processar e prever séries temporais com gaps de duração desconhecida. A insensibilidade ao comprimento do gap dá vantagem à LSTM sobre RNNs tradicionais ("vanilla"), Modelos Ocultos de Markov (MOM) e outros métodos de aprendizado de sequências.


## Aprendizado de máquina: tipos de aprendizado e tipos de problema
- [ ] status [dom:: 1] [peso:: 3] [prova:: 4]

**Machine Learning** permite que sistemas aprendam padrões a partir de dados para realizar **previsões, classificações ou agrupamentos** sem que todas as regras sejam explicitamente programadas (Bizu Guruja, Fluência de Dados, 07/10/2026, p. 3).

| Aprendizado | Característica |
| --- | --- |
| **Supervisionado** | Treina com exemplos **rotulados**, como classificação e regressão. |
| **Não supervisionado** | Busca estruturas e agrupamentos **sem rótulos** prévios. |
| **Por reforço** | O agente aprende por interação com o ambiente, por **recompensas e penalidades** (pp. 3-4). |

| Problema | Saída | Exemplo do bizu |
| --- | --- | --- |
| **Classificação** | Categoria ou classe | Regular, médio risco, alto risco |
| **Regressão** | <mark style="background:rgba(255,0,0,0.25)">Valor numérico contínuo</mark> | Estimar arrecadação futura |
| **Clusterização** | Grupos formados por similaridade, <mark style="background:rgba(255,0,0,0.25)">sem rótulos prévios</mark> | Segmentar contribuintes (p. 4) |

Mnemônico do bizu: <mark style="background:#fff88f">TEM RÓTULO → supervisionado. NÃO TEM RÓTULO → não supervisionado. RECOMPENSA/PENALIDADE → reforço</mark> (p. 4).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q66 (gab. C · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q23 (gab. D · preliminar)
> **Trecho usado:** "TEM RÓTULO → supervisionado. NÃO TEM RÓTULO → não supervisionado."
> **Q66 (SEFAZ-MT, Gerais) — como cobrou:** conceito — a certa é «(C) k-means»; k-NN, SVM, Random Forest e regressão logística são supervisionados
> **Q23 (SEFAZ-MT, Específicos) — como cobrou:** conceito — a certa é «(D) não supervisionado, com identificação de estruturas e agrupamentos sem variável-alvo definida»; (B), (C) e (E) falam em supervisionado
> **Lastro:** Q66: PDF p. 19 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q66]] · Q23: PDF p. 5 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q23]]

> [!tip]- Lupa: o dado decide o tipo
> **A ideia em uma frase:** o tipo de aprendizado depende de o dado trazer ou não a resposta certa (o rótulo), e o tipo de problema, de o que sai ser classe, número ou grupo.
> **O passo a passo:** (1) Os exemplos têm rótulo? Sim: **supervisionado**. Se a saída é uma classe (regular, médio risco, alto risco), é **classificação**; se é um número (arrecadação futura), é **regressão**. (2) Não têm rótulo e o objetivo é formar grupos de contribuintes? **Não supervisionado**, na forma de **clusterização**. (3) O agente aprende tentando e recebendo recompensa ou penalidade? **Reforço**.
> **O erro clássico:** chamar de regressão qualquer previsão (se a saída é uma categoria, é classificação) e dizer que a clusterização usa rótulos prévios.

> [!example]- Lupa visual: regressão linear × logística × multinomial × ordinal
> Exemplo ilustrativo (sem lastro). **Regressão logística, multinomial e ordinal classificam**; só a linear devolve número. "Sem ordenação" no enunciado é multinomial; "ordem natural" é ordinal.
> ![[regressao-logistica.svg]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] — a base de IA, com cadernos marcados como erro em 06/09, 11/09, 19/09 e 02/10.
> - [[P2 - Fluência de Dados CD#Detecção de Anomalias: tipos e classificação]] — o tema vizinho: outliers e anomalias.

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q79 (Específicos)
> **Q79 (Específicos, gab. D · oficial, definitivo)**
> **Trecho usado:** "Não supervisionado | Busca estruturas e agrupamentos sem rótulos prévios. |"
> **Como cobrou:** conceito — a certa diz: "K-means clustering, pois agrupa empresas por similaridade sem necessidade de rótulos prévios, identificando padrões naturais nos dados declarados pelos contribuintes."
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q79]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q30 (gab. E · oficial)
> **Trecho usado:** "Mnemônico do bizu: TEM RÓTULO → supervisionado. NÃO TEM RÓTULO → não supervisionado. RECOMPENSA/PENALIDADE → reforço (p. 4)."
> **Como cobrou:** conceito — Aprendizado sem rótulos; a certa é "(E) não supervisionado."
> **Lastro:** PDF p. 7 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q30]]

## Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais
- [ ] status [dom:: 1] [peso:: 3] [prova:: 1]

| Algoritmo | Ideia |
| --- | --- |
| **KNN** (K-Nearest Neighbors) | Classifica a nova observação pelos **exemplos mais próximos**, segundo uma medida de distância. |
| **SVM** (Support Vector Machine) | Busca um **hiperplano** de separação entre classes, procurando **maximizar a margem** entre elas. |
| **Naive Bayes** | Classificador **probabilístico**, baseado no Teorema de Bayes, que assume **<mark style="background:rgba(255,0,0,0.25)">independência condicional</mark>** entre atributos dada a classe. |
| **Redes neurais** | Multicamadas, com camadas de **entrada, ocultas e saída**; em arquiteturas densamente conectadas, os neurônios de uma camada podem se conectar aos da seguinte (Bizu Guruja, Fluência de Dados, 07/10/2026, pp. 4-5). |

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q71 (gab. B · oficial)
> **Trecho usado:** "Classificador probabilístico, baseado no Teorema de Bayes"
> **Como cobrou:** conceito — Naive Bayes: passos; a certa é "(B) Naive Bayes."
> **Lastro:** PDF p. 17 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q71]]

> [!tip]- Lupa de prova: Naive Bayes: passos
> **O padrão:** a FGV cobrou por conceito (padrão de 1 prova FGV, não confirmado); o heading já tinha caído em 0 prova(s) de outras bancas e tem 5 entrada(s) suas no caderno de erros.
> **A armadilha:** Prioris por classe, probabilidade de cada atributo dada a classe e escolha da classe mais provável: Naive Bayes. K-Means é agrupamento; as regressões e o Random Forest não calculam essas probabilidades.
> **Como resolver:** volte ao trecho da nota: "Classificador probabilístico, baseado no Teorema de Bayes".

**Naive Bayes, em passos (p. 5):**
- *Treinamento:* <mark style="background:#fff88f">(1) estima as probabilidades das classes; (2) estima as probabilidades condicionais dos atributos</mark>.
- *Predição:* (3) calcula a probabilidade de cada classe para a nova entrada; <mark style="background:#fff88f">(4) escolhe a classe de maior probabilidade</mark>.

Mnemônicos do bizu: <mark style="background:#fff88f">KNN = VIZINHOS · SVM = HIPERPLANO · NAIVE BAYES = PROBABILIDADE</mark> (pp. 4, 11).

> [!tip]- Lupa: três jeitos de decidir a classe
> **A ideia em uma frase:** KNN, SVM e Naive Bayes respondem à mesma pergunta, "a que classe pertence esta observação?", por caminhos diferentes: vizinhança, fronteira e probabilidade.
> **O passo a passo:** (1) KNN: olha quem está **perto** da nova observação. (2) SVM: traça um **hiperplano** entre as classes, com a maior margem possível. (3) Naive Bayes: **treina** estimando as probabilidades das classes e dos atributos, e **prediz** calculando a probabilidade de cada classe e escolhendo a maior.
> **O erro clássico:** trocar o nome pela ideia (KNN com hiperplano, SVM com vizinhos) e entender a independência do Naive Bayes como entre as classes: ela é entre os **atributos**, dada a classe.

> [!example]- Lupa visual: Naive Bayes × Random Forest
> Exemplo ilustrativo (sem lastro): números inventados. Random Forest não estava no cofre; entrou pelo comentário do TEC (ver [[Erradas/ERRO P2 - Fluência de Dados CD]]).
> ![[naive-bayes-vs-random-forest.svg]]

> [!example]- Lupa visual: SVM, rede densa × CNN e árvore de decisão
> **SVM:** escolhe a linha com a **maior margem**. Só os vetores de suporte (contorno preto) seguram a fronteira.
> ![[svm-hiperplano.svg]]
>
> **Rede multicamadas:** "conectada a todos da camada anterior" vale só para a MLP densa (*fully connected*). CNN e outras não.
> ![[mlp-vs-cnn.svg]]
>
> **Árvore de decisão:** acíclica, com raiz, nós internos (testes) e folhas (decisão). Só os internos dividem. Exemplo ilustrativo (sem lastro): os testes da figura são inventados.
> ![[arvore-decisao.svg]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#LSTM (Long Short-Term Memory)]] — outra arquitetura de rede neural (recorrente), para séries temporais.

**Complementos do Estratégia: classificação × regressão** *(Estratégia, Mineração de Dados – Básico, p. 31-65, 89-93)*

- **Classificação** (supervisionada): atribui **categorias predefinidas** a novos registros a partir de dados rotulados (ex.: adimplente × inadimplente). Além de KNN, SVM e Naive Bayes, o PDF lista as **árvores de decisão** (mapeiam observações a conclusões por decisões lógicas) e as **florestas aleatórias** (<mark style="background:rgba(255,0,0,0.25)">*ensemble* de várias árvores para melhorar a classificação</mark>).
- **Regressão (estimação)**: prevê **valores numéricos contínuos** (preço, lucro, temperatura). Algoritmos: regressão linear (Y = aX + b), polinomial (potências dos atributos, relações não lineares), SVR (SVM para valores contínuos, com margem de tolerância) e redes neurais.

| Aprendizado | Entrada | Saída | Exemplos |
| --- | --- | --- | --- |
| Supervisionado | dados rotulados | previsões ou classificações | spam, preço, diagnóstico |
| Não supervisionado | dados não rotulados | padrões, clusters, regras | segmentação de clientes, cesta de mercado |
| Por reforço | feedback e recompensas | ações que maximizam a recompensa | jogos, robôs, recomendação |

*(p. 89)*

## Clusterização: K-Means, DBSCAN e SOM
- [ ] status [dom:: 2] [peso:: 3] [prova:: 2]

| Algoritmo | Características |
| --- | --- |
| **K-Means** | <mark style="background:rgba(255,0,0,0.25)">Particiona os dados em **K** grupos</mark> e busca reduzir a dispersão intracluster; é **sensível a outliers** e exige definir **K previamente**. |
| **DBSCAN** | Agrupa por **densidade**, identifica **ruídos/outliers** e pode encontrar grupos de **formatos arbitrários**. |
| **SOM** | **Mapa auto-organizável**: rede neural não supervisionada, útil para organização e visualização, preservando relações topológicas (Bizu Guruja, Fluência de Dados, 07/10/2026, p. 5). |

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q21 (gab. C · preliminar)
> **Trecho usado:** "K-Means Particiona os dados em K grupos e busca reduzir a dispersão intracluster"
> **Como cobrou:** conceito — a certa é «(C) usar k-means++ e múltiplas inicializações, selecionando a solução com menor inércia»
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q21]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q33 (gab. D · oficial)
> **Trecho usado:** "## Clusterização: K-Means, DBSCAN e SOM"
> **Como cobrou:** conceito — Passos do K-Means; a certa é "(D) F – F – V."
> **Lastro:** PDF p. 8 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q33]]

Mnemônicos do bizu: <mark style="background:#fff88f">K-MEANS → precisa de K · DBSCAN → densidade + ruído + formatos arbitrários · SOM → mapa auto-organizável</mark> (pp. 5-6).

> [!tip]- Lupa: três jeitos de formar grupos sem rótulo
> **A ideia em uma frase:** os três formam grupos sem saber a resposta de antemão, e cada um parte de um critério: centros (K-Means), densidade (DBSCAN) ou mapa (SOM).
> **O passo a passo:** (1) Você já sabe quantos grupos quer? **K-Means**: precisa de K, e outliers o desviam. (2) Há ruído e grupos de forma irregular? **DBSCAN**: agrupa por densidade e já marca o que é ruído. (3) Quer organizar e visualizar preservando a vizinhança? **SOM**.
> **O erro clássico:** dizer que o K-Means detecta ruído (ele é sensível a outliers), que o DBSCAN exige K, ou que o SOM é supervisionado.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Detecção de Anomalias: tipos e classificação]] — o DBSCAN é um dos jeitos de apontar ruído e outliers.

**Complementos do Estratégia: classificações e outros algoritmos** *(Estratégia, Mineração de Dados – Básico, p. 94-97; Algoritmos de Mineração de Dados, p. 5-34, 51-64)*

| Classificação | Descrição |
| --- | --- |
| Determinístico × estocástico | o determinístico sempre gera o mesmo agrupamento com os mesmos dados e parâmetros; o estocástico pode variar com a condição inicial |
| **Hierárquico** × **particional** | o hierárquico decompõe os dados em hierarquia (**aglomerativo**: cada objeto começa como grupo e os grupos se unem; **divisivo**: todos começam juntos e se separam); o particional cria **k** partições e realoca objetos iterativamente (k-médias, k-medoides) |
| **Rígido** (*hard*) × **suave** (*soft/fuzzy*) | no rígido, cada ponto pertence a um único cluster; no suave, pertence a vários, com grau de pertinência |

| Algoritmo | Características |
| --- | --- |
| **Agrupamento hierárquico** | resultado num **dendrograma**; <mark>não exige definir o número de clusters</mark>; depende da métrica de distância e do critério de ligação (simples = menor distância, completa = maior, média); custo alto em bases grandes; sensível a ruído |
| **K-médias** | centroide = **média** dos pontos; exige **k** prévio; minimiza a soma das distâncias quadráticas; sensível à inicialização e a outliers; escalável |
| **K-medoides** | o centro é um **ponto real** do conjunto (medoide); <mark>mais robusto a outliers</mark>; aceita várias métricas e dados não numéricos; custo maior que o k-médias |
| **Fuzzy k-médias** | cada ponto pertence a vários clusters com graus diferentes |
| **Árvore geradora mínima** (MST) | conecta todos os vértices com o menor custo, sem ciclos, com n−1 arestas; remover as arestas longas revela clusters; Kruskal e Prim |
| **DBSCAN** | densidade, com os parâmetros **ε** (raio) e **MinPts**; pontos de núcleo, borda e ruído; não exige k; clusters de formato arbitrário; dificuldade com densidades muito diferentes |
| **Misturas gaussianas** (GMM) | probabilístico: os dados vêm de várias normais (média, covariância, coeficiente); pertencimento **probabilístico**; treinamento por **Expectation-Maximization**; clusters elípticos; exige definir o número de componentes |

*(Mineração, p. 94-97; Algoritmos, p. 51-64)*

> [!tip]- Lupa: k-médias × k-medoides × DBSCAN × hierárquico
> **A ideia:** cada algoritmo responde de um jeito a duas perguntas: "preciso dizer quantos grupos quero?" e "o que acontece com um ponto muito fora da curva?".
> **Passo a passo:** k-médias e k-medoides exigem **k**; o hierárquico e o DBSCAN não. Diante de um outlier, a média do k-médias se desloca; o medoide, que é um ponto real, resiste; o DBSCAN marca o ponto como ruído. Se o enunciado fala em dendrograma, é hierárquico; em ε e MinPts, DBSCAN; em probabilidade de pertencer a cada grupo, GMM ou fuzzy.
> **Erro clássico:** dizer que o k-médias é robusto a outliers ou que o DBSCAN exige definir o número de clusters.

## Regras de Associação: Apriori e FP-Growth
- [ ] status [dom:: 2] [peso:: 3]

**Regras de associação** identificam relações frequentes entre itens em grandes bases (ex.: análise de cesta de compras, "fraldas e cerveja"); é <mark style="background:rgba(255,0,0,0.25)">tarefa não supervisionada</mark>. A relevância das regras se avalia por **suporte** e **confiança**. *(Estratégia, Mineração de Dados – Básico, p. 98-100)*

| Medida | Definição | Exemplo do PDF |
| --- | --- | --- |
| **Suporte** (prevalência) | frequência com que o conjunto de itens aparece nas transações: <mark>percentual de transações que contêm X e Y</mark> | 70% das compras contêm arroz e refrigerante |
| **Confiança** (força) | frequência de Y ser comprado <mark>dado que X foi comprado</mark> | 70% de probabilidade de quem compra fraldas comprar cerveja |

**Apriori**: gera os conjuntos de 1 item, mantém os que atingem o **suporte mínimo** e os combina iterativamente em conjuntos maiores, eliminando os infrequentes. Baseia-se no **princípio Apriori**: <mark>se um conjunto de itens não é frequente, <mark style="background:rgba(255,0,0,0.25)">nenhum superconjunto dele será</mark></mark> (todo subconjunto de um conjunto frequente é frequente). Faz múltiplas varreduras da base e tem custo alto em bases densas. *(Algoritmos de Mineração de Dados, p. 35-46, 65-67)*

| Critério | Apriori | FP-Growth |
| --- | --- | --- |
| Busca | em largura (nível a nível) | em profundidade |
| Candidatos | gera explicitamente a cada nível | <mark><mark style="background:rgba(255,0,0,0.25)">não gera candidatos</mark></mark> |
| Estrutura | listas de transações e candidatos | **FP-Tree** (árvore de padrões frequentes) |
| Leituras da base | múltiplas (uma por nível) | normalmente **duas** |
| Memória e eficiência | alto consumo; baixa eficiência em bases densas | estrutura compacta; adequado a bases grandes e densas |
| Concursos | muito frequente | frequente, em geral em comparação com o Apriori |

*(Algoritmos, p. 46-51, 69)*

> [!tip]- Lupa: calcular suporte e confiança
> **A ideia:** o suporte mede quão comum é o par; a confiança mede quão forte é a implicação "quem leva X leva Y".
> **Passo a passo:** exemplo ilustrativo (sem lastro): 100 transações; 20 têm fralda; 10 têm fralda e cerveja. Suporte(fralda → cerveja) = 10/100 = 10%. Confiança(fralda → cerveja) = 10/20 = 50%, porque o denominador é só quem levou fralda. Para a regra inversa (cerveja → fralda), o suporte é o mesmo, mas a confiança muda: o denominador passa a ser quem levou cerveja.
> **Erro clássico:** usar o total de transações como denominador da confiança, ou achar que o FP-Growth gera candidatos como o Apriori.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]]: associação é uma das tarefas da fase de mineração.
> - [[ERRO P2 - Fluência de Dados CD]]: os erros de 07/10 (técnicas de mineração, árvore, bootstrap) são da mesma família de tarefas.

## Overfitting e underfitting
- [ ] status [dom:: 1] [peso:: 3] [prova:: 2]

| Fenômeno | Comportamento | Treinamento | Dados novos |
| --- | --- | --- | --- |
| **Overfitting** | O modelo se ajusta **excessivamente** ao treinamento e perde capacidade de **generalização** | Muito bom | Piora significativamente |
| **Underfitting** | O modelo é simples ou insuficientemente ajustado e tem desempenho ruim **até no treinamento** | Ruim ou insuficiente | Também ruim (Bizu Guruja, Fluência de Dados, 07/10/2026, pp. 6, 12) |

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q67 (gab. D · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q24 (gab. A · preliminar)
> **Trecho usado:** "Overfitting O modelo se ajusta excessivamente ao treinamento e perde capacidade de generalização Muito bom Piora significativamente"
> **Q67 (SEFAZ-MT, Gerais) — como cobrou:** conceito — a certa é «(D) overfitting, pois o modelo capturou ruído específico da base de treino»
> **Q24 (SEFAZ-MT, Específicos) — como cobrou:** conceito — a certa é «(A) overfitting, por adaptação excessiva ao conjunto de treinamento e baixa generalização»; (B), (C) e (D) trocam por underfitting
> **Lastro:** Q67: PDF p. 19 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q67]] · Q24: PDF p. 5 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q24]]

⚠️ <mark style="background:#fff88f">Treino muito bom + teste significativamente pior → forte indício de OVERFITTING.</mark> Não olhe só o desempenho absoluto: compare **treino × dados novos** (p. 13).

Mnemônico do bizu: **OVER = "decorou". UNDER = "nem aprendeu direito"** (pp. 6, 13).

**Trade-off viés-variância** (material 3.8, enviado pelo Pedro): todo modelo de ML enfrenta esse dilema.

- **Viés (bias):** erro por **suposições simplistas**. Modelo com alto viés é muito simples e **não captura a complexidade** dos dados.
- **Variância:** erro por **excesso de complexidade**. Modelo com alta variância é sensível demais aos dados de treino e **não generaliza** para dados novos. Isso leva a dois problemas: **underfitting** e **overfitting**.

| Problema | Descrição | Desempenho | Causa |
| --- | --- | --- | --- |
| **Underfitting** (subajuste) | O modelo é **simples demais** | Ruim no treino **e** no teste | **Alto viés**, baixa variância |
| **Overfitting** (sobreajuste) | O modelo é **complexo demais**; "decora" os dados de treino, incluindo o **ruído** | Ótimo no treino, **ruim no teste** | Baixo viés, **alta variância** |

Gráfico do material (valores × tempo), três ajustes sobre os mesmos pontos:

| Ajuste | Como a linha se comporta |
| --- | --- |
| **Underfitted** | Reta simples, que não acompanha a forma dos pontos |
| **Good fit / robust** | Curva suave que segue a tendência dos pontos |
| **Overfitted** | Linha irregular que passa por quase todos os pontos, ruído incluído |

<mark style="background:#fff88f">O modelo ideal é o que generaliza bem</mark>: bom desempenho nos dados de treino **e** nos de teste (dados novos), no equilíbrio entre viés e variância (quadro "Anota aí", material 3.8).

> [!tip]- Lupa: os dois eixos do overfitting
> **A ideia em uma frase:** viés e variância descrevem o **erro do modelo**; treino e teste mostram **onde ele aparece**.
> **O passo a passo:** (1) Treino ótimo e teste ruim: o modelo decorou, então **baixo viés + alta variância** (overfitting). (2) Ruim nos dois: ele nem aprendeu, então **alto viés + baixa variância** (underfitting). (3) Bom nos dois: viés e variância baixos, o **modelo ideal**. Exemplo ilustrativo (sem lastro): acurácia de 99% no treino e 70% no teste aponta overfitting; 60% no treino e 58% no teste aponta underfitting.
> **O erro clássico:** marcar "baixa variância" para o overfitting, ou juntar alto viés com alta variância; a banca monta alternativas com um dos pares trocados (errei em 07/10, #3879019).

> [!example]- Lupa visual: viés × variância nos mesmos pontos
> Mesmos dados, três modelos. O contexto (prever arrecadação mês a mês) é **exemplo ilustrativo (sem lastro)**.
> ![[vies-variancia.svg]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Discriminação algorítmica e viés]] — lá, "viés" é o **viés algorítmico** (preconceito reproduzido pelo sistema); aqui é **viés estatístico** (erro por modelo simples demais). Mesma palavra, assuntos diferentes.
> - [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]] — a comparação **treino × teste** que revela o overfitting.
> - [[ERRO P2 - Fluência de Dados CD#💭 Dúvidas respondidas]] — caderno de 07/10, #3879019 (FADESP 2026).

> [!example]- Prova anterior: questão comentada #3863445 (gab. A)
> **Trecho usado:** "Há overfitting quando o modelo se ajusta excessivamente aos dados de treinamento, apresentando desempenho elevado nesses dados, mas desempenho significativamente inferior em dados novos."
> **Como cobrou:** conceito — a certa descreve desempenho elevado no treino com queda consistente em dados novos. Os distratores: divisão treino/teste sem estratificação não define underfitting (B); a incapacidade de representar o treino é underfitting, mas aqui o treino é alto (C); underfitting não é "baixa variância em conjuntos desbalanceados" (D); AUC-ROC próxima do aleatório no teste indica baixo poder discriminativo, mas isso sozinho não define overfitting (E). Banca e ano não aparecem no bizu.
> **Lastro:** Bizu Guruja, Fluência de Dados, 07/10/2026, pp. 12-13

> [!tip]- Lupa: a comparação treino × novo
> **A ideia em uma frase:** um modelo vale pelo que faz com dado que nunca viu, e não pelo que faz com o dado em que treinou.
> **O passo a passo:** (1) Compare o desempenho no **treino** com o desempenho em **dados novos**. (2) Ótimo no treino e pior fora: **overfitting** (decorou). (3) Ruim já no treino: **underfitting** (não aprendeu). Exemplo do bizu: AUC-ROC perto do acaso no teste, sozinha, não diz overfitting.
> **O erro clássico:** olhar só o desempenho absoluto e declarar overfitting por um mau resultado no teste, esquecendo de comparar com o treino.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] — base de IA, com cadernos marcados como erro.

## Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE
- [ ] status [dom:: 1] [peso:: 3] [prova:: 1]

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q72 (gab. A · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** conceito — Métricas: recall quando o falso negativo é crítico; a certa é "(A) I e III, apenas."
> **Lastro:** PDF p. 17 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q72]]

A avaliação deve usar dados **distintos** dos usados para ajustar o modelo, para evitar estimativas excessivamente otimistas (Bizu Guruja, Fluência de Dados, 07/10/2026, p. 7).

| Método | Como funciona |
| --- | --- |
| **Holdout** | Separa os dados em subconjuntos distintos, tipicamente **treinamento e teste**: aprende em um, é avaliado em outro. |
| **K-Fold cross-validation** | Divide os dados em **K partes**; em cada rodada, uma parte valida e as demais treinam, alternando a parte reservada (p. 7). |

- **Matriz de confusão:** compara a **classe real** com a **classe prevista**. Em matriz multiclasse, as previsões corretas ficam na **diagonal principal**.
- **Acurácia** = número de previsões corretas ÷ total de previsões. ⚠️ **Isolada, pode enganar** em conjuntos muito desbalanceados; dependendo do problema, observam-se também **precisão, recall e F1-score** (p. 7).
- **MSE** (Mean Squared Error) = média[(valor real − valor previsto)²]; métrica de **regressão**. Quanto **menor**, melhor o ajuste. ⚠️ O MSE **não** fica obrigatoriamente entre 0 e 1: a escala depende da variável (pp. 7-8).

Mnemônicos do bizu: <mark style="background:#fff88f">HOLDOUT = uma divisão · K-FOLD = várias rodadas · ACURÁCIA = acertos ÷ total · MSE menor = melhor</mark> (pp. 7, 11).

> [!tip]- Lupa: contas de avaliação
> **A ideia em uma frase:** avaliar é comparar o que o modelo previu com o que aconteceu, em dados que ele não usou para aprender.
> **O passo a passo:** (1) Separe treino e teste (**holdout**, uma divisão) ou rode **K-Fold** (K rodadas). (2) Classificação: monte a matriz de confusão e some a **diagonal**; acurácia = diagonal ÷ total. Exemplo ilustrativo (sem lastro): uma diagonal de 40 + 30 + 20 = 90 acertos em 100 previsões dá acurácia de 90%. (3) Regressão: eleve cada erro ao quadrado e tire a média. Exemplo ilustrativo (sem lastro): erros de 2, −1 e 3 dão (4 + 1 + 9) ÷ 3 ≈ 4,67, bem acima de 1.
> **O erro clássico:** achar que acurácia alta basta em dados muito desbalanceados, que o MSE vai de 0 a 1, ou que holdout e K-Fold são a mesma coisa (um tem uma divisão, o outro várias rodadas).

> [!example]- Lupa visual: o que o MSE mede e por que não comparar entre problemas
> Exemplo ilustrativo (sem lastro), salvo temperatura × preço de carros, que veio do comentário do TEC (FGV Cuiabá 2024, #3195655).
> ![[mse.svg]]

> [!example]- Lupa visual: resubstituição, holdout, K-Fold, leave-one-out e bootstrap
> Os mesmos 10 clientes de um banco, testados de cinco jeitos. Azul treina, laranja testa. O contexto (banco, pacientes) é **exemplo ilustrativo (sem lastro)**. No cofre só entram holdout e K-Fold; os outros três vieram do comentário do TEC (ver [[Erradas/ERRO P2 - Fluência de Dados CD]]).
> ![[validacao-modelos.svg]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Dimensões de qualidade de dados]] — lá, "acurácia" é uma dimensão de qualidade do **dado** (descreve a realidade); aqui é métrica de **modelo** de classificação. Você errou essa troca em 29/09.

## Transfer learning
- [ ] status [dom:: 2] [peso:: 3]

**Transfer learning** reutiliza o conhecimento de um modelo previamente treinado em uma **nova tarefa relacionada**. É comum partir de modelos pré-treinados em grandes bases e adaptá-los ao problema específico. A adaptação pode envolver **congelamento de parte das camadas**, **substituição das camadas finais** e **fine-tuning** de pesos selecionados (Bizu Guruja, Fluência de Dados, 07/10/2026, p. 8).

Mnemônico do bizu: <mark style="background:#fff88f">TRANSFER LEARNING → não começa do zero</mark>: aproveita conhecimento prévio e adapta o modelo (p. 8).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Espaço Latente]] e [[P2 - Fluência de Dados CD#LSTM (Long Short-Term Memory)]] — outras peças do mesmo bloco de redes neurais.

# Bloco D: PLN, IA e LLMs

## Conceitos Iniciais e Gerais de IA
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-12

<mark style="background:#fff88f">IA Fraca (Estreita)</mark>: modela a inteligência humana <mark style="background:rgba(255,0,0,0.25)">para tarefas específicas, sem habilidades cognitivas completas</mark> — <mark style="background:rgba(255,0,0,0.25)">opera só dentro de um conjunto de funções predefinidas, sem desviar do caminho programado</mark>. Ex.: assistentes de voz (Siri, Alexa) classificam dados e respondem consultas rapidamente, mas não realizam tarefas fora do escopo treinado.
> [!warning]- Pendência de autoria
> A captura original citava "8 exemplos práticos de IA fraca/estreita" mas só trouxe o primeiro (assistentes de voz). Completar com os outros 7 se for revisar o material de origem.

<mark style="background:#fff88f">IA deve seguir as leis de proteção de dados do país onde for utilizada e comercializada</mark>, independentemente de onde foi desenvolvida ou fabricada — a legislação aplicável é a do local de uso, não a de origem.

#### Discriminação algorítmica e viés

<mark style="background:#fff88f">Discriminação algorítmica</mark>: o sistema de IA usa, numa tomada de decisão e sem justificativa válida, a informação de que alguém pertence a um grupo social (ou características que funcionam como **proxies**), gerando desvantagens sistemáticas para esse grupo em contextos em que esse critério não deveria influenciar a decisão.

**Viés (Algorithmic Bias):** o sistema reflete, reproduz ou **amplifica** preconceitos históricos ou sociais, tratando indivíduos de forma injusta com base em características inerentes a eles. Costuma ocorrer porque os **dados de treinamento** (o histórico do passado) já contêm essas injustiças humanas. A máquina não tem bússola moral nem analisa o contexto real das situações para filtrar as nuances que dados históricos podem carregar.

**Atributos protegidos:** características sensíveis que, por lei ou ética, não devem ser usadas para negar oportunidades (ex.: raça, gênero, religião, orientação sexual, origem nacional).

⚠️ **Variável proxy:** remover a coluna "Raça" não neutraliza o modelo. Se ele mantiver "CEP" ou "Histórico Escolar" com forte correlação histórica com grupos raciais marginalizados, a IA usa o CEP como <mark style="background:#fff88f">substituto disfarçado da raça</mark> e discrimina da mesma forma.

**Viés de automação:** tendência de confiar nas decisões automatizadas da IA como sempre precisas ou imparciais, mesmo quando estão incorretas.

> [!warning]- Pendência de autoria
> A captura trazia a dúvida "discriminação algorítmica é a mesma coisa que viés algorítmico?" sem resposta. O material de origem escreve "Discriminação Algorítmica (Viés/Bias)", tratando os termos lado a lado. Confirmar se a banca os distingue.

⚠️ **Pegadinha CEBRASPE (item ERRADO):** um auditor usa IA generativa (IAG) na análise de informações de diferentes fontes e na redação dos achados de uma auditoria operacional em programa social para comunidades quilombolas. O item afirma que a IAG contribui para a imparcialidade porque, **desde que treinadas com grandes volumes de dados**, as ferramentas **não reproduzem** tendências humanas discriminatórias, como o racismo.

- A IA **pode** contribuir com a imparcialidade, mas reflete os dados com que foi treinada. Não está imune a reproduzir tendências discriminatórias, mesmo programada com essa diretriz.
- A IAG **herda** os vieses dos dados de treinamento, não os elimina.
- A imparcialidade em auditoria exige **julgamento humano crítico**, sobretudo em contextos sensíveis como políticas sociais.

O erro veio de tomar o enunciado por genérico demais e supor que a banca o aceitaria. O item é categórico ("não reproduzem").

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q78 (Específicos)
> **Q78 (Específicos, gab. C · oficial, definitivo)**
> **Trecho usado:** "Viés (Algorithmic Bias): o sistema reflete, reproduz ou amplifica preconceitos históricos ou sociais, tratando indivíduos de forma injusta com base em características inerentes a eles."
> **Como cobrou:** conceito — a certa diz: "Viés algorítmico, pois o modelo reproduz desproporções presentes nos dados de treinamento, gerando discriminação sistemática contra determinados grupos sem justificativa técnica objetiva."
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q78]]

#### Agentes de IA

- **Agente reativo simples (de reflexo simples):** realiza tarefas que **não exigem aprendizado**, previamente projetadas. Exemplos: redefinição de senhas; acionar o ar condicionado quando a temperatura ultrapassa a pré-programada.
- **Agente baseado em aprendizado:** o agente de IA que utiliza dados anteriores.

## IA Generativa: modelos de difusão
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-12

Modelos generativos profundos: adicionam ruído gaussiano aos dados de treinamento (difusão direta) e depois invertem o processo, removendo o ruído (difusão reversa), para recuperar/gerar dados. O modelo aprende gradualmente a remover ruído, gerando novas imagens de alta qualidade a partir de sementes aleatórias.
⚠️ Modelos de difusão não fazem classificação (tarefa tradicional de ML que atribui uma classe a um conjunto de dados) — pertencem ao âmbito da <mark style="background:#fff88f">IA generativa</mark>, focada em gerar dados novos a partir de ruído.
> [!warning]- Pendência de autoria
> A captura original termina cortada em "É um processo mais complexo, portanto" — sem concluir a frase.

## Processamento de Linguagem Natural e LLMs
- [x] status [dom:: 2] [peso:: 3] [prova:: 1] ✅ 2026-09-12

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q75 (gab. A · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** conceito — Processamento de linguagem natural; a certa é "(A) I e IV, apenas."
> **Lastro:** PDF p. 17 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q75]]

LLMs avançaram o PLN e se tornaram acessíveis via interfaces como ChatGPT (GPT-3/GPT-4). Outros exemplos: <u><mark style="background:rgba(255,0,0,0.25)">Llama, e os codificadores bidirecionais BERT e RoBERTa</mark></u>.
GPT-3 (OpenAI, 2020): 175 bilhões de parâmetros — ficou famoso por gerar texto preciso a partir de entradas no ChatGPT.
Aplicações: responder perguntas, redigir textos, traduzir, resumir documentos, gerar código, chatbots e assistentes digitais — qualquer tarefa de geração ou compreensão de texto.

**Incorporações de palavras (word embeddings):** os LLMs representam as palavras por <mark style="background:#fff88f">vetores multidimensionais</mark>, de modo que palavras com significados contextuais semelhantes ou com outras relações fiquem **próximas entre si no espaço vetorial**. Com isso, os transformadores pré-processam o texto como representações numéricas por meio do **codificador** e entendem o contexto de palavras e frases de significado semelhante, bem como outras relações entre palavras, como partes do discurso. Os LLMs aplicam esse conhecimento da linguagem por meio do **decodificador** para produzir um resultado exclusivo. Item que descreve isso foi dado como CORRETO.


## Índice de Jaccard (similaridade entre conjuntos)
- [ ] status [dom:: 2] [peso:: 3]

O **Índice de Jaccard** mede a similaridade entre dois conjuntos: **J(A,B) = |A ∩ B| ÷ |A ∪ B|**, ou seja, <mark style="background:#fff88f">INTERSEÇÃO ÷ UNIÃO</mark>. Quanto **maior** o índice, maior a proporção de elementos compartilhados entre os conjuntos (Bizu Guruja, Fluência de Dados, 07/10/2026, pp. 8-9, em Processamento de Linguagem Natural).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Processamento de Linguagem Natural e LLMs]] — o bizu coloca o Jaccard dentro de PLN, como medida de similaridade.

# Bloco E: Power BI, AED, Ferramentas de BI e Visualização de Dados, Ferramentas de análise de dados e observabilidade

## - Análise Exploratória de Dados (AED) — variáveis qualitativas e quantitativas
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-12

Na classificação de variáveis em AED, os valores não numéricos são **qualitativos**, subdivididos em:

- **nominais** — categorias sem ordem (ex.: raça, cor);
- **ordinais** — categorias com ordem (ex.: tamanho de roupa, classe social).

⚠️ **Discreta não é subtipo de qualitativa** — é classificação de variável **quantitativa** (valores inteiros e contáveis). O erro clássico de banca troca "nominal" por "discreta" dentro da árvore de variáveis qualitativas.

## - Integração de Sistemas
- [ ] status [dom:: 2] [peso:: 3]

Integração de sistemas permite que aplicações distintas troquem dados e utilizem funcionalidades de maneira coordenada. Na administração tributária é fundamental porque as informações fiscais normalmente estão distribuídas entre diferentes sistemas internos, órgãos públicos e fontes externas.

```
SISTEMA A ↔ API / SERVIÇO / MENSAGERIA ↔ SISTEMA B
                    ↓
            TROCA DE INFORMAÇÕES
```

#### APIs

Uma <mark style="background:#fff88f">API (Application Programming Interface)</mark> estabelece regras e interfaces para que sistemas se comuniquem. Permite integração sem que uma aplicação precise ter acesso direto à implementação interna da outra.

| Benefício | Resultado |
| --- | --- |
| **Interoperabilidade** | Sistemas diferentes conseguem trocar informações. |
| **Automação** | Redução de tarefas manuais de transferência e redigitação. |
| **Atualização** | Possibilidade de fluxos de dados mais tempestivos. |
| **Reutilização** | Serviços podem ser consumidos por diferentes aplicações autorizadas. |

⚠️ **Pegadinha:** integração **não** significa simplesmente colocar todos os dados em um único banco. Sistemas podem permanecer independentes e interoperar por APIs, serviços, eventos ou outros mecanismos.

#### ETL × API

| ETL | API |
| --- | --- |
| Extrai, transforma e carrega dados; muito associado à integração de dados e a ambientes analíticos. | Define uma interface de comunicação entre aplicações e serviços. |
| Foco no fluxo e na preparação dos dados. | Foco na interação entre sistemas. |

## - Inteligência Fiscal
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**Inteligência fiscal** é o uso organizado de dados, técnicas analíticas e conhecimento especializado para produzir informação útil à gestão do risco tributário, à seleção de casos, à fiscalização e à promoção da conformidade.

```
COLETA
  ↓
INTEGRAÇÃO
  ↓
TRATAMENTO E QUALIDADE
  ↓
ANÁLISE / CRUZAMENTO / IA
  ↓
IDENTIFICAÇÃO DE RISCOS
  ↓
PRODUÇÃO DE INTELIGÊNCIA
  ↓
DECISÃO / AÇÃO
```

É mais ampla que uma tecnologia específica: pode usar BI, mineração de dados, inteligência artificial, geoprocessamento, cruzamentos, indicadores e conhecimento de especialistas.

⚠️ Inteligência fiscal ≠ simples acúmulo de dados. Os dados precisam ser tratados, contextualizados e analisados para virar informação útil à decisão.

| Nível | Conceito |
| --- | --- |
| **Dado** | Registro bruto de um fato. |
| **Informação** | Dado tratado e contextualizado. |
| **Conhecimento / Inteligência** | Interpretação capaz de apoiar decisões e ações. |

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q27 (gab. B · preliminar)
> **Trecho usado:** "Dado | Registro bruto de um fato. Informação | Dado tratado e contextualizado."
> **Como cobrou:** troca de termo — a errada E inverte os conceitos: "A informação corresponde ao registro bruto captado da realidade, ao passo que o dado é o produto de sua interpretação"; a A põe o conhecimento antes da informação. A certa (B) diz que o dado é registro bruto, e a informação resulta de significado e contexto.
> **Lastro:** PDF p. 11 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q27]]

⭐ Pense como um ciclo: coletar → integrar → analisar → identificar riscos → priorizar → agir → avaliar resultados.

## - Business Intelligence e Analytics
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**Business Intelligence (BI)** é o conjunto de tecnologias, processos e práticas que transforma dados brutos em informações organizadas e visualmente compreensíveis, para apoiar a tomada de decisão. Segundo Turban, a arquitetura de BI tem quatro componentes:

| Componente | Função |
| --- | --- |
| **Data Warehouse** | <mark style="background:rgba(255,0,0,0.25)">repositório com os dados-fonte</mark>, já integrados e tratados |
| **Análise de Negócios** | ferramentas para manipular e analisar os dados do DW (inclui Data Mining) |
| **Business Performance Management (BPM)** | monitora e otimiza o desempenho, conectando metas estratégicas a indicadores (ex.: Balanced Scorecard) |
| **Interface de Usuário** | dashboards, portais e painéis que apresentam a informação de forma visual e interativa |

O **processo de BI** segue esse fluxo: **Data Sources** (ERP, CRM, planilhas, APIs — lógica OLTP) → **ETL** → **Data Warehouse** (ou EDW) → ferramentas de consulta, relatório e visualização.

⚠️ **BI clássico só faz análise descritiva e diagnóstica** ("o que aconteceu" e "por que aconteceu") — análise preditiva e prescritiva pertencem, a rigor, a Business Analytics, Data Science ou Analytics Avançado. Na prática, porém, ferramentas de BI (Power BI, Tableau, Qlik Sense) já embarcam funções preditivas simples.

**BI 3.0** é a fase que incorpora inteligência artificial para automatizar a tomada de decisão em tempo real.

O **dashboard** organiza a informação em três camadas: **monitoramento** (visão em tempo real), **análise** (exploração para gerar insight) e **gerenciamento** (apoio à decisão).

Em BI, vale a tríade: <mark class="prova" style="background:rgba(0,170,170,0.28)">**dado** (registro bruto) → **informação** (dado organizado)</mark> → **conhecimento** (valor gerado a partir da informação, para apoiar a decisão).

> [!info]- Ponte
> A mesma tríade dado → informação → conhecimento aparece em [[#- Inteligência Fiscal|Inteligência Fiscal]] (linha 493), aplicada ao contexto fiscal. Ferramentas de mercado citadas aqui (Power BI, Tableau, Qlik Sense) reaparecem em [[#- Ferramentas de BI e Visualização de Dados|Ferramentas de BI e Visualização de Dados]], logo abaixo, e na dúvida sobre QlikView em `Erradas/ERRO P2 - Fluência de Dados CD.md` (heading Dúvidas respondidas).

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q27 (gab. B · preliminar)
> **Trecho usado:** "Em BI, vale a tríade: dado (registro bruto) → informação (dado organizado) → conhecimento (valor gerado a partir da informação, para apoiar a decisão)."
> **Como cobrou:** troca de termo — a errada E inverte os conceitos: "A informação corresponde ao registro bruto captado da realidade, ao passo que o dado é o produto de sua interpretação"; a A põe o conhecimento antes da informação. A certa (B) diz que o dado é registro bruto, e a informação resulta de significado e contexto.
> **Lastro:** PDF p. 11 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q27]]

**Tipos de análise** (apresentados no capítulo de BI do Estratégia) *(Estratégia, BI e DW, p. 11-19, 97)*

| Análise | Pergunta | Técnicas típicas |
| --- | --- | --- |
| **Descritiva** | "O que aconteceu / está acontecendo?" | BI tradicional, gráficos de pizza e barras |
| **Diagnóstica** | "Por que aconteceu?" | detalhamento, descoberta de dados, mineração, correlações; investigação de causa-raiz |
| **Preditiva** | "O que vai acontecer?" | estatística, mineração e *machine learning*, probabilidades |
| **Prescritiva** | "O que deve ser feito?" | simulação, redes neurais, mecanismos de recomendação, heurísticas |
| **Exploratória** | padrões, tendências e relações ocultas; formular hipóteses | histogramas, *scatter plots* |
| **Explanatória** | relações de causa e efeito entre variáveis | modelos estatísticos, como regressão |

⚠️ O PDF lista as seis no capítulo de BI. Isso convive com a ressalva acima: no rigor, preditiva e prescritiva são de *analytics* avançado.

**Do dado ao DW** *(p. 28-35, 100)*: fontes (CRM/ERP, sistemas legados, bancos de dados, dados web em XML/JSON, planilhas, dados externos) → **seleção** (o que trazer e sob quais critérios de negócio e privacidade) → **extração** (completa, incremental, CDC, em lote ou quase em tempo real) → **transformação** (limpeza, padronização, deduplicação, enriquecimento, conformidade de chaves) → **integração** (modelo comum: dimensões, códigos, calendários) → **carga** (no DW ou no ODS). A *staging area* é a zona técnica temporária durante a extração e a transformação.



## - Sistemas de Suporte à Decisão (SSD)
- [ ] status [dom:: 2] [peso:: 3]

*Fonte: Estratégia, "TI para SEFAZ-RS", aula 5 (Sistemas de Suporte à Decisão), atualizada em 22/10/2026. Incidência em prova: baixa a baixíssima.*

**SSD** é o sistema de informação que auxilia gestores e analistas a decidir, sobretudo em situações complexas, **semiestruturadas ou não estruturadas**. Integra dados de várias fontes, modelos analíticos e ferramentas de interação (simulações, análises comparativas, consultas, visualizações). Tem foco analítico, diferente dos sistemas operacionais que registram transações. <mark>Apoia a decisão sem tirar do gestor o protagonismo</mark>. *(Estratégia, SSD, p. 4-8)*

- **DW × BI × SSD**: o DW fornece os dados, o BI os transforma em conhecimento analítico e o SSD usa esse conhecimento para apoiar decisões. <mark>Um DW sozinho não é SSD</mark>: são precisos modelos analíticos ou de simulação e uma interface com o usuário. *(p. 7)*
- **Tempo real × consolidado**: o tempo real privilegia velocidade e atualidade, mas os dados podem estar incompletos ou inconsistentes; os consolidados (integrados e validados, como no DW) dão mais consistência para decisões de longo prazo. *(p. 8-9)*

| Decisão | Característica | Sistema de apoio | Exemplo |
| --- | --- | --- | --- |
| **Estruturada** | procedimentos definidos de antemão; rotineira e repetitiva | SIG e SPT (sistemas de processamento de transações) | reposição automática de estoque, folha de pagamento |
| **Semiestruturada** | parte sistemática, parte julgamento humano | SSD | investimento em novos projetos, planejamento de RH |
| **Não estruturada** | sem regras predefinidas; alta incerteza; intuição e experiência | SSD baseado em conhecimento e SIE (sistemas de informações executivas) | entrar em novo mercado, fusões e aquisições |

*(p. 9-11)*

| Classificação de Hättenschwiller (relação com o usuário) | |
| --- | --- |
| **Passivo** | repositório de informações e análises; <mark>não recomenda</mark> nada; a decisão fica toda com o usuário |
| **Ativo** | recomenda ações específicas a partir de algoritmos e modelos |
| **Cooperativo** | diálogo de mão dupla: adapta as recomendações ao feedback do usuário e aprende com decisões passadas |

| Classificação de Daniel J. Power (modo de assistência) | Exemplo |
| --- | --- |
| **Orientado a modelos** (estatísticos, financeiros, de otimização, de simulação) | otimização da cadeia de suprimentos por programação linear |
| **Orientado a comunicação** (colaboração de grupos) | videoconferência, brainstorming online |
| **Orientado a dados** (grandes conjuntos históricos e atuais) | SIG geográfico para localizar nova loja |
| **Orientado a conhecimento** (especialização do domínio) | diagnóstico médico |
| **Orientado a documentos** (informação não estruturada) | localizar expertise em relatórios de projetos |

*(p. 12-14)*

**Arquitetura (subsistemas)** *(p. 15-17)*: gerenciamento de **dados** (base, catálogo, SGBD); de **modelos** (modelos matemáticos e estatísticos, simulação, otimização; aqui entra a **análise de sensibilidade**, que varia as entradas para ver o efeito nas saídas); de **conhecimento** (regras e conhecimento especializado); de **diálogo** (a interface com o usuário); e, às vezes, de **comunicação**. Não existe modelo único de SSD.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#- Business Intelligence e Analytics]]: o BI é a camada que transforma os dados do DW no conhecimento que o SSD usa.
> - [[P2 - Fluência de Dados CD#- Data Warehouse e Data Mart]]: o DW é a base de dados consolidada, mas sozinho não é SSD.

## Indicadores de TI: KPI
- [ ] status [dom:: 2] [peso:: 3]

**KPI** (Key Performance Indicator) é um indicador-chave para acompanhar o desempenho em relação a **objetivos relevantes**. Deve estar associado a uma **finalidade clara** e permitir acompanhamento e tomada de decisão (Bizu Guruja, Fluência de Dados, 07/10/2026, p. 9).

| Dimensão | Exemplos |
| --- | --- |
| **Produtividade** | Eficiência dos processos e recursos, tempo de ciclo, tempo de entrega, produção por trabalhador |
| **Qualidade** | Erros, defeitos, conformidade e satisfação |
| **Capacidade** | Volume máximo ou potencial de processamento ou entrega (p. 9) |

Mnemônico do bizu: <mark style="background:#fff88f">PRODUTIVIDADE → relação entre resultados e recursos/tempo utilizados</mark> (p. 9).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#- Business Intelligence e Analytics]] — o KPI como saída de BI e painéis.
> - [[P2 - Fluência de Dados CD#- Inteligência Fiscal]] — indicadores fiscais.

## SLA, OLA e contrato de apoio
- [ ] status [dom:: 2] [peso:: 3]

| Instrumento | Função |
| --- | --- |
| **SLA** | Acordo de nível de serviço entre **provedor e cliente**, com metas e compromissos de serviço. |
| **OLA** | Acordo operacional entre **áreas ou equipes internas** que dão suporte à entrega do serviço. |
| **Contrato de apoio** | Compromisso com **fornecedor externo** necessário para sustentar o serviço (Bizu Guruja, Fluência de Dados, 07/10/2026, pp. 9-10). |

⚠️ **SLA não é catálogo de serviços:** o catálogo descreve os serviços disponíveis; o SLA formaliza os **níveis de serviço acordados** (p. 9).

Mnemônico do bizu: <mark style="background:#fff88f">SLA → CLIENTE · OLA → INTERNO · CONTRATO DE APOIO → FORNECEDOR EXTERNO</mark> (p. 10).

> [!tip]- Lupa: quem promete o quê a quem
> **A ideia em uma frase:** os três formalizam compromissos que sustentam um serviço, e o que os distingue é com quem o compromisso é firmado.
> **O passo a passo:** (1) O compromisso é com o **cliente** do serviço? **SLA**. (2) É entre **áreas da própria organização**? **OLA**. (3) É com um **fornecedor de fora**? **Contrato de apoio**. Exemplo ilustrativo (sem lastro): a equipe de infraestrutura promete à equipe de sistemas um prazo para liberar ambientes: é um OLA.
> **O erro clássico:** chamar de SLA o acordo entre equipes internas (é OLA) e confundir SLA com catálogo de serviços.

> [!info]- Ponte
> - [[P2 - Tecnologia da Informação#Conceitos de Governança de TI]] — a governança de TI, tema vizinho dos instrumentos de serviço.

## - Data Warehouse e Data Mart
- [ ] status [dom:: 2] [peso:: 3]

**Definições formais** — palavras-chave mais cobradas em prova:

| Autor | Definição |
| --- | --- |
| **Ralph Kimball** | conjunto de ferramentas e técnicas de projeto que, aplicadas às necessidades dos usuários e aos bancos de dados específicos, permitem planejar e construir um Data Warehouse |
| **Bill Inmon** | coleção de dados orientada por assunto, integrada, variável com o tempo e **não volátil**, para dar suporte à tomada de decisão |
| **Arun Sen** | banco de dados para suporte à decisão de negócios, com dados históricos sumarizados e consolidados a partir de bancos de dados operacionais |
| **Kenneth Laudon** | banco de dados — com ferramentas de consulta e relatório — que armazena dados atuais e históricos extraídos de vários sistemas, consolidados para análise e relatórios administrativos |

<mark style="background:rgba(240, 200, 0, 0.2)">Orientado por assunto</mark>: organizado por tema de negócio (Vendas, Clientes, Finanças), não por sistema. <mark style="background:rgba(240, 200, 0, 0.2)">Integrado</mark>: dados de várias fontes são padronizados e consolidados. <mark style="background:rgba(240, 200, 0, 0.2)">Variável no tempo</mark>: guarda a perspectiva histórica (ano, mês, dia). <mark style="background:rgba(240, 200, 0, 0.2)">Não volátil</mark>: depois de carregado via ETL, o dado não é alterado ou apagado individualmente — sem UPDATE/DELETE linha a linha, só atualização em ciclos.

**Tipos de repositório no ecossistema do DW:**

| Tipo | O que é |
| --- | --- |
| **Enterprise Data Warehouse (EDW)** | repositório corporativo centralizado, com dados de todas as áreas — a "fonte única da verdade" da empresa |
| **Operational Data Store (ODS)** | intermediário entre OLTP e o DW; atualização quase em tempo real, sem grande histórico, e pode permitir atualização direta (insert/update/delete) |
| **Data Mart (DM)** | subconjunto do DW dedicado a uma área (Vendas, RH, Finanças); mais simples e rápido que o EDW completo |

> [!tip]- Lupa: Data Mart dependente × independente (Inmon × Kimball)
> **A ideia em uma frase:** a banca cobra quem defende cada abordagem e a direção do fluxo de dados.
> 
> **O passo a passo:** no modelo **dependente** (Top-Down, Bill Inmon), o Data Mart nasce **depois** do EDW — puxa dados já integrados e limpos dele, o que dá mais governança mas exige que o EDW já exista. No modelo **independente** (Bottom-Up, Ralph Kimball), o Data Mart é construído **direto dos sistemas transacionais**, sem depender de um DW central — implantação mais rápida, mas com risco de inconsistência entre Data Marts e de "ilhas de informação" (data silos). O modelo **híbrido** combina os dois: recebe dados do DW e de fontes operacionais.
> 
> **O erro clássico:** trocar a autoria (dizer que Kimball defende o Top-Down ou Inmon o Bottom-Up) ou afirmar que o modelo independente sempre é pior — ele só troca governança por velocidade de implantação.

**Evolução dos repositórios** *(Estratégia, BI e DW, p. 105-106)*

| Período | Repositório | Característica |
| --- | --- | --- |
| 1960-1980 | arquivos planos | sem padronização, metadados ou governança; redundância |
| 1970-1990 | SGBD relacional | SQL e ACID; processamento transacional (OLTP) |
| 1990-2005 | Data Warehouse | dados integrados, limpos e historizados, via ETL |
| 1995-2005 | Data Marts | subconjuntos temáticos, em geral dimensionais |
| 2000-2010 | ODS | integração quase em tempo real, pouca história |
| 2010-2018 | Data Lake | dados brutos de todos os tipos; Hadoop/HDFS; *schema-on-read* |
| 2018+ | Data Lakehouse | governança do DW com a flexibilidade do lake; tabelas ACID |
| 2019+ | Data Mesh | descentralizado: domínios tratam dados como produtos |

**Data mart híbrido** *(p. 110)*: além do dependente (Inmon) e do independente (Kimball), há o **híbrido**, que recebe dados tanto do DW quanto das fontes transacionais; é mais consistente que o independente, permite evolução gradual para um EDW e exige governança forte (risco de duplicidade).

| Característica | Kimball (bottom-up, data marts) | Inmon (top-down, EDW) |
| --- | --- | --- |
| Foco | processos de negócio e áreas | assuntos corporativos |
| Modelagem | <mark>dimensional (desnormalizada)</mark> | <mark>relacional corporativa (normalizada até a 3FN)</mark> |
| Investimento inicial e entrega | menor, resultados mais rápidos | maior, mais lento, com visão integrada desde o início |
| Consultas | principalmente nos data marts | no EDW ou em data marts dependentes |

*(p. 112)*

#### Data Lake

O Data Lake adota <mark class="prova" style="background:rgba(0,170,170,0.28)">**schema-on-read**: os dados entram brutos e só são estruturados quando alguém precisa usá-los</mark>. O Data Warehouse, ao contrário, exige **schema-on-write**: <mark style="background:rgba(255,0,0,0.25)">a modelagem vem antes do armazenamento</mark>.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-GO (Específicos) · Q6 (gab. E · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q14 (gab. E · preliminar)
> **Trecho usado:** "schema-on-read: os dados entram brutos e só são estruturados quando alguém precisa usá-los. O Data Warehouse, ao contrário, exige schema-on-write: a modelagem vem antes do…"
> **Como cobrou:** conceito — NF-e, EFD, logs e convênios guardados no formato original; a certa é "(E) o armazenamento de dados brutos em múltiplos formatos, aplicando o conceito de schema-on-read no momento da análise"; as erradas descrevem data warehouse e data marts
> **Como cobrou:** conceito — a certa é «(E) Data Lake com schema-on-read para ingestão e retenção de dados brutos multiformato»; o Data Warehouse é schema-on-write
> **Lastro:** PDF p. 2 · [[FCC 2026 - SEFAZ-GO - Auditor-Fiscal da Receita Estadual (Específicos)#Q6]] · PDF p. 4 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q14]]

⚠️ Sem governança, catalogação, controle de acesso e versionamento, o Data Lake vira um **Data Swamp** (pântano de dados): arquivos duplicados, dados desatualizados, sem metadados e sem utilidade prática.

| Critério | Data Warehouse | Data Lake |
| --- | --- | --- |
| Tratamento dos dados | extraídos, transformados e só então carregados (ETL) | carregados brutos, transformados depois (ELT) |
| Tipo de dados | principalmente estruturados | estruturados, semiestruturados (JSON, XML) e não estruturados (imagem, áudio, vídeo, log) |
| Usuários | analistas de BI, gestores | cientistas e engenheiros de dados, IA/ML |
| Esquema | schema-on-write | schema-on-read |
| Objetivo | relatórios, dashboards, indicadores (KPI) | exploração, Machine Learning, Big Data |

> [!info]- Ponte
> A dúvida #3116008 (QlikView) em `Erradas/ERRO P2 - Fluência de Dados CD.md` troca justamente ferramenta de BI por componente técnico (OLAP, DW, ETL) — o mesmo cuidado vale aqui: Data Lake e Data Warehouse são repositórios, não ferramentas.

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q40 (gab. E · preliminar)
> **Trecho usado:** "O Data Lake adota schema-on-read: os dados entram brutos e só são estruturados quando alguém precisa usá-los."
> **Como cobrou:** conceito — afirmativas I, II e III: a II ("armazena dados brutos em múltiplos formatos e posterga a definição do esquema para o momento da leitura") é certa, com a I; a III diz que o Data Lake, "por conter dados já tratados e agregados, dispensa processos de governança" e é errada. A certa é "(E) I e II, apenas".
> **Lastro:** PDF p. 14 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q40]]

> [!tip]- Lupa de prova: Data Lake: dado bruto e governança
> **O padrão:** a afirmativa errada dá ao Data Lake o atributo do Data Warehouse (dado tratado) e tira dele a governança. (padrão de 1 prova, não confirmado)
> **A armadilha:** "por conter dados já tratados e agregados, dispensa processos de governança" — troca "brutos" por "tratados e agregados".
> **Como resolver:** Data Lake = schema-on-read, dados brutos; Data Warehouse = schema-on-write; sem governança, catalogação, controle de acesso e versionamento o Data Lake vira Data Swamp.

#### Data Lakehouse e Data Mesh

**Data Lakehouse**: arquitetura que combina Data Lake e Data Warehouse num só ambiente: armazena dados brutos a baixo custo e oferece consultas eficientes e governança. Benefícios: menos redundância (o dado não é copiado do lake para o DW), custo menor, governança e segurança de DW, SQL de alto desempenho mesmo sobre dados brutos, BI e IA/ML no mesmo lugar, flexibilidade de formatos (Parquet, JSON, CSV, Avro, imagens, logs). *(Estratégia, BI e DW, p. 83-88, 118)*

| Característica | Data Warehouse | Data Lake | Data Lakehouse |
| --- | --- | --- | --- |
| Tipos de dados | estruturados | todos | todos |
| Esquema | antes (*schema-on-write*) | na leitura (*schema-on-read*) | na leitura ou na escrita |
| Transações ACID | sim | não | <mark>sim</mark> |
| Governança | alta | baixa sem controle | alta |
| Suporte a ML/IA | limitado | excelente | excelente |
| Uso por BI | excelente | limitado | excelente |
| Custo | alto | baixo | médio |

*(p. 120)*

**Data Mesh**: abordagem **descentralizada**: a responsabilidade pelo tratamento, qualidade e disponibilização dos dados fica com os **<mark style="background:rgba(255,0,0,0.25)">domínios de negócio</mark>**, que mantêm seus conjuntos como **produtos de dados** (*data products*), com padrões de acesso, qualidade e documentação. A governança é **federada**: diretrizes comuns com autonomia por domínio. *(p. 89-92, 121-122)*

| | Data Warehouse | Data Mart | Data Lake | Data Mesh |
| --- | --- | --- | --- | --- |
| Arquitetura | centralizada e estruturada | subconjunto especializado do DW | centralizada, dados brutos | <mark>descentralizada por domínios</mark> |
| Governança | centralizada e rígida | local, sob as diretrizes do DW | inicialmente flexível | federada |
| Responsabilidade | TI central | equipe departamental | central ou em silos | equipes de domínio |
| Uso ideal | relatórios corporativos e compliance | KPIs por setor | ciência de dados, ML | organizações com muitas áreas produtoras e consumidoras |

*(p. 122-123)*

## - OLAP × OLTP
- [ ] status [dom:: 2] [peso:: 3]

| Característica | OLTP (dados operacionais) | OLAP (dados informacionais) |
| --- | --- | --- |
| Finalidade | suporte a operações do dia a dia (transações) | suporte à análise, decisão e relatórios |
| Conteúdo dos dados | valores atuais/detalhados, registro a registro | dados sumarizados, históricos, integrados de várias fontes |
| Organização | por aplicação/processo (sistema de vendas, RH) | por assunto/tema de negócio (Vendas, Clientes, Finanças) |
| Natureza | dinâmica (muda constantemente) | estática ou historizada (só muda em ciclos de carga) |
| Modelo de dados | relacional, normalizado (3FN) | dimensional (fatos e dimensões), desnormalizado |
| Atualização | CRUD frequente (INSERT/UPDATE/DELETE) | carregamento em lote (ETL/ELT), sem UPDATE direto na maior parte dos casos |
| Tempo de resposta | milissegundos a menos de 1 segundo | segundos a minutos, conforme a complexidade |
| Usuários típicos | operadores, sistemas de cadastro | gestores, analistas, BI, cientistas de dados |

> [!info]- Ponte
> O detalhamento dos tipos de armazenamento OLAP (MOLAP/ROLAP/HOLAP), das variações de acesso (DOLAP/WOLAP) e das operações sobre o cubo (slice, dice, pivot, drill down/up/across/through) está em [[P2 - Fluência de Dados BD#- OLAP e suas diferenças com OLTP|P2 - Fluência de Dados BD]] — não repito aqui para não duplicar.

## - ETL (Extração, Transformação e Carga)
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

O ETL é considerado uma das etapas mais críticas e demoradas de um projeto de Data Warehouse: estima-se que **70% a 80%** do esforço total do projeto esteja no ETL, e que cerca de **60%** do esforço do próprio ETL esteja só na **extração** — os dados vêm espalhados em sistemas, planilhas, APIs e bancos legados, cada um exigindo captura e conversão diferentes.

Entre a extração e a carga, os dados passam pela **Staging Area** (ou ODS/Staging): uma zona técnica e temporária, não acessível a usuários finais, onde ocorrem limpeza, padronização de formatos (ex.: "SP", "São Paulo", "S. Paulo" viram um só padrão), remoção de duplicidades e verificação de integridade, antes da carga no DW.

Depois da carga inicial (todo o histórico disponível), o mais comum é a **carga incremental**: carregar só o que é novo ou mudou desde a última atualização, usando técnicas como *timestamp*, logs de transação ou **Change Data Capture (CDC)**.

> [!tip]- Lupa: ETL × ELT
> **A ideia em uma frase:** as duas siglas levam dados de sistemas transacionais a um ambiente analítico — a diferença é **onde** a transformação acontece.
> 
> **O passo a passo:** no **ETL**, a ordem é Extrair → **Transformar** → Carregar: os dados só entram no destino (DW) depois de tratados. No **ELT**, a ordem é Extrair → Carregar → **Transformar**: os dados brutos vão primeiro para o repositório (DW, Data Lake ou Lakehouse) e são transformados **dentro** dele, sob demanda, geralmente com processamento paralelo em nuvem (MPP). O ELT virou tendência porque armazenamento e processamento em nuvem ficaram baratos e rápidos, permitindo guardar tudo bruto (schema-on-read) e deixar analistas transformarem via SQL/BI, sem depender só de engenheiros de dados.
> 
> **O erro clássico:** achar que ELT substitui ETL — na prática convivem em arquiteturas híbridas (ETL para dados críticos/legados, ELT para Big Data em nuvem); e esquecer que o ELT também tem risco, o de virar Data Swamp se faltar governança.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q20 (gab. A · preliminar)
> **Trecho usado:** "No ELT, a ordem é Extrair → Carregar → Transformar"
> **Como cobrou:** conceito — a certa é «(A) ELT, pois a carga ocorre primeiro e a transformação é posterior conforme necessidade»
> **Lastro:** PDF p. 4 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q20]]

> [!info]- Ponte
> A distinção **ETL × API** (fluxo de dados × interface de comunicação entre sistemas) está em [[#- Integração de Sistemas|Integração de Sistemas]] (linha 459) — é outro corte, não confundir com ETL × ELT acima.

## - Ferramentas de BI e Visualização de Dados
- [ ] status [dom:: 2] [peso:: 3]

Ferramentas de mercado citadas como exemplo de BI: **<mark style="background:rgba(255,0,0,0.25)">Power BI</mark>**, **Tableau**, **Qlik Sense** e **Excel avançado**.

> [!warning]- Pendência de autoria
> O material-fonte só cita esses nomes, sem comparar recursos, licenciamento ou arquitetura entre eles. Para um heading mais completo (o que cada ferramenta faz de diferente), falta capturar material específico sobre BI de mercado.

> [!info]- Ponte
> A dúvida #3116008, em `Erradas/ERRO P2 - Fluência de Dados CD.md` (heading Dúvidas respondidas), erra justamente ao confundir OLAP (componente técnico) com QlikView (ferramenta) — a pegadinha central deste heading. Ver também [[#- Business Intelligence e Analytics|Business Intelligence e Analytics]], que já cita as mesmas ferramentas.

## - Mapa de Fixação
- [ ] status [dom:: 2] [peso:: 3]

| Se a questão falar em... | Pense em... |
| --- | --- |
| Aprender padrões, classificar ou prever | IA / Machine Learning |
| Comparar informações de fontes distintas | Cruzamento de Dados |
| Gráficos, KPIs, filtros e acompanhamento visual | Painel Gerencial |
| Medir desempenho, arrecadação, conformidade ou risco | Indicador Fiscal |
| Coordenadas, parcelas, mapas e análise espacial | Georreferenciamento / SIG |
| Comunicação e troca de dados entre aplicações | Integração de Sistemas / APIs |
| Transformar dados e análises em apoio à ação fiscal | Inteligência Fiscal |
| Regras automáticas que identificam divergências | Automação de Malhas Fiscais |





---



