---
disciplina: Fluência de Dados CD
bloco: Fluência de Dados
revisado:
prova: I
peso: 1
pontos: 0
origem: CE 2026 (novidade FCC)
prioridade: importante
pontos_rs: 0
peso_rs: 3
prioridade_rs: importante
prova_rs: II
foco: RFB 2023 (FGV) · desde 2026-12-05
cssclasses:
  - estudo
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

> **Edital RFB 2026 (FGV): Fluência em Dados tem 10 questões · peso 1 · 10 pontos (Módulo I)**
> A disciplina está dividida em [[P2 - Fluência de Dados BD]], [[P2 - Fluência de Dados CD]] e [[P2 - Tecnologia da Informação]].

[[ERRO P2 - Fluência de Dados CD]]

---

> [!info]- Como preencher
> Cada `- [ ]` é um tópico. Ajuste `[dom:: N]` de 0 a 5 ao estudar; acrescente `[rev:: AAAA-MM-DD]` para
> o painel te cobrar. Escreva o conteúdo logo abaixo do cabeçalho do tópico, no formato que quiser.



# Bloco A:  Teoria da Informação. Dados Abertos. Ciclo de Vida. Governança. Qualidade de Dados, DMBOK

### Fluência em Dados: tipos de dados, atributos e métricas
- [ ] status [dom:: 0] [peso:: 2]

- **Dado × Informação (Pirâmide DIKW)** *(Estratégia RFB · Fluência em Dados, p. 3–4)*: <mark>dados são fatos brutos, discretos e sem significado isolado</mark> (matéria-prima); ao receberem contexto, processamento e propósito, tornam-se **informação**. Cada linha de um *dataset* é uma **instância/tupla/observação**; cada coluna é um **atributo** (*feature*, variável, dimensão). Análise com 1 atributo = **univariada**; 2 = **bivariada**; ≥ 3 = **multivariada** (p. 12–13).

Classificação dos dados quanto à estrutura *(Estratégia RFB · Fluência em Dados, p. 5–11, 33–39)*:

| Tipo | Esquema / Descrição | Exemplos e observações |
| --- | --- | --- |
| **Estruturados** | esquema rígido e fixo (linhas e colunas); estrutura descrita de forma **explícita** | tabelas de BDs relacionais, planilhas, Data Warehouses |
| **Semiestruturados** | marcações/tags flexíveis sem ordem ou esquema fixo; estrutura descrita **implicitamente** | **XML**, **JSON**, **CSV**, HTML, logs de sistemas, NoSQL de documentos |
| **Não estruturados** | sem esquema predefinido (não descrita implícita nem explicitamente); **maior parte** dos dados corporativos | textos livres, e-mails, PDFs, áudios, vídeos, imagens, redes sociais |

Tipos de atributos *(Estratégia RFB · Fluência em Dados, p. 13–17)*:

| Tipo | Ordem? | Numérico? | Operações matemáticas? | Observação e exemplos |
| --- | --- | --- | --- | --- |
| **Nominal (categórico)** | não | não | não | rótulos sem hierarquia (cor dos olhos, estado civil); usa **one-hot encoding** em ML |
| **Binário (booleano)** | não | não (conceitualmente) | não | caso especial do nominal com 2 estados (`0/1`, sim/não); `1` indica presença, não grandeza |
| **Ordinal** | sim | não (conceitualmente) | limitadas | há progressão sem distância uniforme entre graus (escolaridade; ruim/regular/bom/excelente) |
| **Numérico discreto** | sim | sim | sim | valores contáveis/separados (nº de filhos, calçado 8,0/8,5/9,0 — pode ter decimal se enumerável) |
| **Numérico contínuo** | sim | sim | sim | medições em intervalo real com granularidade potencialmente infinita (altura, peso, temperatura) |

⚠️ **Número que é só rótulo:** <mark>CPF é **qualitativo nominal**</mark>. Ser escrito com algarismos não torna a variável quantitativa; pergunte se faz sentido somar ou tirar média. FGV, CVM 2024 (gab. A, impresso no PDF): CPF e sexo = qualitativos nominais; quantidade de carros comprados = quantitativo discreto *(TI Descomplicada · Teoria da Informação, p. 12)*.

- **Atributos de fluência de dados (conjunto enxuto)** *(p. 20)*: <mark style="background:#fff88f">precisão, pontualidade, confiabilidade, relevância</mark>, escalabilidade, custo/benefício, qualidade, validade, segurança e robustez. (Os 8 atributos centrais de um *dataset* — relevância, cobertura, profundidade, custo, história, frequência, processamento e custo de aquisição — já constam no item 1.6; o PDF lista ainda amplitude, tempo de publicação, estruturação, qualidade, tendência/viés, disponibilidade, originalidade, tecnologia, *trial*, legalidade/ética, portfólio/ortogonalidade, tipo/frequência de investimento e custo de análise, p. 18–19.)
- **Boas métricas organizacionais** *(p. 23–26)*: baseadas em dados confiáveis, transparentes (número/percentual + unidade de medida), interpretação comum e acionáveis. Princípios: escolher **poucas métricas-chave** (<span class="g-num">3 a 5</span>), alinhar à missão/visão, conectar à contribuição individual, usar tendências/comparações/benchmarks, aplicar o <mark style="background:#fff88f">**teste de responsabilidade**</mark> (permite responsabilizar objetivamente), evitar **silos** e **métricas de autopromoção**, analisar outliers sem comprometer a utilidade prática e praticar o <mark style="background:#fff88f">**descarte consciente** de indicadores obsoletos</mark>.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#-  3 Ciclo de Vida dos Dados: coleta, armazenamento, processamento, compartilhamento, retenção e descarte.]]: item 1.6 traz a tabela de atributos de dados e item 1.4 traz transformação/codificação (*one-hot encoding*).
> - [[P2 - Fluência de Dados CD#- Análise Exploratória de Dados (AED) — variáveis qualitativas e quantitativas]]: classifica as variáveis em qualitativas e quantitativas na análise exploratória.

## - 2 Dados Abertos: princípios (abertos por padrão, acessíveis, reutilizáveis), transparência governamental e interoperabilidade.
- [x] status [dom:: 1] [peso:: 3] [prova:: 1] ✅ 2026-09-12

**A ideia em uma frase:** dado aberto é o que <mark style="background:#fff88f">qualquer pessoa pode usar, reutilizar e redistribuir</mark>, no máximo com a exigência de citar a autoria e compartilhar pela mesma licença.

- Segundo a Open Knowledge Foundation - OKFn, “**dados são abertos** quando qualquer pessoa pode <mark style="background:#fff88f">livremente usá-los, reutilizá-los e redistribuí-los</mark>, estando sujeito a, <span class="g-cond">no máximo</span>, a exigência de creditar a sua autoria e compartilhar pela mesma licença”. Quando os dados são produzidos, coletados ou custodiados por autoridades públicas e disponibilizados em formato aberto, diz-se que são dados abertos governamentais. Ainda segundo a OKFn, dados abertos também são pautados por três leis e oito princípios:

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
- **Reuso e Redistribuição**: Dados abertos são disponibilizados de forma a permitir seu uso e redistribuição sem restrições, desde que respeitados os direitos autorais e outras leis aplicáveis. Isso significa que qualquer pessoa pode utilizar, modificar e compartilhar os dados abertos <mark style="background:#fff88f">sem precisar de autorização prévia ou pagar taxas</mark> adicionais.
- **Disponibilidade e Acesso:** Dados abertos devem estar disponíveis de forma <span class="cloze-span">acessível</span> e <span class="cloze-span">fácil</span>, <mark style="background:#fff88f">sem barreiras técnicas ou comerciais </mark>que impeçam o acesso. Isso inclui a disponibilidade de metadados, documentação e formatos de arquivo apropriados para seu uso e reutilização.
- **Participação Universal:** A ideia por trás dos dados abertos é fomentar a colaboração, a inovação e a participação universal na sociedade. Todos devem ter acesso e liberdade para utilizar, compartilhar e contribuir com os dados abertos, <mark style="background:#fff88f">independentemente de sua localização, capacidade financeira</mark> ou outros fatores. Essa abertura e acessibilidade permitem que todos tenham a chance de aprender, colaborar e construir soluções juntos, independentemente das fronteiras.

- **Escala de 5 estrelas** *(Sprint AFRFB, P1, p. 208)*: a <mark>terceira estrela</mark> exige formato estruturado **e** não proprietário, como o **CSV**.

>**accessURL → acesso direto ao dado**  
 **landingPage → página explicativa**  
 **contactPoint → contato**  
 **endpointURL → API/serviço**

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q25 (gab. C · oficial)
> **Trecho usado:** "Reuso e Redistribuição: Dados abertos são disponibilizados de forma a permitir seu uso e redistribuição sem restrições, desde que respeitados os direitos autorais e outras…"
> **Como cobrou:** troca de termo — Características dos dados abertos; a certa é "(C) III, apenas."
> **Lastro:** PDF p. 7 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q25]]

## -  3 Ciclo de Vida dos Dados: coleta, armazenamento, processamento, compartilhamento, retenção e descarte.
- [x] status [dom:: 1] [peso:: 3] [prova:: 3] ✅ 2026-09-12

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

**1.4 Transformação dos dados**

A transformação de dados é um processo no qual os dados brutos são modificados ou manipulados de alguma forma para se adequar às necessidades específicas de análise. No contexto de data literacy, a transformação de dados é uma habilidade crucial para trabalhar eficientemente com grandes conjuntos de dados e extrair insights valiosos. Algumas tarefas comuns de transformação de dados incluem:==

| Tarefa                          | Descrição                                                                                                            | Quando Usar                                                                                                                             | Benefícios                                                                                      | Exemplo                                                                               |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| **Anonimização**                | Remoção ou substituição de informações identificáveis para proteger a privacidade.                                   | Usar ao trabalhar com dados <mark style="background:rgba(136, 49, 204, 0.2)">sensíveis</mark> para cumprir regulamentos de privacidade. | Protege a privacidade dos indivíduos, conforme GDPR ou outras leis de proteção de dados.        | Remoção de nomes e endereços de um conjunto de dados de pacientes.                    |
| **Discretização**               | Transformação de variáveis <mark style="background:rgba(240, 200, 0, 0.2)">contínuas</mark> em categorias discretas. | Usar quando variáveis contínuas precisam ser agrupadas em intervalos ou categorias.                                                     | Facilita a análise de dados categóricos e a construção de modelos de classificação.             | Transformação de idades em grupos etários (0-18, 19-35, 36-50, etc.).                 |
| **Normalização**                | Ajuste dos valores das variáveis para um intervalo comum.                                                            | <font color="#366092">Usar quando variáveis têm escalas diferentes e precisam ser comparáveis.</font>                                   | Melhora o desempenho de algoritmos de aprendizado de máquina.                                   | Escalonamento de dados de renda anual para um intervalo de 0 a 1.                     |
| **Padronização**                | <font color="#de7802">Transformação de dados para ter média zero e desvio padrão de um.</font>                       | Usar quando variáveis têm escalas diferentes e se quer média 0 e desvio 1. ⚠️ Muda a **escala**, não o **formato** da distribuição (corrigido em 24/12/2026).                                                                                 | Ajuda algoritmos sensíveis à escala, como o PCA, que **não** exige distribuição normal.                         | Ajuste de notas de teste para terem média zero e desvio padrão de um.                 |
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
> Exemplo ilustrativo (sem lastro).
>
> A pergunta que decide: <mark style="background:#fff88f">**outra coluna que eu tenho prevê a falta?**</mark>
> - Sim → MAR.
> - Só sorte → MCAR.
> - Só o próprio valor explica → MNAR.
>
> ![[dados-ausentes.svg]]

**1.6 Atributos dos Dados**

- **Relevância, Cobertura, Profundidade, Custo, História (duração), Frequência, Processamento, Custo de aquisição**: Estes atributos ajudam a <mark style="background:#fff88f">avaliar a utilidade, aplicabilidade, custo e qualidade</mark> dos dados. São essenciais para entender o valor e as limitações dos dados em diferentes contextos.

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

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q56 (gab. B · oficial)
> **Trecho usado:** "Redução de Dimensionalidade | PCA (Análise de Componentes Principais)"
> **Como cobrou:** conceito — objetivo principal do PCA = redução de dimensionalidade (distratoras: discretização, normalização, padronização)
> **Lastro:** PDF p. 13 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q56]]

> [!tip]- Lupa de prova: PCA — objetivo principal × pré-requisitos
> **O padrão:** ATRFB 2023 Q56, objetivo principal do PCA; esta regra só apareceu aqui até agora (padrão de 1 prova, não confirmado). As outras provas do heading não cobraram PCA.
>
> **A armadilha:** confundir padronização/normalização (que costumam ser feitas <mark style="background:rgba(255,0,0,0.25)">*antes* do PCA</mark>) com o objetivo principal do PCA.
>
> **Como resolver:**
> - PCA = <mark style="background:#fff88f">**redução de dimensionalidade**</mark>;
> - padronização e normalização são escalonamento;
> - discretização cria faixas.

### Transformação de dados: escala, faixas, codificação e ausentes
- [ ] status [dom:: 0] [peso:: 1]

**A ideia em uma frase:** transformar é deixar o dado no formato que a análise pede; para saber a técnica, <mark>olhe o que **sai**</mark>: número em outra escala, faixa, coluna 0/1 ou valor preenchido.

**Escala** *(TI Descomplicada · Tratamento de Dados, p. 43–48)*

| Técnica | Fórmula | O que sai | Outlier |
| --- | --- | --- | --- |
| <mark>**Min-Max**</mark> (normalização) | (x − mín) ÷ (máx − mín) | intervalo fixo, em geral de 0 a 1 | distorce: o extremo vira o mínimo ou o máximo |
| <mark>**Z-Score**</mark> (padronização) | (x − μ) ÷ σ | média 0 e desvio 1, sem limite fixo | também sensível, porque usa μ e σ |
| ***Robust scaling*** | usa mediana e intervalo interquartil | escala pouco afetada | indicado quando há muitos outliers |
| **Quantis** | leva os quantis a uma distribuição-alvo | preserva a ordem | lida bem; custo maior |

Só se põe em escala variável **contínua**, não categórica. Entrou dado novo, recalculam-se μ e σ (p. 45).

**Discretização (*binning*): de número para faixa** *(p. 49–51)*

| Tipo | Critério | Fraqueza |
| --- | --- | --- |
| **Largura igual** | faixas do **mesmo tamanho** | faixas cheias e vazias se a distribuição for assimétrica |
| **Frequência igual** | **mesma quantidade** de observações por faixa | faixas de tamanhos diferentes |
| **Entropia** | menor mistura de classes em cada faixa; usa o rótulo | voltado à classificação |
| **K-Means** | cada cluster vira uma faixa | (o PDF não indica) |

O *binning* também **suaviza ruído**; nesse uso é técnica de **limpeza** (p. 70–72).

**Codificação: de categoria para número** *(p. 52–54)*

| Técnica | Como | Quando ou risco |
| --- | --- | --- |
| **One-hot** | uma coluna 0/1 por categoria, só **uma** ativa | poucas categorias; muitas geram colunas demais |
| **Label** | um inteiro por categoria | o modelo pode ler uma **ordem que não existe** |
| **Binary** | o inteiro escrito em bits | muitas categorias: cerca de log2(n) colunas |

> [!tip]- Lupa: normalizar, padronizar ou discretizar?
> **A ideia em uma frase:** normalizar e padronizar devolvem **número**; discretizar devolve <mark style="background:#fff88f">**faixa**</mark>.
>
> **O passo a passo** (Min-Max, valores de 5 a 25, contas refeitas):
>
> ```text
> x =  5                   → 0
> x = 10  →  5 ÷ 20        → 0,25
> x = 20                   → 0,75
> x = 25                   → 1
> ```
>
> O PDF imprime 25 no lugar do último resultado, na p. 44, por engano.
>
> **A pista do enunciado:**
> - "Intervalo de 0 a 1" → Min-Max.
> - "**Média 0 e desvio 1**" → <mark style="background:rgba(255,0,0,0.25)">Z-Score</mark>.
> - "Número finito de intervalos", "partição sem sobreposição" → discretização.
>
> **O erro clássico:** achar que o Z-Score deixa os dados com distribuição normal. Ele centra e divide pelo desvio; <mark style="background:rgba(255,0,0,0.25)">o formato continua o mesmo</mark> ([documentação do scikit-learn](https://scikit-learn.org/stable/modules/preprocessing.html)).
>
> ⚠️ A FGV já escreveu "distribuição normal, isto é, com média igual a zero e desvio padrão igual a um" (CGE-PB 2024): na prova, essa redação aponta para a **padronização**.

**Dados ausentes: remover ou imputar** *(TI Descomplicada · Tratamento de Dados, p. 29–35)*

- **Remover** (linha ou coluna): amostra grande, ausência MCAR, coluna com falta demais ou pouco ligada ao resto.
- **Imputar** (preencher): <mark>poucas observações ou forte dependência entre os atributos</mark>, que permite estimar.

| Imputação | Como | Observação |
| --- | --- | --- |
| **Simples** | um valor só: média, mediana ou moda | fácil, mas pode enviesar |
| ***Forward-fill* / *backward-fill*** | repete o valor **anterior** / **posterior** | séries temporais |
| **Por regressão** | a variável com falhas vira a **dependente** | linear para contínua; logística para categórica |
| **Múltipla** | gera várias versões, analisa cada uma e **combina** | reflete a incerteza |
| **Interpolação linear** | reta entre dois pontos conhecidos | séries temporais |

> [!tip]- Lupa: faltou dado, e agora?
> **A ideia em uma frase:** primeiro descubra <mark style="background:#fff88f">**por que** faltou</mark>; depois veja se dá para perder a linha ou se dá para estimar o valor.
>
> **O passo a passo:** classifique a falta: MCAR, MAR ou MNAR (tabela do item 1.5, acima). Depois:
>
> ```text
> Como estão os dados?
> ├─ sobra observação E a falta é ao acaso
> │    └─ remover não enviesa
> └─ faltam observações, OU os atributos
>    dependem uns dos outros
>      └─ impute
> ```
>
> **Interpolação,** com os pontos (1; 15) e (3; 18) e x = 2: 15 + (1 ÷ 2) × 3 = <span class="g-num">**16,5**</span>.
>
> **O erro clássico:** decidir sempre por imputar. O PDF diz isso do MNAR (p. 30), mas ali <mark style="background:rgba(255,0,0,0.25)">a falta depende do próprio valor</mark>, e preencher às cegas distorce; vale a tabela do item 1.5.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · Tratamento de Dados; gabarito impresso no PDF)
> - **FGV, CGE-PB 2024 → escalas diferentes, outliers e "média zero e desvio padrão um": Z-Score (gab. D) (p. 73–74).** O que decide é "média 0 e desvio 1", não o outlier.
> - **FGV, ISS-RJ 2023 → só se normaliza variável contínua, não categórica (gab. D) (p. 69–70).**
> - FGV, CVM 2024 → remoção × imputação multivariável: decidem o **número de observações** e a **dependência estatística entre os atributos** (gab. E) (p. 80–81).
> - FGV, TJ-SE 2023 → "número finito de intervalos" e "partição não sobreposta": **discretização** (p. 70–72).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Outliers: identificação e tratamento]]: o que fazer com o extremo antes de pôr em escala.
> - [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]]: no KDD, imputar é **limpeza**; normalizar e discretizar são **transformação**.
> - [[P2 - Fluência de Dados CD#Árvore de decisão, bagging e Random Forest]]: a entropia que separa as faixas é a mesma que divide a árvore.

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
- Representam os interesses de <mark style="background:#fff88f">**todas as partes interessadas**</mark> e adotam perspectiva empresarial, para que os dados sejam de alta qualidade e usados com eficácia.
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

- Governança de dados é um conjunto abrangente de práticas, processos, papéis, responsabilidades e métricas para garantir a <mark style="background:#fff88f">**qualidade, a privacidade, a integridade e a proteção**</mark> dos dados, com atividades como gestão de dados mestres, qualidade de dados e gerenciamento do ciclo de vida.
- Lida com a maneira como os dados são coletados, armazenados, gerenciados, compartilhados e usados na organização.
- A criptografia é uma ferramenta vital contra o acesso não autorizado, mas é **apenas um componente** dessas práticas.

Erro que cometi: não percebi o reducionismo do enunciado.


### Governança × Gestão, papéis, documentos e modelos operacionais
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

- **Governança de Dados × Gestão de Dados** *(Estratégia RFB · Governança de Dados, p. 5–8, 22)*:
  - <mark>**Governança de Dados**</mark> (DAMA-DMBOK2): exercício de **autoridade e controle** (planejamento, monitoramento e execução) sobre o gerenciamento de ativos de dados — **direciona, supervisiona e avalia** (define políticas, diretrizes, padrões e direitos de decisão). **Não é um projeto temporário**, mas um **programa contínuo** de gestão estratégica que exige **patrocínio constante** da alta administração e atua de forma análoga a um governo: função **legislativa** (políticas, padrões, arquitetura), **judiciária** (gestão e escalonamento de conflitos) e **executiva** (proteção e serviços administrativos) *(p. 12, 22)*.
  - <mark>**Gestão de Dados**</mark>: **executa** os processos e práticas definidos pela Governança ao longo do ciclo de vida.
  - **Governança Corporativa** (interesses de acionistas/partes interessadas) × **Governança de TI** (investimentos tecnológicos e portfólio de aplicações) × **Governança de Dados** (<mark style="background:#fff88f">foco exclusivo em ativos de dados</mark>) *(p. 6, 22)*.
  - **Administração Pública Federal (Cartilha de GD)** *(p. 7)*: o **Agente de Governança de Dados** é a <mark style="background:#fff88f">pessoa natural formalmente designada</mark> para atuar como ponto focal e articulador, gerenciar o inventário de ativos de dados e ligar TI às áreas de negócio.
- **Visão regulatória × Visão executiva e instâncias** *(p. 22–23)*:
  - **CDO (*Chief Data Officer*)** — visão **regulatória** (<mark style="background:#fff88f">"fazer as coisas certas"</mark>): políticas, padrões, arquitetura e resolução de conflitos → **Comitê Diretor (*Steering Committee*)** (<mark style="background:#fff88f">nível estratégico, autoridade máxima e financiamento</mark>) → **Conselho de Governança de Dados (DGC)** (nível tático/divisões, políticas, métricas e escalonamento) → **Escritório de Governança de Dados (EGD/DGO)** (<mark style="background:#fff88f">motor operacional</mark> que mantém definições/padrões e coordena *Data Stewards*).
  - **CIO (*Chief Information Officer*)** — visão **executiva** (<mark style="background:rgba(255,0,0,0.25)">"fazer as coisas do jeito certo"</mark>): implementação técnica e infraestrutura → **Serviços de Gerenciamento de Dados (DMS)** (arquitetos, analistas e gestores técnicos) e **PMO** (projetos de TI).
- **Documentos da Governança de Dados** *(p. 13, 52, 146)*: **Princípios** (filosóficos) → **Políticas** (diretrizes normativas/regulatórias do "o quê" e "quem" — não são necessariamente conhecidas em detalhe por todos sem treinamento) → **Normas** (⚠️ <mark style="background:rgba(255,0,0,0.25)">**obrigatórias**, não meras recomendações</mark>) → **Procedimentos** (orientam o <mark style="background:#fff88f">**"como fazer"** tarefas específicas</mark>) → **Instruções de Trabalho** → **Registros** (<mark style="background:#fff88f">evidência auditável de conformidade</mark>).

Papéis clássicos do DAMA-DMBOK *(Estratégia RFB · Governança de Dados, p. 18–21)*:

| Papel | Função central |
| --- | --- |
| <mark>**Data Owner**</mark> (Dono / *Business Data Steward* com autoridade) | possui **autoridade de aprovação** para decisões sobre dados no seu domínio; responde formalmente (*accountability*) pela qualidade, uso ético e definição de quem acessa/usa os dados |
| <mark>**Data Steward**</mark> (Curador / Custodiante / Mordomo de Dados) | gerencia ativos de dados **em nome de outros** dentro da **área de negócios** (controle, uso, glossário, regras de qualidade e resolução de problemas) |
| **Technical Data Steward** | profissional de TI (ex.: **DBA**) responsável pela implementação técnica, segurança, armazenamento, disponibilidade e integridade conforme as regras definidas |
| **Data Producers** | criam ou capturam os dados; ponto crítico para prevenir entrada de dados de má qualidade |
| **Data Consumers** | usam os dados para suas funções e **definem as expectativas e requisitos de qualidade** |

Três modelos operacionais de Governança de Dados no DAMA-DMBOK2 *(Estratégia RFB · Governança de Dados, p. 24–29, 132, 138, 152)*:

| Modelo oficial (DMBOK2) | Como funciona | Prós e contras |
| --- | --- | --- |
| <mark>**Centralizado**</mark> | uma **única** organização/departamento (frequentemente TI ou escritório central) supervisiona todas as atividades em todas as áreas temáticas | alta padronização; risco de pouca autonomia local e gargalo central |
| <mark>**Replicado**</mark> *(às vezes chamado "colegiado")* | o mesmo modelo operacional e padrões são **adotados (replicados) individualmente** por cada unidade de negócio, sem autoridade central única no dia a dia | alta autonomia; risco de divergência de padrões entre unidades |
| <mark>**Federado**</mark> *(às vezes chamado "compartilhado")* | organização central coordena múltiplas unidades de negócio para manter definições/padrões globais consistentes, preservando autonomia local para regras específicas | equilibra consistência corporativa e flexibilidade local |

⚠️ **Pegadinha de nomenclatura na FGV:** no DMBOK2 os nomes oficiais são **Centralizado, Replicado e Federado** ("simplificado" e "híbrido" são distratores falsos — CGM-BH 2024). Quando a FGV cobra **modelo colegiado** isoladamente (TJ-MT 2024), define-o como **múltiplas áreas compartilhando a responsabilidade sob liderança de um comitê interdepartamental**.

> [!tip]- Lupa: Governança × Gestão, modelos operacionais e papéis (erro 17/11)
> **A ideia em uma frase:** Governança <mark style="background:#fff88f">**manda e fiscaliza**</mark> (CDO / políticas / direitos de decisão); Gestão **executa** (CIO / TI / processos). Os 3 modelos do DMBOK2 são **Centralizado, Replicado e Federado**.
>
> **O passo a passo:**
>
> ```text
> O enunciado fala em...
> ├─ exercício de autoridade e controle
> │  de estratégias
> │    └─ GOVERNANÇA DE DADOS
> ├─ manter dados no ciclo de vida
> │    └─ ARMAZENAMENTO E OPERAÇÕES
> └─ Golden Record
>      └─ MDM
> ```
>
> - **Governança de Dados** nesses termos: SEFAZ-MG 2023.
> - **Tipos do DAMA-DMBOK2:** busque exatamente o trio <mark style="background:rgba(255,0,0,0.25)">**Centralizado, Replicado e Federado**</mark> (descarte "simplificado", "híbrido", "startup", "ad hoc").
> - **Data Steward:** atua *dentro da área de negócios* (não é etapa de teste nem usuário consumidor).
> - **Data Owner:** tem <span class="g-comp">autoridade formal de aprovação</span> (*accountability*).
> - **Normas** são <mark style="background:rgba(255,0,0,0.25)">**obrigatórias**</mark>; **Procedimentos** dizem o **"como fazer"**.
>
> **O erro clássico:**
> - confundir modelo **federado** com "híbrido" quando a FGV testa a nomenclatura literal do DMBOK2 (CGM-BH 2024);
> - achar que *normas* são recomendações facultativas (TCE-PA 2024).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 11)
> - FGV, CAGE-RS 2025 → governança **centralizada**: um único departamento (geralmente TI) é responsável pela gestão e controle dos dados (gab. A) (GD, p. 132–133).
> - FGV, TCE-PE 2025 → I e II corretas (gestão de metadados dá contexto/linhagem/sensibilidade; *data ownership* atribui responsabilidade formal a áreas de negócio); III falsa (exclusão de dados não estruturados exige revisão contextual) (gab. D) (GD, p. 136).
> - FGV, Pref. SJC 2024 → modelos operacionais de governança no DAMA-DMBOK2: **centralizado, replicado e federado** (gab. D) (GD, p. 138).
> - FGV, CGM-BH 2024 → F–V–F: não existe modelo "simplificado" (é centralizado) nem "híbrido" (é federado); **replicado** adota o mesmo modelo e padrões em cada unidade (gab. A) (GD, p. 28–29).
> - FGV, TCE-PA 2024 → documentos de GD: só III correta (**procedimentos** indicam o "como fazer"); normas são **obrigatórias** (II falsa) e políticas não são automaticamente conhecidas por todos sem capacitação (I falsa) (gab. C) (GD, p. 146).
> - FGV, TJ-MT 2024 → modelo **colegiado**: múltiplas áreas compartilham a responsabilidade pelas decisões sob liderança de um comitê interdepartamental (gab. B) (GD, p. 152).
> - FGV, SEFAZ-MG 2023 → Governança de Dados (DAMA): função central da Gestão que representa o **exercício da autoridade e do controle** de estratégias (gab. A) (GD, p. 153).
> - FGV, CGU 2021 → **Data Stewards**: responsáveis, **dentro da área de negócios**, pelo controle e uso dos dados (gab. D) (GD, p. 155–156).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#- 6 DMBOK: áreas de conhecimento, governança, arquitetura de dados, metadados, qualidade, segurança e master data.]]: tabela das 11 áreas do DAMA Wheel governadas a partir do centro.

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q62 (gab. A · oficial, definitivo)
> **Trecho usado:** "Governança de Dados (DAMA-DMBOK2): exercício de autoridade e controle (planejamento, monitoramento e execução) sobre o gerenciamento de ativos de dados — direciona, supervisiona e avalia…"
> **Como cobrou:** Governança de dados centralizada — Confundir governança centralizada com compartilhada ou federada; a certa é "(A) um único departamento, geralmente TI, seja responsável pela gestão e pelo controle dos dados da organização."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q62]]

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


**Complementos do curso RFB — 11 Dimensões do DAMA-DMBOK2 e Práticas de DQ** *(Estratégia RFB · Governança de Dados, p. 64–69, 133–151)*

A qualidade de um dado depende do **contexto** e de atender às necessidades e expectativas de seus **consumidores** (adequação ao uso) *(p. 64, 150)*.

Onze dimensões de Qualidade de Dados no DAMA-DMBOK2 *(p. 66–67)*:

| Dimensão | O que mede / pegadinha FGV |
| --- | --- |
| <mark>**Acurácia** (*Accuracy*)</mark> | grau em que o dado representa corretamente a **"vida real"** (ex.: erro de digitação de volume viola acurácia) |
| **Completude** (*Completeness*) | se todos os dados necessários/obrigatórios estão presentes |
| <mark>**Consistência** (*Consistency*)</mark> | uniformidade dos valores dentro de um registro, entre registros/bancos diferentes ou no tempo (ex.: mesmo CPF para 2 clientes distintos entre bancos viola consistência) |
| **Atualidade** (*Currency*) | subdimensão da tempestividade: corresponde à versão mais recente ("concorrente com o mundo") |
| **Integridade** (*Data Integrity*) | coerência referencial entre objetos (ausência de registros órfãos ou chaves inválidas) |
| **Razoabilidade** (*Reasonableness*) | se o padrão dos dados faz sentido lógico frente a benchmarks ou histórico |
| **Tempo Adequado** (*Timeliness*) | disponibilidade do dado no momento necessário ao uso (considera volatilidade e latência; ⚠️ TCE-RR 2025 rotulou tempo de resposta e acesso como **performance**) |
| <mark>**Unicidade / Singularidade** (*Uniqueness*)</mark> | nenhuma entidade existe mais de uma vez (sem duplicatas; ex.: `matricula` única entre BDs) |
| <mark>**Validade** (*Validity*)</mark> | conformidade com a **sintaxe/formato/domínio** definido (ex.: separador decimal americano × brasileiro). ⚠️ Um dado pode ser **válido** (formato certo) e **não acurado** (valor falso) |
| **Acessibilidade** | facilidade de obtenção segura pelos usuários autorizados |
| **Privacidade** (*Privacy*) | adesão a controles legais/regulatórios de proteção de dados sensíveis |

- **Perfilagem de Dados (*Data Profiling*)** *(p. 68, 139, 142, 150)*: usa estatística para <mark style="background:#fff88f">**inspecionar e diagnosticar**</mark> estrutura, conteúdo, nulos, min/máx, outliers, formatos e restrições. ⚠️ <mark style="background:rgba(255,0,0,0.25)">**Não corrige** dados</mark> (isso é *data cleansing*), **não** identifica causas raiz sozinha e **não** adiciona atributos (isso é *enhancement*).
- **Enriquecimento (*Data Enhancement*)** *(p. 68, 150–151)*: <mark style="background:#fff88f">adiciona atributos</mark> (temporais, auditoria, geocodificação, demográficos, psicográficos) para elevar qualidade e usabilidade, usando fontes <mark style="background:rgba(255,0,0,0.25)">**internas e externas**</mark> (⚠️ falso dizer "exclusivamente internas").
- **Ciclo de Melhoria (Shewhart/Deming — PDCA)** *(p. 68)*: *Plan* (escopo, prioridade, causa raiz) → *Do* (<mark style="background:#fff88f">corrigir causas raiz e defeitos</mark>) → *Check* (<mark style="background:#fff88f">monitorar contra padrões</mark>) → *Act* (tratar novos problemas, melhoria contínua).
- **Análise de Causa Raiz** *(p. 69)*: <mark style="background:#fff88f">previne o erro na origem</mark> (design/processo) em vez de apenas limpar sintomas; usa **Pareto**, **espinha de peixe (Ishikawa)** e **Cinco Porquês**.
- **Regras de Negócio de DQ** *(p. 69)*: traduzem expectativas de negócio em <mark style="background:#fff88f">restrições mensuráveis</mark> (formato, domínio, completude, consistência lógica) vinculadas a SLAs.

> [!tip]- Lupa: Validade × Acurácia × Consistência × Unicidade e Profiling × Cleansing × Enhancement
> **A ideia em uma frase:** **Validade** checa a forma (domínio/formato), **Acurácia** checa a realidade, **Consistência** checa contradições entre fontes e **Unicidade** checa duplicatas; **Profiling** <mark style="background:#fff88f">só diagnostica, nunca corrige</mark>.
>
> **O passo a passo:**
>
> | Situação | Nome |
> | --- | --- |
> | valor fora do domínio ou formato errado (ponto vs. vírgula) | **Validade** |
> | erro de digitação que diverge da realidade | **Acurácia** |
> | mesmo CPF ligado a 2 clientes em bancos diferentes | **Consistência** |
> | identificador único sem duplicidade | **Unicidade (singularidade)** |
> | levantar nº de tabelas, nulos, espaços em branco, formatos | **Profiling** (diagnóstico) |
> | corrigir | **Cleansing** |
> | somar dados internos <mark style="background:rgba(255,0,0,0.25)">**ou externos**</mark> | **Enhancement** |
>
> **O erro clássico:**
> - dizer que *Data Profiling* remove outliers/duplicatas e adiciona timestamps (TJ-RR 2024, falso);
> - dizer que *Data Enhancement* usa apenas fontes internas (TJ-RR 2024, falso).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 11)
> - FGV, TCE-RR 2025 → tempo de resposta e acesso satisfatório aos requisitos de uso: **performance** (observação do PDF: corresponde à ideia de Tempo Adequado) (gab. A) (GD, p. 133–134).
> - FGV, Pref. SJC 2024 → grau em que os dados representam corretamente entidades da "vida real": **accuracy** (gab. B) (GD, p. 137).
> - FGV, CGE-PB 2024 → diagnosticar 30% de espaços em branco e 200 linhas órfãs sem detalhes: **profiling** (não *cleansing* nem *matching*) (gab. A) (GD, p. 139–140).
> - FGV, TJ-MS 2024 → levantar nº de tabelas, registros, valores válidos, formatos e restrições de integridade: **profiling** (gab. C) (GD, p. 142–143).
> - FGV, TCE-PA 2024 → incidentes I (erro de digitação de volume), II (separador decimal americano × brasileiro) e III (mesmo CPF em 2 clientes em BDs distintos): **acurácia, validade e consistência** (gab. A) (GD, p. 144–145).
> - FGV, TRF-1 2024 → `matricula` como identificador único em BD relacional e semiestruturado: **uniqueness (singularidade)** (gab. E) (GD, p. 147–149).
> - FGV, TJ-RR 2024 → valores não condizentes com o domínio definido: **Validity** (gab. B) (GD, p. 149–150).
> - FGV, TJ-RR 2024 → V–F–F: qualidade depende do contexto/consumidor (V); Profiling **não** corrige/remove outliers nem adiciona timestamps (F); Enhancement **não** se restringe a fontes internas (F) (gab. B) (GD, p. 150–151).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#4 Governança de Dados: papéis, políticas, accountability, stewardship e alinhamento estratégico.]]: a Governança define os padrões de qualidade e o *Data Steward* gerencia os problemas de DQ.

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


### Dados Mestres, de Referência e Transacionais (MDM/RDM)
- [ ] status [dom:: 0] [peso:: 2]

Comparativo entre os três tipos de dados corporativos no DMBOK *(Estratégia RFB · Governança de Dados, p. 53–56)*:

| Tipo | Papel no negócio | Estrutura e volatilidade | Exemplos |
| --- | --- | --- | --- |
| <mark>**Dados Mestres** (*Master Data*)</mark> | **"substantivos"** (entidades centrais compartilhadas entre sistemas) | **muitas linhas, muitas colunas, poucas tabelas**; muda mais rápido que referência; muito compartilhado **dentro** da empresa | clientes, produtos, fornecedores, funcionários, promotores, juízes, alunos |
| <mark>**Dados de Referência** (*Reference Data*)</mark> | **domínios/códigos** para classificar/categorizar outros dados ou ligar a padrões externos | **poucas linhas, poucas colunas, muitas tabelas**; **menos volátil** (muda lentamente); compartilhado **dentro e entre** empresas | UF/Estados, ISO 3166 (países), status de pedido, tipos de processo, CNAE/NAICS |
| **Dados Transacionais** | **"verbos"** (eventos/atividades em um instante) | altíssimo volume; volátil na criação e **histórico/não volátil** após concluído; depende de mestres e referência | vendas, depósitos, entregas, chamadas telefônicas, faturas |

- **Resolução de Entidades (MDM)** *(p. 56)*: identifica se registros de sistemas distintos representam a mesma entidade do mundo real via **matching** (**determinístico** = regras exatas; **probabilístico** = pesos/similaridade estatística), consolida por **merging** em um registro único — o <mark>**Golden Record** (*Trusted Source*)</mark> — e mantém histórico para **unmerge** em caso de falso positivo.
- **System of Record (SOR) × System of Reference** *(p. 57)*:
  - **System of Record (SOR):** sistema autoritativo <mark style="background:#fff88f">onde o dado **nasce**</mark> (é criado, capturado e mantido operacionalmente — ex.: ERP para funcionários, CRM para clientes).
  - **System of Reference:** sistema autoritativo onde os consumidores **consultam** dados consolidados e confiáveis, <mark style="background:rgba(255,0,0,0.25)">mesmo sem originá-los</mark> (ex.: plataformas MDM, Data Warehouses, hubs de dados).
- **Gestão de Hierarquias (Afiliação) e Stewardship em MDM** *(p. 57–58)*: <mark style="background:#fff88f">afiliações são mais flexíveis que pai-filho rígido</mark>; **Data Stewards** atuam manualmente em falsos positivos/negativos da resolução de entidades e reconciliam definições corporativas.

> [!tip]- Lupa: Dados Mestres × Dados de Referência × Metadados e SOR × System of Reference
> **A ideia em uma frase:** **Mestres** são <mark style="background:#fff88f">os cadastros centrais (*quem/o quê*)</mark>, **Referência** são as tabelas de domínio/códigos que classificam os mestres, e **Metadados** descrevem a estrutura/contexto (nunca são o dado de cliente).
>
> **O passo a passo:**
> 1. Vários sistemas têm tabelas duplicadas de *promotor, juiz, funcionário, aluno, UF, tipo de processo* → área de **Dados Mestres e de Referência** (MPU 2025, TJ-MS 2024, TCE-PA 2024).
> 2. Onde o dado mora:
>
> ```text
> criado/mantido na operação
>   └─ System of Record (SOR)
>
> consolidado para consulta
>   └─ System of Reference (MDM/DW)
> ```
>
> **Golden Record** nasce da **resolução de entidades** (matching + merging), com possibilidade de **unmerge**.
>
> **O erro clássico:**
> - chamar cadastro de *clientes* de "dado de referência" (<mark style="background:rgba(255,0,0,0.25)">é **Dado Mestre**</mark>);
> - atribuir a criação de visão única de entidades cadastrais à área de *Metadados* ou *Integração*.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 11)
> - FGV, MPU 2025 → unificar cadastros repetidos entre sistemas (`PROMOTOR, JUIZ, ESTADO, FUNCIONÁRIO`) com versão mais precisa e oportuna: **Dados Mestres e de Referência** (gab. D) (GD, p. 134–135).
> - FGV, TJ-MS 2024 → integrar sistemas começando por dados comuns (`Analistas Judiciários, Estados da Federação, Tipos de Processos`): **dados mestre e referência** (gab. D) (GD, p. 141–142).
> - FGV, TCE-PA 2024 → área do DMBOK que faz reconciliação e manutenção contínuas de dados críticos compartilhados: **Referência e Dados Mestres** (gab. C) (GD, p. 143–144).
> - FGV, TCU 2021 → resolver aluno repetido em 6 sistemas com erros de digitação via plataforma de **gestão de dados mestre (MDM)** (⚠️ **divergência no PDF**, p. 154–155: gabarito do sistema marca **C** [atualizar sistemas de origem], mas comentário do professor marca **A** [nova fonte para BI]; conferir gabarito definitivo se revisar).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#4 Governança de Dados: papéis, políticas, accountability, stewardship e alinhamento estratégico.]]: o *Data Steward* faz a mediação manual de falsos positivos/negativos no MDM.

### Metadados, Linhagem, Arquitetura e demais áreas do DMBOK
- [ ] status [dom:: 0] [peso:: 2]

- **DAMA Wheel** *(Estratégia RFB · Governança de Dados, p. 29–33)*: coloca a <mark style="background:#fff88f">**Governança de Dados** no centro</mark>, orientando as <span class="g-num">**10 áreas**</span> especializadas ao redor (total: 11 áreas de conhecimento do DMBOK2).
- **Gestão de Metadados** *(p. 60–64, 146–147)*: "dados sobre dados".
  - **Três tipos:** **Negócio** (definições, regras de negócio/qualidade, glossários, stewardship), **Técnicos** (nomes de tabelas/colunas, modelos físicos, permissões, mapeamentos ETL) e **Operacionais** (logs de execução, histórico de cargas, erros, backups, padrões de acesso). ⚠️ **Pegadinha:** um valor de evento (ex.: *duração de uma chamada telefônica*) <mark style="background:rgba(255,0,0,0.25)">é **dado transacional**, **não** metadado</mark> (TCE-PA 2024).
  - **Repositórios:** **Centralizado** (<mark style="background:#fff88f">alta disponibilidade, mas exige sincronização</mark>), **Distribuído** (sempre atualizado direto na fonte, mas depende da disponibilidade dela e <mark style="background:#fff88f">não guarda anotações manuais</mark>) e **Híbrido** (críticos/manuais no central + operacionais dinâmicos direto da fonte).
  - <mark>**Linhagem de Dados (*Data Lineage*)**</mark>: rastreia o caminho do dado da origem (*SOR*), passando pelas transformações, até o destino (conexão entre ferramentas = *stitching*); útil na **elucidação de erros, mudanças de processos e migrações de sistemas** (CGE-PB 2024). Dois focos: **negócio** (do relatório de volta à fonte) e **técnico** (da fonte para frente → **análise de impacto**).
  - **Glossário de Negócios × Dicionário de Dados:** glossário alinha terminologia/conceitos de negócio; <mark style="background:#fff88f">dicionário é técnico</mark>. Padrão de registro de metadados: **ISO/IEC 11179**.
- **Arquitetura de Dados** *(p. 33–36, 151)*: <mark style="background:#fff88f">define e planeja a gestão de ativos de dados</mark> alinhada à estratégia organizacional (TJ-RR 2024). Componentes: **Framework de Zachman** (matriz 6×6: *O quê, Como, Onde, Quem, Quando, Porquê* × 6 perspectivas), **EDM** (*Enterprise Data Model* — *blueprint* conceitual/lógico corporativo), **Fluxos de Dados** (matrizes CRUD e diagramas), **Cadeia de Valor** (estabilizar mestres independentes antes de transacionais dependentes) e **Roadmap** (horizonte de <span class="g-prazo">**3 a 5 anos**</span>, *As-Is* → *To-Be*).
- **Complementos das demais áreas de conhecimento (baixa incidência)** *(p. 36–52)*:
  - **Modelagem:** **Engenharia Reversa** <mark style="background:#fff88f">parte do banco físico</mark> (`PDM → LDM → CDM`) para documentar legados; controle de qualidade exige **revisão por pares (*peer review*)** (p. 39).
  - **Armazenamento e Operações:** **DBA** é o custodiante técnico das alterações; **Arquivamento** <mark style="background:#fff88f">move dados inativos para mídia mais barata</mark> (restaurável) × **Expurgo (*Purging*)** é <mark style="background:#fff88f">remoção completa e irrecuperável</mark> após o prazo legal (p. 40–42).
  - **Segurança de Dados:** **4 A's** (*Acesso, Autenticação, Autorização, Auditoria*); **5 níveis de confidencialidade** (*Público, Uso Interno, Confidencial, Confidencial Restrito, Confidencial Registrado*) + categorias regulatórias (**PII**, **PHI**, PCI-DSS — cumulativas); **Mascaramento persistente** (<mark style="background:#fff88f">altera permanentemente para teste</mark>) × **dinâmico** (<mark style="background:#fff88f">ofusca em tempo real na tela</mark>); **Anonimização de identificadores** (remove/hash de nome/CPF) × **de atributos** (generaliza/perturba *quasi-identificadores* contra cruzamento indireto) (p. 43–45).
  - **Integração e Interoperabilidade** *(nova no DMBOK2, 2017)*: latência **Batch** (alta), **Near-Real-Time/Eventos** (assíncrona via ESB) e **Tempo Real** (síncrona); interação **Ponto-a-Ponto** (<mark style="background:#fff88f">interfaces crescem quadraticamente</mark> `n²`) × **Hub-and-Spoke / ESB**; **Orquestração**; **CDC (*Change Data Capture*)** <mark style="background:#fff88f">move apenas *deltas*</mark> (baseado em dados/timestamps ou baseado em **logs**, menos invasivo e captura exclusões) (p. 46–48).
  - **Gestão de Conteúdo e Documento:** registros provam ações e <mark style="background:#fff88f">não podem ser alterados no prazo legal</mark>; **Taxonomias** e vocabulários controlados; **E-Discovery** (busca de ESI em litígios via modelo **EDRM**, *Legal Hold* e *Data Map*); metadados de conteúdo (**descritivos, estruturais e administrativos**); **Pirâmide Documental** (Leis/Regulamentos → Políticas/Padrões → Processos/Procedimentos → Instruções de Trabalho → Registros) (p. 48–52).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 11)
> - FGV, CGE-PB 2024 → aspecto da GD útil na elucidação de erros, mudanças nos processos e migrações de sistemas: **Linhagem de dados** (gab. B) (GD, p. 62–63, 140).
> - FGV, TCE-PA 2024 → **não** é metadado (é dado transacional): **duração de uma chamada telefônica** (regras, conexões, logs de execução e estruturas lógicas/físicas são metadados) (gab. C) (GD, p. 146–147).
> - FGV, TJ-RR 2024 → área do DMBOK que aborda definição e planejamento para gestão dos ativos de dados alinhados à estratégia organizacional: **Arquitetura de Dados** (gab. C) (GD, p. 151).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#-  3 Ciclo de Vida dos Dados: coleta, armazenamento, processamento, compartilhamento, retenção e descarte.]]: retenção, arquivamento e descarte (ILM) complementados por Armazenamento e Operações.
> - [[P2 - Fluência de Dados BD#NoSQL]]: detalha ACID, BASE e Teorema CAP (citados em Armazenamento e Operações, p. 41).

# Bloco B: Data mining, CSV, XML, JSON, CRISP-DM
 **Ténicas de Pré-Processamento:**

**Limpeza dos Dados –** Preenche valores faltantes, suaviza dados ruidosos, identifica ou remove “outliers” e resolve inconsistências.
**Integração –** Dados de origens diferentes devem ser integrados. <mark style="background:rgba(240, 200, 0, 0.2)">Resolver conflitos e redundância</mark>
**Transformação –** Normalização e agregação dos dados.
**Redução -** Tenta reduzir o volume de dados sem provocar grandes alterações no resultado. Compressão de atributos e redução do número de dados.
<mark style="background:rgba(240, 200, 0, 0.2)">Discretização</mark> – Faz parte do processo de redução, mas tem papel importante, especialmente com dados numéricos. <font color="#ff0000">Visa estabelecer valores discretos para variáveis contínuas.</font>

## - Análise Exploratória de Dados (AED) — variáveis qualitativas e quantitativas
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-12

Na classificação de variáveis em AED, os valores não numéricos são **qualitativos**, subdivididos em:

- **nominais** — categorias sem ordem (ex.: raça, cor);
- **ordinais** — categorias com ordem (ex.: tamanho de roupa, classe social).

⚠️ **Discreta não é subtipo de qualitativa** — é classificação de variável **quantitativa** (valores inteiros e contáveis). O erro clássico de banca troca "nominal" por "discreta" dentro da árvore de variáveis qualitativas.

## Data Mining: fases do KDD (Knowledge Discovery in Databases)
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**A ideia em uma frase:** KDD é o processo inteiro de descobrir conhecimento nos dados; <mark style="background:#fff88f">a mineração é só uma das fases</mark>, a que encontra os padrões.

Processo de descoberta de conhecimento em bancos de dados (Navathe), em seis fases:

1. Seleção de dados — escolha de itens ou categorias específicas.
2. Limpeza de dados — correção de dados e tratamento de valores nulos.
3. Enriquecimento — adição de novas informações a partir de fontes externas, integração de dados de origens diferentes ou aplicação de regras de negócio, para melhorar qualidade e relevância dos dados.
4. Transformação/codificação de dados — agregação, discretização ou redução de dimensionalidade.
5. Mineração de dados — <mark class="prova" style="background:rgba(0,170,170,0.28)">identificação de padrões e relacionamentos</mark> (agrupamento, regressão, classificação, associação etc.).
6. Relatório e exibição da informação descoberta — resultados apresentados em listas, gráficos, tabelas etc.

As <mark style="background:rgba(255,0,0,0.25)">quatro primeiras fases</mark> compõem o pré-processamento.

⚠️ Não confundir enriquecimento com fases vizinhas: seleção de amostras pertence à fase de seleção; deduplicação de registros pertence à limpeza; integração de bases diferentes é combinar dados de fontes distintas numa única base; tratamento de valores nulos é técnica de limpeza — nenhuma dessas é enriquecimento.

**Complementos do Estratégia** *(Estratégia, Mineração de Dados – Básico, p. 4-25, 79-84)*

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

| Tipo de dado | Característica |
| --- | --- |
| **Estruturado** | campos fixos (tabela, planilha, banco); depende de um modelo de dados |
| **Semiestruturado** | sem estrutura completa; usa marcadores (*tags*), mas sem rigidez |
| **Não estruturado** | sem modelo de dados; difícil de indexar (imagens, vídeos, sons, textos livres) |

**Definição e tarefas** *(Estratégia RFB · Mineração de Dados, p. 74 e 85–95)*: mineração é o conjunto de processos e técnicas para explorar de forma **automática ou semiautomática** grandes volumes de dados brutos e descobrir informações implícitas, padrões e regras de forma **não trivial**.

| Tarefa | Supervisão | O que faz |
| --- | --- | --- |
| **Classificação** | supervisionada | atribui categorias predefinidas a partir de dados rotulados |
| **Regressão (estimação)** | supervisionada | prevê valores numéricos contínuos |
| **Agrupamento (clusterização, segmentação)** | não supervisionada | junta os semelhantes e separa os diferentes |
| **Regras de associação** | não supervisionada | relações frequentes entre itens (antecedente → consequente) |
| **Detecção de anomalias** | — | instâncias que se desviam do esperado (fraude, erro) |

⚠️ Nas listas da FGV, **tarefa** (classificação, associação, agrupamento, regressão) não é o mesmo que **algoritmo** (árvore de decisão, k-NN, k-médias, redes neurais); seleção, limpeza, codificação e enriquecimento são **pré-processamento**, não mineração.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 18)
> - **FGV, Nova Iguaçu 2024 (Analista Tributário) → agrupamento divide elementos similares num grupo e distintos em grupos diferentes; erradas: classificação não supervisionada; confiança = % de transações com R ∪ S (isso é suporte) (gab. D) (p. 108).**
> - FGV, STN 2024 → só técnicas de mineração: associação, agrupamento e regressão (gab. A) (p. 112).
> - FGV, TJ-RR 2024 → só tarefas: classificação e análise de associação (gab. B) (p. 106).
> - FGV, TCE-PA 2024 → tarefa da etapa de mineração: descoberta de associações; seleção, limpeza, codificação e enriquecimento são pré-processamento (gab. D) (p. 110).
> - FGV, TCE-PI 2025 → certas II (consumidores similares = segmentação) e III (classificação é supervisionada); errada I (coocorrência de colunas não é detecção de discrepantes) (gab. D) (p. 101).
> - FGV, TCE-PI 2025 → navegar automaticamente por páginas web e extrair informações = raspagem de dados (gab. C) (p. 102).
> - FGV, CVM 2024 → gerar vetores (word2vec) a partir dos textos é a fase de transformação do KDD (gab. D) (p. 104).
> - FGV, TCE-SP 2023 → identificar anomalias e fraudes nos dados já preparados = fase de mineração de dados do KDD (gab. B) (p. 115).
> - FGV, TRF-1 2024 → descobrir padrões para estimar eventos futuros = data mining (gab. A) (p. 109).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE · Q70 (gab. A · preliminar) e IBAM 2026 · Guarulhos · Q28 (gab. E · preliminar)
> **Trecho usado:** "Mineração de dados — identificação de padrões e relacionamentos (agrupamento, regressão, classificação, associação etc.)."
> **Q70 (SEFAZ-CE, 2026) — como cobrou:** conceito — a certa é "(A) a identificação de grupos de contribuintes… por técnicas de agrupamento, enquanto tendências e projeções… por métodos estatísticos e modelos aplicados a séries históricas"; as erradas invertem agrupamento e projeção (C e D), exigem classificação supervisionada (B) ou dispensam métodos estatísticos (E)
> **Q28 (Guarulhos, 2026) — como cobrou:** conceito — V/F: o item diz que a mineração "consiste na transferência de grandes volumes de dados brutos entre repositórios, sem a aplicação de algoritmos de descoberta de padrões" e é falso; a certa é "(E) V, F, V, F" (no PDF as alternativas C e E repetem essa sequência).
> **Lastro:** Q70: PDF p. 21 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Específicos)#Q70]] · Q28: PDF p. 11 · Q28

> [!tip]- Lupa de prova: Mineração de dados: o que ela faz
> **O padrão:** a prova descreve a mineração com o oposto da fase 5 do KDD, tirando dela a descoberta de padrões. (padrão de 1 prova, não confirmado) A FCC 2026 SEFAZ-CE Q70 cobrou o agrupamento (clusterização) de contribuintes em contraste com projeções e tendências.
>
> **A armadilha:** "transferência de grandes volumes de dados brutos entre repositórios, sem a aplicação de algoritmos de descoberta de padrões". A fase 5 é identificação de padrões e relacionamentos.
>
> **Como resolver:**
> - Na nota, mineração é a fase 5 e <mark style="background:#fff88f">identifica padrões e relacionamentos</mark> (agrupamento, regressão, classificação, associação).
> - Mover dados entre repositórios <mark style="background:rgba(255,0,0,0.25)">não é mineração</mark>.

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
> **A ideia em uma frase:** cada fase do CRISP-DM responde a uma pergunta diferente sobre o projeto, e <mark style="background:#fff88f">a banca troca a pergunta de lugar</mark>.
>
> **O passo a passo:**
>
> ```text
> 1. Business Understanding
>    qual é o objetivo do negócio?
> 2. Data Understanding
>    que dados existem e com que qualidade?
> 3. Data Preparation
>    como deixá-los prontos para o modelo?
> 4. Modeling
>    qual técnica e qual validação?
> 5. Evaluation
>    o desempenho serve ao negócio?
> 6. Deployment
>    como pôr em uso e acompanhar?
> ```
>
> Na questão do bizu, "integrar score, monitorar e recalibrar" é Deployment.
>
> **O erro clássico:**
> - pôr a seleção de técnicas em Data Preparation (<mark style="background:rgba(255,0,0,0.25)">é Modeling</mark>);
> - mapear fontes e qualidade em Data Preparation (<mark style="background:rgba(255,0,0,0.25)">é Data Understanding</mark>);
> - inverter Evaluation e Deployment.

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

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 18)
> - **FGV, SEFAZ-AM 2022 → a 3ª fase do CRISP-DM é a preparação de dados (gab. E) (p. 117).**
> - **FGV, SEFAZ-AM 2022 → lacunas: compreensão dos dados – preparação dos dados – avaliação (gab. D) (p. 120); é a Q29 da Prova II já citada acima.**
> - FGV, TCE-PI 2025 → agregar as tabelas num único banco para a ferramenta de mineração = preparação dos dados (gab. E) (p. 97).
> - FGV, TCE-PA 2024 → só a III certa: na preparação pode haver construção de novos atributos; erradas: compreensão vem **antes** da preparação; não há fase "Mineração de Dados" (gab. B) (p. 111).
> - FGV, Câmara dos Deputados 2023 → a definição do problema ocorre no *business understanding* (gab. E) (p. 114).

## Ciência de dados: análises, processo e papéis
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

**Ciência de dados** é o campo interdisciplinar que usa métodos científicos, processos, algoritmos e sistemas para extrair conhecimento de dados **estruturados e não estruturados**, com técnicas da matemática, da estatística e da ciência da computação. A ideia vem de John Tukey (1962, "análise de dados"); Peter Naur propôs o termo "ciência de dados" em 1974, e ganhou força com o Big Data *(Estratégia RFB · Ciência de Dados, p. 3)*. O PDF marca incidência baixa em prova.

Desafios listados: dados ausentes ou incompletos, erros e inconsistências, volume (Big Data), velocidade, seleção de modelos, **interpretabilidade** (redes profundas são difíceis de explicar), viés nos dados e justiça e ética (p. 6).

| Análise | Pergunta | Técnicas do PDF |
| --- | --- | --- |
| **Descritiva** | o que aconteceu ou está acontecendo | gráficos, tabelas, narrativas |
| **Diagnóstica** | <mark>por que</mark> aconteceu | drill-down, descoberta de dados, mineração, correlações |
| **Preditiva** | o que provavelmente vai acontecer | machine learning, previsão, modelagem preditiva |
| **Prescritiva** | <mark>o que fazer</mark>: recomenda o melhor plano de ação | simulação, processamento de eventos complexos, redes neurais, recomendação |

*(p. 9–10)*

**Processo de ciência de dados** (começa por um problema de negócio): **coleta** → **limpeza** (padronizar formatos, tratar ausentes, corrigir erros, remover atípicos) → **exploração** (estatística descritiva e visualização) → **modelagem** (machine learning: associação, classificação, clustering; testar e ajustar) → **interpretação dos resultados** (diagramas e tabelas para as partes interessadas) (p. 11).

| Papel | O que faz |
| --- | --- |
| **Analista de dados** | dá sentido aos dados existentes; análises de rotina e relatórios |
| **Cientista de dados** | cria métodos e ferramentas para processar dados; treina modelos preditivos |
| **Analista de negócios** | concilia negócio e TI; usa a saída do cientista para contar a história à empresa |
| **Engenheiro de dados** | constrói e mantém os sistemas, os pipelines e o ETL que dão acesso aos dados |
| **Engenheiro de machine learning** | especialista em computação, algoritmos e código de ML |

*(p. 15–16)* A análise de dados é um **subconjunto** da ciência de dados (p. 15).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#CRISP-DM: as seis fases]]: outro modelo de processo para o mesmo ciclo, do entendimento do negócio à implantação.
> - [[P2 - Fluência de Dados CD#Engenheiro de dados × cientista de dados]]: a mesma divisão de papéis, vista pela governança.

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q56 (gab. C · oficial, definitivo)
> **Trecho usado:** — (sem frase decisiva destacada; ver a prova resolvida)
> **Como cobrou:** Linguagens para Ciência de Dados — Python e R — Trocar `pandas` (manipulação de dados em Python) por `Scikit-learn` (machine learning); a certa é "(C) V – V – F."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q56]]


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
> **A ideia:** os dois reduzem variações de uma palavra a uma forma comum. <mark style="background:#fff88f">O stemming **corta**; a lematização **consulta a gramática**</mark>.
>
> | | Stemming | Lematização |
> | --- | --- | --- |
> | Como faz | aplica regras de corte | leva em conta a classe gramatical |
> | O que sai | um radical, que pode não ser palavra | a forma de dicionário |
> | "estudando", "estudou", "estudos" | algo como "estud" | "estudar" ou "estudo" |
>
> A última linha é exemplo ilustrativo (sem lastro).
>
> **Erro clássico:** dizer que o stemming considera o contexto linguístico. <mark style="background:rgba(255,0,0,0.25)">É a lematização que considera</mark>.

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

- Em JSON, quando há múltiplos valores para uma mesma chave, eles devem ser <mark style="background:#fff88f">representados como um array</mark> entre colchetes `[ ]`: `"telefones": ["(71) 98765-8976", "(71) 98756-4678"]`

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
    - No contexto do problema: Se a quantidade de fertilizante (X) for zero, a produção esperada (Y) é de <span class="g-num">**30 sacas/ha**</span>. A afirmação do item está correta quanto a este ponto.
        
2. **O Coeficiente Angular (Inclinação): 0,8**
    - Representa a taxa de variação de Y em relação a uma unidade de X. Ou seja, para cada 1 kg de fertilizante, a produção aumenta em 0,8 saca.
    - O item propõe um aumento de **10 kg** de fertilizante. Para calcular o impacto, multiplicamos a variação de X pelo coeficiente angular:
        10 kg×0,8 saca/kg=8 sacas
    - Portanto, espera-se um aumento de **8 sacas** na produção. A afirmação também está correta neste ponto


## Aprendizado de máquina: tipos de aprendizado e tipos de problema
- [ ] status [dom:: 1] [peso:: 3] [prova:: 5]

**A ideia em uma frase:** o aprendizado de máquina tira padrões dos dados, e <mark style="background:#fff88f">ter ou não ter rótulo</mark> separa o supervisionado do não supervisionado.

**Machine Learning** permite que sistemas aprendam padrões a partir de dados para realizar **previsões, classificações ou agrupamentos** sem que todas as regras sejam explicitamente programadas (Bizu Guruja, Fluência de Dados, 07/10/2026, p. 3).

| Aprendizado | Característica |
| --- | --- |
| **Supervisionado** | Treina com exemplos **rotulados**, como classificação e regressão. |
| **Não supervisionado** | Busca estruturas e agrupamentos **sem rótulos** prévios. |
| **Por reforço** | O agente aprende por interação com o ambiente, por **recompensas e penalidades** (pp. 3-4). |

**Dois paradigmas além dos três clássicos** *(TI Descomplicada · Machine Learning, p. 20–24)*

| Aprendizado | Rótulo | Palavra-chave |
| --- | --- | --- |
| <mark>**Semissupervisionado**</mark> | **poucos** exemplos rotulados e **muitos** sem rótulo | propagação de rótulos, pseudorrótulos |
| <mark>**Autossupervisionado**</mark> | nenhum rótulo humano; o alvo sai do **próprio dado** | tarefa pretextual; pré-treino em larga escala, depois ajuste fino |

Pseudorrótulo, em ordem: treina com os rotulados → prevê os sem rótulo → incorpora só as previsões de alta confiança → treina de novo (p. 20). O **não supervisionado** busca estrutura, sem alvo; o **autossupervisionado cria** um alvo (p. 23).

> [!example]- Cobrado em prova (FGV, TI Descomplicada · Machine Learning; gabarito impresso no PDF)
> - **FGV, TJ-RJ 2026 → algoritmos de propagação de rótulos: aprendizado semissupervisionado; *clustering* sem rótulo de saída: não supervisionado (gab. D) (p. 21–22).**

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Transfer learning]]: o pré-treino autossupervisionado é o ponto de partida que se reaproveita.

| Problema | Saída | Exemplo do bizu |
| --- | --- | --- |
| **Classificação** | Categoria ou classe | Regular, médio risco, alto risco |
| **Regressão** | <mark style="background:rgba(255,0,0,0.25)">Valor numérico contínuo</mark> | Estimar arrecadação futura |
| **Clusterização** | Grupos formados por similaridade, <mark style="background:rgba(255,0,0,0.25)">sem rótulos prévios</mark> | Segmentar contribuintes (p. 4) |

Mnemônico do bizu: <mark style="background:#fff88f">TEM RÓTULO → supervisionado. NÃO TEM RÓTULO → não supervisionado. RECOMPENSA/PENALIDADE → reforço</mark> (p. 4).

**Complementos do curso RFB** *(Estratégia RFB · ML, p. 147–155)*

- Machine learning é o subcampo da IA que dá ao computador a habilidade de **aprender sem ser explicitamente programado**. Difere da programação tradicional porque <mark>parte do resultado para chegar às regras</mark>, e não o contrário (p. 147).
- <mark>A etapa de treinamento é mais custosa; a de inferência, menos custosa</mark> (p. 147).
- Termos que a banca troca (p. 147):

| Termo | O que é | Exemplo do PDF |
| --- | --- | --- |
| **Tarefa** | o que se quer produzir | classificar um documento em três categorias |
| **Técnica** | procedimento que melhora o resultado | regularização (contra overfitting); hold-out (medir generalização) |
| **Algoritmo** | a "fórmula" que relaciona as variáveis independentes à dependente | regressão linear, árvores de decisão |
| **Modelo (treinado)** | o algoritmo instanciado e treinado, que transforma uma observação em previsão | — |

- <mark class="prova" style="background:rgba(0,170,170,0.28)">**Regressão linear** prevê valor contínuo ajustando uma reta (ou hiperplano) e minimizando o erro quadrático médio</mark>. A <mark>**regressão logística** é de classificação</mark>: aplica a sigmoide e devolve a probabilidade, entre 0 e 1, de a observação ser de uma classe (p. 155).
- No **por reforço**, o agente aprende uma **política** que maximiza o retorno acumulado, por tentativa e erro, <mark style="background:rgba(255,0,0,0.25)">sem rótulo indicando a ação certa</mark> (p. 149).

> [!tip]- Lupa: o dado decide o tipo
> **A ideia em uma frase:** o tipo de aprendizado depende de <mark style="background:#fff88f">o dado trazer ou não a resposta certa (o rótulo)</mark>. O tipo de problema depende de o que sai ser classe, número ou grupo.
>
> ```text
> Os exemplos têm rótulo?
> ├─ sim → SUPERVISIONADO
> │    ├─ sai uma classe → classificação
> │    │    regular, médio risco, alto risco
> │    └─ sai um número → regressão
> │         arrecadação futura
> └─ não, e o objetivo é formar grupos
>      de contribuintes
>      └─ NÃO SUPERVISIONADO → clusterização
>
> O agente aprende tentando e recebendo
> recompensa ou penalidade?
> └─ sim → REFORÇO
> ```
>
> **O erro clássico:**
> - Chamar de regressão qualquer previsão: <mark style="background:rgba(255,0,0,0.25)">se a saída é uma categoria, é classificação</mark>.
> - Dizer que a clusterização usa rótulos prévios.

> [!example]- Lupa visual: regressão linear × logística × multinomial × ordinal
> Exemplo ilustrativo (sem lastro).
>
> - **Regressão logística, multinomial e ordinal classificam**; <mark style="background:#fff88f">só a linear devolve número</mark>.
> - "Sem ordenação" no enunciado é **multinomial**.
> - "Ordem natural" é **ordinal**.
>
> ![[regressao-logistica.svg]]

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q57 (gab. E · oficial)
> **Trecho usado:** "Regressão linear prevê valor contínuo ajustando uma reta (ou hiperplano) e minimizando o erro quadrático médio"
> **Como cobrou:** exceção — Regressão Linear é supervisionado (não agrupamento/clustering)
> **Lastro:** PDF p. 13 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q57]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q30 (gab. E · oficial)
> **Trecho usado:** "Mnemônico do bizu: TEM RÓTULO → supervisionado. NÃO TEM RÓTULO → não supervisionado. RECOMPENSA/PENALIDADE → reforço (p. 4)."
> **Como cobrou:** conceito — Aprendizado sem rótulos; a certa é "(E) não supervisionado."
> **Lastro:** PDF p. 7 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q30]]

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - FGV, TCE-PE 2025 → não supervisionado identifica padrões e estruturas **sem rótulos**; árvore de decisão e regressão logística são supervisionadas (gab. C) (IA, p. 197).
> - FGV, TCE-PE 2025 → supervisionado treina com entradas e **saídas esperadas** e prevê rótulos para dados novos (gab. B) (ML, p. 179–180).
> - FGV, Pref. Belo Horizonte 2024 → V–V–F: o por reforço não "prevê o resultado" a partir de rótulos (gab. D) (ML, p. 180–181).
> - FGV, TCE-GO 2024 → modelos supervisionados **requerem dados rotulados** (gab. C) (ML, p. 183).
> - FGV, SES-MT 2024 → classificação (categorias predefinidas), regressão linear (reta), gradient boosting (combina modelos fracos) e clustering (similaridade) (gab. C) (ML, p. 184).
> - FGV, SEDUC-SP 2024 → I, II e III corretas sobre os três tipos (gab. B) (ML, p. 188).
> - FGV, DPE-RO 2025 → só o III: o supervisionado aprende a partir de pares entrada–saída rotulados (gab. C) (ML, p. 189).
> - FGV, TCE-RR 2025 → V–V–V: classificação e regressão usam rótulos; o não supervisionado não tem variável-alvo (gab. A) (ML, p. 190).
> - FGV, DATAPREV 2024 → segmentar clientes sem rótulo é não supervisionado; o supervisionado aprende a função a partir de pares (gab. D) (ML, p. 193).
> - FGV, Pref. Vitória 2024 → **agrupamento** junta dados por similaridade sem classes prévias; **classificação** atribui classes já conhecidas (gab. A) (ML, p. 196).
> - **FGV, SEFAZ-AM 2022 (Técnico da Fazenda)** → dados sem rótulo e padrões ocultos por semelhança: **não supervisionado** (gab. E) (ML, p. 216).
> - FGV, TJ-RO 2021 → a área que melhora com a experiência a partir de dados de treinamento é o **machine learning**; motor de inferência de sistema especialista não aprende (gab. E) (ML, p. 215).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q66 (gab. C · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q23 (gab. D · preliminar)
> **Trecho usado:** "TEM RÓTULO → supervisionado. NÃO TEM RÓTULO → não supervisionado."
> **Q66 (SEFAZ-MT, Gerais) — como cobrou:** conceito — a certa é «(C) k-means»; k-NN, SVM, Random Forest e regressão logística são supervisionados
> **Q23 (SEFAZ-MT, Específicos) — como cobrou:** conceito — a certa é «(D) não supervisionado, com identificação de estruturas e agrupamentos sem variável-alvo definida»; (B), (C) e (E) falam em supervisionado
> **Lastro:** Q66: PDF p. 19 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q66]] · Q23: PDF p. 5 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q23]]

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q79 (Específicos)
> **Q79 (Específicos, gab. D · oficial, definitivo)**
> **Trecho usado:** "Não supervisionado | Busca estruturas e agrupamentos sem rótulos prévios. |"
> **Como cobrou:** conceito — a certa diz: "K-means clustering, pois agrupa empresas por similaridade sem necessidade de rótulos prévios, identificando padrões naturais nos dados declarados pelos contribuintes."
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q79]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] — a base de IA, com cadernos marcados como erro em 06/09, 11/09, 19/09 e 02/10.
> - [[P2 - Fluência de Dados CD#Detecção de Anomalias: tipos e classificação]] — o tema vizinho: outliers e anomalias.

## Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais
- [ ] status [dom:: 1] [peso:: 3] [prova:: 1]

**A ideia em uma frase:** classificar é <mark style="background:#fff88f">dizer a que classe uma observação pertence</mark>; cada algoritmo decide de um jeito: vizinhos, hiperplano, probabilidade ou camadas de neurônios.

| Algoritmo | Ideia |
| --- | --- |
| **KNN** (K-Nearest Neighbors) | Classifica a nova observação pelos **exemplos mais próximos**, segundo uma medida de distância. |
| **SVM** (Support Vector Machine) | Busca um **hiperplano** de separação entre classes, procurando **maximizar a margem** entre elas. |
| **Naive Bayes** | Classificador **probabilístico**, baseado no Teorema de Bayes, que assume **<mark style="background:rgba(255,0,0,0.25)">independência condicional</mark>** entre atributos dada a classe. |
| **Redes neurais** | Multicamadas, com camadas de **entrada, ocultas e saída**; em arquiteturas densamente conectadas, os neurônios de uma camada podem se conectar aos da seguinte (Bizu Guruja, Fluência de Dados, 07/10/2026, pp. 4-5). |

**Naive Bayes, em passos (p. 5):**
- *Treinamento:* <mark style="background:#fff88f">(1) estima as probabilidades das classes; (2) estima as probabilidades condicionais dos atributos</mark>.
- *Predição:* (3) calcula a probabilidade de cada classe para a nova entrada; <mark style="background:#fff88f">(4) escolhe a classe de maior probabilidade</mark>.

Mnemônicos do bizu: <mark style="background:#fff88f">KNN = VIZINHOS · SVM = HIPERPLANO · NAIVE BAYES = PROBABILIDADE</mark> (pp. 4, 11).

**KNN e SVM: os ajustes que a banca cobra** *(TI Descomplicada · Machine Learning, p. 53–54, 73–76 e 100)*

| | KNN | SVM |
| --- | --- | --- |
| Tarefas | classificação e regressão | classificação e regressão |
| Decide por | maioria entre os **K** vizinhos mais próximos | hiperplano de **maior margem** |
| Peça-chave | o valor de K e a distância (em geral, euclidiana) | **vetores de suporte**: os pontos mais próximos do hiperplano |
| *Overfitting* | <mark>**K muito baixo**</mark> | **kernel** complexo demais |
| *Underfitting* | <mark>**K muito alto**</mark> | — |
| Ponto fraco | sensível a ruído, *outliers* e <mark>**atributos irrelevantes**</mark> | dados não linearmente separáveis, que pedem kernel |

**Kernel:** função que leva os dados a um espaço de dimensão maior, onde é mais provável que um hiperplano os separe. Tipos: linear, polinomial, RBF e sigmoide (p. 74–76).

> [!tip]- Lupa: o K do KNN não é o K do K-Means
> **A ideia em uma frase:** no KNN, <mark style="background:#fff88f">K conta **vizinhos**</mark>; no K-Means, K conta **grupos**.
>
> **O passo a passo** *(FGV, TCU 2022, K = 3; p. 55–56, distâncias refeitas)*:
>
> ```text
> Classe A: (0,1)  (1,0)   (1,2)  (2,3)
> Classe B: (0,2)  (1,−1)  (2,2)  (−1,1)
>
> ponto    a distância 1 estão        vira
> (1,1)    (0,1), (1,0), (1,2)
>          todos A                  →  A
> (0,0)    (0,1), (1,0)
>          ambos A                  →  A
> (−1,2)   (−1,1), (0,2)
>          ambos B                  →  B
> ```
>
> No ponto (0,0), o terceiro vizinho é B, mas já há maioria de A. Gabarito: A, A, B (letra D).
>
> **O erro clássico:** achar que K maior é sempre melhor. K baixo segue o ruído; K alto apaga o padrão. E o KNN é <mark style="background:rgba(255,0,0,0.25)">**supervisionado**: os vizinhos já têm classe</mark>.

> [!example]- Cobrado em prova (TI Descomplicada · Machine Learning; gabarito impresso no PDF)
> - **FGV, SEFAZ-AM 2022 → KNN é aprendizado supervisionado (gab. C) (p. 99).**
> - FGV, MPE-SC 2022 → com mais atributos, relevantes e irrelevantes, a segunda classificação tende a ser diferente: o KNN é sensível a atributos não relevantes (gab. E) (p. 99–100).
> - FGV, TJ-RN 2023 → reta que separa duas classes, com a maior distância possível até o dado mais próximo de cada lado: SVM (gab. E) (p. 107–108).
> - Cesgranrio, IPEA 2024 → dados não linearmente separáveis, com kernel: SVM (gab. D) (p. 75–76); para evitar *overfitting* no SVM: kernel linear (gab. E) (p. 77).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Clusterização: K-Means, DBSCAN e SOM]]: o outro K, em aprendizado não supervisionado.

**Complementos do Estratégia: classificação × regressão** *(Estratégia, Mineração de Dados – Básico, p. 31-65, 89-93)*

- **Classificação** (supervisionada): atribui **categorias predefinidas** a novos registros a partir de dados rotulados (ex.: adimplente × inadimplente). Além de KNN, SVM e Naive Bayes, o PDF lista as **árvores de decisão** (mapeiam observações a conclusões por decisões lógicas) e as **florestas aleatórias** (<mark style="background:rgba(255,0,0,0.25)">*ensemble* de várias árvores para melhorar a classificação</mark>).
- **Regressão (estimação)**: prevê <mark style="background:#fff88f">**valores numéricos contínuos**</mark> (preço, lucro, temperatura). Algoritmos: regressão linear (Y = aX + b), polinomial (potências dos atributos, relações não lineares), SVR (SVM para valores contínuos, com margem de tolerância) e redes neurais.

| Aprendizado | Entrada | Saída | Exemplos |
| --- | --- | --- | --- |
| Supervisionado | dados rotulados | previsões ou classificações | spam, preço, diagnóstico |
| Não supervisionado | dados não rotulados | padrões, clusters, regras | segmentação de clientes, cesta de mercado |
| Por reforço | feedback e recompensas | ações que maximizam a recompensa | jogos, robôs, recomendação |

*(p. 89)*

> [!tip]- Lupa: três jeitos de decidir a classe
> **A ideia em uma frase:** KNN, SVM e Naive Bayes respondem à mesma pergunta por caminhos diferentes.
>
> ```text
> A que classe pertence esta observação?
> ├─ KNN: vizinhança
> │    olha quem está perto dela
> ├─ SVM: fronteira
> │    traça um hiperplano entre as classes,
> │    com a maior margem possível
> └─ Naive Bayes: probabilidade
>      ├─ treina: estima as probabilidades
>      │    das classes e dos atributos
>      └─ prediz: calcula a probabilidade de
>           cada classe e escolhe a maior
> ```
>
> **O erro clássico:**
> - Trocar o nome pela ideia (KNN com hiperplano, SVM com vizinhos).
> - Entender a independência do Naive Bayes como entre as classes: ela é <mark style="background:rgba(255,0,0,0.25)">entre os **atributos**, dada a classe</mark>.

> [!example]- Lupa visual: Naive Bayes × Random Forest
> Exemplo ilustrativo (sem lastro): números inventados.
>
> Random Forest não estava no cofre; entrou pelo comentário do TEC (ver [[Erradas/ERRO P2 - Fluência de Dados CD]]).
>
> ![[naive-bayes-vs-random-forest.svg]]

> [!example]- Lupa visual: SVM, rede densa × CNN e árvore de decisão
> **SVM:** escolhe a linha com a <mark style="background:#fff88f">**maior margem**</mark>. Só os vetores de suporte (contorno preto) seguram a fronteira.
> ![[svm-hiperplano.svg]]
>
> **Rede multicamadas:** "conectada a todos da camada anterior" <mark style="background:rgba(255,0,0,0.25)">vale só para a MLP densa</mark> (*fully connected*). CNN e outras não.
> ![[mlp-vs-cnn.svg]]
>
> **Árvore de decisão:** acíclica, com três peças:
> - raiz;
> - nós internos (testes): só eles dividem;
> - folhas (decisão).
>
> Exemplo ilustrativo (sem lastro): os testes da figura são inventados.
> ![[arvore-decisao.svg]]

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q71 (gab. B · oficial)
> **Trecho usado:** "Classificador probabilístico, baseado no Teorema de Bayes"
> **Como cobrou:** conceito — Naive Bayes: passos; a certa é "(B) Naive Bayes."
> **Lastro:** PDF p. 17 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q71]]

> [!tip]- Lupa de prova: Naive Bayes: passos
> **O padrão:** a FGV cobrou por conceito (padrão de 1 prova FGV, não confirmado). O heading já tinha caído em 0 prova(s) de outras bancas e tem 5 entrada(s) suas no caderno de erros.
>
> **A armadilha:** três sinais juntos apontam <mark style="background:#fff88f">**Naive Bayes**</mark>:
> - prioris por classe;
> - probabilidade de cada atributo dada a classe;
> - escolha da classe mais provável.
>
> K-Means é agrupamento; <mark style="background:rgba(255,0,0,0.25)">as regressões e o Random Forest não calculam essas probabilidades</mark>.
>
> **Como resolver:** volte ao trecho da nota: "Classificador probabilístico, baseado no Teorema de Bayes".

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#LSTM (Long Short-Term Memory)]] — outra arquitetura de rede neural (recorrente), para séries temporais.

### Árvore de decisão, bagging e Random Forest
- [ ] status [dom:: 0] [peso:: 1]

**A ideia em uma frase:** a árvore decide por perguntas em sequência e tende a **decorar** o treino; a floresta junta muitas árvores para errar menos.

**Árvore de decisão** *(TI Descomplicada · Machine Learning, p. 62–66)*: supervisionada, serve à **classificação e à regressão**. Raiz e nós internos fazem o teste, os ramos são os resultados e as folhas dão a predição. É simples e interpretável, mas tende ao <mark>**overfitting**</mark> e muda muito com pequenas mudanças no treino. Remédios: **poda** e *ensemble* (vários modelos juntos).

- **Entropia** mede a **impureza** do nó: nó puro (uma classe só) = **0**; classes igualmente divididas = máxima.
- **Ganho de informação** = entropia do pai − média das entropias dos filhos, ponderada pelo tamanho de cada um (o PDF diz só "média"). A árvore <mark style="background:#fff88f">escolhe a divisão de **maior ganho**</mark>.

| | ID3 | C4.5 | CART |
| --- | --- | --- | --- |
| Dados | só categóricos | categóricos e numéricos | categóricos e numéricos |
| Critério | ganho de informação (entropia) | razão de ganho | <mark>índice de **Gini**</mark> |
| Tarefa | classificação | classificação | classificação **e regressão** |
| Poda e ausentes | não | sim | sim |

**Bagging** (*bootstrap aggregating*) *(p. 67–69)*: treina modelos de forma **independente**, cada um numa amostra **com reposição**, e junta as respostas por <mark>**voto majoritário** (classificação) ou **média** (regressão)</mark>. A **Random Forest** é o bagging de árvores: menos overfitting, porém mais custo e menos interpretabilidade.

> [!tip]- Lupa: Random Forest × Naive Bayes × árvore
> **A ideia em uma frase:** a floresta **vota**, o Naive Bayes **calcula probabilidade**, a árvore sozinha **pergunta**.
>
> ```text
> O que o enunciado diz?
> ├─ "prioris por classe"
> │  "Teorema de Bayes"
> │  "independência entre atributos"
> │    └─ NAIVE BAYES
> ├─ "várias árvores"
> │  "amostras com reposição"
> │  "voto da maioria"
> │    └─ RANDOM FOREST
> └─ "raiz, nós e folhas"
>    "ganho de informação", "Gini"
>      └─ ÁRVORE DE DECISÃO
> ```
>
> **O erro clássico:**
> - Marcar Random Forest quando o enunciado descreve <mark style="background:rgba(255,0,0,0.25)">probabilidades por classe</mark> (RFB 2023, Q71).
> - Dizer que a floresta é tão interpretável quanto uma árvore.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · Machine Learning; gabarito impresso no PDF)
> - **FGV, CGE-PB 2024 → modelo simples e interpretável, que serve a base pequena: árvore de decisão (p. 97).**
> - FGV, CGU 2022 → qual árvore classifica os quatro pontos sem erro: aplique cada regra a cada ponto e conte os erros (gab. B, conta refeita) (p. 63–64).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Overfitting e underfitting]]: o problema que a poda e a floresta combatem.
> - [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]]: o *bootstrap* como forma de amostrar.

## Clusterização: K-Means, DBSCAN e SOM
- [ ] status [dom:: 2] [peso:: 3] [prova:: 4]

**A ideia em uma frase:** clusterizar é <mark style="background:#fff88f">formar grupos por semelhança, sem rótulo prévio</mark>; o que muda entre os algoritmos é o critério e a exigência ou não de informar o número de grupos.

| Algoritmo | Características |
| --- | --- |
| **K-Means** | <mark style="background:rgba(255,0,0,0.25)">Particiona os dados em **K** grupos</mark> e busca reduzir a dispersão intracluster; é **sensível a outliers** e exige definir **K previamente**. |
| **DBSCAN** | Agrupa por **densidade**, identifica **ruídos/outliers** e pode encontrar grupos de **formatos arbitrários**. |
| **SOM** | **Mapa auto-organizável**: rede neural não supervisionada, útil para organização e visualização, preservando relações topológicas (Bizu Guruja, Fluência de Dados, 07/10/2026, p. 5). |

Mnemônicos do bizu: <mark style="background:#fff88f">K-MEANS → precisa de K · DBSCAN → densidade + ruído + formatos arbitrários · SOM → mapa auto-organizável</mark> (pp. 5-6).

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

**Coeficiente Silhouette:** avalia a **coesão** (quão perto cada ponto está do próprio grupo) e a **separação** (quão longe está dos outros grupos) dos agrupamentos *(questão FGV, Câmara dos Deputados 2023, p. 113; o PDF não tem teoria própria)*.

> [!tip]- Lupa: três jeitos de formar grupos sem rótulo
> **A ideia em uma frase:** os três formam grupos <mark style="background:#fff88f">sem saber a resposta de antemão</mark>, e cada um parte de um critério: centros (K-Means), densidade (DBSCAN) ou mapa (SOM).
>
> ```text
> O que você tem ou quer?
> ├─ já sabe quantos grupos quer
> │    └─ K-MEANS
> │       precisa de K; outliers o desviam
> ├─ há ruído e grupos de forma irregular
> │    └─ DBSCAN
> │       agrupa por densidade e já marca
> │       o que é ruído
> └─ organizar e visualizar preservando
>    a vizinhança
>      └─ SOM
> ```
>
> **O erro clássico:**
> - Dizer que o K-Means detecta ruído (<mark style="background:rgba(255,0,0,0.25)">ele é sensível a outliers</mark>).
> - Dizer que o DBSCAN exige K.
> - Dizer que o SOM é supervisionado.

> [!tip]- Lupa: k-médias × k-medoides × DBSCAN × hierárquico
> **A ideia:** cada algoritmo responde de um jeito a duas perguntas: "preciso dizer quantos grupos quero?" e "o que acontece com um ponto muito fora da curva?".
>
> | Algoritmo | Exige **k**? | Diante de um outlier |
> | --- | --- | --- |
> | k-médias | sim | a média se desloca |
> | k-medoides | sim | o medoide, que é um ponto real, resiste |
> | DBSCAN | não | marca o ponto como ruído |
> | hierárquico | não | – |
>
> **Palavra que entrega o algoritmo:**
> - dendrograma → hierárquico;
> - ε e MinPts → DBSCAN;
> - probabilidade de pertencer a cada grupo → GMM ou fuzzy.
>
> **Erro clássico:** dizer que o k-médias é <mark style="background:rgba(255,0,0,0.25)">robusto a outliers</mark> ou que o DBSCAN <mark style="background:rgba(255,0,0,0.25)">exige definir o número de clusters</mark>.

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q57 (gab. E · oficial)
> **Trecho usado:** "probabilístico: os dados vêm de várias normais (média, covariância, coeficiente); pertencimento probabilístico"
> **Como cobrou:** exceção — Regressão Linear é supervisionado (não agrupamento/clustering)
> **Lastro:** PDF p. 13 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q57]]

> [!tip]- Lupa de prova: Separação supervisionado × não supervisionado (clustering)
> **O padrão:** ATRFB 2023 Q57, qual algoritmo não é de agrupamento. Esta regra só apareceu aqui até agora (padrão de 1 prova, não confirmado). O agrupamento, como tema, tem 4 provas.
>
> **A armadilha:** misturar a Regressão Linear (<mark style="background:rgba(255,0,0,0.25)">supervisionado, prevê valor contínuo</mark>) com os quatro de clustering.
>
> **Como resolver:**
>
> ```text
> SEM RÓTULO = agrupamento (clustering)
> ├─ K-Means
> ├─ K-Medoids
> ├─ DBSCAN
> └─ GMM
>
> SUPERVISIONADOS
> ├─ Regressão
> └─ Classificação
> ```
>
> Em uma linha: <mark style="background:#fff88f">agrupamento = sem rótulo</mark>.

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q33 (gab. D · oficial)
> **Trecho usado:** "## Clusterização: K-Means, DBSCAN e SOM"
> **Como cobrou:** conceito — Passos do K-Means; a certa é "(D) F – F – V."
> **Lastro:** PDF p. 8 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q33]]

> [!example]- Prova anterior: FGV 2021 · SEFAZ-ES (Específicos) · Q44 (gab. B · oficial)
> **Trecho usado:** "K-Means | Particiona os dados em K grupos e busca reduzir a dispersão intracluster; é sensível a outliers e exige definir K previamente."
> **Como cobrou:** conceito — Formar grupos sem rótulo; a certa é "(B) Algoritmos de clusterização."
> **Lastro:** PDF p. 13 · [[FGV 2021 - SEFAZ-ES - AFRE (Específicos)#Q44]]

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 18)
> - **FGV, SEFAZ-ES 2021 (Auditor Fiscal) → estabelecer faixas de faturamento para agrupar empresas por porte = algoritmos de clusterização (gab. B) (p. 122).**
> - FGV, Câmara dos Deputados 2023 → o Silhouette examina separação e coesão dos agrupamentos (gab. A) (p. 113).
> - FGV, Nova Iguaçu 2024 → agrupamento: similares no mesmo grupo, distintos em grupos diferentes (gab. D) (p. 108); detalhe em Data Mining.

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q21 (gab. C · preliminar)
> **Trecho usado:** "K-Means Particiona os dados em K grupos e busca reduzir a dispersão intracluster"
> **Como cobrou:** conceito — a certa é «(C) usar k-means++ e múltiplas inicializações, selecionando a solução com menor inércia»
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q21]]

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Detecção de Anomalias: tipos e classificação]] — o DBSCAN é um dos jeitos de apontar ruído e outliers.

## Detecção de Anomalias: tipos e classificação
- [x] status [dom:: 1] [peso:: 3] [prova:: 1] ✅ 2026-09-12

**A ideia em uma frase:** anomalia é o dado que <mark style="background:#fff88f">destoa do restante</mark>, sozinho, dentro de um contexto ou em conjunto.

Duas categorias de anomalias, por origem: <mark style="background:#fff88f">não intencionais</mark> (desvio da norma por erro ou ruído na coleta — sensor defeituoso, erro humano) e <mark style="background:#fff88f">intencionais</mark> (desvio por ação ou evento real, ex.: pico de vendas em época festiva).

Três subtipos, por escopo (podem ser intencionais ou não intencionais):
- **Pontuais** (outliers globais) — ponto individual muito fora do restante do conjunto. Ex.: saque bancário muito acima do padrão do usuário.
- **Contextuais** — não são outliers isolados, mas <mark style="background:#fff88f">destoam dentro de um contexto específico</mark> (hora do dia, local). Ex.: pico de consumo de energia ao meio-dia, quando a casa costuma estar vazia.
- **Coletivas** — um conjunto de instâncias que, juntas, destoam da norma, mesmo com <mark style="background:#fff88f">cada instância parecendo normal isoladamente</mark>. Ex.: aumento simultâneo de tráfego de rede vindo de vários IPs.

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova II) · Q34 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** conceito — Detecção de anomalias como classificação; a certa é "(D) classificação binária – falso negativo – falso positivo."
> **Lastro:** PDF p. 8 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q34]]

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - FGV, AgSUS 2025 → pontuais = valores discrepantes individuais; coletivas = grupos de dados; não intencionais = erro ou ruído; contextuais = dependem do contexto (gab. B, 2–4–1–3) (ML, p. 177–178).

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
> - *Variância* = quanto cada variável se espalha sozinha.
> - *Covariância* = como as variáveis se movem juntas.
>
> Exemplo ilustrativo (sem lastro): média do grupo 1,70 m e 70 kg, e altura e peso andam juntos.
>
> | Pessoa | Altura e peso | Estranho? |
> | --- | --- | --- |
> | A | 1,90 m, 90 kg | **Não**: alto e pesado combina. |
> | B | 1,50 m, 90 kg | **Sim**: baixo e pesado foge do padrão conjunto. |
>
> - **Distância euclidiana:** A e B ficam quase à mesma distância da média, porque olha cada variável separada.
> - **Mahalanobis:** A fica perto e B longe, porque desconta a relação entre as variáveis.
> - **Para a prova:** serve para <mark style="background:#fff88f">outliers **multivariados**</mark>, que só aparecem olhando as variáveis em conjunto; cada valor isolado pode parecer normal.
>
> ![[mahalanobis.svg]]
>
> **Modelos probabilísticos.** Ajusta-se um modelo (ex.: distribuição normal) e marca-se como suspeito o que ele considera muito improvável.
>
> **GMM (mistura de gaussianas), em figura:** modelo probabilístico que ajusta vários "sinos"; o que cai onde a densidade é quase zero é suspeito. O item da FGV (TCE-PI 2025) que diz "GMM só considera gaussianas" foi dado como verdadeiro pelo TEC, **sem fonte confirmada no cofre**.
>
> ![[gmm-outliers.svg]]
>
> **Transformações.** Aplicar uma função (ex.: logaritmo) para reduzir a influência de valores gigantes. Exemplo ilustrativo (sem lastro): rendas de 2 mil, 3 mil e 5 milhões; com o log, os 5 milhões deixam de dominar a escala.
>
> **Pegadinha:** dizer que transformar é "remover definitivamente" o outlier está errado. <mark style="background:rgba(255,0,0,0.25)">O outlier **continua nos dados**</mark>.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Detecção de Anomalias: tipos e classificação]] — as anomalias pontuais, contextuais e coletivas; aqui entram as técnicas e a regra de decidir pela causa. O quadro de transformação do Bloco A tem a linha "Remoção de Outliers".

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 18)
> - FGV, TJ-SE 2023 → para verificar anomalias que impediam resultados compreensíveis, a técnica é a detecção de outlier (gab. B) (p. 116).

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
>
> **Passo a passo:** exemplo ilustrativo (sem lastro), regra fralda → cerveja.
>
> ```text
> 100 transações
> └─ 20 têm fralda
>      └─ 10 têm fralda e cerveja
>
> SUPORTE     par / total de transações
>             10/100 = 10%
> CONFIANÇA   par / quem levou fralda
>             10/20  = 50%
> ```
>
> Na regra inversa (cerveja → fralda), o suporte é o mesmo, mas a confiança muda: <mark style="background:#fff88f">o denominador passa a ser quem levou cerveja</mark>.
>
> **Erro clássico:**
> - Usar o <mark style="background:rgba(255,0,0,0.25)">total de transações como denominador da confiança</mark>.
> - Achar que o FP-Growth gera candidatos como o Apriori.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]]: associação é uma das tarefas da fase de mineração.
> - [[ERRO P2 - Fluência de Dados CD]]: os erros de 07/10 (técnicas de mineração, árvore, bootstrap) são da mesma família de tarefas.

**Fórmula formal** *(Estratégia RFB · Mineração de Dados, p. 94; questão FGV, SEFAZ-AM 2022, p. 118)*: para X → Y, com X ∩ Y = Ø, **sup(X → Y) = sup(X ∪ Y)** (fração das transações com X e Y) e <mark>conf(X → Y) = sup(X ∪ Y) / sup(X)</mark>.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 18)
> - **FGV, SEFAZ-AM 2022 → definição formal da confiança: conf(X → Y) = sup(X ∪ Y) / sup(X) (gab. D) (p. 118).**
> - **FGV, SMF Cuiabá 2024 (Auditor Fiscal) → o Apriori é algoritmo iterativo de descoberta de regras de associação (gab. E) (p. 105).**
> - **FGV, Rio de Janeiro 2023 (Fiscal de Rendas) → padrões "MEI, nível A → 1 sócio, regular" com suporte e confiança = regras de associação (gab. D) (p. 117).**
> - FGV, MPU 2025 → {Roubo, Antecedentes, RJ, 2024} → {Pena > 5 anos} [suporte 50%, confiança 80%] = regras de associação (gab. E) (p. 103).
> - FGV, Macaé 2024 → descobrir padrões em dados categóricos sem rótulo de classe = Apriori (gab. D) (p. 107).
> - FGV, Manaus 2021 → algoritmo de regras de associação = Apriori (gab. A) (p. 119).
> - FGV, TJDFT 2022 → Cacau ⇒ Chia, suporte 50%, confiança 66,7% = regra de associação (gab. C) (p. 121).
> - FGV, Niterói 2018 → confiança de {cerveja → gelo} na amostra de dez compras = 0,5 (gab. C) (p. 123); a tabela está em imagem no PDF, conta não refeita.

## Overfitting e underfitting
- [ ] status [dom:: 1] [peso:: 3] [prova:: 3]

**A ideia em uma frase:** overfitting é o modelo que <mark style="background:#fff88f">decorou o treino e falha em dados novos</mark>; underfitting é o que já vai mal no próprio treino.

| Fenômeno | Comportamento | Treinamento | Dados novos |
| --- | --- | --- | --- |
| **Overfitting** | O modelo se ajusta **excessivamente** ao treinamento e perde capacidade de **generalização** | Muito bom | Piora significativamente |
| **Underfitting** | O modelo é simples ou insuficientemente ajustado e tem desempenho ruim **até no treinamento** | Ruim ou insuficiente | Também ruim (Bizu Guruja, Fluência de Dados, 07/10/2026, pp. 6, 12) |

⚠️ <mark style="background:#fff88f">Treino muito bom + teste significativamente pior → forte indício de OVERFITTING.</mark> Não olhe só o desempenho absoluto: compare **treino × dados novos** (p. 13).

**Data drift: o modelo que piora depois de pronto** *(TI Descomplicada · Tratamento de Dados, p. 19 e 80)*

| | O que muda |
| --- | --- |
| <mark>***Data drift***</mark> | a distribuição das **entradas** |
| ***Concept drift*** | a **relação** entre entrada e alvo |

Detecta-se acompanhando as métricas ou comparando distribuições; trata-se atualizando o modelo. ⚠️ **Não é overfitting:** no overfitting o **teste** já vai mal; no *drift*, o teste foi bom e a queda vem **em produção**.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · Tratamento de Dados; gabarito impresso no PDF)
> - FGV, CVM 2024 → 94% no teste e 72% em operação, com média e desvio dos dados diferentes: ***drifting*** (gab. B) (p. 80).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#CRISP-DM: as seis fases]]: o monitoramento fica na fase de implantação (*deployment*).

Mnemônico do bizu: **OVER = "decorou". UNDER = "nem aprendeu direito"** (pp. 6, 13).

**Trade-off viés-variância** (material 3.8, enviado pelo Pedro): todo modelo de ML enfrenta esse dilema.

- **Viés (bias):** erro por **suposições simplistas**. Modelo com alto viés é muito simples e **não captura a complexidade** dos dados.
- **Variância:** erro por <mark style="background:#fff88f">**excesso de complexidade**</mark>. Modelo com alta variância é sensível demais aos dados de treino e <mark style="background:rgba(255,0,0,0.25)">**não generaliza**</mark> para dados novos.
- **Os dois problemas:** viés alto leva a **underfitting**; variância alta leva a **overfitting**.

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

**Complementos do curso RFB** *(Estratégia RFB · ML, p. 164–169)*

- **Fontes de erro** de um modelo preditivo: <mark style="background:#fff88f">limitações intrínsecas</mark> (variável relevante indisponível ou impossível de medir; padrões verdadeiramente aleatórios) e <mark style="background:#fff88f">imperfeições externas</mark> (ruído, erro de medida, arredondamento, falha de registro, inconsistência) (p. 164).
- **Viés** = <mark style="background:#fff88f">diferença entre a previsão média e o valor correto</mark>, por suposições imprecisas; **variância** = sensibilidade do modelo a conjuntos de dados diferentes (p. 165).

| Combinação | Leitura do PDF |
| --- | --- |
| Baixo viés, baixa variância | ótima precisão e pouca variação em dados novos (o ideal) |
| Baixo viés, alta variância | bom no treino, varia muito em dados novos: <mark>overfitting</mark> |
| Alto viés, baixa variância | ruim no treino, varia pouco: <mark>underfitting</mark> |
| Alto viés, alta variância | ruim e instável |

*(p. 166)*
- A **validação cruzada** é a resposta técnica ao overfitting: o resultado é a <mark style="background:#fff88f">**média** das métricas de todas as rodadas</mark>, uma estimativa mais estável, útil com poucos dados. O **holdout** é rápido, mas instável em base pequena ou pouco representativa (p. 168–169).

> [!tip]- Lupa: os dois eixos do overfitting
> **A ideia em uma frase:** viés e variância descrevem o **erro do modelo**; treino e teste mostram **onde ele aparece**.
>
> | Treino e teste | Viés e variância | Diagnóstico |
> | --- | --- | --- |
> | treino ótimo, teste ruim | <mark style="background:#fff88f">**baixo viés + alta variância**</mark> | **overfitting**: decorou |
> | ruim nos dois | **alto viés + baixa variância** | **underfitting**: nem aprendeu |
> | bom nos dois | os dois baixos | **modelo ideal** |
>
> Exemplo ilustrativo (sem lastro), em acurácia:
> - 99% no treino e 70% no teste aponta overfitting;
> - 60% no treino e 58% no teste aponta underfitting.
>
> **O erro clássico:** marcar <mark style="background:rgba(255,0,0,0.25)">"baixa variância" para o overfitting</mark>, ou juntar alto viés com alta variância. A banca monta alternativas com um dos pares trocados (errei em 07/10, #3879019).

> [!tip]- Lupa: a comparação treino × novo
> **A ideia em uma frase:** um modelo vale <mark style="background:#fff88f">pelo que faz com dado que nunca viu</mark>, e não pelo que faz com o dado em que treinou.
>
> ```text
> Compare o desempenho no TREINO com o
> desempenho em DADOS NOVOS
> ├─ ótimo no treino e pior fora
> │    └─ OVERFITTING (decorou)
> └─ ruim já no treino
>      └─ UNDERFITTING (não aprendeu)
> ```
>
> Exemplo do bizu: AUC-ROC perto do acaso no teste, sozinha, não diz overfitting.
>
> **O erro clássico:** olhar só o desempenho absoluto e declarar overfitting por um mau resultado no teste, <mark style="background:rgba(255,0,0,0.25)">esquecendo de comparar com o treino</mark>.

> [!example]- Lupa visual: viés × variância nos mesmos pontos
> Mesmos dados, três modelos.
>
> O contexto (prever arrecadação mês a mês) é **exemplo ilustrativo (sem lastro)**.
>
> ![[vies-variancia.svg]]

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q61 (gab. C · oficial, definitivo)
> **Trecho usado:** — (sem frase decisiva destacada; ver a prova resolvida)
> **Como cobrou:** Machine Learning — Overfitting e regularização L1/L2 — Inverter o efeito de diminuir dados de treino ou aumentar complexidade (ambos pioram o overfitting); a certa é "(C) utilizar regularização, como L1 ou L2."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q61]]

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - FGV, DATAPREV 2024 → overfitting = bom desempenho no treino e baixo no teste (gab. A) (ML, p. 119).
> - FGV, CGE-PB 2024 (Auditor) → acerta no treino e erra muito no teste: **overfitting** (gab. B) (ML, p. 182).
> - FGV, EPE 2024 → alta precisão no treino e baixa em dados novos: overfitting, modelo excessivamente ajustado (gab. B) (ML, p. 187).
> - FGV, TCE-PI 2025 → I, II e III: underfitting é baixa capacidade já no treino; overfitting perde generalização (gab. E) (ML, p. 192).
> - FGV, TJ-MT 2024 → o modelo se ajusta excessivamente ao treino e piora em dados novos (gab. B) (ML, p. 198).
> - FGV, INPE 2024 → o modelo "decora" o treino e falha em dados novos: overfitting (gab. C) (ML, p. 211).
> - FGV, CGU 2021 (Auditor) → treino ótimo e teste péssimo: overfitting (gab. D) (ML, p. 217).
> - FGV, EPE 2024 → dividir em k partes, testar em uma e treinar nas k−1, repetir e tirar a média: **validação cruzada** (gab. C; k-NN é distrator) (ML, p. 212).
> - FGV, Câmara dos Deputados 2023 → o modelo de capacete associou calvície a capacete porque o treino **não tinha calvos sem capacete** em quantidade balanceada (gab. D) (ML, p. 213).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q67 (gab. D · preliminar) e FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q24 (gab. A · preliminar)
> **Trecho usado:** "Overfitting O modelo se ajusta excessivamente ao treinamento e perde capacidade de generalização Muito bom Piora significativamente"
> **Q67 (SEFAZ-MT, Gerais) — como cobrou:** conceito — a certa é «(D) overfitting, pois o modelo capturou ruído específico da base de treino»
> **Q24 (SEFAZ-MT, Específicos) — como cobrou:** conceito — a certa é «(A) overfitting, por adaptação excessiva ao conjunto de treinamento e baixa generalização»; (B), (C) e (D) trocam por underfitting
> **Lastro:** Q67: PDF p. 19 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q67]] · Q24: PDF p. 5 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q24]]

> [!example]- Prova anterior: questão comentada #3863445 (gab. A)
> **Trecho usado:** "Há overfitting quando o modelo se ajusta excessivamente aos dados de treinamento, apresentando desempenho elevado nesses dados, mas desempenho significativamente inferior em dados novos."
> **Como cobrou:** conceito — a certa descreve desempenho elevado no treino com queda consistente em dados novos. Os distratores: divisão treino/teste sem estratificação não define underfitting (B); a incapacidade de representar o treino é underfitting, mas aqui o treino é alto (C); underfitting não é "baixa variância em conjuntos desbalanceados" (D); AUC-ROC próxima do aleatório no teste indica baixo poder discriminativo, mas isso sozinho não define overfitting (E). Banca e ano não aparecem no bizu.
> **Lastro:** Bizu Guruja, Fluência de Dados, 07/10/2026, pp. 12-13

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Discriminação algorítmica e viés]] — lá, "viés" é o **viés algorítmico** (preconceito reproduzido pelo sistema); aqui é **viés estatístico** (erro por modelo simples demais). Mesma palavra, assuntos diferentes.
> - [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]] — a comparação **treino × teste** que revela o overfitting.
> - [[ERRO P2 - Fluência de Dados CD#💭 Dúvidas respondidas]] — caderno de 07/10, #3879019 (FADESP 2026).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]] — base de IA, com cadernos marcados como erro.

## Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE
- [ ] status [dom:: 1] [peso:: 3] [prova:: 2]

**A ideia em uma frase:** avaliar um modelo é comparar a previsão com a realidade <mark style="background:#fff88f">em dados que ele não usou para aprender</mark>, com a métrica certa para o erro que custa mais caro.

A avaliação deve usar dados **distintos** dos usados para ajustar o modelo, para evitar estimativas excessivamente otimistas (Bizu Guruja, Fluência de Dados, 07/10/2026, p. 7).

| Método | Como funciona |
| --- | --- |
| **Holdout** | Separa os dados em subconjuntos distintos, tipicamente **treinamento e teste**: aprende em um, é avaliado em outro. |
| **K-Fold cross-validation** | Divide os dados em **K partes**; em cada rodada, uma parte valida e as demais treinam, alternando a parte reservada (p. 7). |

**Outros métodos de validação** *(TI Descomplicada · Avaliação de Modelos, p. 23–26; bootstrap em Machine Learning, p. 68)*

| Método | Como funciona | Palavra-chave |
| --- | --- | --- |
| **K-Fold estratificado** | cada parte mantém, aproximadamente, a **proporção das classes** da base; útil em base desbalanceada | mesma proporção |
| **Leave-one-out** | K-Fold com K = n: cada observação é o teste **uma vez**; caro em base grande | deixa um de fora |
| **Bootstrap** | sorteia amostras <mark>**com reposição**</mark> da mesma base | com reposição |

O resultado do K-Fold é a **média** das rodadas; K alto encarece. Treino e teste são partes **disjuntas** (FGV, SEFAZ-AM 2022, gab. E, p. 41).

- **Matriz de confusão:** compara a **classe real** com a **classe prevista**. Em matriz multiclasse, as previsões corretas ficam na <mark style="background:#fff88f">**diagonal principal**</mark>.
- **Acurácia** = número de previsões corretas ÷ total de previsões. ⚠️ <mark style="background:rgba(255,0,0,0.25)">**Isolada, pode enganar**</mark> em conjuntos muito desbalanceados; dependendo do problema, observam-se também **precisão, recall e F1-score** (p. 7).
- **MSE** (Mean Squared Error) = média[(valor real − valor previsto)²]; métrica de **regressão**. Quanto **menor**, melhor o ajuste. ⚠️ O MSE <mark style="background:rgba(255,0,0,0.25)">**não** fica obrigatoriamente entre 0 e 1</mark>: a escala depende da variável (pp. 7-8).

Mnemônicos do bizu: <mark style="background:#fff88f">HOLDOUT = uma divisão · K-FOLD = várias rodadas · ACURÁCIA = acertos ÷ total · MSE menor = melhor</mark> (pp. 7, 11).

**Métricas de classificação** *(Estratégia RFB · ML, p. 153; o PDF marca incidência média)*

| Métrica | Pergunta que responde | Fórmula |
| --- | --- | --- |
| **Acurácia** | de todas as previsões, quantas acertou? | (VP + VN) ÷ (VP + FP + VN + FN) |
| <mark>**Sensibilidade** (revocação, *recall*)</mark> | dos **realmente positivos**, quantos achou? | VP ÷ (VP + FN) |
| **Especificidade** | dos **realmente negativos**, quantos acertou? | VN ÷ (VN + FP) |
| <mark>**Precisão**</mark> | dos **previstos como positivos**, quantos eram? | VP ÷ (VP + FP) |
| **F1-score** | média harmônica de precisão e sensibilidade | 2 × (precisão × recall) ÷ (precisão + recall) |

- **Curva ROC**: relação entre a taxa de <mark style="background:#fff88f">verdadeiros positivos e a de falsos positivos</mark> em diferentes limiares; quanto mais perto do canto superior esquerdo, melhor. A **AUC** (área sob a curva) resume o quanto o modelo separa as classes (p. 171).

**Erros e taxas da matriz** *(TI Descomplicada · Avaliação de Modelos, p. 7 e 12–21)*

- <mark>**Falso positivo = erro tipo 1; falso negativo = erro tipo 2.**</mark> A RFB 2023 usou esses nomes no enunciado (p. 46).
- Taxa de verdadeiros positivos = recall. Taxa de falsos positivos = 1 − especificidade. Taxa de falsos negativos = 1 − recall.
- **ROC:** eixo Y = taxa de verdadeiros positivos; eixo X = taxa de falsos positivos. AUC 1 = perfeito; perto de **0,5 = acaso**.
- ⚠️ De **uma única** matriz saem acurácia, precisão, recall e F1, **não a AUC**: a curva exige variar o limiar (FGV, TCE-ES 2022, gab. D, p. 40).

> [!tip]- Lupa: ler uma matriz 3 × 3
> **A ideia em uma frase:** escolha <mark style="background:#fff88f">**uma classe**</mark> e trate as outras como "não é".
>
> **O passo a passo:** primeiro veja onde está o **real**, linha ou coluna. Não há padrão (p. 7). Com o real nas linhas:
>
> ```text
> VP = célula da diagonal da classe
> FP = resto da COLUNA da classe
>      previu, mas não era
> FN = resto da LINHA da classe
>      era, mas não previu
>
> FGV, TJDFT 2022, classe "rato" (gab. D)
> VP 14   FP 4   FN 6
> Precisão = 14 ÷ 18 = 0,78
> Recall   = 14 ÷ 20 = 0,70
> ```
>
> **O erro clássico:**
> - Trocar linha por coluna, o que <mark style="background:rgba(255,0,0,0.25)">troca precisão por recall</mark>.
> - Achar que a matriz múltipla não tem VN: por classe, tem.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · Avaliação de Modelos; gabarito impresso no PDF, contas refeitas)
> - FGV, CGU 2022 → precisão ≈ 0,83 e recall ≈ 0,91 (gab. C).

> [!info]- Ponte
> - [[P1 - Estatística]]: erro tipo I e tipo II no teste de hipóteses, a mesma ideia.

**Métricas de regressão** *(Estratégia RFB · ML, p. 142–144; incidência baixíssima, segundo o PDF)*: o erro é e = y − ŷ (real menos previsto).

| Métrica | Como calcula | Detalhe |
| --- | --- | --- |
| **MAE** | média dos erros em módulo | quanto menor, melhor |
| **MSE** | média dos erros ao quadrado | <mark>penaliza muito os desvios grandes</mark> (real 5, previsto 35: MAE 30, MSE 900); a unidade fica ao quadrado (m → m²) |
| **RMSE** | raiz do MSE | volta à unidade original; penaliza menos os outliers que o MSE |
| **R²** | proporção da variância explicada pelo modelo | de 0 a 1; R² = 0,8234 explica 82,34% da variância |

> [!tip]- Lupa: contas de avaliação
> **A ideia em uma frase:** avaliar é comparar o que o modelo previu com o que aconteceu, <mark style="background:#fff88f">em dados que ele não usou para aprender</mark>.
>
> **O passo a passo:**
> 1. Separe treino e teste (**holdout**, uma divisão) ou rode **K-Fold** (K rodadas).
> 2. **Classificação:** monte a matriz de confusão e some a **diagonal**; acurácia = diagonal ÷ total.
> 3. **Regressão:** eleve cada erro ao quadrado e tire a média (MSE).
>
> Acurácia, exemplo ilustrativo (sem lastro):
>
> ```text
> diagonal    40 + 30 + 20 = 90 acertos
> previsões   100
> acurácia    90 ÷ 100     = 90%
> ```
>
> MSE, exemplo ilustrativo (sem lastro):
>
> ```text
> erros       2, −1 e 3
> quadrados   4 + 1 + 9
> média       (4 + 1 + 9) ÷ 3 ≈ 4,67
>             bem acima de 1
> ```
>
> **O erro clássico:**
> - Achar que acurácia alta basta em dados muito desbalanceados.
> - Achar que <mark style="background:rgba(255,0,0,0.25)">o MSE vai de 0 a 1</mark>.
> - Achar que holdout e K-Fold são a mesma coisa (um tem uma divisão, o outro várias rodadas).

> [!tip]- Lupa: recall ou precisão?
> **A ideia em uma frase:** escolha a métrica pelo erro que custa mais caro: <mark style="background:#fff88f">o recall pune o falso negativo; a precisão pune o falso positivo</mark>.
>
> **O passo a passo:** monte a matriz (VP, FP, VN e FN) e pergunte qual erro é grave.
>
> ```text
> Qual erro é grave?
> ├─ deixar passar o caso positivo → FN
> │    câncer não detectado, fraude não pega,
> │    auditoria complexa não examinada
> │    └─ maximize o RECALL = VP ÷ (VP + FN)
> ├─ alarme falso caro → FP
> │    bloquear cliente honesto,
> │    examinar à toa
> │    └─ maximize a PRECISÃO = VP ÷ (VP + FP)
> └─ quer equilibrar os dois → F1
> ```
>
> **Conta de acurácia do PDF** (FGV SEFAZ-MT 2023, p. 214): 50 maçãs e 98 laranjas certas em 160 fotos → 148 ÷ 160 = <span class="g-num">**0,925**</span>.
>
> **O erro clássico:**
> - Trocar os denominadores: <mark style="background:rgba(255,0,0,0.25)">recall divide pelos **reais** positivos; precisão, pelos **previstos** positivos</mark>.
> - Escolher a acurácia num problema desbalanceado.

> [!example]- Lupa visual: o que o MSE mede e por que não comparar entre problemas
> Exemplo ilustrativo (sem lastro), salvo temperatura × preço de carros, que veio do comentário do TEC (FGV Cuiabá 2024, #3195655).
>
> ![[mse.svg]]

> [!example]- Lupa visual: resubstituição, holdout, K-Fold, leave-one-out e bootstrap
> Os mesmos 10 clientes de um banco, testados de cinco jeitos. **Azul treina, laranja testa.**
>
> - O contexto (banco, pacientes) é **exemplo ilustrativo (sem lastro)**.
> - Holdout, K-Fold, leave-one-out e bootstrap estão nas tabelas acima.
> - A resubstituição veio só do comentário do TEC (ver [[Erradas/ERRO P2 - Fluência de Dados CD]]).
>
> ![[validacao-modelos.svg]]

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q72 (gab. A · oficial)
> **Trecho usado:** "Sensibilidade (revocação, recall): dos realmente positivos, quantos achou? VP ÷ (VP + FN)" (Estratégia RFB · ML, p. 153; tabela de métricas acima)
> **Como cobrou:** conceito — Métricas: recall quando o falso negativo é crítico; a certa é "(A) I e III, apenas."
> **Lastro:** PDF p. 17 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q72]]

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q60 (gab. C · oficial)
> **Trecho usado:** "F1-score | média harmônica de precisão e sensibilidade"
> **Como cobrou:** cálculo — matriz de confusão (VP=80, FP=15, FN=20): F1 = 2·VP/(2·VP+FP+FN) = 160/195 ≈ 0,82
> **Lastro:** PDF p. 14 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q60]]

> [!tip]- Lupa de prova: F1-Score direto da matriz de confusão
> **O padrão:** ATRFB 2023 Q60, cálculo do F1 a partir de VP, VN, FP e FN. Esta regra só apareceu aqui até agora (padrão de 1 prova, não confirmado). A AFRFB 2023 Q72 cobrou a escolha da métrica (recall).
>
> **A armadilha:**
> - incluir VN na conta;
> - fazer média aritmética simples entre Precisão e Recall <mark style="background:rgba(255,0,0,0.25)">em vez da média harmônica</mark>.
>
> **Como resolver:** use a forma direta.
>
> `F1 = 2·VP / (2·VP + FP + FN)`
>
> Ela evita arredondamento intermediário e <mark style="background:#fff88f">ignora VN</mark>.

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - **FGV, SEFAZ-MT 2023 (Fiscal de Tributos Estaduais)** → matriz de confusão de 160 fotos com 148 acertos: acurácia **0,925** (gab. D) (ML, p. 214).
> - FGV, CVM 2024 → deixar de examinar um caso complexo custa caro (falso negativo): **revocação** (gab. B) (ML, p. 185).
> - FGV, CGE-PB 2024 (Auditor) → equilibrar precisão e recall na detecção de fraude: **F1-score** (gab. B) (ML, p. 182).
> - FGV, INPE 2024 → MAE de cinco previsões: soma dos erros absolutos ÷ 5 = **0,3** (gab. E) (ML, p. 186).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Dimensões de qualidade de dados]] — lá, "acurácia" é uma dimensão de qualidade do **dado** (descreve a realidade); aqui é métrica de **modelo** de classificação. Você errou essa troca em 29/09.

## Transfer learning
- [ ] status [dom:: 2] [peso:: 3]

**Transfer learning** reutiliza o conhecimento de um modelo previamente treinado em uma **nova tarefa relacionada**. É comum partir de modelos pré-treinados em grandes bases e adaptá-los ao problema específico. A adaptação pode envolver **congelamento de parte das camadas**, **substituição das camadas finais** e **fine-tuning** de pesos selecionados (Bizu Guruja, Fluência de Dados, 07/10/2026, p. 8).

Mnemônico do bizu: <mark style="background:#fff88f">TRANSFER LEARNING → não começa do zero</mark>: aproveita conhecimento prévio e adapta o modelo (p. 8).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Espaço Latente]] e [[P2 - Fluência de Dados CD#LSTM (Long Short-Term Memory)]] — outras peças do mesmo bloco de redes neurais.

## Redes neurais e deep learning
- [ ] status [dom:: 0] [peso:: 2]

**Rede neural artificial**: neurônios artificiais ligados por **pesos ajustáveis**, que aprendem ajustando esses pesos a partir de exemplos *(Estratégia RFB · ML, p. 156)*.

- **Perceptron** (Frank Rosenblatt): o neurônio mais simples. Multiplica cada entrada por um peso, soma, aplica a função de ativação e dá **saída binária**; separa duas classes <mark style="background:#fff88f">**linearmente separáveis**</mark>. Partes: entradas, pesos, somatório, *bias*, função de ativação e saída (p. 156–157). O PDF marca incidência baixíssima.
- **Função de ativação**: introduz <mark>não linearidade</mark>; sem ela, uma rede de várias camadas se comportaria como um modelo linear. Exemplos: ReLU, sigmoide e tanh (p. 157).
- **Deep learning**: redes com **muitas camadas**, que aprendem <mark style="background:#fff88f">representações **hierárquicas**</mark> (as primeiras camadas pegam padrões simples; as profundas os combinam em conceitos complexos), direto de dados brutos (p. 158).
- **Feed-forward (MLP)**: a informação vai só da entrada para a saída, <mark style="background:rgba(255,0,0,0.25)">**sem ciclos**</mark>; camada de entrada, uma ou mais ocultas e camada de saída (p. 159).
- <mark>**Backpropagation**</mark>: calcula o gradiente do erro em relação aos pesos, propagando-o da **saída para as camadas anteriores**. O **gradiente descendente** ajusta os parâmetros na direção oposta ao gradiente, com uma taxa de aprendizado, "descendo a ladeira" do erro (p. 161).

**Funções de ativação e camada de saída** *(TI Descomplicada · Redes Neurais, p. 8–17)*

| Função | Saída | Uso ou marca |
| --- | --- | --- |
| **Degrau** | 0 ou 1 | limiar |
| **Sigmoide** | entre 0 e 1 | camada de saída da classificação **binária** |
| **Tanh** | entre −1 e 1 | parecida com a sigmoide, centrada em 0 |
| **ReLU** = máx(0, x) | 0 ou o próprio x | negativo vira zero ("neurônio morto") |
| **Leaky ReLU** | negativo vira um valor pequeno (αx) | corrige o neurônio morto |
| <mark>**Softmax**</mark> | probabilidades que **somam 1** | camada de saída **multiclasse** |
| **Linear** | o próprio valor | camada de saída da **regressão** |

O neurônio faz a **soma ponderada mais o viés** e só depois aplica a ativação. O peso é da **ligação**, não do neurônio (p. 8).

> [!tip]- Lupa: passar um vetor pela rede com ReLU
> **A ideia em uma frase:** em cada camada, <mark style="background:#fff88f">primeiro a conta, depois a ativação</mark>.
>
> **O passo a passo** (FGV, TCE-ES 2023, gab. B, p. 19–21; conta refeita):
>
> ```text
> camada oculta soma  [−0,3; 0,4; 0,4]
>         │ ReLU: o negativo vira zero
>         ▼
>                     [0; 0,4; 0,4]
>         │ pesos da camada de saída
>         ▼
>                     [−0,16; 0,04]
>         │ ReLU de novo
>         ▼
> resultado           [0; 0,04]
> ```
>
> **O erro clássico:**
> - <mark style="background:rgba(255,0,0,0.25)">Esquecer a ReLU entre as camadas</mark>.
> - Usar sigmoide quando a saída tem mais de duas classes exclusivas (é softmax).

> [!info]- Ponte
> - [[P1 - Estatística]]: a regressão logística usa a mesma sigmoide.

| Arquitetura | Ideia | Uso típico |
| --- | --- | --- |
| **Feed-forward (MLP)** | fluxo único, camadas totalmente conectadas, retropropagação | classificação, regressão, padrões simples |
| **Convolucional (CNN)** | <mark>filtros de convolução e pooling</mark> extraem padrões visuais locais | visão computacional, imagens, detecção de objetos |
| **Recorrente (RNN)** | conexões recorrentes dão **memória** de estados anteriores; variantes LSTM e GRU | texto, áudio, séries temporais, tradução |
| **Transformer** | <mark>elimina a recorrência</mark>; mecanismo de **atenção** processa a sequência **em paralelo** | PLN, tradução, geração de texto (GPT, BERT) |
| **GAN** | duas redes (geradora × discriminadora) competem | imagens, deepfakes |

*(Estratégia RFB · IA, p. 138–139; ML, p. 162–163)*

> [!tip]- Lupa: o neurônio com limiar e qual rede escolher
> **A ideia em uma frase:** o neurônio soma as entradas pesadas e <mark style="background:#fff88f">"dispara" (saída 1) se a soma alcança o limiar</mark>; o tipo de rede se escolhe pelo formato do dado.
>
> **Neurônio com limiar T:** y = 1 se w1·x1 + w2·x2 ≥ T; senão, y = 0.
>
> **Operação "E"** (FGV SMF Cuiabá 2024, ML p. 206), com w1 = w2 = 1:
>
> ```text
> soma nos quatro casos: 0, 1, 1 e 2
> só (1, 1) deve dar 1
>   └─ T tem de ser maior que 1 e até 2
>        └─ T = 1,5
>           gab. D, "1, 1 e 1,5"
> ```
>
> **Qual rede, pelo formato do dado:**
> - imagem → **CNN**;
> - sequência ou tempo → **RNN/LSTM**;
> - texto em larga escala, com atenção → **Transformer**;
> - gerar dado novo → **GAN**.
>
> **O erro clássico:**
> - Dizer que a rede profunda tem <mark style="background:rgba(255,0,0,0.25)">uma só camada oculta</mark>.
> - Dizer que a CNN é a rede de sequência.
> - Dizer que uma transformação afim (linear) serve de função de ativação.

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - **FGV, SEFAZ-AM 2022 (Analista de TI da Fazenda)** → deep learning é uma família de métodos baseada em redes neurais com **múltiplas camadas**; não se limita a classificação binária nem a poucos parâmetros (gab. C) (ML, p. 69).
> - FGV, TCE-PE 2025 → redes profundas aprendem representações **hierárquicas** por múltiplas camadas e extraem características de alto nível sozinhas (gab. C) (ML, p. 174–176).
> - FGV, TCE-PE 2025 → LLMs usam arquiteturas profundas, como Transformers, para capturar dependências em texto; rede profunda não tem "uma camada oculta" (gab. D) (IA, p. 200).
> - FGV, Câmara dos Deputados 2023 → sequências de tamanho variável, treino eficiente com muitos dados e **mecanismo de atenção**: **Transformer** (gab. A) (ML, p. 92).
> - FGV, PGM Rio 2025 → reconhecimento de imagens e visão computacional: redes **convolucionais** (gab. B) (ML, p. 176–177).
> - FGV, TCE-PA 2024 → camadas convolucionais que filtram características: CNN (gab. C) (ML, p. 200).
> - FGV, EPE 2024 → o que torna a CNN eficaz em imagens são as **camadas convolucionais** que exploram a estrutura espacial; função não linear existe em várias redes (gab. B) (ML, p. 204).
> - FGV, AgSUS 2025 → V–V–F: visão computacional usa câmeras, sensores e algoritmos; CNN para imagens, RNN para vídeo; ela **não altera** a imagem para dar sentido (gab. B) (ML, p. 178–179).
> - FGV, MPU 2025 → quantidade de vezes que o modelo percorre todo o conjunto de treino: **época** (TPU e NPU são hardware) (gab. C) (ML, p. 172–173).
> - FGV, MP-RJ 2025 → sigmoide: σ(x) = 1 / (1 + exp(−ax)), com *a* = inclinação (gab. E) (ML, p. 173–174).
> - FGV, Pref. Niterói 2024 → I e III: ReLU devolve 0 para negativo e o próprio valor para não negativo; MLP tem entrada, ocultas e saída (gab. C) (ML, p. 194).
> - FGV, INPE 2024 → a que menos serve de função de ativação: **transformação afim**, que é linear (softmax, sigmoide, tanh e ReLU servem) (gab. C) (ML, p. 203).
> - FGV, SMF Cuiabá 2024 (Auditor Fiscal) → minimizar a diferença entre saída desejada e saída da rede: **aprendizagem por correção de erro** (gab. A) (ML, p. 197).
> - FGV, SMF Cuiabá 2024 (Auditor Fiscal) → neurônio "E" com limiar: w1 = 1, w2 = 1, T = 1,5 (gab. D) (ML, p. 206).
> - FGV, SMF Cuiabá 2024 (Auditor Fiscal) → neurônio de três entradas com pesos e limiar dados: soma abaixo de T, **y = 0** (gab. B; tabela em imagem) (ML, p. 207).
> - FGV, MACAEPREV 2024 → algoritmo que calcula os gradientes da perda e ajusta os pesos: **backpropagation** (gab. D) (ML, p. 209).
> - FGV, CVM 2024 → a camada de saída mapeia as características aprendidas para os **rótulos de classe** (gab. C) (ML, p. 198).
> - FGV, DATAPREV 2024 → o conceito que aprende ajustando parâmetros a partir de dados: **redes neurais artificiais** (gab. B) (ML, p. 205).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#LSTM (Long Short-Term Memory)]]: a variante de RNN para dependências longas.
> - [[P2 - Fluência de Dados CD#Transfer learning]]: reaproveitar uma rede pré-treinada.
> - [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]]: a rede neural como um dos classificadores.


## Espaço Latente
- [x] status [dom:: 3] [peso:: 3] ✅ 2026-09-12

Representação abstrata e compactada dos dados, usada por algoritmos de aprendizado de máquina em vez das informações brutas e de alta dimensionalidade (ex.: cada pixel de uma imagem) — foca nas características essenciais, descobrindo padrões e relações ocultas.

## LSTM (Long Short-Term Memory)
- [x] status [dom:: 3] [peso:: 3] ✅ 2026-09-12

Arquitetura de rede neural recorrente (RNN) que retém valores por intervalos arbitrários — adequada para classificar, processar e prever séries temporais com gaps de duração desconhecida. A insensibilidade ao comprimento do gap dá vantagem à LSTM sobre RNNs tradicionais ("vanilla"), Modelos Ocultos de Markov (MOM) e outros métodos de aprendizado de sequências.


# Bloco D: PLN, IA e LLMs

## Conceitos Iniciais e Gerais de IA
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-12

<mark style="background:#fff88f">IA Fraca (Estreita)</mark>: modela a inteligência humana <mark style="background:rgba(255,0,0,0.25)">para tarefas específicas, sem habilidades cognitivas completas</mark> — <mark style="background:rgba(255,0,0,0.25)">opera só dentro de um conjunto de funções predefinidas, sem desviar do caminho programado</mark>. Ex.: assistentes de voz (Siri, Alexa) classificam dados e respondem consultas rapidamente, mas não realizam tarefas fora do escopo treinado.
> [!warning]- Pendência de autoria
> A captura original citava "8 exemplos práticos de IA fraca/estreita" mas só trouxe o primeiro (assistentes de voz). Completar com os outros 7 se for revisar o material de origem.

<mark style="background:#fff88f">IA deve seguir as leis de proteção de dados do país onde for utilizada e comercializada</mark>, independentemente de onde foi desenvolvida ou fabricada — a legislação aplicável é a do local de uso, não a de origem.

**Complementos do curso RFB** *(Estratégia RFB · IA, p. 8–10, 124–125)*

- **Linha do tempo:** lógica simbólica de Boole e Frege (séc. XIX) → **Máquina de Turing** (1936) e o <mark>**Teste de Turing**</mark>, que avalia se a máquina imita o humano numa conversa a ponto de não se distinguir → o termo "Inteligência Artificial" nasce na **Conferência de Dartmouth (1956)** → Logic Theorist (1956) e ELIZA (1966) → <mark>primeiro **"Inverno da IA"** nos anos 1970</mark> (computadores lentos e caros, **corte de investimento** e desânimo) → sistemas especialistas nos anos 1980 (MYCIN) → ascensão do **machine learning** nos anos 1990 e 2000 → Deep Blue vence Kasparov (1997) (p. 8–9). A AlexNet (2012) e o GPT-3 aparecem como marcos nas questões da STN (p. 212).

| | IA fraca | IA forte |
| --- | --- | --- |
| Definição | tarefa específica, <mark style="background:rgba(255,0,0,0.25)">sem compreensão ou consciência</mark> | raciocínio geral e autoconsciência |
| Exemplos | ChatGPT, Alexa, Siri, tradutor, reconhecimento facial, filtro de spam | hipotética (AGI); HAL 9000 na ficção |
| Aprendizado | não transfere para contextos novos | generaliza entre domínios |
| Status | <mark>é a que existe hoje</mark> | ainda teórica |

*(p. 124)*

| Sigla | Ideia |
| --- | --- |
| **ANI** (estreita) | um único domínio, sem generalização ampla |
| **AGI** (geral) | capacidade cognitiva comparável à humana, transfere conhecimento entre domínios |
| **ASI** (superinteligência) | hipotética; ultrapassaria amplamente o humano, com debate sobre controle |

*(p. 125)*

> [!tip]- Lupa: fraca, forte, ANI, AGI, ASI
> **A ideia em uma frase:** <mark style="background:#fff88f">só existe hoje a IA fraca (ANI)</mark>; a AGI e a ASI são hipóteses.
>
> ```text
> O que ela faz?
> ├─ uma tarefa só, por mais
> │  impressionante que seja
> │  (inclusive o ChatGPT)
> │    └─ FRACA, ANI
> ├─ faria qualquer tarefa cognitiva
> │  humana, com generalização
> │    └─ FORTE, AGI: ainda não alcançada
> └─ superaria o humano em quase tudo
>      └─ ASI: hipotética
> ```
>
> **O erro clássico:**
> - Afirmar que <mark style="background:rgba(255,0,0,0.25)">a ANI evolui sozinha para AGI</mark> (falso, STN 2024).
> - Chamar o "Inverno da IA" de fase de investimento maciço.
> - Dizer que o ML foi abandonado nos anos 1990 e 2000.

> [!tip]- Lupa: o que NÃO classifica a IA em fraca ou forte
> **A ideia em uma frase:** só dois critérios valem: o **escopo** (uma tarefa ou qualquer uma) e a **generalização** (leva ou não o que aprendeu para outro domínio).
>
> **O passo a passo** *(TI Descomplicada · Inteligência Artificial, p. 22–23, 37 e 92)*:
>
> ```text
> A frase fala de quê?
> ├─ tarefa específica, sem generalizar
> │    └─ FRACA
> │       reconhecimento de fala e de imagem,
> │       tradução, diagnóstico médico,
> │       recomendação
> ├─ aprender e resolver em domínios
> │  diferentes, como um humano
> │    └─ FORTE, só teórica
> └─ fluência, hardware, dono ou fornecedor
>      └─ não classifica nada: descarte
> ```
>
> **O erro clássico:** "o texto é tão convincente que a IA compreende o mundo, logo é forte". <mark>Fluente não é infalível, plausível não é verdadeiro</mark> e autonomia aparente não é ausência de limites (p. 37).

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - FGV, CGM-BH 2024 → uma tarefa = IA fraca; gera conteúdo novo = IA generativa; qualquer tarefa com eficácia humana = IA forte; passar por humano numa conversa de texto = **Teste de Turing** (gab. A) (IA, p. 206).
> - FGV, STN 2024 → F–V–F–V: os Invernos da IA foram de ceticismo e corte; AlexNet (2012) marcou o deep learning; o ML não foi abandonado; o GPT-3 avançou a geração de texto (gab. D) (IA, p. 212).
> - FGV, STN 2024 → F–V–V: a ANI **não** transita sozinha para AGI; a AGI ainda não foi alcançada; a ASI levanta preocupações de controle (gab. A) (IA, p. 213).
> - FGV, SEDUC-SP 2024 → assistentes são IA fraca porque não evoluem sozinhos após o treino, apenas simulam inteligência e generalizam mal (I, IV e V; gab. A) (IA, p. 216).
> - FGV, TJ-MT 2024 → IA forte envolve compreensão geral e consciência (gab. C) (IA, p. 217).
> - FGV, Pref. Caraguatatuba 2024 → V–V–F: a IA tem riscos éticos, não é "neutra" (gab. E) (IA, p. 205).
> - FGV, DPE-RS 2023 → programa que simula conversa humana por bate-papo: **chatbot** (gab. E) (IA, p. 218).


#### Discriminação algorítmica e viés

<mark style="background:#fff88f">Discriminação algorítmica</mark>: o sistema de IA usa, numa tomada de decisão e sem justificativa válida, a informação de que alguém pertence a um grupo social (ou características que funcionam como **proxies**), gerando desvantagens sistemáticas para esse grupo em contextos em que esse critério não deveria influenciar a decisão.

**Viés (Algorithmic Bias):** o sistema reflete, reproduz ou **amplifica** preconceitos históricos ou sociais, tratando indivíduos de forma injusta com base em características inerentes a eles. Costuma ocorrer porque os **dados de treinamento** (o histórico do passado) já contêm essas injustiças humanas. A máquina não tem bússola moral nem analisa o contexto real das situações para filtrar as nuances que dados históricos podem carregar.

**Atributos protegidos:** características sensíveis que, por lei ou ética, não devem ser usadas para negar oportunidades (ex.: raça, gênero, religião, orientação sexual, origem nacional).

⚠️ **Variável proxy:** remover a coluna "Raça" não neutraliza o modelo. Se ele mantiver "CEP" ou "Histórico Escolar" com forte correlação histórica com grupos raciais marginalizados, a IA usa o CEP como <mark style="background:#fff88f">substituto disfarçado da raça</mark> e discrimina da mesma forma.

**Viés de automação:** tendência de confiar nas decisões automatizadas da IA como sempre precisas ou imparciais, mesmo quando estão incorretas.

> [!warning]- Pendência de autoria
> A captura trazia a dúvida "discriminação algorítmica é a mesma coisa que viés algorítmico?" sem resposta. O material de origem escreve "Discriminação Algorítmica (Viés/Bias)", tratando os termos lado a lado. Confirmar se a banca os distingue.

⚠️ **Pegadinha CEBRASPE (item ERRADO):** um auditor usa IA generativa (IAG) na análise de informações de diferentes fontes e na redação dos achados de uma auditoria operacional em programa social para comunidades quilombolas. O item afirma que a IAG contribui para a imparcialidade porque, **desde que treinadas com grandes volumes de dados**, as ferramentas **não reproduzem** tendências humanas discriminatórias, como o racismo.

- A IA **pode** contribuir com a imparcialidade, mas reflete os dados com que foi treinada. <mark style="background:rgba(255,0,0,0.25)">Não está imune a reproduzir tendências discriminatórias</mark>, mesmo programada com essa diretriz.
- A IAG **herda** os vieses dos dados de treinamento, não os elimina.
- A imparcialidade em auditoria exige **julgamento humano crítico**, sobretudo em contextos sensíveis como políticas sociais.

O erro veio de tomar o enunciado por genérico demais e supor que a banca o aceitaria. O item é categórico ("não reproduzem").

> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q78 (Específicos)
> **Q78 (Específicos, gab. C · oficial, definitivo)**
> **Trecho usado:** "Viés (Algorithmic Bias): o sistema reflete, reproduz ou amplifica preconceitos históricos ou sociais, tratando indivíduos de forma injusta com base em características inerentes a eles."
> **Como cobrou:** conceito — a certa diz: "Viés algorítmico, pois o modelo reproduz desproporções presentes nos dados de treinamento, gerando discriminação sistemática contra determinados grupos sem justificativa técnica objetiva."
> **Lastro:** PDF, caderno A, tipo 4 · [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Específicos)#Q78]]

**Tipos de viés** *(Estratégia RFB · IA, p. 127–128)*

| Viés | O que é | Exemplo do PDF |
| --- | --- | --- |
| **De dados** | o treino não representa a realidade | crédito treinado só com homens urbanos |
| **De amostragem** | amostra desproporcional entre grupos | reconhecimento facial com 90% de pessoas brancas |
| **De rotulagem** | erro ou preconceito na rotulagem manual | pessoas negras rotuladas como "suspeitos" |
| **Histórico** | reproduz a discriminação dos dados passados | recrutamento que penaliza mulheres |
| **Algorítmico** | a estrutura ou a ponderação do modelo amplifica distorções | peso alto num atributo irrelevante |
| **De exclusão** | grupos ou contextos omitidos | modelo que não reconhece dialetos regionais |
| **De resposta** | responde de forma "aceitável", genérica | chatbot que evita temas sensíveis |
| **De confirmação** | reforça crenças já existentes | recomendação que forma bolha |
| **De seleção** | critério de escolha dos dados enviesado | IA médica treinada só com hospital privado |
| **De interpretação** | o humano aceita o resultado sem crítica ("overtrust") | auditor aceita previsão sem checar a metodologia |

Ferramentas: painéis de explicabilidade (XAI: SHAP, LIME), alertas de confiabilidade, **logs de auditoria**, validação colaborativa e políticas de uso responsável (p. 128).

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - FGV, Câmara dos Deputados 2024 → a IA pode **inadvertidamente** discriminar com base nos dados de treino; não depende de intenção do programador (gab. C) (IA, p. 207).
> - FGV, SEDUC-SP 2023 → "biased AI" é a tendência de gerar saídas tendenciosas quando o treino contém vieses (gab. B) (IA, p. 219).


#### Agentes de IA

- **Agente reativo simples (de reflexo simples):** realiza tarefas que <mark style="background:#fff88f">**não exigem aprendizado**</mark>, previamente projetadas. Exemplos: redefinição de senhas; acionar o ar condicionado quando a temperatura ultrapassa a pré-programada.
- **Agente baseado em aprendizado:** o agente de IA que utiliza dados anteriores.

**Complementos do curso RFB** *(Estratégia RFB · IA, p. 141–142)*

- **Agente** percebe o ambiente por **sensores** e age por **atuadores**. O <mark>**agente racional**</mark> escolhe, em cada situação, a ação que **maximiza o desempenho esperado**, com o conhecimento disponível (p. 141).

| Agente | Como decide |
| --- | --- |
| **Reativo** | só a percepção atual, regras "se–então"; <mark>sem memória nem modelo interno</mark>; ambientes simples e totalmente observáveis |
| **Baseado em modelo** | <mark style="background:rgba(255,0,0,0.25)">mantém um modelo interno</mark> (estados passados e atuais); lida com ambiente **parcialmente** observável |
| **Baseado em objetivo** | avalia se a ação o aproxima de uma meta; analisa estados futuros |
| **Baseado em utilidade** | compara alternativas por uma **função de utilidade** e escolhe a que maximiza o benefício |
| **De aprendizado** | melhora com experiência, feedback ou recompensas |

O PDF cita ainda o deliberativo (planejamento simbólico), o híbrido (reativo + deliberativo) e o multiagente (p. 142).

> [!tip]- Lupa: "reativo" não basta; procure a memória
> **A ideia em uma frase:** o que separa o reativo simples do baseado em modelo é <mark style="background:#fff88f">**guardar ou não um estado interno**</mark>.
>
> **O passo a passo** *(TI Descomplicada · Inteligência Artificial, p. 63–65)*:
>
> ```text
> O que o agente faz?
> ├─ só regra "se–então" sobre o que percebe
> │  agora, sem histórico
> │    └─ REATIVO SIMPLES
> ├─ guarda uma representação interna do
> │  que não está vendo
> │    └─ BASEADO EM MODELO
> ├─ pergunta se a ação aproxima da meta
> │    └─ OBJETIVO
> ├─ dá nota a cada ação, escolhe a maior
> │    └─ UTILIDADE
> └─ muda com a experiência
>      └─ APRENDIZADO
> ```
>
> O baseado em modelo pode aparecer como <mark>**"reativo baseado em modelo"**</mark>.
>
> **O erro clássico:** ler "reativo" e marcar "sem memória". Alternativas falsas do TCE-PE 2025:
> - o reativo simples guarda histórico;
> - o de objetivo decide ao acaso;
> - todo agente precisa de consciência;
> - agente só opera em ambiente totalmente observável.

**O agente que usa LLM** *(p. 63–68)*: o LLM sozinho **gera texto**; o agente **escolhe e executa ações** (APIs, bancos, arquivos) até a meta, no ciclo perceber → decidir → agir → observar → reavaliar. **ReAct** intercala pensar, agir e observar; **ReWOO** planeja tudo antes e gasta menos tokens. *Tool calling* = uso de ferramentas externas.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Engenharia de prompt]]: o ReAct como técnica de prompt.

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - FGV, TCE-PE 2025 → agentes baseados em **utilidade** comparam alternativas e escolhem a ação que maximiza uma função numérica; o reativo simples não guarda histórico (gab. C) (IA, p. 198).

## Processamento de Linguagem Natural e LLMs
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-12

**A ideia em uma frase:** LLMs são modelos de linguagem que <mark style="background:#fff88f">representam palavras por vetores</mark> e, com a atenção do Transformer, mantêm o contexto para compreender e gerar texto.

LLMs avançaram o PLN e se tornaram acessíveis via interfaces como ChatGPT (GPT-3/GPT-4). Outros exemplos: <u><mark style="background:rgba(255,0,0,0.25)">Llama, e os codificadores bidirecionais BERT e RoBERTa</mark></u>.
GPT-3 (OpenAI, 2020): 175 bilhões de parâmetros — ficou famoso por gerar texto preciso a partir de entradas no ChatGPT.
Aplicações: responder perguntas, redigir textos, traduzir, resumir documentos, gerar código, chatbots e assistentes digitais — qualquer tarefa de geração ou compreensão de texto.

**Incorporações de palavras (word embeddings):** os LLMs representam as palavras por <mark style="background:#fff88f">vetores multidimensionais</mark>, de modo que palavras com significados contextuais semelhantes ou com outras relações fiquem **próximas entre si no espaço vetorial**. Com isso, os transformadores pré-processam o texto como representações numéricas por meio do **codificador** e entendem o contexto de palavras e frases de significado semelhante, bem como outras relações entre palavras, como partes do discurso. Os LLMs aplicam esse conhecimento da linguagem por meio do **decodificador** para produzir um resultado exclusivo. Item que descreve isso foi dado como CORRETO.

**Complementos do curso RFB** *(Estratégia RFB · IA, p. 138; ML, p. 163)*

- O **Transformer** é a base dos LLMs: <mark>dispensa recorrência e convolução</mark>, usa **atenção** (multi-head) e processa a sequência **em paralelo**, com codificação de posição dos tokens. É o que permite manter o contexto em diálogos longos.

**Como o LLM lê e escreve** *(TI Descomplicada · Inteligência Artificial, p. 39–45)*

- **Gera um token por vez:** contexto → próximo token → novo contexto → próximo token (modelo **autorregressivo**).
- **Token** pode ser palavra, parte de palavra, pontuação ou símbolo: 1 token **nem sempre** é 1 palavra.
- <mark>**Janela de contexto**</mark>: limite, **em tokens**, do que o modelo considera de uma vez (instruções, histórico, documentos e a própria saída). Janela maior **não** garante raciocínio melhor, memória permanente nem ausência de erro.
- **Encoder × decoder:** o encoder **representa** a entrada (BERT, bidirecional); o decoder **gera** em sequência (GPT).

> [!tip]- Lupa: parâmetro do modelo × parâmetro de geração
> **A ideia em uma frase:** um foi **aprendido** no treino; o outro é **escolhido** por quem usa.
>
> ```text
> [1] "175 bilhões de parâmetros"
>      └─ PESOS
>         ajustados no treino
>
> [2] "temperatura", "top-p",
>     "máximo de tokens"
>      └─ CONFIGURAÇÃO da resposta
>         não altera nenhum peso
> ```
>
> **O erro clássico:**
> - Dizer que <mark style="background:rgba(255,0,0,0.25)">mudar a temperatura retreina o modelo</mark>.
> - Dizer que o usuário configura os pesos.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q75 (gab. A · oficial)
> **Trecho usado:** o PLN permite que computadores "compreendam, interpretem, analisem e gerem linguagem humana", em **texto e fala**, inclusive em recuperação de informações e assistentes virtuais (I e IV certas; II reduz a tradução; III exclui a voz).
> **Como cobrou:** conceito — Processamento de linguagem natural; a certa é "(A) I e IV, apenas."
> **Lastro:** PDF p. 17 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q75]]

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - FGV, TCE-PE 2025 → V–V–V: LLMs fazem inferências, traduzem, resumem e geram código; exemplos GPT, Llama, BERT e RoBERTa; servem à IA generativa (gab. C) (IA, p. 199).
> - FGV, TCE-PE 2025 → LLMs usam **vetores multidimensionais** (incorporações de palavras), não uma tabela numérica fixa nem processamento sequencial (gab. D) (IA, p. 202).
> - FGV, MACAEPREV 2024 → coerência em conversas longas: **mecanismo de atenção** (mais parâmetros, BPE e fine-tuning não rotulado são distratores) (gab. C) (IA, p. 202).

### Conceitos básicos, níveis de análise e sumarização
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

**Processamento de Linguagem Natural (PLN)** é a área da inteligência artificial que combina linguística, estatística, aprendizado de máquina e ciência da computação para permitir que computadores <mark>compreendam, interpretem, analisem e gerem linguagem humana</mark> de forma automática — em **texto e fala** (incluindo sistemas de recuperação de informações, assistentes virtuais, tradução, sumarização, classificação e reconhecimento de voz) *(Estratégia RFB · PLN, p. 6, 17, 110–111)*.

- **Paradigmas de PLN:** <mark>Simbólico</mark> (regras, gramáticas e conhecimento explícito) e <mark>Neural</mark> (redes neurais e aprendizado profundo) *(p. 100)*.
- **Conceitos de IA Clássica cobrados junto a PLN** *(p. 7)*:
  - **Motor de Inferência:** núcleo dos Sistemas Especialistas; aplica regras lógicas à base de conhecimento (fatos) para deduzir novas informações.
  - **Lógica Nebulosa (Fuzzy Logic):** admite <mark>graus de pertinência contínuos entre 0 e 1</mark> (não apenas 0 ou 1 como a booleana), lidando com incerteza e conceitos vagos.
- **Recursos clássicos:** **Árvore de Análise Sintática (*Parse Tree*)** marca classes gramaticais e estrutura da frase para reduzir ambiguidade (p. 10); **Grafo do Conhecimento (*Knowledge Graph*)** <mark style="background:#fff88f">armazena fatos e relacionamentos entre entidades</mark> para gerar respostas factuais (p. 12–13); **ELIZA** (1964, Joseph Weizenbaum) foi o primeiro chatbot, <mark style="background:#fff88f">baseado em regras e palavras-chave</mark> (p. 14).

Cinco aspectos da linguagem natural e suas três camadas *(Estratégia RFB · PLN, p. 15)*:

| Camada | Aspecto | Foco |
| --- | --- | --- |
| **Som** | **Fonologia** | reconhecimento dos sons que compõem as palavras |
| **Estrutura** | **Morfologia** | unidades primitivas que compõem as palavras (**morfema** = menor unidade dotada de significado, p. 105–106) |
| **Estrutura** | **Sintaxe** | estrutura da frase e relação entre palavras segundo regras gramaticais |
| **Significado** | **Semântica** | significado associado à estrutura sintática; <mark>resolução de ambiguidades</mark> |
| **Significado** | **Pragmática** | significado mais apropriado ao **contexto** externo (intenção do falante e situação comunicativa) |

Cinco etapas de análise linguística *(p. 16)*: **Pré-processamento** (tokenização) → **Análise Léxica** (morfologia, decomposição morfológica, classes, radicais e flexões — usada para mitigar termos técnicos fora do vocabulário, p. 115–116) → **Análise Sintática** (*parsing*, estrutura formal da sentença) → **Análise Semântica** (sentido e redução de ambiguidades) → **Análise Pragmática** (contexto e significados implícitos).

Cinco etapas da interação humano-máquina por voz *(p. 18)*: **Captação da voz** (microfone converte ondas sonoras em sinais elétricos) → **Reconhecimento de fala** (fala → texto) → **Entendimento de Linguagem Natural (NLU)** (interpreta significado e intenções) → **Geração de Linguagem Natural (NLG)** (gera texto a partir de dados estruturados) → **Síntese de fala (*Text-To-Speech* / TTS)** (converte texto em áudio falado).

Sumarização (geração de resumos) *(p. 17–18)*:

| Tipo | Como opera |
| --- | --- |
| <mark>**Sumarização Extrativa**</mark> | seleciona e copia frases ou trechos mais importantes do texto original sem reescrever (subconjunto do texto) |
| <mark>**Sumarização Abstrativa**</mark> | interpreta o texto e **reescreve** com novas palavras, mantendo coesão e podendo alterar o tom (ex.: linguagem jurídica para coloquial) |

> [!tip]- Lupa: níveis de análise linguística e sumarização
> **A ideia em uma frase:** cada camada sobe um degrau, da palavra até o contexto externo.
>
> ```text
> PRAGMÁTICA    contexto externo
>     ▲         intenção implícita e
>     │         situação comunicativa
> SEMÂNTICA     sentido
>     ▲         resolver ambiguidade em
>     │         prompts ou frases
> SINTÁTICA     estrutura da frase
>     ▲         estrutura gramatical (parsing)
>     │
> LÉXICA        som/forma da palavra
>               morfemas/radicais ou termos
>               técnicos fora do vocabulário
> ```
>
> A quebra em morfemas da análise léxica é a **decomposição morfológica**.
>
> **Sumarização:** resumo que só recorta frases originais = <mark style="background:#fff88f">**extrativa**</mark>; resumo que reescreve em outro estilo = **abstrativa**.
>
> **O erro clássico:**
> - Dizer que tradução é "a tarefa principal" do PLN.
> - Dizer que PLN não atua em processamento de voz (AFRFB 2023).
> - Confundir <mark style="background:rgba(255,0,0,0.25)">análise sintática com decomposição morfológica</mark> (CGU 2022).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 26)
> - FGV, AFRFB 2023 (Q75) → I e IV certas: PLN envolve compreensão e geração e é aplicado em recuperação de informações e assistentes virtuais; tradução não é "a tarefa principal" e PLN atua em voz (gab. A) (PLN, p. 110–111).
> - FGV, ATRFB 2023 → resolver ambiguidades em chatbots baseados em prompts textuais: **Análise Semântica** (gab. D) (PLN, p. 110).
> - FGV, TCE-GO 2024 → paradigmas de PLN: **Neural e Simbólico** (gab. A) (PLN, p. 100).
> - FGV, TRF-1 2024 → gerar resumos de sentenças em linguagem coloquial mantendo coerência e coesão: **sumarização abstrativa** (gab. D) (PLN, p. 106–107).
> - FGV, TRF-1 2024 → menor unidade dotada de significado em uma língua: **morfema** (gab. C) (PLN, p. 105–106).
> - FGV, CGU 2022 → mitigar termos técnicos fora do vocabulário (OOV) em busca biomédica: **decomposição morfológica** no estágio de **análise léxica** (gab. C) (PLN, p. 115–116).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]]: a IA simbólica (regras/sistemas especialistas) e a IA moderna que fundamentam os paradigmas de PLN.

> [!example]- Prova anterior: FGV 2023 · RFB Analista (Gerais) · Q62 (gab. D · oficial)
> **Trecho usado:** "Significado | Semântica | significado associado à estrutura sintática; resolução de ambiguidades"
> **Como cobrou:** conceito — PLN/NLP: Análise Semântica trata de significado e resolução de ambiguidades
> **Lastro:** PDF p. 14 · [[FGV 2023 - RFB - Analista-Tributário (Gerais)#Q62]]

### Pré-processamento, POS Tagging e NER
- [ ] status [dom:: 0] [peso:: 2]

O **pré-processamento** abstrai e normaliza texto bruto (estrutura e vocabulário) para remover ruídos e gerar uma representação estruturada e manipulável *(Estratégia RFB · PLN, p. 19–21)*.

- **Técnicas de normalização e limpeza** *(p. 21)*: remoção de espaços/pontuação duplicados, acentuação, caracteres especiais/emojis, contrações e tags HTML/CSS/JS/URLs; transformação em minúsculas (⚠️ <span class="g-cond">**exceto** quando se pretende extrair nomes e locais</span>); numerais por extenso → números; substituição de valores pelo tipo (`R$50 → Dinheiro`); padronização de siglas, abreviações, datas e CPF; correção ortográfica; remoção de variações de gênero/tempo/grau/número; substituição de palavras raras por sinônimos comuns.
- **Análise lexical (tokenização)** *(p. 22, 100–101, 107–108)*: separa o texto em <mark style="background:#fff88f">unidades linguísticas mínimas</mark> (**tokens** — palavras, subpalavras ou sinais), eliminando pontuação/caracteres desnecessários; diferente de **sentenciação** (que separa frases). Idiomas sem espaço entre palavras (ex.: tailandês) exigem regras léxicas e morfológicas adicionais.
- **Erros clássicos do Stemming** *(p. 23–24)*: como aplica <mark style="background:#fff88f">corte heurístico de terminações</mark> sem analisar contexto ou morfologia completa, sofre dois erros opostos:
  - <mark>**Over-stemming** (excesso de corte)</mark>: corta demais e reduz palavras de significados distintos ao mesmo radical (**Falso-Positivo**; ex.: *Universidade* e *Universo* → *Univers*).
  - <mark>**Under-stemming** (falta de corte)</mark>: corta de menos e mantém flexões da mesma palavra em radicais separados (**Falso-Negativo**; ex.: *aluno* e *alunos*).
- **Lematização** *(p. 24, 103–104)*: **deflexiona** a palavra retirando inflexões <mark style="background:#fff88f">até a forma canônica</mark> (**lema** — verbos no infinitivo, substantivos/adjetivos no masculino singular) e agrupa sinônimos/formas relacionadas (ex.: *bom*, *melhor*, *ótimo* → *bom*), preservando o significado original.

Etapas de rotulação e extração pós-normalização *(Estratégia RFB · PLN, p. 24–26)*:

| Técnica | O que faz |
| --- | --- |
| <mark>**POS Tagging**</mark> (*Part-of-Speech*) | atribui a **classe gramatical** a cada token (ex.: `Cheguei/V ontem/ADV`) |
| <mark>**NER**</mark> (*Named Entity Recognition*) | identifica e classifica **entidades nomeadas** (pessoas, datas, organizações, locais); apoia a criação de Grafos do Conhecimento |
| **Resolução de Correferência** | vincula expressões distintas à mesma entidade do mundo real (ex.: pronome *"ele"* → *"João"*) |
| **Extração de Eventos** | identifica ações/ocorrências específicas (*quem fez o quê com quem*; ex.: aquisição corporativa) |
| **Extração de Relacionamentos** | identifica vínculos semânticos entre entidades (ex.: *trabalha para*, *localizado em*) |

> [!tip]- Lupa: over/under-stemming e o quinteto de pré-processamento da FGV
> **A ideia em uma frase:** no stemming, cortar demais mistura sentidos diferentes (<mark style="background:#fff88f">over = FP</mark>) e cortar de menos separa o que era igual (under = FN). No pipeline, cada etapa tem um verbo-chave fixo.
>
> | Verbo-chave | Etapa |
> | --- | --- |
> | **divide** o texto em unidades mínimas (palavras/subpalavras) | **Tokenização / Análise lexical** |
> | **corta** sufixos até radical aproximado | **Stemming** (radicalização) |
> | **deflexiona** até forma de dicionário, preservando sentido | **Lematização** |
> | **atribui** classe gramatical | **POS Tagging** (etiquetagem) |
> | **localiza** pessoas, locais, organizações, datas | **NER** |
> | **analisa** a estrutura sintática da frase | **Parsing** |
>
> **O erro clássico:**
> - Trocar **sentenciação** (frases) por **tokenização** (unidades mínimas).
> - Marcar **estemização** quando o enunciado fala em *deflexionar retirando inflexões* (TRF-1 2024: <mark style="background:rgba(255,0,0,0.25)">**lematização**</mark>).
> - Confundir análise lexical com eliminação de stopwords (Cuiabá 2024).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 26)
> - FGV, SEDUC-SP 2025 → sequência de lacunas: **Tokenization**, **Stemming**, **POS Tagging**, **NER**, **Parsing** (gab. D) (PLN, p. 99–100).
> - FGV, CVM 2024 → separar o texto em unidades linguísticas mínimas (14 unidades): **tokenização** (não sentenciação) (gab. B) (PLN, p. 100–101).
> - FGV, TRF-1 2024 → ferramenta que deflexiona palavras retirando suas inflexões: **lematização** (gab. E) (PLN, p. 103–104).
> - FGV, Pref. Cuiabá 2024 → **análise lexical** = gerar lista de termos eliminando pontuação e caracteres desnecessários (antes de stopwords e radicalização) (gab. A) (PLN, p. 107–108).
> - FGV, TJ-MT 2024 → **tokenização** divide o texto em unidades menores (palavras ou subpalavras) (gab. B) (PLN, p. 108–109).
> - FGV, SEDUC-SP 2023 → stemização reduz ao radical eliminando afixos/sufixos; **lematização preserva o significado original** da palavra (gab. A) (PLN, p. 111–112).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Mineração de Texto (Text Mining)]]: traz a tabela base de tokenização, stopwords, stemming e lematização e a lupa de stemming × lematização.

### Representação de texto: Semântica Vetorial, BoW, TF-IDF e N-Gramas
- [ ] status [dom:: 0] [peso:: 2]

**Representação de texto (vetorização)** transforma linguagem natural em vetores numéricos para que algoritmos de ML operem sobre eles *(Estratégia RFB · PLN, p. 27)*.

- **Semântica Vetorial e Hipótese Distributiva** *(p. 27–37)*: <mark>palavras que ocorrem em contextos linguísticos semelhantes tendem a ter significados semelhantes</mark> (e documentos com palavras semelhantes têm vetores semelhantes).
  - **Matriz Termo-Documento:** linhas = termos do vocabulário, colunas = documentos (espaço `|V|`-dimensional).
  - **Matriz Termo-Termo (Palavra-Contexto):** dimensão `|V| × |V|`; conta <mark style="background:#fff88f">coocorrências em uma janela curta</mark> (ex.: `±4` palavras ao redor da palavra-alvo).
  - **Similaridade de Cosseno:** mede quão semelhantes são dois vetores <mark style="background:#fff88f">pelo **ângulo** entre eles</mark>, resultando em valor de `0` (díspares) a `1` (alinhados/semelhantes) <span class="g-cond">quando os vetores não têm valores negativos</span>, como em BoW e TF-IDF; no caso geral, como em *embeddings*, vai de `-1` (opostos) a `1` (corrigido em 24/12/2026).
- **Bag of Words (BoW)** *(p. 38–41)*: modela o documento como conjunto **não ordenado** de palavras usando apenas a **frequência** de ocorrência. ⚠️ <mark style="background:rgba(255,0,0,0.25)">Ignora gramática, ordem das palavras, contexto</mark> e relações sinonímicas; gera vetores **esparsos** e sofre com termos muito frequentes (stopwords).
- **TF-IDF (*Term Frequency – Inverse Document Frequency*)** *(p. 42–43)*: pondera a importância de um termo valorizando sua frequência no documento (`TF`) e <mark style="background:#fff88f">**penalizando** termos que aparecem em muitos documentos</mark> do corpus (`IDF`):
  - `TF(t, d) = qtd. de ocorrências do termo t no documento d ÷ total de termos no documento d`
  - `IDF(N, n) = log(N ÷ n)`, onde `N` = total de documentos e `n` = nº de documentos que contêm o termo `t`
  - `TF-IDF = TF × IDF` (quanto maior / mais próximo de 1 no exemplo do texto, mais relevante; se o termo <mark style="background:#fff88f">aparece em **todos** os documentos</mark>, `N/n = 1` → `log(1) = 0` → `TF-IDF = 0`).
- **N-Gramas** *(p. 45–52, 97–98, 118–119)*: sequências contíguas de `n` palavras ou caracteres (unigrama `n=1`, bigrama `n=2`, trigrama `n=3`). Diferente do BoW, captura **parcialmente a ordem e o contexto local** e permite representar <mark>termos compostos</mark> como unidade única (ex.: *"Ministério Público"*), porém torna a matriz ainda **mais esparsa** (maior dimensionalidade).
  - **Propriedade e Ordem de Markov** *(p. 50)*: aproxima a probabilidade da próxima palavra olhando apenas as `N−1` palavras anteriores. Regra geral: <mark>um N-grama é um modelo de Markov de ordem `N−1`</mark> (Bigrama `N=2` → 1ª ordem; Trigrama `N=3` → 2ª ordem).
  - **Underflow numérico** *(p. 50)*: multiplicar muitas probabilidades pequenas entre `0` e `1` pode arredondar para zero; evita-se usando a <mark>soma dos logaritmos</mark> das probabilidades.
  - **Avaliação de modelos de linguagem** *(p. 50–51)*: **extrínseca** (<mark style="background:#fff88f">roda na aplicação real</mark>; cara e demorada) × **intrínseca** (<mark style="background:#fff88f">independente da aplicação</mark>, no conjunto de teste, usando a métrica **perplexidade** — probabilidade inversa normalizada pelo nº de palavras).

> [!tip]- Lupa: cálculo do TF-IDF e pegadinha da ordem de Markov
> **A ideia em uma frase:** no TF-IDF, termo presente em todos os documentos zera (`log 1 = 0`); nos N-gramas, a ordem de Markov é <mark style="background:#fff88f">sempre `N−1`</mark> (nunca `N`).
>
> **TF-IDF (padrão TCU 2022):**
> 1. Conte o total de palavras de cada documento (`11`).
> 2. Calcule `TF = ocorrências / 11`.
> 3. Conte em quantos documentos (`n`) o termo aparece, de um total `N = 2`.
> 4. Calcule `IDF = log(N/n)`.
> 5. Multiplique `TF × IDF`.
>
> Se o termo aparece nos 2 documentos (`Rosas`), `IDF = log(2/2) = 0`, logo a coluna inteira zera.
>
> **Ordem de Markov:**
> - Bigrama (`N=2`) olha `1` palavra anterior → **1ª ordem**.
> - Trigrama (`N=3`) olha `2` palavras anteriores → **2ª ordem**.
>
> **Underflow:** troque produto de probabilidades por **soma de logaritmos**.
>
> **O erro clássico:**
> - Marcar que o trigrama é modelo de Markov de **terceira** ordem (TCE-PI 2025, falso: <mark style="background:rgba(255,0,0,0.25)">é de **segunda** ordem</mark>).
> - Confundir *n-gramas* com *NER* para representar termos compostos como "Ministério Público" (MPE-SC 2022).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 26)
> - FGV, TCE-PI 2025 → V–F–V: bigrama usa só a palavra anterior (V); trigrama **não** é Markov de 3ª ordem, é de 2ª (F); logaritmos evitam **underflow numérico** (V) (gab. E) (PLN, p. 97–98).
> - FGV, TCU 2022 → submatriz TF-IDF de 2 documentos de 11 palavras para *Rosas*, *Choram* e *Sorriem*: *Rosas* zera nos dois (`log 2/2 = 0`); *Choram* (doc A) e *Sorriem* (doc B) valem `(log 2)/11` (gab. C) (PLN, p. 113–114).
> - FGV, MPE-SC 2022 → tratar termos compostos por mais de um token (ex.: *"Ministério Público"*) como unidade linguística distinta: **representação por n-gramas** (gab. D) (PLN, p. 118–119).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Índice de Jaccard (similaridade entre conjuntos)]]: métrica complementar à similaridade de cosseno para comparar conjuntos de palavras ou caracteres.

### Embeddings (Word2Vec, GloVe, BERT), RAG e Dimensionalidade
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

**Word Embeddings** mapeiam palavras para **vetores densos de baixa dimensionalidade**, preservando relações semânticas e sintáticas e <mark>mitigando a maldição da dimensionalidade</mark> típica das matrizes esparsas (BoW/TF-IDF) *(Estratégia RFB · PLN, p. 53–63, 97, 109–110)*.

Comparativo dos principais modelos de representação vetorial *(Estratégia RFB · PLN, p. 53–61, 104–105, 114–115)*:

| Modelo | Natureza do vetor | Como aprende | Cache por vocábulo? |
| --- | --- | --- | --- |
| **Word2Vec** (CBOW / Skip-Gram) | **denso e estático** (1 vetor fixo por palavra) | rede neural **rasa/linear** (não profunda) sobre janela de contexto local | **sim** |
| **GloVe** | **denso e estático** | combina **estatísticas globais** (matriz de coocorrência de todo o corpus) com aprendizado vetorial | **sim** |
| **Doc2Vec (PV-DM)** | vetor por **parágrafo/documento** | adiciona `Paragraph ID` às palavras de contexto; **considera a ordem das palavras** (ao contrário da média de vetores), mas tem **maior custo computacional** | — |
| **BERT** | **denso e contextual/dinâmico** (muda conforme a frase) | **Transformer bidirecional** (olha antes e depois); pré-treino em **MLM** (linguagem mascarada) e **NSP** (próxima sentença) + *fine-tuning* | **não** (depende da sentença) |

- **CBOW × Skip-Gram (Word2Vec)** *(p. 53–54)*:
  - **CBOW** (*Continuous Bag-of-Words*): <mark style="background:#fff88f">prevê a **palavra central**</mark> a partir do contexto; treino mais rápido, levemente melhor para palavras frequentes.
  - **Skip-Gram**: <mark style="background:#fff88f">prevê as **palavras de contexto**</mark> a partir da palavra central; funciona bem com poucos dados e palavras raras (janela típica ~10 palavras).
  - ⚠️ **Pegadinha:** Word2Vec <mark style="background:rgba(255,0,0,0.25)">**não** ignora o contexto</mark> (ele usa o contexto local para aprender), mas gera vetor **estático** após o treino (ex.: *"banco"* fica com o mesmo vetor médio em qualquer frase).
- **RNN × Transformer** *(p. 56)*:
  - **RNN (Redes Neurais Recorrentes):** processa sequencialmente mantendo estado oculto (memória), capturando ordem e dependência contextual melhor que Word2Vec/BoW/TF-IDF sem usar Transformers; porém o processamento sequencial <mark style="background:#fff88f">dificulta paralelização</mark> e perde contexto em textos longos.
  - **Transformer:** usa **autoatenção (*self-attention*)** e <mark style="background:#fff88f">processa a sequência **em paralelo**</mark>, capturando dependências de longo alcance (base dos *foundation models* e tarefas *Seq2Seq*). ⚠️ O custo computacional e de memória da atenção <mark style="background:rgba(255,0,0,0.25)">cresce **quadraticamente** com o tamanho da sequência</mark> (não tem menor custo em absoluto para sequências muito longas).
- **RAG (*Retrieval-Augmented Generation*)** *(p. 58–59, 102–103, 107)*: combina **recuperação de informação** em bases externas confiáveis (via embeddings em *vectorstores*) com **geração** em LLM na hora da consulta (*inferência*). <mark>Mitiga alucinações e desatualização</mark>, permite **atualizar conhecimento sem retreinar** a rede neural e dá **rastreabilidade** (citar a fonte).
- **Matrizes esparsas e Redução de Dimensionalidade** *(p. 61–63)*: matrizes de coocorrência/BoW em vocabulários reais (~50.000 palavras) têm quase todas as células zeradas (**esparsas**), gerando a <mark style="background:#fff88f">**Maldição da Dimensionalidade**</mark> (mais difícil achar similaridades e maior custo). Resolve-se com <mark style="background:#fff88f">**embeddings densos de baixa dimensão**</mark> ou técnicas de redução como **PCA** e **t-SNE**.

> [!tip]- Lupa: embeddings estáticos × contextuais × RNN/Transformer (erro 10/11)
> **A ideia em uma frase:** Word2Vec e GloVe congelam um vetor por palavra (estáticos); RNN e BERT/GPT adaptam o vetor à frase (contextuais).
>
> ```text
> ESTÁTICOS → vão para cache
> ├─ Word2Vec: rede neural rasa
> │    + janela local
> │    ├─ CBOW: contexto → palavra
> │    └─ Skip-Gram: palavra → contexto
> └─ GloVe: coocorrência global
>      no corpus inteiro
>
> CONTEXTUAIS → não vão para cache fixo
> ├─ RNN
> └─ BERT/GPT
> ```
>
> **O que o enunciado quer:**
> - **Cachear um vetor por palavra do vocabulário:** <mark style="background:#fff88f">só os **estáticos**</mark>, `Word2Vec` e `GloVe` (nunca BERT, GPT-2 ou TF-IDF).
> - **Dependência contextual na frase**, sem Transformer na lista: **RNN** (vence BoW, TF-IDF e Word2Vec).
> - **Reduzir alucinação**, buscando em base externa no momento da consulta: **RAG**.
>
> **O erro clássico:**
> - Dizer que Word2Vec usa rede neural **profunda** (TRF-1 2024, falso: <mark style="background:rgba(255,0,0,0.25)">é rasa</mark>).
> - Inverter CBOW com Skip-Gram.
> - Achar que BERT/GPT permitem cache de vetor único por palavra (TCU 2022).
> - Dizer que RAG reduz dados de treinamento ou usa aprendizado por reforço (STN 2024).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 26)
> - FGV, CAGE-RS 2025 → **word embeddings**: representação vetorial de palavras em espaço de baixa dimensão que preserva relações semânticas (gab. A) (PLN, p. 97).
> - FGV, CVM 2024 → vetores reais de baixa dimensionalidade obtidos via `word2vec`: **word embeddings** (gab. E) (PLN, p. 101–102).
> - FGV, TCE-PA 2024 → técnicas de representação numérica vetorial de palavras em NLP: **word2vec e GloVe** (gab. A) (PLN, p. 59–60).
> - FGV, TRF-1 2024 → **GloVe** captura correlações globais além das locais (Word2Vec não usa rede profunda; CBOW não é fatoração; Skip-Gram prevê contexto, não palavra central) (gab. B) (PLN, p. 104–105).
> - FGV, Pref. Macaé 2024 → técnica para capturar dependência contextual de palavras na frase: **Redes Neurais Recorrentes (RNN)** (vence BoW, TF-IDF e Word2Vec estático) (gab. D) (PLN, p. 105).
> - FGV, TCU 2022 → modelos compatíveis com **caching** de vetores de todo o vocabulário: **Word2Vec e GloVe** (estáticos; BERT e GPT-2 são contextuais) (gab. D) (PLN, p. 114–115).
> - FGV, TCE-ES 2023 → `word embeddings` resolve a **maldição da dimensionalidade** ao representar palavras em vetores de baixa dimensão (gab. C) (PLN, p. 109–110).
> - FGV, TJDFT 2022 → **Paragraph Vector (PV-DM)** vs. média de vetores: razão = **considera a ordem das palavras**; contrapartida = **maior custo computacional** (gab. A) (PLN, p. 116–117).
> - FGV, STN 2024 → **RAG** enriquece modelos generativos com bases externas no momento da geração, elevando precisão e riqueza (gab. E) (PLN, p. 102).
> - FGV, TCE-PA 2024 → **RAG**: I e II corretas (combina recuperação + geração e busca em bases confiáveis durante a consulta); III incorreta pelo gabarito (gab. D) (PLN, p. 102–103).
> - FGV, TJ-RR 2024 → técnica para mitigar alucinações combinando modelos generativos com recuperação em bases confiáveis: **RAG** (gab. D) (PLN, p. 107).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#IA Generativa: modelos de difusão]]: risco de alucinação mitigado pela arquitetura RAG.
> - [[P2 - Fluência de Dados CD#LSTM (Long Short-Term Memory)]] e [[P2 - Fluência de Dados CD#Redes neurais e deep learning]]: arquitetura recorrente comparada aos Transformers.

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q64 (gab. A · oficial, definitivo)
> **Trecho usado:** "Word Embeddings mapeiam palavras para vetores densos de baixa dimensionalidade, preservando relações semânticas e sintáticas e mitigando a maldição da dimensionalidade típica das matrizes esparsas…"
> **Como cobrou:** PLN — Word Embeddings — Confundir *word embeddings* com remoção de *stopwords* (E) ou árvores de decisão (B); a certa é "(A) uma representação vetorial de palavras em um espaço de baixa dimensão, que preserva relações semânticas entre elas."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q64]]

### Tarefas clássicas: Classificação, Análise de Sentimentos e Modelagem de Tópicos
- [ ] status [dom:: 0] [peso:: 2]

- **Classificação de Textos** *(Estratégia RFB · PLN, p. 64–67)*: tarefa de <mark style="background:#fff88f">aprendizado **supervisionado**</mark> que atribui rótulos/categorias predefinidos a documentos (ex.: filtragem de **SPAM**, categorização de notícias, **análise de sentimentos**). Três abordagens: **baseada em regras** (manual, sofre com polissemia), **baseada em ML** (extração/treino + teste; gargalo na rotulagem manual; usa modelos simples com BoW/TF-IDF ou Deep Learning para ironia/nuances) e **híbrida**.
- **Análise de Sentimentos (Mineração de Opinião)** *(p. 68–72, 98–99)*: caso particular de classificação de texto que identifica <mark style="background:#fff88f">polaridade emocional</mark> (positivo, negativo, neutro; pontuação típica de `-1,0` a `+1,0`).
  - **Sentenças objetivas** (fatos) × **subjetivas** (opiniões — foco principal).
  - **Duas abordagens:** **baseada em léxico/regras** (não supervisionada/híbrida: <mark style="background:#fff88f">dicionário de polaridades</mark>, extração de frases, indicador de orientação e média) × **supervisionada (ML)** (<mark style="background:#fff88f">treino rotulado</mark> com Naive Bayes, SVM, Redes Neurais).
  - **Granularidade** (quanto menor, mais específica): documento → sentença → palavra/dicionário → aspecto.
  - **Desafios:** <mark style="background:#fff88f">dupla negação, ironia</mark>, gírias/estrangeirismos, polissemia e **dificuldade de rotulagem manual** (ex.: avaliações falsas em e-commerce).
- **Modelagem de Tópicos Latentes** *(p. 73–79)*: conjunto de técnicas <mark style="background:#fff88f">**não supervisionadas**</mark> para descobrir temas ocultos (*latentes*, não *patentes*) por coocorrência de palavras. **Nuvem de Palavras (*Word Cloud*)** visualiza a frequência de termos de forma proporcional ao tamanho da fonte (p. 74).
  - ⚠️ **Classificação de tópicos × Modelagem de tópicos** *(p. 75)*: classificação é **supervisionada** e normalmente <mark style="background:#fff88f">**mutuamente exclusiva**</mark> (1 classe por documento); modelagem de tópicos é <mark style="background:rgba(255,0,0,0.25)">**não supervisionada** e **não mutuamente exclusiva**</mark> (um documento mistura vários tópicos).

Comparativo dos modelos de tópicos latentes *(Estratégia RFB · PLN, p. 77–79, 112–113, 117–118)*:

| Técnica | Base matemática | Característica decisiva em prova |
| --- | --- | --- |
| **LSA** (*Latent Semantic Analysis*) | decomposição em valores singulares (**SVD**) | gera pesos positivos e **negativos**; sem pressuposto probabilístico; **pouco interpretável** |
| <mark>**LDA**</mark> (*Latent Dirichlet Allocation*) | modelo **estatístico generativo** (distribuição de **Dirichlet**) | cada documento = **distribuição de probabilidade sobre tópicos**; cada tópico = **distribuição de probabilidade sobre todas as palavras** do corpus (não gera títulos automáticos; palavra pode estar em vários tópicos) |
| <mark>**NMF**</mark> (*Non-Negative Matrix Factorization*) | decomposição matricial **estritamente não negativa** (`≥ 0`) | combinação aditiva, representação **esparsa** e de alta **interpretabilidade / inspeção humana** |

> [!tip]- Lupa: classificação × sentimentos × tópicos (LSA × LDA × NMF)
> **A ideia em uma frase:** classificação exige rótulos (supervisionada); modelagem de tópicos descobre misturas de assuntos <mark style="background:#fff88f">sem rótulos (não supervisionada)</mark>. Entre os modelos de tópicos, LDA é probabilidade dupla e NMF é não negatividade interpretável.
>
> ```text
> O que a pergunta pede?
> ├─ exemplos de classificação de documentos
> │    └─ SPAM e análise de sentimento
> │       (rotulam o documento inteiro)
> ├─ extrair frases com padrões + indicador
> │  de orientação + média
> │    └─ léxico/regras
> ├─ resultado do LDA
> │    └─ distribuição de probabilidade de
> │       documentos sobre tópicos
> │       + de tópicos sobre palavras
> └─ interpretabilidade / inspeção, esparsa
>    e estritamente não negativa
>      └─ NMF
> ```
>
> - Tokenização, stopwords, POS e NER são pré-processamento ou rotulação de token, não classificação de documentos.
> - Léxico/regras não é algoritmo **supervisionado** (TCE-PI 2025).
> - LDA: TCU 2022. NMF: TJDFT 2022.
>
> **O erro clássico:**
> - Dizer que no LDA cada documento, ou cada palavra, pertence a <mark style="background:rgba(255,0,0,0.25)">**um único tópico**</mark>.
> - Chamar o fluxo lexical de análise de sentimentos de "supervisionado".

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 26)
> - FGV, TCE-PI 2025 → Análise de sentimentos: I e II corretas (separar objetivo/subjetivo; difícil rotular reviews falsas); III falsa (padrões + indicador + média é abordagem lexical/heurística, não supervisionada) (gab. B) (PLN, p. 98–99).
> - FGV, TCU 2022 (Q22 e Q31) → resultado do **LDA**: cada documento tem distribuição de probabilidade sobre tópicos e cada tópico tem distribuição de probabilidade sobre todas as palavras do corpus (gab. E) (PLN, p. 112–113, 119–120).
> - FGV, TJDFT 2022 → modelo de tópicos com foco em interpretabilidade e inspeção: **Non-Negative Matrix Factorization (NMF)**, pela representação esparsa e estritamente não negativa (gab. C) (PLN, p. 117–118).
> - FGV, MPE-SC 2022 → exemplos de **classificação de documentos**: **filtragem de SPAM e análise de sentimento** (gab. C) (PLN, p. 118).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]]: separação entre tarefas supervisionadas (classificação) e não supervisionadas (modelagem de tópicos).
> - [[P2 - Fluência de Dados CD#Algoritmos de classificação: KNN, SVM, Naive Bayes e redes neurais]]: classificadores usados na abordagem supervisionada de classificação de textos e análise de sentimentos.

## IA Generativa: modelos de difusão
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-12

Modelos generativos profundos: adicionam ruído gaussiano aos dados de treinamento (difusão direta) e depois invertem o processo, removendo o ruído (difusão reversa), para recuperar/gerar dados. O modelo aprende gradualmente a remover ruído, gerando novas imagens de alta qualidade a partir de sementes aleatórias.
⚠️ Modelos de difusão não fazem classificação (tarefa tradicional de ML que atribui uma classe a um conjunto de dados) — pertencem ao âmbito da <mark style="background:#fff88f">IA generativa</mark>, focada em gerar dados novos a partir de ruído.
> [!warning]- Pendência de autoria
> A captura original termina cortada em "É um processo mais complexo, portanto" — sem concluir a frase.

**Complementos do curso RFB** *(Estratégia RFB · IA, p. 129–140)*

IA generativa cria **conteúdo novo** (texto, imagem, som, código) a partir de padrões estatísticos do treino; não copia, gera saídas probabilísticas conforme o prompt. Apoia-se em pré-treinamento não supervisionado e em reforço para alinhamento; usa **modelos de base** ajustáveis a várias tarefas; é **multimodal** (p. 132–134).

| | Generativo | Discriminativo |
| --- | --- | --- |
| Objetivo | aprender a **distribuição** dos dados e gerar amostras novas | separar ou classificar: aprender a **fronteira** entre classes |
| Exemplos | GAN, VAE, mistura gaussiana (GMM) | regressão logística, SVM, redes neurais tradicionais |
| Dados | pode ser eficiente com poucos dados | costuma exigir mais dados |

*(p. 136)*

| Modelo | Ideia |
| --- | --- |
| **GAN** | geradora cria dados sintéticos; discriminadora julga se são reais; jogo **min–max**. Problema: <mark>**colapso de modo**</mark> (a geradora produz poucos tipos de dado) |
| **VAE** | encoder e decoder com **espaço latente probabilístico**; mais estável, imagem menos nítida |
| **Difusão** | reverte, passo a passo, a adição de ruído; estável e de alta qualidade, porém mais lenta |

*(p. 140)*

**Prompt × RAG × ajuste fino** *(TI Descomplicada · Inteligência Artificial, p. 42, 46–47 e 51–57)*

| Recurso | Muda os pesos? | De onde vem o ganho |
| --- | --- | --- |
| **Engenharia de prompt** | não | instrução melhor |
| <mark>**RAG**</mark> | não | trechos externos postos no contexto, na hora da consulta |
| <mark>**Ajuste fino** (*fine-tuning*)</mark> | **sim** | treino adicional com dados do domínio; caro em modelo grande |

- **Treinamento** ajusta os pesos; **inferência** usa o modelo pronto (p. 33).
- **Modelo fundacional** (de base): amplo, pré-treinado, reutilizável em várias tarefas. **IA generativa**: capacidade de criar conteúdo. São correlatos, <mark style="background:rgba(255,0,0,0.25)">**não sinônimos**</mark> (p. 35).
- O pré-treinamento, chamado acima de não supervisionado, aparece nesta fonte como <mark style="background:#fff88f">**autossupervisionado**</mark>: o alvo é o próximo token, tirado do próprio texto.

> [!tip]- Lupa: retreinou?
> **A ideia em uma frase:** <mark style="background:#fff88f">só o ajuste fino mexe no modelo</mark>; prompt e RAG mexem no que ele **lê**.
>
> ```text
> Mexe no que o modelo LÊ
> ├─ [1] "atualizar com documentos novos,
> │      sem treinar" → RAG
> └─ [2] "reescrever a instrução,
>        dar exemplos" → PROMPT
>
> Mexe no MODELO
> └─ [3] "treinar com dados do domínio",
>        "ajustar pesos" → AJUSTE FINO
> ```
>
> **O erro clássico:**
> - Dizer que <mark style="background:rgba(255,0,0,0.25)">o RAG retreina o modelo</mark>.
> - Dizer que o few-shot é uma forma de ajuste fino.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Embeddings (Word2Vec, GloVe, BERT), RAG e Dimensionalidade]]: como o RAG acha os trechos.
> - [[P2 - Fluência de Dados CD#Transfer learning]]: o ajuste fino é uma forma de reaproveitar o pré-treino.

**Riscos** (p. 129–130): desinformação e **deepfakes**; violação de **direitos autorais** (modelos treinados com obras protegidas); **alucinação** (o modelo prevê a palavra mais provável e inventa com aparência convincente); dados sensíveis (LGPD).

**Alucinação: mitiga-se, não se elimina** *(TI Descomplicada · Inteligência Artificial, p. 71–72)*: o modelo é treinado para o **plausível**, não para o verdadeiro; sem informação suficiente, continua gerando. Exemplo: norma ou referência inventada. Reduzem o risco: RAG, prompt menos ambíguo, fontes adequadas, validação e supervisão humana. ⚠️ <mark>Nenhum mecanismo elimina por completo</mark>: alternativa com "elimina" ou "garante" é suspeita.

> [!tip]- Lupa: generativo × discriminativo
> **A ideia em uma frase:** o generativo aprende <mark style="background:#fff88f">**como o dado é feito**</mark> e por isso consegue fabricar outro; o discriminativo só aprende **onde fica a fronteira** entre as classes.
>
> | | Generativo | Discriminativo |
> | --- | --- | --- |
> | Tarefa | criar amostra nova (imagem, texto) | rotular (spam ou não) |
> | Exemplos | GAN, VAE, difusão | regressão logística, SVM |
>
> **Cuidado com a GAN:** gerador e discriminador estão **dentro** de um modelo generativo. O "discriminador" da GAN <mark style="background:rgba(255,0,0,0.25)">não faz do modelo um discriminativo</mark>.
>
> **O erro clássico:**
> - Dizer que a IA generativa se baseia principalmente em aprendizado supervisionado.
> - Dizer que ela elimina problemas de direito autoral.
> - Confundir colapso de modo com overfitting.

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - FGV, TCE-PA 2024 → a geradora produz poucos tipos de dado e engana a discriminadora: **colapso de modo** (gab. C) (IA, p. 203).
> - FGV, EPE 2024 → gerador × discriminador em jogo min–max: **GAN** (gab. A) (IA, p. 205).
> - FGV, TCE-PA 2024 → I e III: reprodução de vieses e deepfakes; a IA generativa **não elimina** a propriedade intelectual (gab. E) (IA, p. 204).
> - FGV, CNU 2025 → a supervisão humana, com ajuste e captura de padrões nos dados, ocorre na fase de **treinamento** (gab. E) (IA, p. 196).


## Engenharia de prompt
- [ ] status [dom:: 0] [peso:: 2]

**Engenharia de prompt**: criar instruções otimizadas (perguntas, contexto, exemplos) para orientar um modelo generativo; pequenos ajustes no comando mudam muito o resultado *(Estratégia RFB · IA, p. 149)*.

| Técnica | Como funciona |
| --- | --- |
| <mark>**Zero-shot**</mark> | só a instrução, **sem exemplos**; depende do pré-treino |
| <mark>**Few-shot**</mark> | **poucos exemplos resolvidos** no próprio prompt mostram o padrão (2+2=4, 3+3=6… 7+7=?) |
| **Chain of Thought (CoT)** | pede o raciocínio em **etapas** antes da resposta; ajuda em lógica e cálculo |
| **Zero-shot CoT** | sem exemplos, mas pede explicitamente "passo a passo" |
| **Self-consistency** | gera várias cadeias de raciocínio e fica com a resposta **mais recorrente** |
| **Árvore de pensamentos** | explora caminhos alternativos e escolhe o mais promissor, como uma árvore de decisão |
| **Role prompting** | o modelo assume um papel ("você é um professor de banco de dados") |
| **Instruction prompting** | instruções explícitas de formato, estilo e limite |
| **ReAct** | raciocina, age (consulta ferramenta ou base), observa e refina |
| **Decomposition** | divide o problema em subtarefas e depois integra |

*(p. 150–151)*

**Parâmetros de geração** *(TI Descomplicada · Inteligência Artificial, p. 36 e 49–50)*: ajustam a resposta **sem mudar o modelo**. A saída é **probabilística**: o mesmo prompt pode dar respostas diferentes.

| Parâmetro | Controla |
| --- | --- |
| <mark>**Temperatura**</mark> | aleatoriedade: **baixa** = previsível e conservadora; **alta** = variada e criativa |
| **Top-k** | escolhe só entre os **k** tokens mais prováveis |
| **Top-p** | escolhe no menor grupo de tokens cuja probabilidade somada chega a **p** |
| **Máximo de tokens** | tamanho da saída |
| ***Stop sequence*** | sequência que encerra a geração |

⚠️ Temperatura baixa reduz a **variação**, não garante a **verdade** (dedução; o PDF não escreve a frase).

> [!tip]- Lupa: quantos exemplos o prompt traz?
> **A ideia em uma frase:** <mark style="background:#fff88f">o número de exemplos</mark> separa zero-shot de few-shot; o pedido de raciocínio em passos é o que faz o CoT.
>
> ```text
> O que o prompt traz?
> ├─ nenhum exemplo → zero-shot
> ├─ alguns exemplos certos e errados
> │  antes do caso novo → few-shot
> ├─ "explique passo a passo" → CoT
> │    └─ e sem exemplos → zero-shot CoT
> └─ várias respostas e votação
>      └─ self-consistency
> ```
>
> Few-shot caiu no TCE-PE 2025, com cláusulas de contrato.
>
> **O erro clássico:**
> - Dizer que o zero-shot exige <mark style="background:rgba(255,0,0,0.25)">"grande conjunto de exemplos"</mark> (STN 2024, falso).
> - Confundir o *soft prompt* (ajuste de embeddings) com few-shot.
> - Achar que prompt precisa ser escrito em Python ou SQL.

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - FGV, TCE-PE 2025 → exemplos de cláusulas corretas e incorretas antes de analisar as novas: **few-shot prompt** (gab. E) (IA, p. 195).
> - FGV, STN 2024 → F–V–V–V: o zero-shot **não** exige exemplos; CoT decompõe o raciocínio; few-shot usa poucos exemplos; zero-shot CoT combina os dois (gab. E) (IA, p. 214).
> - FGV, TCE-PE 2025 → instruções explícitas, exemplos e delimitação da tarefa aumentam a chance de resposta adequada; o prompt afeta a segurança (gab. C) (IA, p. 201).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Processamento de Linguagem Natural e LLMs]]: os modelos que o prompt orienta.
> - [[P2 - Fluência de Dados CD#IA Generativa: modelos de difusão]]: a alucinação, risco que o prompt bem feito reduz mas não elimina.



### Segurança em dados usados por IA e automação (prompts, bases de treinamento e OWASP LLM)
- [ ] status [dom:: 0] [peso:: 2]

- **Riscos ao inserir dados sensíveis em ferramentas de IA (`[externa]` — OWASP Top 10 for LLM Applications; item `19.1` do programa RFB):**
  - **Vazamento de informações em prompts (*Sensitive Information Disclosure*):** colar dados pessoais (LGPD), informações sob **sigilo fiscal** (`CTN, art. 198`), credenciais ou segredos institucionais em LLMs públicos/não homologados pode expor os dados em <mark style="background:#fff88f">**logs**, **treinamento futuro**</mark> do fornecedor ou respostas a terceiros.
  - ***Prompt Injection* (direta e indireta):** entradas maliciosas que levam o modelo a ignorar instruções de sistema e vazar contexto, chaves ou documentos internos — **direta** (<mark style="background:#fff88f">digitada pelo usuário</mark>) ou **indireta** (<mark style="background:#fff88f">embutida em e-mail, PDF ou página lida</mark> pelo modelo).
  - **Controle de acesso em RAG e *guardrails*:** em arquiteturas RAG (*Retrieval-Augmented Generation*), o modelo só pode recuperar documentos que o usuário solicitante tem permissão de ver <mark style="background:#fff88f">(**menor privilégio**)</mark>, com filtros (*guardrails*) na entrada e na saída.
- **Cuidados com bases usadas para treinamento, teste e validação (`[externa]` — OWASP / governança de ML; item `19.2` do programa RFB):**
  - **Envenenamento de dados (*Training Data Poisoning*):** <mark style="background:#fff88f">adulteração maliciosa de dados</mark> de pré-treinamento ou *fine-tuning* para injetar **vieses**, *backdoors* ou respostas corrompidas no modelo.
  - **Separação rigorosa e *data leakage*:** manter <mark style="background:#fff88f">separação estrita entre bases</mark> de **treinamento, validação e teste** para evitar vazamento de dados (*data leakage*) que mascare a acurácia real; testar resiliência com *adversarial testing* antes de ir à produção.
  - **Privacidade na origem:** aplicar **anonimização/pseudonimização**, minimização de dados, controle de linhagem (*data lineage*) e revisão de licenças/sigilo <mark style="background:#fff88f">antes de incorporar qualquer base</mark> ao pipeline de IA.

**Outras ameaças** *(TI Descomplicada · Inteligência Artificial, p. 69 e 77–78)*

| Ameaça | O que é |
| --- | --- |
| <mark>***Jailbreak***</mark> | contornar de propósito as **travas do modelo** para obter o que ele bloqueia |
| **Agência excessiva** (*excessive agency*) | agente com **permissão demais** ou sem supervisão |
| **Esgotamento de recursos** | entradas que consomem tokens, processamento e dinheiro |

O envenenamento também atinge a **base do RAG**, não só o treino. *Guardrails* **reduzem** o risco, não o eliminam (p. 78).

> [!tip]- Lupa: *jailbreak* × *prompt injection* e os dois "data leakage"
> **A ideia em uma frase:** no *jailbreak*, quem usa quer <mark style="background:#fff88f">**furar a trava**</mark>; na *injection*, uma instrução maliciosa **desvia** o modelo das regras.
>
> ```text
> [1] o alvo é o conteúdo bloqueado
>     pelo modelo
>      └─ JAILBREAK
>
> [2] a instrução manda ignorar as regras
>     ou vem escondida em página,
>     documento ou e-mail
>      └─ PROMPT INJECTION
>
> [3] "data leakage": o contexto decide
>      ├─ em segurança → exposição de dado
>      │    sensível em prompt, resposta
>      │    ou log
>      └─ em ML → mistura entre treino
>           e teste
> ```
>
> **O erro clássico:** tratar <mark style="background:rgba(255,0,0,0.25)">os dois sentidos de *data leakage*</mark> como um só.

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Portaria RFB 647/2026: uso, rastreabilidade, capacitação e disposições finais (arts. 15 a 27)]]: os deveres de quem usa IA na Receita, inclusive revisar e validar o resultado.

> [!tip]- Lupa: 3 ameaças clássicas de segurança em IA (OWASP LLM)
> **A ideia:** na IA generativa, o risco existe na **entrada** (prompt), na **base** (treinamento/RAG) e na **saída** (vazamento).
>
> **Como não confundir:**
> 1. ***Prompt Injection***: o atacante manipula o **prompt** (direto ou escondido em um arquivo) para sequestrar o comportamento do LLM.
> 2. ***Sensitive Information Disclosure***: o modelo **vaza** dado sigiloso/pessoal (inserido em prompt, memorizado no treino ou puxado sem filtro de um RAG).
> 3. ***Training Data Poisoning***: o atacante contamina a <mark style="background:#fff88f">**base de treinamento/fine-tuning**</mark> para corromper o modelo desde a raiz.
>
> **O erro clássico:** achar que "usar RAG elimina risco de vazamento". <mark style="background:rgba(255,0,0,0.25)">Sem controle de acesso por usuário no índice vetorial</mark>, o RAG pode devolver documentos restritos para quem não tem permissão.

> [!info]- Ponte
> - [[#Política de IA da Receita Federal (Portaria RFB 647/2026)]]: normas internas da RFB sobre sigilo legal, supervisão humana e uso seguro de IA.
> - [[P2 - Tecnologia da Informação#Segurança da informação; malwares; backup]]: pilares CID, classificação da informação e controles de acesso.

## IA responsável e explicável
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

**Responsible AI** é a abordagem que leva em conta os impactos éticos, sociais e ambientais da IA para que ela seja **justa, transparente, confiável e segura** *(Estratégia RFB · IA, p. 39)*. Objetivos: desenvolvimento ético e **legalmente** responsável; transparência e explicabilidade (para entender e **contestar** decisões); equidade e inclusão; segurança e confiabilidade (p. 40).

⚠️ <mark>IA Responsável não é sinônimo de IA Explicável.</mark> A responsável cuida da ética e da lei em **todo o ciclo de vida**, da concepção à **desativação**; a explicável é a capacidade de mostrar **como** o modelo chegou à decisão. <mark>Uma IA pode ser responsável e ainda ser opaca</mark> (p. 40).

| Princípio | O que garante |
| --- | --- |
| **Transparência** | processos, dados, propósito, limitações e riscos compreensíveis; o humano sabe que fala com uma IA |
| **Explicabilidade / interpretabilidade** | entender como e por que a decisão foi tomada; achar erros e vieses (muitos tratam os termos como sinônimos) |
| **Privacidade / segurança** | dados pessoais coletados e usados de forma ética |
| **Responsabilidade / accountability** | alguém responde pelos danos e pela conformidade |
| **Inclusividade / diversidade** | acessível a todos, sem perpetuar preconceitos |
| **Justiça / equidade** | não discriminar por características protegidas |
| **Confiabilidade / uso seguro** | desempenho consistente em condições diferentes |

*(p. 41, 131)*

- **FAT**: *Fairness* (justiça), *Accountability* (responsabilidade) e *Transparency* (transparência) (p. 129).
- **Supervisão humana**: *human-in-the-loop* (o humano dá a decisão final) e *human-on-the-loop* (vigilância constante) (p. 130).
- A **LGPD** exige base legal para o tratamento (o consentimento é só uma das hipóteses do art. 7º), transparência de finalidade e, nas decisões só automatizadas, dá ao titular direito a pedir revisão e informação sobre os critérios (art. 20) (p. 130).

> [!tip]- Lupa: responsável × explicável
> **A ideia em uma frase:** "responsável" é o guarda-chuva; <mark style="background:#fff88f">"explicável" é uma das peças embaixo dele</mark>.
>
> ```text
> IA RESPONSÁVEL
> │  ética, lei, impacto social, ciclo de
> │  vida até a desativação
> │
> └─ EXPLICABILIDADE (XAI)
>      mostrar entradas, saídas e o peso
>      de cada parte no resultado
> ```
>
> "Sinônimos" ou "uma implica a outra"? Falso: <mark style="background:rgba(255,0,0,0.25)">um modelo caixa-preta pode cumprir a lei e a ética e continuar inexplicável</mark>.
>
> **O erro clássico:**
> - Marcar como certa a frase que iguala os dois conceitos (foi a incorreta da RFB 2023).
> - Achar que a autonomia da IA dispensa a supervisão humana.

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q73 (gab. C · definitivo)
> **Trecho usado:** "IA Responsável não é sinônimo de IA Explicável. [...] Uma IA pode ser responsável e ainda ser opaca."
> **Como cobrou:** assinalar a incorreta sobre Responsible AI; a incorreta é "(C) A Responsible AI é sinônimo de IA Explicável"; (D) e (E) estão certas
> **Lastro:** PDF IA, p. 40 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q73]]

> [!example]- Cobrado em prova (FGV, questões dos PDFs Flu. 24 e 25)
> - **FGV, RFB 2023** → a incorreta: Responsible AI "é sinônimo" de IA Explicável (gab. C) (IA, p. 218).
> - FGV, CNU 2025 → informar entradas, saídas e funcionamento do algoritmo e como cada parte contribui: **explicabilidade** (gab. A) (IA, p. 199).
> - FGV, Câmara dos Deputados 2024 → XAI reúne técnicas para que humanos compreendam, confiem e gerenciem a IA (gab. C) (IA, p. 211).
> - FGV, TCE-PA 2024 → diretriz ética da IA generativa: **FAT** (justiça, responsabilidade, transparência) (gab. C) (IA, p. 215).
> - FGV, CNU 2025 → I e II: cumprir a regulação e proteger a privacidade; III errada, a autonomia da IA não se sobrepõe à supervisão humana (gab. B) (IA, p. 196).
> - FGV, Câmara dos Deputados 2024 → regulação: padrões internacionais e marcos jurídicos (gab. A) (IA, p. 208).
> - FGV, Câmara dos Deputados 2024 → a autonomia jurídica da IA não é reconhecida; a responsabilidade recai sobre humanos (gab. C) (IA, p. 208).
> - FGV, Câmara dos Deputados 2024 → réplica de pessoa por IA: Código Civil (personalidade) e LGPD se aplicam, no que couber (gab. C) (IA, p. 209).
> - FGV, Câmara dos Deputados 2024 → a IA segue a lei de dados do país onde é **usada e ofertada** (gab. B) (IA, p. 210).
> - FGV, Câmara dos Deputados 2024 → nos tribunais, IA como **ferramenta auxiliar**, com transparência como regra (gab. B) (IA, p. 211).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Discriminação algorítmica e viés]]: a justiça e a equidade dos princípios, vistas pelo lado do viés.
> - [[P2 - Fluência de Dados CD#Conceitos Iniciais e Gerais de IA]]: a regra do país onde a IA é usada, já na nota.


## Política de IA da Receita Federal (Portaria RFB 647/2026)

*(Portaria RFB nº 647, de 5/02/2026, publicada no DOU de 12/02/2026, seção 1, p. 60; texto oficial do sistema de normas da Receita em `inbox/RFB/fontes-oficiais/Portaria RFB 647-2026 (normas RFB, baixado 2026-12-18).txt`. Item 14.5 do conteúdo programático provisório de Fluência em Dados da RFB, 2026. Gravado em 18/12/2026.)*

### Portaria RFB 647/2026: alcance, conceitos e princípios (arts. 1º a 6º)
- [ ] status [dom:: 0] [peso:: 3]

**Alcance (art. 1º):** a Política fixa diretrizes, princípios, limites e salvaguardas para o <mark>uso, o desenvolvimento, a contratação, a implantação, o monitoramento e a desativação</mark> de soluções de IA na RFB, visando à melhoria do desempenho operacional e ao uso responsável, e assegura à sociedade a <mark>competência decisória exclusiva do agente público</mark>. Deve ser observada por **todos os usuários** dos ambientes informatizados: agente político, servidor, empregado público, prestador de serviços, terceiro colaborador ou quem exerça, ainda que transitoriamente ou sem remuneração, mandato, cargo, emprego, função ou atividade na RFB (§§ 1º e 2º).

**Conceitos (art. 2º, 17 incisos).** Os que mais rendem prova:

| Conceito | Definição na portaria |
| --- | --- |
| **IA** (V) | Sistema baseado em máquina que, para objetivos explícitos ou implícitos, gera saídas (previsões, conteúdos, recomendações ou decisões) a partir de inferências, com variados níveis de autonomia e adaptabilidade |
| **IA generativa** (VI) | Categoria específica de IA que produz **conteúdo novo e original** (textos, imagens, sons ou códigos) a partir de padrões aprendidos |
| **Caso de uso** (VII) × **solução** (VIII) | O caso de uso é o problema ou oportunidade mapeado pela **área de negócio**; a solução é o sistema que implementa técnicas de IA para um ou mais casos de uso, próprios ou de terceiros |
| **Estágio experimental** (IX) | Solução **temporária** para protótipos ou provas de conceito; <mark>vedado o uso como piloto ou em ambiente produtivo</mark> |
| **Nível de acurácia** (X) | Grau de exatidão dos resultados em relação ao objetivo, aferido por indicadores **quantitativos** |
| **Explicabilidade** (XII) | Capacidade de apresentar, de forma compreensível ao ser humano, as razões, os fatores ou o processo que levaram ao resultado |
| **Soberania do modelo** (XIII) | Grau de **controle institucional** da RFB sobre armazenamento, execução e evolução do modelo, para evitar dependências indevidas |
| **Alucinação** (XIV) | Informações inexatas, irrelevantes ou totalmente fabricadas, **mesmo que pareçam confiáveis e coerentes** |
| **Viés** (XV) | Valoração ou desvalorização **indevida** de informações em favor ou em detrimento de pessoas, coisas ou ideias |
| **Alfabetização em IA** (XVI) | Conhecimentos e competências críticas para compreender a **natureza probabilística** das soluções, exercer supervisão humana informada e reconhecer, mitigar e reportar riscos |
| **Curador de IA generativa** (XVII) | **Servidor da área de negócio**, formalmente designado para acompanhar a solução, zelar pela qualidade e acurácia e identificar, comunicar e mitigar riscos |

Também são conceituados ambiente informatizado (I), área de negócio (II), dado pessoal (III), dado sigiloso (IV) e modelo de IA (XI).

> [!quote]- Texto literal: Art. 2º da Portaria RFB 647/2026 (sistema de normas da Receita; DOU de 12/02/2026)
> Art. 2º Para fins do disposto nesta Portaria, consideram-se:
>
> I - ambiente informatizado da Secretaria Especial da Receita Federal do Brasil: conjunto de ativos e recursos de tecnologia da informação e comunicação que compõem o ecossistema digital do órgão, compreendendo infraestruturas, redes, hardwares, softwares, bancos de dados e serviços de processamento e armazenamento, <mark>independentemente de sua localização física</mark>, natureza da hospedagem ou modalidade de acesso;
>
> II - área de negócio: unidade administrativa da Secretaria Especial da Receita Federal do Brasil <mark>competente para dispor sobre determinado assunto</mark> ou processo de trabalho;
>
> III - dado pessoal: informação relacionada a pessoa natural <mark>identificada ou identificável</mark>;
>
> IV - dado sigiloso: dado <span class="g-cond">submetido temporariamente à restrição</span> de acesso público em razão de sua imprescindibilidade para a segurança da sociedade e do Estado e aquele abrangido pelas demais hipóteses de sigilo estabelecidas pela legislação;
>
> V - inteligência artificial - IA: sistema baseado em máquina que, para objetivos explícitos ou implícitos, permite, a partir das informações recebidas e <mark>mediante inferências, a geração de saídas</mark>, tais como previsões, conteúdos, recomendações ou decisões, que podem influenciar ambientes físicos ou virtuais, com variados níveis de autonomia e adaptabilidade;
>
> VI - IA generativa: categoria específica de IA capaz de produzir <mark>conteúdo novo e original</mark>, incluindo textos, imagens, sons ou códigos, a partir de padrões aprendidos;
>
> VII - caso de uso de IA: problema, demanda ou oportunidade mapeada pela área de negócio da Secretaria Especial da Receita Federal do Brasil que potencialmente pode ser atendida, <span class="g-cond">total ou parcialmente</span>, por solução de IA, compreendendo finalidade, escopo, requisitos, riscos e resultados esperados;
>
> VIII - solução de IA: sistema que implementa técnicas de IA para viabilizar um ou mais casos de uso, sejam <mark>próprios ou de terceiros</mark>;
>
> IX - solução de IA em estágio experimental: solução de IA de caráter temporário, que tem por objetivo produzir <mark>protótipos ou provas de conceito</mark> para testes e apurações de viabilidade e eficácia, sendo <span class="g-cond">vedado seu uso como piloto ou em ambiente produtivo</span>;
>
> X - nível de acurácia da IA: <mark>grau de exatidão</mark> com que a solução de IA produz resultados corretos em relação ao objetivo para o qual foi desenvolvida, aferido por indicadores quantitativos definidos no processo de avaliação e monitoramento do modelo;
>
> XI - modelo de IA: estrutura computacional composta por algoritmos e parâmetros <mark>treinados a partir de grandes volumes de dados</mark>, capaz de identificar padrões, inferir relações ou gerar resultados para apoiar ou automatizar análises, decisões ou interações;
>
> XII - explicabilidade: no contexto da IA, refere-se à capacidade de um sistema ou modelo de IA de apresentar, <mark>de forma compreensível ao ser humano</mark>, as razões, os fatores ou o processo que levaram ao resultado ou à decisão produzida;
>
> XIII - soberania do modelo de IA: <mark>grau de controle institucional</mark> da Secretaria Especial da Receita Federal do Brasil sobre o armazenamento, a execução e a evolução de um modelo de IA, visando evitar dependências indevidas e preservar a segurança e a autonomia da Instituição;
>
> XIV - alucinação: situação em que um modelo de IA gera informações inexatas, irrelevantes ou totalmente fabricadas, <mark style="background:rgba(255,0,0,0.25)">mesmo que pareçam confiáveis e coerentes</mark>;
>
> XV - viés: <mark>valoração ou desvalorização indevida</mark> de informações em favor ou em detrimento de pessoas, coisas ou ideias;
>
> XVI - alfabetização em IA (AI literacy): desenvolvimento de conhecimentos, habilidades e competências críticas relativas à IA, que permite ao usuário:
>
> a) compreender o funcionamento, as limitações e a natureza probabilística das soluções;
>
> b) exercer <mark>supervisão humana informada</mark> e interpretar criticamente os resultados das soluções; e
>
> c) <mark>reconhecer, mitigar e reportar riscos</mark> técnicos, éticos e sociotécnicos associados ao seu uso; e
>
> XVII - curador de solução de IA generativa: servidor da área de negócio, <span class="g-cond">formalmente designado</span> para:
>
> a) acompanhar o funcionamento da solução de IA generativa;
>
> b) zelar pela <mark>qualidade e acurácia</mark> dos resultados obtidos no uso da solução de IA generativa; e
>
> c) identificar, comunicar e mitigar riscos, desvios de finalidade ou comportamentos inadequados.

**Finalidades (art. 3º):** as soluções desenvolvidas devem promover a melhoria do desempenho operacional, a qualificação dos serviços ao cidadão e a inovação responsável alinhada aos objetivos estratégicos.

**Princípios (art. 4º), observados <mark>cumulativamente</mark>:**
1. preservação da autonomia e da supervisão humana: a IA <mark>apoia, e não substitui</mark>, a decisão humana;
2. abordagem centrada no ser humano: produtividade e bem-estar de servidores e cidadãos, e nada de manipulação, coação ou influência indevida;
3. direitos humanos, dignidade e equidade, com prevenção contínua de vieses e discriminações;
4. privacidade e proteção de dados, respeitado o sigilo legal;
5. transparência: informar o usuário quando houver uso de IA e assegurar explicabilidade e auditabilidade <mark>proporcionais ao risco</mark>;
6. segurança, resiliência e não maleficência;
7. inovação responsável e eficiência institucional;
8. responsabilização e prestação de contas, com papéis claros em todo o ciclo de vida;
9. capacitação contínua sobre uso responsável;
10. melhoria contínua das práticas de uso, desenvolvimento e governança.

> [!quote]- Texto literal: Art. 4º da Portaria RFB 647/2026 (sistema de normas da Receita; DOU de 12/02/2026)
> Art. 4º No uso de tecnologia de IA, deverão ser observados, <span class="g-cond">cumulativamente</span>, os seguintes princípios:
>
> I - preservação da autonomia e da supervisão humana, de forma a assegurar que a IA <mark style="background:rgba(255,0,0,0.25)">apoie, e não substitua, a decisão humana</mark>;
>
> II - adoção de abordagem centrada no ser humano, para assegurar que o uso da IA:
>
> a) contribua para a produtividade e o bem-estar de servidores e cidadãos; e
>
> b) <span class="g-cond">não se destine à manipulação</span>, coação ou influência indevida para promover comportamentos ou decisões específicos;
>
> III - garantia de direitos humanos, dignidade e equidade, mediante prevenção contínua de vieses e discriminações, de forma a garantir decisões justas e imparciais;
>
> IV - privacidade e proteção de dados, com respeito ao sigilo legal e à proteção de dados pessoais;
>
> V - transparência, com informação clara aos usuários quando houver uso de IA e assegurar explicabilidade e auditabilidade <span class="g-cond">proporcionais ao risco</span>, priorizando soluções que viabilizem tais atributos;
>
> VI - segurança, resiliência e não maleficência, com adoção de salvaguardas que assegurem operação segura e resiliente, prevenindo falhas, vulnerabilidades e impactos adversos aos cidadãos, aos dados protegidos e às atividades institucionais;
>
> VII - inovação responsável e eficiência institucional, com estímulo à aplicação da IA para ganhos de eficiência e melhoria da qualidade do serviço ao cidadão, observadas as salvaguardas de segurança e ética;
>
> VIII - <mark>responsabilização e prestação de contas</mark>, com definição clara de papéis e responsabilidades ao longo do ciclo de vida das soluções de IA;
>
> IX - promoção de capacitação contínua sobre o uso responsável da IA, com atenção às suas capacidades, limitações, riscos e à mitigação de vieses; e
>
> X - melhoria contínua e o compromisso permanente com a evolução das práticas de uso, desenvolvimento e governança de IA, de forma a assegurar a atualização das soluções de IA frente ao ritmo acelerado das mudanças tecnológicas na área.

**Decisão humana (art. 5º):** as soluções de IA <mark>não substituem, não condicionam e nem vinculam</mark> as competências legais dos agentes públicos. A decisão final e a prática do ato administrativo decorrente do uso de IA <mark>competem exclusivamente ao agente público responsável</mark>, que exerce juízo crítico e independente sobre o resultado e responde pela decisão (parágrafo único).

**Vedação (art. 6º):** é vedado desenvolver ou usar IA incompatível com direitos fundamentais, valores democráticos ou garantias constitucionais, por causar prejuízos graves ou irreversíveis, incluindo, entre outros, sistemas de <mark>manipulação subliminar de comportamento, pontuação social ou vigilância massiva e indiscriminada</mark>.

> [!quote]- Texto literal: Arts. 5º e 6º da Portaria RFB 647/2026 (sistema de normas da Receita; DOU de 12/02/2026)
> Art. 5º As soluções de IA utilizadas no âmbito da Secretaria Especial da Receita Federal do Brasil <mark style="background:rgba(255,0,0,0.25)">não substituem, não condicionam e nem vinculam</mark> o exercício das competências legais atribuídas aos agentes públicos nos termos da legislação vigente.
>
> Parágrafo único. A decisão final e a prática de ato administrativo decorrente do uso de solução de IA competem <span class="g-cond">exclusivamente</span> <mark>ao agente público responsável</mark>, que deverá exercer juízo crítico e independente sobre os resultados de análises, recomendações, classificações ou resultados automatizados gerados pela solução, sendo responsável pela respectiva decisão.
>
> Art. 6º <span class="g-cond">É vedado</span> o desenvolvimento ou utilização de sistemas de IA cujo uso seja incompatível com direitos fundamentais, valores democráticos ou garantias constitucionais, por envolver práticas que causam prejuízos graves ou irreversíveis às pessoas ou à sociedade, incluindo, entre outros, sistemas voltados à manipulação subliminar de comportamento, à <mark>pontuação social ou à vigilância massiva</mark> e indiscriminada.

> [!tip]- Lupa: o que é da Portaria 647 e o que é conceito geral de IA responsável
> **A ideia:** a portaria reaproveita os princípios gerais de IA responsável (transparência, explicabilidade, viés, privacidade), mas acrescenta regras próprias da RFB. São elas que distinguem uma alternativa certa de uma "quase certa".
>
> **O passo a passo:**
> 1. Os princípios do art. 4º valem **cumulativamente**, não um ou outro.
> 2. Explicabilidade e auditabilidade são **proporcionais ao risco**, não absolutas.
> 3. A IA **não substitui, não condiciona e não vincula** a competência do agente, e <span class="g-comp">a decisão final é **exclusiva** dele</span> (art. 5º).
> 4. A vedação do art. 6º traz exemplos ("entre outros"), não uma lista fechada.
> 5. A solução experimental é **temporária** e <span class="g-cond">nunca piloto nem produção</span> (art. 2º, IX).
>
> **O erro clássico:**
> - Dizer que a IA pode decidir sozinha em casos de baixo risco, ou que a recomendação da IA vincula o auditor.
> - Tratar o curador como qualquer usuário (é <mark style="background:rgba(255,0,0,0.25)">**servidor da área de negócio formalmente designado**</mark>).
> - Dar a vigência como 05/02/2026 (é a data da portaria; ela vigora na <span class="g-prazo">**publicação**, em 12/02/2026</span>, art. 27).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#IA responsável e explicável]]: os princípios gerais (transparência, explicabilidade, FAT, *human-in-the-loop*) que a portaria aplica na RFB.
> - [[P2 - Fluência de Dados CD#Discriminação algorítmica e viés]]: o viés do art. 2º, XV, e a prevenção do art. 4º, III.
> - [[P2 - Fluência de Dados CD#Engenharia de prompt]]: alucinação e IA generativa, que o art. 2º, VI e XIV, define.

### Portaria RFB 647/2026: governança, curador e desenvolvimento de modelos (arts. 7º a 14)
- [ ] status [dom:: 0] [peso:: 3]

**Matriz de direitos de decisão (art. 7º):**

| Decisão | Quem decide | Sobre o quê |
| --- | --- | --- |
| **De negócio** | <mark>Área de negócio</mark> | Valor público, viabilidade para o negócio e **aceitação dos riscos operacionais** do caso de uso |
| **Tecnológica** | <mark>Cotec</mark> (Coordenação-Geral de Tecnologia e Segurança da Informação) | Arquitetura, viabilidade técnica, segurança da informação, integridade dos modelos e infraestrutura |
| **Ética e estratégica** | <mark>CTSI</mark> (Comitê de Tecnologia e Segurança da Informação) | Aderência à estratégia institucional, riscos éticos relevantes, dilemas éticos, vieses e direitos humanos |

> [!quote]- Texto literal: Art. 7º da Portaria RFB 647/2026 (sistema de normas da Receita; DOU de 12/02/2026)
> Art. 7º A governança de IA na Secretaria Especial da Receita Federal do Brasil observará a seguinte matriz de direitos de decisão:
>
> I - decisões de negócio: <span class="g-comp">a área de negócio</span> é a unidade responsável por decisões relativas ao valor público, à viabilidade para o negócio e à <mark>aceitação dos riscos operacionais</mark> associados aos casos de uso de IA;
>
> II - decisões tecnológicas: a Coordenação-Geral de Tecnologia e Segurança da Informação - <span class="g-comp">Cotec</span> é a unidade responsável por decisões relativas à arquitetura, à <mark>viabilidade técnica</mark>, à segurança da informação, à integridade dos modelos e à infraestrutura tecnológica das soluções de IA; e
>
> III - decisões éticas e estratégicas: o Comitê de Tecnologia e Segurança da Informação - <span class="g-comp">CTSI</span> é o responsável por decisões relacionadas à aderência dos casos de uso de IA à estratégia institucional, à <mark>avaliação dos riscos éticos relevantes</mark>, bem como à deliberação, em nível institucional, sobre dilemas éticos, vieses e conformidade com os princípios de direitos humanos.

**CTSI (art. 8º):** aprova e prioriza os casos de uso; analisa e delibera sobre soluções de <mark>risco moderado</mark> e sobre os **tratamentos** das de <mark>risco alto ou extremo</mark>, nos termos da Declaração de Apetite de Riscos da RFB; acompanha desempenho, segurança e explicabilidade; determina medidas corretivas, mitigatórias ou preventivas; delibera sobre revisão, suspensão ou descontinuação; propõe atualizações da Política.
- A solução **em estágio experimental** pode ser desenvolvida <mark>sem a aprovação do CTSI</mark>, para estimular a inovação (§ 1º).
- O CTSI pode criar <mark style="background:#fff88f">**tipologias de casos de uso automaticamente aprovadas**</mark>, sem análise individual, por nível de risco, similaridade com soluções já aprovadas ou critérios técnicos prévios (§ 2º).

> [!quote]- Texto literal: Art. 8º da Portaria RFB 647/2026 (sistema de normas da Receita; DOU de 12/02/2026)
> Art. 8º Compete ao <span class="g-comp">CTSI</span>, no que se refere à governança de IA:
>
> I - <mark>aprovar e priorizar os casos de uso</mark> de IA, em alinhamento aos objetivos estratégicos institucionais e aos níveis de risco aceitáveis;
>
> II - analisar e <mark style="background:rgba(255,0,0,0.25)">deliberar sobre soluções de IA que apresentem risco moderado</mark>, bem como sobre os tratamentos de soluções de IA que apresentem risco alto ou extremo, nos termos da Declaração de Apetite de Riscos da Secretaria Especial da Receita Federal do Brasil;
>
> III - acompanhar o desempenho, a segurança, a explicabilidade das soluções de IA e sua aderência ao interesse público;
>
> IV - determinar medidas corretivas, mitigatórias ou preventivas diante de riscos ou incidentes relacionados ao uso de IA;
>
> V - deliberar sobre a necessidade de revisão, suspensão ou descontinuação de soluções de IA que apresentem riscos altos ou extremos, obsolescência, não conformidade ou impacto indevido; e
>
> VI - propor atualizações e aprimoramentos da Política de que trata esta Portaria.
>
> § 1º O disposto no inciso I do caput <span class="g-cond">não se aplica às soluções de IA em estágio experimental</span>, as quais poderão ser desenvolvidas <span class="g-cond">sem a aprovação do CTSI</span>, com o objetivo de estimular a inovação institucional.
>
> § 2º O CTSI poderá, mediante deliberação, estabelecer tipologias de casos de uso de IA que, em razão do seu nível de risco, da similaridade com soluções já aprovadas ou de critérios técnicos previamente definidos, sejam consideradas automaticamente aprovadas, <mark>dispensando análise individual</mark>.

**Cotec (arts. 9º e 10):** faz a governança **tecnológica**: gere o **catálogo institucional** de soluções (finalidade, responsáveis, riscos, modelos, curadores, nível de acurácia e tipos de dados permitidos); propõe padrões e requisitos de segurança; faz a **análise técnica** dos casos de uso; gere ambientes e infraestrutura; define critérios técnicos de classificação de risco; mantém o **canal** de comunicação de incidentes, alucinações e vieses; apoia as áreas de negócio quanto aos curadores; e dá apoio técnico ao CTSI. Os casos de uso vão <mark>primeiro à Cotec</mark>, que consolida os subsídios para a deliberação do CTSI; a análise de impacto e dos riscos **de negócio** é da área de negócio (art. 10).

**IA generativa (art. 11):** exige controles adicionais proporcionais ao risco, <mark>de responsabilidade da área de negócio</mark>: designação de **curador**, definição do **nível de acurácia aceitável** e **monitoramento contínuo** dos resultados.

**Curador (art. 12, 8 atribuições):** monitorar continuamente as respostas; assegurar o nível de acurácia aceitável e comunicar desvios; verificar alucinações, vieses, comportamentos anômalos e desvios de finalidade; supervisionar a qualidade dos dados e as alterações no grau de sigilo; acompanhar a evolução dos modelos; registrar evidências para rastreabilidade e auditoria; atuar com a área de negócio e a Cotec nos ajustes; comunicar **imediatamente** à Cotec e à área de negócio o resultado inesperado ou de risco. Tem acesso a registros, logs e, quando disponíveis, <mark>prompts, saídas e metadados</mark>, exclusivamente para supervisão, rastreabilidade, auditoria e melhoria contínua (parágrafo único).

> [!quote]- Texto literal: Arts. 11 e 12 da Portaria RFB 647/2026 (sistema de normas da Receita; DOU de 12/02/2026)
> Art. 11. As soluções de IA generativa no âmbito da Secretaria Especial da Receita Federal do Brasil deverão contar com controles adicionais proporcionais ao risco, <mark>de responsabilidade da área de negócio</mark>, incluindo a designação de curador, a definição do nível de acurácia aceitável e o monitoramento contínuo dos resultados produzidos.
>
> Art. 12. Compete ao curador de solução de IA generativa:
>
> I - monitorar, de forma contínua, as respostas e os resultados produzidos pela solução, avaliando sua qualidade, precisão e aderência ao caso de uso;
>
> II - assegurar o atendimento ao <mark>nível de acurácia aceitável</mark> definido para o caso de uso, comunicando tempestivamente quaisquer desvios;
>
> III - verificar a existência de alucinações, vieses, comportamentos anômalos ou desvios de finalidade, adotando as medidas corretivas cabíveis;
>
> IV - realizar supervisão contínua da qualidade dos dados utilizados e processados pela solução de IA, bem como possíveis alterações no grau de sigilo dos dados, avaliando riscos e reportando aos responsáveis;
>
> V - acompanhar a evolução dos modelos e suas atualizações, avaliando impactos no desempenho, segurança e confiabilidade da solução;
>
> VI - registrar evidências relevantes sobre o comportamento da solução, para fins de rastreabilidade, auditoria e melhoria contínua;
>
> VII - atuar em coordenação com a área de negócio e com a Cotec para o aprimoramento da solução e para a implementação de ajustes, reavaliações ou restrições de uso; e
>
> VIII - comunicar <span class="g-cond">imediatamente</span> <span class="g-comp">à Cotec e à área de negócio</span> qualquer desempenho, comportamento ou resultado inesperado, inadequado ou que represente risco à Instituição, aos dados protegidos ou ao cidadão.
>
> Parágrafo único. Para o cumprimento de suas atribuições, o curador de solução de IA generativa deverá dispor de acesso aos registros, logs e demais informações técnicas relevantes sobre o funcionamento da solução, inclusive, quando disponíveis e observadas as restrições legais, técnicas e contratuais, os prompts, as saídas geradas e os metadados associados, <span class="g-cond">exclusivamente para fins de supervisão</span>, rastreabilidade, auditoria e melhoria contínua.

**Desenvolvimento e treinamento (art. 13, 10 incisos):** amostras de dados **representativas**, para evitar vieses; dados pessoais e sigilosos conforme os normativos; **rastreabilidade e versionamento** dos conjuntos de dados, associados às versões dos modelos; privacidade, segurança e ética **desde a concepção**; prioridade a modelos com explicabilidade e auditabilidade proporcionais ao risco; <mark>preferência por código aberto, quando compatível com a segurança</mark>; governança de dados; interfaces de programação (APIs) para interoperabilidade; armazenamento e execução em ambientes compatíveis com os padrões de segurança e soberania da RFB; robustez e resiliência.

**Soberania (art. 14):** privilegiar o <mark>maior grau de soberania e controle institucional</mark> sobre os modelos, com prioridade a ambientes sob governança técnica da RFB. Modelo em ambiente **externo ou não soberano** depende de **avaliação técnica da Cotec** (segurança, proteção de dados, integridade do modelo, acessos indevidos), observadas as instâncias de governança quando houver aceitação de riscos (parágrafo único).

> [!quote]- Texto literal: Arts. 13 e 14 da Portaria RFB 647/2026 (sistema de normas da Receita; DOU de 12/02/2026)
> Art. 13. No desenvolvimento de soluções de IA e no treinamento de modelos de IA no âmbito da Secretaria Especial da Receita Federal do Brasil, deverão ser observados:
>
> I - a utilização de <mark>amostras de dados representativas</mark>, de modo a evitar vieses e assegurar equidade nas conclusões;
>
> II - o emprego de dados pessoais e de dados sigilosos em conformidade com os normativos vigentes;
>
> III - a confiabilidade dos dados de treinamento, com mecanismos de rastreabilidade e versionamento dos conjuntos de dados utilizados, associados às versões dos modelos, <span class="g-cond">sempre que tecnicamente possível</span>;
>
> IV - a adoção de práticas de desenvolvimento responsáveis, incorporando, desde a concepção, princípios de privacidade, segurança, direitos humanos e ética com mecanismos de monitoramento contínuo da conformidade ao longo de todo o ciclo de vida;
>
> V - a priorização de modelos de IA que viabilizem explicabilidade e auditabilidade proporcionais ao risco e ao impacto do caso de uso;
>
> VI - a preferência, <span class="g-cond">quando compatível com os requisitos de segurança</span>, por soluções e modelos de <mark>código aberto</mark> que favoreçam transparência, interoperabilidade e colaboração;
>
> VII - a aderência às regras de governança de dados;
>
> VIII - a utilização, quando aplicável, de interfaces de programação que permitam interoperabilidade e reaproveitamento de módulos por outros sistemas;
>
> IX - o armazenamento e a execução dos modelos de IA em ambientes compatíveis com os padrões de segurança da informação e soberania adotados pela Secretaria Especial da Receita Federal do Brasil, observados os controles mínimos necessários à proteção da integridade, disponibilidade e confidencialidade; e
>
> X - a robustez e a resiliência, de forma a garantir o funcionamento adequado diante de falhas, incidentes ou tentativas de comprometimento da segurança.
>
> Art. 14. Deverá ser privilegiado, <span class="g-cond">sempre que possível</span>, <mark>o maior grau de soberania</mark> e de controle institucional sobre os modelos de IA, com priorização de ambientes sob governança técnica da Secretaria Especial da Receita Federal do Brasil e avaliação técnica de riscos nos casos de uso de modelos externos ou não soberanos.
>
> Parágrafo único. A utilização de modelos de IA em ambientes externos ou não soberanos <mark>dependerá de avaliação técnica</mark> quanto aos controles de segurança, proteção de dados, integridade do modelo e prevenção de acessos indevidos, a ser realizada pela <span class="g-comp">Cotec</span>, observadas as instâncias de governança aplicáveis quando envolver aceitação de riscos.

> [!tip]- Lupa: quem decide o quê
> **A ideia:** três atores, três tipos de decisão.
>
> ```text
> ÁREA DE NEGÓCIO: o porquê
> │  valor, risco de negócio, curador
> ├─ "aceitar o risco operacional"
> └─ "designar o curador"
>      arts. 7º, I, e 11
>
> COTEC: o como
> │  técnica, segurança, catálogo,
> │  canal de incidentes
> └─ "catálogo", "análise técnica",
>    "modelo externo"
>      arts. 9º e 14
>
> CTSI: o se pode
> │  ética, estratégia, aprovação dos
> │  casos de uso
> ├─ "aprovar e priorizar caso de uso"
> ├─ "risco moderado", "dilema ético"
> └─ "tratamento do risco alto ou extremo"
>      arts. 7º, III, e 8º
> ```
>
> O caminho é <mark style="background:#fff88f">**Cotec antes, CTSI depois**</mark> (art. 10).
>
> **O erro clássico:**
> - Dizer que o CTSI precisa aprovar a solução experimental (<span class="g-cond">o § 1º do art. 8º dispensa</span>).
> - Pôr o curador sob a Cotec (ele é <span class="g-comp">servidor da área de negócio</span>, art. 2º, XVII).
> - Dizer que a portaria proíbe modelos externos (ela <mark style="background:rgba(255,0,0,0.25)">os admite com avaliação técnica da Cotec</mark>).
> - Dizer que ela exige código aberto (é **preferência**, e só quando compatível com a segurança).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Governança × Gestão, papéis, documentos e modelos operacionais]]: a separação entre quem decide (governança) e quem executa (gestão), que a matriz do art. 7º aplica à IA.
> - [[P2 - Fluência de Dados CD#Processamento de Linguagem Natural e LLMs]]: os modelos de linguagem que o curador de IA generativa supervisiona.
> - [[P2 - Fluência de Dados CD#Avaliação de modelos: holdout, K-Fold, acurácia, matriz de confusão e MSE]]: a acurácia como indicador quantitativo, base do "nível de acurácia aceitável" do art. 11.

### Portaria RFB 647/2026: uso, rastreabilidade, capacitação e disposições finais (arts. 15 a 27)
- [ ] status [dom:: 0] [peso:: 3]

**Uso (arts. 15 e 16):** o uso de IA no ambiente informatizado da RFB é <mark>restrito às soluções desenvolvidas, contratadas ou homologadas</mark> pela instituição, em ambiente seguro e sob sua governança. A inserção de **dados pessoais e sigilosos** em soluções de IA é <mark>vedada, salvo se expressamente autorizada</mark>; a Cotec mantém um repositório com as soluções autorizadas a usar esses dados e as condições de uso (§ 1º). A vedação **não se aplica** à solução em estágio experimental realizada em <mark>estação de trabalho institucional ou ambiente experimental institucional</mark>, observadas as medidas de segurança e proteção de dados (§ 2º).

> [!quote]- Texto literal: Arts. 15 e 16 da Portaria RFB 647/2026 (sistema de normas da Receita; DOU de 12/02/2026)
> Art. 15. O uso de IA no ambiente informatizado da Secretaria Especial da Receita Federal do Brasil <span class="g-cond">é restrito às soluções</span> <mark>desenvolvidas, contratadas ou homologadas</mark> pela Instituição, em ambiente seguro e sob sua governança.
>
> Art. 16. A inserção de dados pessoais e de dados sigilosos em soluções de IA <mark style="background:rgba(255,0,0,0.25)">é vedada, salvo se expressamente autorizada</mark>.
>
> § 1º A Cotec deverá manter repositório atualizado e acessível aos usuários do ambiente informatizado da Secretaria Especial da Receita Federal do Brasil, que contenha a relação das soluções de IA autorizadas a utilizar dados pessoais ou sigilosos, bem como as respectivas condições de uso.
>
> § 2º O disposto no caput <span class="g-cond">não se aplica às soluções de IA em estágio experimental</span>, <span class="g-cond">desde que</span> realizadas em estação de trabalho institucional ou em ambiente experimental institucional, observadas as medidas de segurança da informação e de proteção de dados aplicáveis.

**Responsabilidade do usuário (arts. 17 e 18):** o usuário responde pelas informações que fornece à IA; por **revisar, validar e checar fatos** e avaliar vieses do que a IA produz; e por **justificar e responder** pelo uso das informações geradas em processos de trabalho ou decisões. Deve **comunicar** alucinação, viés, desvio de finalidade, comportamento anômalo ou resultado incompatível ou de risco; a Cotec divulga internamente o canal oficial.

> [!quote]- Texto literal: Arts. 17 e 18 da Portaria RFB 647/2026 (sistema de normas da Receita; DOU de 12/02/2026)
> Art. 17. Os usuários de soluções de IA são responsáveis:
>
> I - pelas informações fornecidas às soluções de IA;
>
> II - por <mark>revisar, validar e checar fatos</mark> e avaliar eventuais vieses dos conteúdos produzidos por IA; e
>
> III - por justificar e responder pelo uso, em processos de trabalho ou decisões, das informações geradas por IA.
>
> Art. 18. Os usuários de soluções de IA da Secretaria Especial da Receita Federal do Brasil <mark>deverão comunicar quaisquer ocorrências</mark> de alucinação, viés, desvio de finalidade, comportamento anômalo ou resultado incompatível com os parâmetros estabelecidos para a solução, ou que representem risco aos dados, ao cidadão ou à instituição.
>
> Parágrafo único. <span class="g-comp">A Cotec</span> deverá divulgar, no âmbito interno da Secretaria Especial da Receita Federal do Brasil, o canal oficial destinado ao recebimento dessas comunicações.

**Rastreabilidade, monitoramento e auditoria (arts. 19 a 21):**
- **Registros mínimos** (art. 19, 7 itens): autorização para início, evolução ou contratação; descrição do problema; objetivos esperados; avaliação de impacto sobre a instituição e a sociedade; principais decisões e parâmetros técnicos de cada etapa; dados de treinamento e operação, com as autorizações; incidentes significativos e medidas de correção. A <span class="g-comp">**Cotec mantém o ambiente**</span> de registros; a <span class="g-comp">**área de negócio registra**</span> e responde pelas informações (parágrafo único).
- Toda solução desenvolvida, contratada ou homologada é <mark>monitorada continuamente</mark> (desempenho, acurácia, segurança, vieses, aderência ao caso de uso, conforme o risco) e está sujeita a **auditorias técnicas e de conformidade**; a periodicidade sai de normas técnicas da Cotec (art. 20).
- Irregularidade, incidente ou desvio relevante leva a <mark>medidas imediatas</mark> (corretivas, mitigatórias ou de suspensão), determinadas pela **Cotec com a área de negócio**, com **posterior** submissão ao CTSI, que delibera sobre continuidade, restrição ou retomada (art. 21).

> [!quote]- Texto literal: Arts. 19 a 21 da Portaria RFB 647/2026 (sistema de normas da Receita; DOU de 12/02/2026)
> Art. 19. Devem ser mantidos, no mínimo, os registros relativos a:
>
> I - autorização para início, evolução ou contratação de soluções de IA;
>
> II - descrição do problema a ser tratado com o uso de IA;
>
> III - descrição dos objetivos esperados com a solução de IA;
>
> IV - avaliação de impacto do uso de IA sobre a Instituição e a sociedade;
>
> V - principais decisões e parâmetros técnicos das etapas de planejamento, desenvolvimento, testes, implantação e monitoração das soluções de IA;
>
> VI - definição dos dados utilizados para treinamento e operação, com as respectivas autorizações; e
>
> VII - incidentes significativos e as medidas de correção adotadas.
>
> Parágrafo único. Compete <span class="g-comp">à Cotec</span> manter o ambiente institucional de registros de que trata este artigo, <mark>cabendo à área de negócio o registro</mark>, a atualização e a responsabilidade pelas informações.
>
> Art. 20. Toda solução de IA desenvolvida, contratada ou homologada pela Secretaria Especial da Receita Federal do Brasil deverá:
>
> I - ser <mark>monitorada de forma contínua</mark>, com avaliação periódica de desempenho, acurácia, segurança, vieses e aderência ao caso de uso, observado o nível de risco da solução; e
>
> II - estar sujeita a auditorias técnicas e de conformidade à Política de que trata esta Portaria.
>
> Parágrafo único. A periodicidade e os procedimentos de monitoramento, avaliação e auditoria deverão ser definidos em normas técnicas complementares a serem editadas pela <span class="g-comp">Cotec</span>.
>
> Art. 21. A identificação de irregularidades, incidentes ou desvios relevantes de desempenho de solução de IA implicará a <mark>adoção imediata de medidas corretivas, mitigatórias ou de suspensão</mark>, a serem determinadas pela Cotec em conjunto com a área de negócio, com posterior submissão das motivações e das medidas adotadas ao <span class="g-comp">CTSI</span>, para fins de avaliação e deliberação quanto à continuidade, restrição ou retomada da solução.

**Capacitação (arts. 22 e 23):** a Cotec promove **plano permanente** de capacitação e alfabetização em IA (funcionamento e limitações; riscos de alucinação, vieses e decisões automatizadas; boas práticas; princípios éticos e legais). É <mark>vedada a capacitação sobre soluções não homologadas</mark>, salvo autorização prévia da Cotec, só para avaliar soluções existentes com vistas a eventual homologação ou contratação.

**Disposições finais (arts. 24 a 27):**
- Contratos e convênios devem contemplar as normas de IA (art. 24). Nos contratos de prestação de serviços, a contratada atua <mark>exclusivamente como fornecedora de infraestrutura ou licenciamento</mark>, e é <mark>vedada a solução cujos termos de uso permitam aproveitar os dados para treinar, aperfeiçoar ou calibrar modelos</mark> próprios ou de terceiros (parágrafo único).
- A Cotec edita normas complementares, padrões técnicos e boas práticas (art. 25).
- O descumprimento é <mark>infração funcional</mark>, apurada em **processo administrativo disciplinar**, sem prejuízo das responsabilidades penal e civil (art. 26).
- Vigência: <mark>na data da publicação no DOU</mark> (art. 27), que foi em **12/02/2026**.

> [!quote]- Texto literal: Arts. 24 a 27 da Portaria RFB 647/2026 (sistema de normas da Receita; DOU de 12/02/2026)
> Art. 24. Os contratos de prestação de serviços e convênios celebrados pela Secretaria Especial da Receita Federal do Brasil devem contemplar, quando aplicáveis, as normas de IA instituídas por esta Portaria e demais normas relativas à IA.
>
> Parágrafo único. Nos contratos de prestação de serviços de que trata o caput, a contratada atuará exclusivamente como fornecedora de infraestrutura ou licenciamento, <span class="g-cond">sendo vedada</span> a adoção de soluções cujos termos de uso permitam o <mark>aproveitamento de dados para treinamento</mark>, aperfeiçoamento ou calibração de modelos de IA próprios ou de terceiros.
>
> Art. 25. A Cotec editará normas complementares, padrões técnicos e boas práticas para o uso, o desenvolvimento, a contratação, a implantação e o monitoramento de soluções de IA no âmbito da Secretaria Especial da Receita Federal do Brasil.
>
> Art. 26. O descumprimento do disposto nesta Portaria e nas demais normas relativas à IA <mark>caracteriza infração funcional</mark>, a ser apurada em processo administrativo disciplinar, <span class="g-cond">sem prejuízo</span> da aplicação das responsabilidades penal e civil.
>
> Art. 27. Esta Portaria entra em vigor <span class="g-prazo">na data de sua publicação</span> no Diário Oficial da União.

> [!tip]- Lupa: o que a solução experimental dispensa, e o que não
> **A ideia:** a portaria dá à solução experimental duas folgas para estimular a inovação, mas a amarra a protótipos e ao ambiente institucional.
>
> ```text
> SOLUÇÃO EXPERIMENTAL
> ├─ DISPENSA
> │   ├─ a aprovação do CTSI
> │   │    art. 8º, § 1º
> │   └─ a vedação de usar dados pessoais
> │      e sigilosos, desde que rode em
> │      estação de trabalho ou ambiente
> │      experimental institucional, com as
> │      medidas de segurança
> │        art. 16, § 2º
> └─ NÃO DISPENSA
>     ├─ continua temporária e proibida como
>     │  piloto ou em produção (art. 2º, IX)
>     └─ continua sujeita aos princípios
>        do art. 4º e à vedação do art. 6º
> ```
>
> **O erro clássico:**
> - Estender a dispensa do § 2º do art. 16 a qualquer computador (<mark style="background:rgba(255,0,0,0.25)">tem de ser **institucional**</mark>).
> - Dizer que a experimental pode virar piloto sem aprovação.

> [!tip]- Lupa: as vedações da portaria
> **A ideia:** quatro "é vedado" concentram as pegadinhas.
>
> | Vedação | Exceção |
> | --- | --- |
> | IA de manipulação subliminar, pontuação social, vigilância massiva e indiscriminada (art. 6º) | Nenhuma; a lista é exemplificativa ("entre outros") |
> | Inserir dado pessoal ou sigiloso em solução de IA (art. 16) | <span class="g-cond">Autorização expressa</span>; solução experimental em ambiente institucional |
> | Capacitar em solução não homologada (art. 23) | <span class="g-comp">Autorização prévia da Cotec</span>, só para avaliar a solução |
> | Solução contratada cujos termos permitam treinar modelos com os dados (art. 24, parágrafo único) | Nenhuma |
>
> **O erro clássico:**
> - Trocar "salvo se expressamente autorizada" por "salvo para fins de fiscalização".
> - Dizer que o descumprimento gera só responsabilidade civil (<mark style="background:rgba(255,0,0,0.25)">é infração funcional, apurada em PAD</mark>, sem prejuízo da penal e da civil).

> [!info]- Ponte
> - [[P2 - Fluência de Dados SGE-C#- Lei Geral de Proteção de Dados Pessoais — LGPD]]: o dado pessoal (art. 2º, III) e a proteção de dados do art. 4º, IV.
> - [[P2 - Tecnologia da Informação#Classificação de Dados]]: o dado sigiloso e o grau de sigilo que o curador acompanha (art. 12, IV).
> - [[P1 - Direito Administrativo#Processo administrativo disciplinar (arts. 143 a 182)]]: o processo em que se apura a infração funcional do art. 26.

## Índice de Jaccard (similaridade entre conjuntos)
- [ ] status [dom:: 2] [peso:: 3]

O **Índice de Jaccard** mede a similaridade entre dois conjuntos: **J(A,B) = |A ∩ B| ÷ |A ∪ B|**, ou seja, <mark style="background:#fff88f">INTERSEÇÃO ÷ UNIÃO</mark>. Quanto **maior** o índice, maior a proporção de elementos compartilhados entre os conjuntos (Bizu Guruja, Fluência de Dados, 07/10/2026, pp. 8-9, em Processamento de Linguagem Natural).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Processamento de Linguagem Natural e LLMs]] — o bizu coloca o Jaccard dentro de PLN, como medida de similaridade.

Também pode comparar caracteres dentro de palavras (interseção ÷ união das letras únicas) e apoiar correspondência aproximada (*fuzzy matching*) *(Estratégia RFB · PLN, p. 37 — nota: a p. 37 traz gralha no denominador da fórmula; a forma correta é `|A ∩ B| / |A ∪ B|`, confirmada na p. 116)*.

> [!example]- Cobrado em prova (FGV, questão do PDF Flu. 26)
> - FGV, SEFAZ-AM 2022 → `A = {bolo, vela, faca, aniversário}` e `B = {crime, vela, faca, polícia}`: interseção `2` (*vela, faca*) ÷ união `6` = **1/3** (gab. C) (PLN, p. 116).


# Bloco E: Power BI, AED, Ferramentas de BI e Visualização de Dados, Ferramentas de análise de dados e observabilidade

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

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 6)
> - FGV, TCE-SE 2015 → em API RESTful, o método HTTP que cria uma nova entrada na coleção é o `POST`; `PUT` substitui ou atualiza um recurso de URI conhecida; `CREATE` e `GENERATE` não existem (gab. C) (p. 121).

#### ETL × API

| ETL | API |
| --- | --- |
| Extrai, transforma e carrega dados; muito associado à integração de dados e a ambientes analíticos. | Define uma interface de comunicação entre aplicações e serviços. |
| Foco no fluxo e na preparação dos dados. | Foco na interação entre sistemas. |

## - Inteligência Fiscal
- [ ] status [dom:: 2] [peso:: 3]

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
> **Lastro:** PDF p. 11 · Q27

⭐ Pense como um ciclo: coletar → integrar → analisar → identificar riscos → priorizar → agir → avaliar resultados.

## - Business Intelligence e Analytics
- [ ] status [dom:: 2] [peso:: 3]

**A ideia em uma frase:** BI <mark style="background:#fff88f">transforma dados em informação para decidir</mark>. O estudo completo fica na nota de Banco de Dados.

- **Quatro componentes (Turban):** data warehouse, análise de negócios, BPM e interface de usuário.
- **Quatro análises:** descritiva (o que houve), diagnóstica (por quê), preditiva (o que virá) e prescritiva (o que fazer).
- ⚠️ BI clássico é descritivo e diagnóstico; preditiva e prescritiva são de *analytics* avançado.

> [!info]- Ponte: onde estudar
> - [[P2 - Fluência de Dados BD#- Business Intelligence e Analytics]]: definição, tipos de análise e provas.
> - [[P2 - Fluência de Dados BD#Componentes, capacidades e práticas de BI]]: componentes, processo, dashboard, dado → informação → conhecimento e questões FGV.
> - [[#- Inteligência Fiscal]]: a mesma tríade no contexto fiscal.
> - [[#- Ferramentas de BI e Visualização de Dados]]: Power BI, Tableau e Qlik Sense.

## - Sistemas de Suporte à Decisão (SSD)
- [ ] status [dom:: 2] [peso:: 3]

*Fonte: Estratégia, "TI para SEFAZ-RS", aula 5 (Sistemas de Suporte à Decisão), atualizada em 22/10/2026. Incidência em prova: baixa a baixíssima.*

**SSD** é o sistema de informação que auxilia gestores e analistas a decidir, sobretudo em situações complexas, **semiestruturadas ou não estruturadas**. Integra dados de várias fontes, modelos analíticos e ferramentas de interação (simulações, análises comparativas, consultas, visualizações). Tem foco analítico, diferente dos sistemas operacionais que registram transações. <mark>Apoia a decisão sem tirar do gestor o protagonismo</mark>. *(Estratégia, SSD, p. 4-8)*

- **DW × BI × SSD**: o DW fornece os dados, o BI os transforma em conhecimento analítico e o SSD usa esse conhecimento para apoiar decisões. <mark>Um DW sozinho não é SSD</mark>: são precisos modelos analíticos ou de simulação e uma interface com o usuário. *(p. 7)*
- **Tempo real × consolidado**: o tempo real privilegia <mark style="background:#fff88f">velocidade e atualidade</mark>, mas os dados podem estar incompletos ou inconsistentes; os consolidados (integrados e validados, como no DW) dão mais consistência para decisões de longo prazo. *(p. 8-9)*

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
> **A ideia em uma frase:** os três formalizam compromissos que sustentam um serviço, e o que os distingue é <mark style="background:#fff88f">com quem o compromisso é firmado</mark>.
>
> ```text
> O compromisso é com quem?
> ├─ o cliente do serviço
> │    └─ SLA
> ├─ entre áreas da própria organização
> │    └─ OLA
> └─ um fornecedor de fora
>      └─ CONTRATO DE APOIO
> ```
>
> Exemplo ilustrativo (sem lastro): a equipe de infraestrutura promete à equipe de sistemas um prazo para liberar ambientes. É um OLA.
>
> **O erro clássico:**
> - Chamar de SLA o <mark style="background:rgba(255,0,0,0.25)">acordo entre equipes internas (é OLA)</mark>.
> - Confundir SLA com catálogo de serviços.

> [!info]- Ponte
> - [[P2 - Tecnologia da Informação#Conceitos de Governança de TI]] — a governança de TI, tema vizinho dos instrumentos de serviço.

## - Data Warehouse e Data Mart
- [ ] status [dom:: 2] [peso:: 3]

**A ideia em uma frase:** o DW é uma coleção de dados <mark style="background:#fff88f">orientada por assunto, integrada, variável no tempo e não volátil</mark> (Inmon), para apoiar a decisão. O estudo completo fica na nota de Banco de Dados.

- **Data mart dependente:** vem do EDW, *top-down* (Inmon). **Independente:** vem direto dos sistemas transacionais, *bottom-up* (Kimball).

> [!info]- Ponte: onde estudar
> - [[P2 - Fluência de Dados BD#- Definições e Funções de Data Warehouse e Data Mart]]: as quatro características.
> - [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]]: EDW, ODS, tipos de data mart e questões FGV.
> - [[P2 - Fluência de Dados BD#Evolução do armazenamento]]: a linha do tempo dos repositórios.
> - Dúvida #3116008 (QlikView) em `Erradas/ERRO P2 - Fluência de Dados CD.md`: DW e data lake são repositórios, não ferramentas de BI.

#### Data Lake

Dados brutos de todos os tipos, com <mark style="background:#fff88f">*schema-on-read*</mark>; o DW usa *schema-on-write*. Sem governança, vira *data swamp*.

> [!info]- Ponte: onde estudar
> - [[P2 - Fluência de Dados BD#Data Lake, Lakehouse e Data Mesh]]: quadros, provas e lupas.

#### Data Lakehouse e Data Mesh

**Lakehouse:** lake com transações ACID e governança. **Data Mesh:** gestão descentralizada, por domínios, com dados tratados como produto.

> [!info]- Ponte: onde estudar
> - [[P2 - Fluência de Dados BD#Data Lake, Lakehouse e Data Mesh]]: comparação entre DW, lake, lakehouse e mesh.

## - OLAP × OLTP
- [ ] status [dom:: 2] [peso:: 3]

**A ideia em uma frase:** OLTP <mark style="background:#fff88f">registra a operação do dia a dia</mark>; OLAP analisa dados históricos e sumarizados para decidir. O estudo completo fica na nota de Banco de Dados.

> [!info]- Ponte: onde estudar
> - [[P2 - Fluência de Dados BD#- OLAP e suas diferenças com OLTP]]: MOLAP, ROLAP e HOLAP, e as operações no cubo.
> - [[P2 - Fluência de Dados BD#Tipos de DW e Data Mart, Kimball × Inmon]]: quadro OLTP × OLAP critério a critério.

## - ETL (Extração, Transformação e Carga)
- [ ] status [dom:: 2] [peso:: 3]

**A ideia em uma frase:** no ETL, transforma-se <mark style="background:#fff88f">antes de carregar</mark>; no ELT, depois, dentro do destino. O estudo completo fica na nota de Banco de Dados.

- **Staging area:** zona técnica temporária entre a extração e a carga, sem acesso do usuário final.
- **Carga incremental:** só o que é novo ou mudou, por *timestamp*, log ou CDC.

> [!info]- Ponte: onde estudar
> - [[P2 - Fluência de Dados BD#- ETL (Extração, Transformação e Carga)]]: as três etapas.
> - [[P2 - Fluência de Dados BD#ETL × ELT e staging area]]: quadro ETL × ELT, lupa e questões FGV.
> - [[#- Integração de Sistemas]]: ETL × API (fluxo de dados × interface entre sistemas).

## - Ferramentas de BI e Visualização de Dados
- [ ] status [dom:: 2] [peso:: 3]

Ferramentas de mercado citadas como exemplo de BI: **<mark style="background:rgba(255,0,0,0.25)">Power BI</mark>**, **Tableau**, **Qlik Sense** e **Excel avançado**.

**Bibliotecas de visualização de dados por linguagem (`[externa]` — documentação oficial; item `3.2` do programa RFB):**

| Linguagem | Principais bibliotecas | Foco e característica de prova |
| --- | --- | --- |
| **Python** | **Matplotlib**, **Seaborn**, **Plotly**, **Bokeh** | `Matplotlib` = base de baixo nível (gráficos estáticos); `Seaborn` = alto nível estatístico sobre Matplotlib; `Plotly` e `Bokeh` = gráficos **interativos** para web/notebooks |
| **R** | **ggplot2**, **Lattice**, **Plotly / Shiny** | `ggplot2` = gramática dos gráficos (*Tidyverse*, padrão ouro em R); `Lattice` = gráficos multivariados em grade (*trellis*); `Shiny` = dashboards interativos web em R |
| **JavaScript** | **D3.js**, **Chart.js**, **ECharts**, **Highcharts** | `D3.js` (*Data-Driven Documents*) = manipulação direta de DOM/SVG para visualizações altamente customizadas; `Chart.js` = leve e simples via Canvas HTML5; `ECharts` / `Highcharts` = painéis interativos corporativos |

> [!warning]- Pendência de autoria
> O material-fonte só cita esses nomes, sem comparar recursos, licenciamento ou arquitetura entre eles. Para um heading mais completo (o que cada ferramenta faz de diferente), falta capturar material específico sobre BI de mercado.

**Qual gráfico responde a qual pergunta** *(TI Descomplicada · Análise Exploratória, p. 24–46)*

| A questão descreve | Gráfico | Detalhe que decide |
| --- | --- | --- |
| evolução no tempo, tendência, sazonalidade | **linha** | pontos ligados sugerem continuidade |
| evolução **com volume ou acúmulo** | **área** | a área sob a linha é preenchida |
| comparar categorias | **barras** | comprimento proporcional ao valor |
| valor inicial, acréscimos e decréscimos até o final | **cascata** (*waterfall*) | mostra o impacto de cada etapa |
| partes de um todo, poucas categorias | **pizza** ou rosca | a rosca tem o centro vazio |
| <mark>**hierarquia** e proporção</mark> | ***treemap*** (mapa de árvore) | retângulos aninhados, área proporcional |
| distribuição de variável contínua | **histograma** | barras adjacentes |
| relação entre duas variáveis numéricas | **dispersão** | cada ponto é um par (x, y) |
| quartis, mediana e outliers | ***box plot*** | compara grupos |
| quartis **e densidade** | **violino** | mais largo onde há mais dados |
| <mark>intensidade numa matriz</mark> | ***heatmap*** (mapa de calor) | a **cor** representa o valor da célula |
| **fluxo** entre etapas, perdas | **Sankey** | largura da seta proporcional à quantidade |
| várias variáveis quantitativas por item | **radar** | eixos saem de um centro |
| uma métrica contra a meta | ***gauge*** (velocímetro) ou ***bullet*** | o *bullet* é compacto e traz a marca da meta |
| relações entre entidades | **grafo** (rede) | nós e arestas |

**Mapas** *(p. 51–53)*

| Mapa | Como representa |
| --- | --- |
| <mark>**Coroplético**</mark> | **regiões** pintadas por tonalidade: claro = menor, escuro = maior |
| **Bolhas** | círculo de **tamanho** proporcional ao valor, no ponto geográfico |
| ***Hexbin*** | grade de **hexágonos**; a cor indica a densidade de pontos |
| **Conexões** | linhas entre locais; espessura ou cor = intensidade do fluxo |

⚠️ Mapa **de árvore** (*treemap*) não é mapa geográfico: foi distrator na SEFAZ-AM 2022 e gabarito no TCE-PA 2024.

> [!tip]- Lupa: os gráficos que a banca troca
> **A ideia em uma frase:** ache <mark style="background:#fff88f">a palavra do enunciado que só um gráfico atende</mark>.
>
> | O enunciado fala de | Gráfico |
> | --- | --- |
> | hierarquia | *Treemap* |
> | só cor numa grade | *Heatmap* |
> | só quartis | *Box plot* |
> | quartis e formato da distribuição | Violino |
> | categorias separadas | Barras |
> | variável contínua em faixas | Histograma |
> | evolução simples | Linha |
> | evolução com volume | Área |
>
> **O erro clássico:**
> - Escolher o *treemap* porque <mark style="background:rgba(255,0,0,0.25)">a palavra "mapa" aparece</mark>.
> - Escolher o histograma para comparar categorias.

> [!example]- Cobrado em prova (FGV, TI Descomplicada · Análise Exploratória)
> - **FGV, SEFAZ-AM 2022 → regiões com sombreamento de claro a escuro: mapa coroplético (gab. D, oficial) (p. 61–62)** · [[FGV 2022 - SEFAZ-AM - AFTE (Prova II)#Q31]]
> - FGV, TCE-PA 2024 → figura de retângulos aninhados: ***treemap*** (gab. C, impresso no PDF) (p. 61).
> - FGV, TCE-PI 2024 → várias variáveis em eixos que partem do centro: **radar** (gabarito impresso no PDF) (p. 49–50).

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#Gráficos, estatística e pacotes]]: os comandos em R (`hist`, `boxplot`, `geom_`).
> - [[P1 - Estatística#Distribuição de frequências]]: histograma, polígono e ogiva.

> [!info]- Ponte
> A dúvida #3116008, em `Erradas/ERRO P2 - Fluência de Dados CD.md` (heading Dúvidas respondidas), erra justamente ao confundir OLAP (componente técnico) com QlikView (ferramenta) — a pegadinha central deste heading. Ver também [[#- Business Intelligence e Analytics|Business Intelligence e Analytics]], que já cita as mesmas ferramentas.

## Microsoft Fabric
- [ ] status [dom:: 0] [peso:: 2]

Plataforma de dados **unificada e 100% SaaS** da Microsoft que converge engenharia de dados, integração, ciência de dados, data warehousing, análise em tempo real, governança e visualização em um único ambiente, eliminando a fragmentação de ferramentas separadas *(Estratégia RFB · PDF 27, p. 3–4, 14)*. Não descarta nem substitui isoladamente o **Azure Synapse Analytics** nem o **Azure Data Factory**: <mark>incorpora suas capacidades</mark> de processamento analítico em larga escala e pipelines ETL/ELT dentro do mesmo ecossistema, com o **Power BI** como camada oficial de visualização (p. 3–5, 14–15).

### Arquitetura, OneLake e comparação com DW, Data Lake e Lakehouse

- **DW × Data Lake × Lakehouse × Fabric:** o Data Warehouse armazena dados estruturados e limpos (ETL pesado, pouca flexibilidade para não estruturados); o Data Lake armazena dados brutos de todos os formatos em baixo custo (risco de virar *data swamp* sem governança); o Lakehouse combina flexibilidade do lake com estrutura/desempenho do DW; o **Microsoft Fabric** leva o conceito além ao fazer <mark>Data Warehouse, Data Lake e Lakehouse conviverem nativamente</mark> sobre um único repositório central (p. 4–5, 11).
- **OneLake ("OneDrive dos dados"):** repositório único e centralizado no coração do Fabric (p. 3, 5–6). Armazena dados **estruturados, semiestruturados e não estruturados** (planilhas, JSON, Parquet, logs, imagens, vídeos) usando o formato **<mark>Delta Lake</mark>** como padrão (p. 5, 11, 16). Permite acesso direto por todas as experiências e perfis <mark>sem cópias redundantes</mark>, com isolamento lógico, controle de versões e colaboração multiusuário (p. 5–6).
- **Convivência Lakehouse × Data Warehouse:** o Lakehouse guarda dados brutos/semiestruturados acessíveis por notebooks Spark e pipelines; o Data Warehouse atende consultas SQL de alto desempenho com tabelas estruturadas. Ambos compartilham o mesmo **OneLake** <mark style="background:#fff88f">sem duplicar ou mover dados</mark> (p. 11, 17, 20).

Experiências integradas no Microsoft Fabric *(Estratégia RFB · PDF 27, p. 6–7, 14)*:

| Experiência integrada | Função principal no Fabric | Herança / recursos destacados no PDF |
| --- | --- | --- |
| **Data Engineering** | Ingestão, transformação e preparação de dados (pipelines ETL/ELT) | Herança do Azure Data Factory + notebooks com Apache Spark (p. 6, 9) |
| **Data Science** | Análise avançada, modelagem preditiva e machine learning | Notebooks interativos (Python, R, SQL e bibliotecas de IA) direto sobre o OneLake (p. 6, 9, 13) |
| **Data Warehouse** | Consultas SQL escaláveis para relatórios corporativos | Evolução do Azure Synapse; compartilha armazenamento do Lakehouse sem duplicação (p. 6–7, 11) |
| **Real-Time Analytics** | Ingestão e análise contínua de fluxos em tempo quase real | Logs, telemetria e IoT; painéis dinâmicos e alertas imediatos (p. 7, 12–13) |
| **Power BI** | Camada oficial de visualização, exploração e storytelling | Conexão nativa ao OneLake (Lakehouse, DW e pipelines), sem conectores externos nem extrações manuais (p. 7, 11–12) |

### Governança, pipelines ETL/ELT e camada semântica

- **Governança e segurança nativas:** integradas desde o início (<mark style="background:rgba(255,0,0,0.25)">não são opcionais nem dependem de ferramenta externa</mark> como Defender ou Security Center) (p. 7–8, 16–17):
  - **Microsoft Purview:** catalogação, <mark style="background:#fff88f">classificação de dados sensíveis</mark> e políticas automáticas de conformidade (LGPD, GDPR), evitando *data swamp* (p. 6–7, 13).
  - **RBAC (*Role-Based Access Control*):** <mark style="background:#fff88f">controle de acesso baseado em papéis</mark> (engenheiro, cientista, analista), evitando permissões manuais por usuário e propagado automaticamente ao Power BI (p. 7, 12).
  - **Data Lineage (linhagem de dados):** rastreia o <mark style="background:#fff88f">caminho ponta a ponta</mark> — da fonte transacional, passando pelos pipelines, até os dashboards do Power BI (análise de impacto e auditoria) (p. 7, 17).
- **ETL × ELT no Fabric:** a plataforma é flexível e suporta ambos (p. 8, 18–19). Usa-se **ETL** (pipelines visuais/scripts herdados do Azure Data Factory) quando a prioridade é rigor, limpeza e padronização <mark style="background:#fff88f">antes de gravar no OneLake</mark>; usa-se **ELT** (<mark style="background:#fff88f">carga bruta no OneLake + transformação posterior</mark> com SQL, Spark ou Synapse) quando o foco é agilidade, experimentação e grandes volumes em Lakehouse (p. 8).
- **Fontes de dados e integrações:** conecta-se a fontes **internas** (SQL Server, Oracle, PostgreSQL, ERP, CRM, SharePoint, OneDrive, recursos Azure) e **externas** (Salesforce, SAP, Google Analytics, Amazon S3, APIs REST, fluxos IoT), com <mark style="background:#fff88f">autenticação forte e criptografia em trânsito</mark> (p. 8–9). O **Apache Spark** vem pré-configurado, e os pipelines podem acionar diretamente notebooks (Python, R, SQL) e tarefas Spark (p. 9–10, 18).
- **Modelos analíticos e camada semântica:** organiza dados brutos em **tabelas de fato** (métricas quantitativas) e **tabelas de dimensão** (contexto), construídas com SQL no DW ou notebooks Spark no Lakehouse; centraliza regras de negócio e métricas (<mark style="background:#fff88f">fonte única da verdade</mark>), com suporte a particionamento e views otimizadas (p. 10, 19–20).
- **Cenários práticos e benefícios:** BI corporativo, análise em tempo real (fraudes em e-commerce/bancos, monitoramento industrial) e ML integrado (ex.: modelo de churn treinado no OneLake e exibido no Power BI); <mark style="background:#fff88f">reduz licenças fragmentadas</mark>, armazenamento duplicado e esforço operacional (p. 12–14).

> [!tip]- Lupa: OneLake e a convivência Lakehouse × Data Warehouse sem duplicação
> **A ideia em uma frase:** no Microsoft Fabric, todas as ferramentas olham para <mark style="background:#fff88f">a mesma pasta central</mark> (OneLake em formato Delta Lake). Muda apenas o motor de leitura (Spark, SQL ou Power BI), em vez de copiar dados de um sistema para outro.
>
> ```text
> fontes internas ou externas
>       │ [1] pipelines ingerem:
>       │     ETL trata antes de gravar,
>       │     ELT grava bruto e trata depois
>       ▼
>    ONELAKE
>       ├─ [2] Lakehouse
>       │      engenheiros e cientistas,
>       │      notebooks Spark/Python/R
>       ├─ [3] Data Warehouse
>       │      analistas, os mesmos dados
>       │      via SQL
>       └─ [4] Power BI
>              lê direto do OneLake
> ```
>
> - Os analistas consultam via SQL ou constroem a camada semântica (fatos e dimensões).
> - O Power BI lê herdando automaticamente as políticas de RBAC e Purview.
>
> **O erro clássico:**
> - Afirmar que o Fabric substitui/descarta o Synapse e o Data Factory (<mark style="background:rgba(255,0,0,0.25)">ele **incorpora** suas capacidades</mark>).
> - Afirmar que o OneLake só armazena dados estruturados (aceita estruturados, semiestruturados e não estruturados).
> - Afirmar que o Power BI exige conectores externos/extrações manuais para ler o OneLake.

> [!warning]- Pendência de lastro e questões
> - **Questões FGV no PDF 27:** **0 questões FGV** (o PDF traz apenas 20 questões inéditas do Prof. Diego, 2025, p. 14–21; incidência marcada como *baixíssima*).
> - **Escopo do PDF-fonte:** o PDF 27 (22 p.) apresenta 5 experiências integradas (Data Engineering, Data Science, Data Warehouse, Real-Time Analytics e Power BI) e o formato padrão Delta Lake, sem detalhar termos adicionais da documentação oficial do Fabric (como *shortcuts/atalhos*, *Direct Lake* ou *Data Activator*).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#- Ferramentas de BI e Visualização de Dados]]: Power BI como ferramenta de BI, agora camada oficial de consumo no Fabric.
> - [[P2 - Fluência de Dados CD#- ETL (Extração, Transformação e Carga)]]: distinção ETL × ELT aplicada aos pipelines do Fabric.
> - [[P2 - Fluência de Dados CD#Metadados, Linhagem, Arquitetura e demais áreas do DMBOK]]: linhagem de dados (*data lineage*) e catalogação presentes no Purview.
> - [[P2 - Fluência de Dados BD#- Definições e Funções de Data Warehouse e Data Mart]] e [[P2 - Fluência de Dados BD#Evolução do armazenamento]]: confronto DW × Data Lake × Lakehouse.
> - [[P2 - Fluência de Dados BD#- Modelagem Dimensional]]: tabelas de fato e dimensão usadas na camada semântica do Fabric.
> - [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]]: modelo SaaS em que o Fabric opera.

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



