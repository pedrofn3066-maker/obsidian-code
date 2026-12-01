---
tipo: caderno-tec
data: 2026-11-10
idCaderno: 108373171
caderno: "Resolvidas: C04.TINFO [CD] (Ninja) - Guruja"
materia: Fluência de Dados CD
questoes: 24
banca: "CEBRASPE"
bancas: {"CEBRASPE": 12, "FGV": 8, "FCC": 4}
ano_min: 2022
ano_max: 2026
fiscal_pct: 25
pontos: "[[Questoes/Pontos/2026-11-10 Resolvidas- C04.TINFO -CD- (Ninja) - Guruja]]"
---
# Caderno — Resolvidas: C04.TINFO [CD] (Ninja) - Guruja (10/11/2026)

Texto do TEC, gravado por `PY/tec-caderno-nota.py` para a `/absorver-caderno` montar itens combinados. Não edite à mão: regerar sobrescreve. O ponto cobrado de cada questão fica na nota de [[Questoes/Pontos/2026-11-10 Resolvidas- C04.TINFO -CD- (Ninja) - Guruja|pontos]].

Status: sem resposta 24. Bancas: CEBRASPE (CESPE) 12, FGV 8, FCC 4.

## Conceitos Iniciais e Gerais de Inteligência Artificial (20)

### Q1 · #3847055 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Determinada Secretaria da Fazenda implementou um sistema de IA para classificar automaticamente declarações fiscais quanto ao risco de irregularidade. Após seis meses de operação, auditores identificaram que o modelo estava atribuindo pontuações de risco sistematicamente mais altas para empresas de setores específicos, mesmo quando os indicadores financeiros eram similares aos de outros setores com pontuações menores. A análise técnica revelou que a base de dados histórica utilizada no treinamento continha proporcionalmente mais autuações em determinados setores devido a fiscalizações direcionadas realizadas no passado, e não necessariamente por maior incidência real de irregularidades. O modelo aprendeu e perpetuou esse padrão desproporcional.

O problema de governança e ética em IA que está caracterizado nessa situação é:

- **A)** Violação de privacidade, pois o modelo está acessando dados sensíveis dos contribuintes sem autorização legal e utilizando informações protegidas pela legislação tributária para treinamento.
- **B)** Falta de explicabilidade, pois o sistema não consegue fornecer justificativas compreensíveis sobre os motivos que levaram à classificação de risco de cada declaração fiscal individual.
- **C)** Viés algorítmico, pois o modelo reproduz desproporções presentes nos dados de treinamento, gerando discriminação sistemática contra determinados grupos sem justificativa técnica objetiva. ✅
- **D)** Alucinação do modelo, pois o sistema está gerando classificações de risco fictícias que não correspondem aos dados reais inseridos pelos contribuintes nas declarações fiscais.
- **E)** Falta de transparência, pois os contribuintes e auditores não têm acesso aos critérios e variáveis utilizados pelo algoritmo para calcular as pontuações de risco atribuídas.

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito: Letra C**
>
> Foi criado um sistema de IA para realizar uma classificação automática de declarações fiscais. Com o passar do tempo, percebeu-se que a IA continha proporcionalmente mais autuações em determinados setores devido a fiscalizações direcionadas realizadas no passado, ou seja, a IA "tava puxando" para um lado.
>
> Quando isso acontece, dizemos que a IA está carregada de viés, isto é, ela está "viciada" em fazer previsões de uma mesma forma. Precisamos analisar as alternativas em busca daquela que aponta este problema.
>
> **a) Violação de privacidade, pois o modelo está acessando dados sensíveis dos contribuintes sem autorização legal e utilizando informações protegidas pela legislação tributária para treinamento.**
>
> **ERRADO**
>
> Não existe violação de privacidade, visto que não há dados sensíveis sendo acessados.
>
> **b) Falta de explicabilidade, pois o sistema não consegue fornecer justificativas compreensíveis sobre os motivos que levaram à classificação de risco de cada declaração fiscal individual.**
>
> **ERRADO**
>
> A explicabilidade da IA é "**um conjunto de técnicas (e ferramentas) utilizadas para ajudar aos desenvolvedores a adicionar uma camada de transparência na demonstração de como os algoritmos fazem suas previsões ou produzem suas saídas**". Porém, não houve acréscimo de camadas adicionais para explicar os dados.
>
> **c) Viés algorítmico, pois o modelo reproduz desproporções presentes nos dados de treinamento, gerando discriminação sistemática contra determinados grupos sem justificativa técnica objetiva.**
>
> **CORRETO**
>
> Em regra, tudo aquilo que é enviesado sempre 'puxa' para um lado. E isso não é diferente com a IA, pois ela vai se comportar de acordo com aquilo que ela foi treinada para fazer. De maneira genérica, uma IA enviesada apresenta parcialidade, e por vezes, preconceitos na geração das respostas.
>
> Suponhamos que o criador de determinada IA treinou seu modelo para gerar respostas agressivas contra carecas. Dessa forma, a IA foi treinada de maneira enviesada para 'maltratar' pessoas que se enquadram nessa característica.
>
> Quando o enunciado fala que o sistema utilizou uma base de dados histórica que continha proporcionalmente mais autuações em determinados setores devido a fiscalizações direcionadas realizadas no passado, e não necessariamente por maior incidência real de irregularidades, nos mostra claramente que estamos diante de uma IA enviesada.
>
> **d) Alucinação do modelo, pois o sistema está gerando classificações de risco fictícias que não correspondem aos dados reais inseridos pelos contribuintes nas declarações fiscais.**
>
> **ERRADO**
>
> Uma alucinação de IA acontece quando o sistema prevê resultados incorretos ou enganosos. O sistema estava realizando classificações corretas, no entanto, com um viés altíssimo.
>
> **e) Falta de transparência, pois os contribuintes e auditores não têm acesso aos critérios e variáveis utilizados pelo algoritmo para calcular as pontuações de risco atribuídas.**
>
> **ERRADO**
>
> A falta de transparência acontece quando não é possível entender como os dados foram obtidos, no entanto, não é o que acontece no modelo indicado.

### Q2 · #3830302 · FCC Técnico do Ministério Público de Sergipe 2026 · sem resposta

Durante o desenvolvimento de um sistema de apoio à elaboração de minutas judiciais em um órgão do Ministério Público, a equipe técnica avaliou o uso de ferramentas de IA generativa para auxiliar na redação inicial dos documentos. Contudo, foi identificado que os textos gerados poderiam conter informações imprecisas e não referenciadas. Para garantir confiabilidade e rastreabilidade das respostas, a equipe decidiu integrar o modelo de IA a uma base de dados institucional, de forma que as respostas fossem fundamentadas em conteúdo validado.

Neste contexto, o recurso técnico que atende a essa necessidade é:

- **A)** o treinamento supervisionado completo do modelo com decisões judiciais recentes.
- **B)** a adoção de filtros de moderação e políticas de conteúdo no endpoint da API.
- **C)** o ajuste de hiperparâmetros do modelo generativo para melhorar a coerência textual.
- **D)** a utilização de embeddings para expandir o vocabulário jurídico do modelo.
- **E)** a implementação de uma arquitetura de Retrieval-Augmented Generation (RAG). ✅

Gabarito: **E**

> [!quote]- Comentário do TEC
> **Gabarito: Letra E**
>
> A questão nos apresenta um cenário em que os textos gerados por uma IA generativa podem conter informações imprecisas e não referenciadas. Em outras palavras, o modelo está gerando um conteúdo que não é tão confiável.
>
> Para sanar este problema, a equipe decidiu integrar o modelo de IA a uma base de dados institucional, de forma que as respostas fossem fundamentadas em conteúdo validado. isso significa que a partir dos dados consolidados, a IA poderia gerar respostas mais confiáveis, pois agora, tem-se uma base mais robusta de informações.
>
> Esta descrição revela para nós a essência de uma técnica conhecida como Retrieval-Augmented Generation (RAG). O RAG é um recurso de geração aumentada de recuperação, que é uma ferramenta de IA utilizada para combinar modelos de recuperação de informações com modelos para geração de textos. Uma definição mais formal é a seguinte:
>
> Retrieval-Augmented Generation (RAG) é o processo de otimizar a saída de um grande modelo de linguagem, de forma que ele faça referência a uma base de conhecimento confiável fora das suas fontes de dados de treinamento antes de gerar uma resposta.
>
> Observe que ao implementar o uso do RAG, as respostas levam em consideração a base de dados confiável, portanto, o gabarito mais indicado para a situação é **LETRA E**. Vejamos as demais alternativas.
>
> **a) o treinamento supervisionado completo do modelo com decisões judiciais recentes.**
>
> **ERRADO**
>
> Apesar de ser uma boa ideia treinar o modelo com decisões judiciais recenetes, não podemos focar o treinamento do modelo somente com estes tipos de dados, mas complementar com diversos outros tipos.
>
> **b) a adoção de filtros de moderação e políticas de conteúdo no endpoint da API.**
>
> **ERRADO**
>
> Um filtro de moderação é um recurso que permite identificar os tipos de conteúdos gerados. Já as políticas de conteúdo determinam o tipo de conteúdo que poderá ter na plataforma. Estas duas medidas não auxiliam em nada no treinamento do modelo em si.
>
> **c) o ajuste de hiperparâmetros do modelo generativo para melhorar a coerência textual.**
>
> **ERRADO**
>
> Um hiperparâmetro é algo definido antes do treinamento do modelo, portanto, ajustá-lo visa definir outros tipos de variáveis para buscar melhorar um modelo que já está com algum tipo de viés. O mais ideal é utilizar um modelo confiável de fonte de dados e preparar o modelo com ele.
>
> **d) a utilização de embeddings para expandir o vocabulário jurídico do modelo.**
>
> **ERRADO**
>
> A técnica acima é muito utilizada em processamento de linguagem natural para auxiliar a máquina no entendimento do significado das palavras.
>
> Referência:** O que é RAG (Retrieval-Augmented Generation)?

### Q3 · #3846477 · FCC Auditor Fiscal de Receita Estadual (SEFAZ SP) 2026 · sem resposta

Uma Secretaria da Fazenda estadual pretende usar um sistema de IA para ranquear contribuintes por risco de sonegação, priorizando autos de infração e fiscalizações. A equipe jurídica alerta que diretrizes de governança em IA enfatizam transparência, explicabilidade e prestação de contas nas decisões automatizadas. Em termos de desenho do sistema e de governança, a medida mais adequada para alinhar o ranqueador de risco fiscal a esses princípios é

- **A)** estabelecer como requisito principal a comprovação de acurácia histórica do modelo e de robustez do ambiente de dados, tratando os detalhes dos critérios de decisão como informação técnica interna restrita à equipe de modelagem.
- **B)** publicar o código-fonte do modelo e dos scripts de treinamento no portal da transparência, entendendo que o acesso público a esse código atende às demandas de transparência sobre o funcionamento do ranqueador.
- **C)** documentar modelo e dados (model card, variáveis de risco, limitações), manter logs das decisões automatizadas e fornecer explicações compreensíveis para auditores e resumos explicativos aos contribuintes afetados. ✅
- **D)** manter o modelo como "caixa-preta" para preservar segredo industrial e reduzir o risco de manipulação pelos contribuintes, complementando essa abordagem com uma nota institucional informando que algoritmos de IA são utilizados na seleção de contribuintes.
- **E)** concentrar a responsabilidade pela explicabilidade na área de TI, que poderá responder às demandas apresentando consultas SQL, logs técnicos e descrições das regras lógicas, recorrendo à área tributária ou de gestão de riscos somente em situações excepcionais.

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito: Letra C**
>
> Para responder a esta questão, precisamos partir do princípio que o sistema de IA deve enfatizar transparência, explicabilidade e prestação de contas nas decisões automatizadas. No entanto, é importante frisar que existirão pessoas que utilizarão este sistema que não são especialistas da área. Assim, vamos analisar as alternativas tendo esta ideia em mente.
>
> **a) estabelecer como requisito principal a comprovação de acurácia histórica do modelo e de robustez do ambiente de dados, tratando os detalhes dos critérios de decisão como informação técnica interna restrita à equipe de modelagem.**
>
> **ERRADO**
>
> Quando se estabelece como requisito principal mostrar o quanto o modelo é bom (comprovação de acurácia histórica), não temos transparência. Além disso, os detalhes críticos também devem ser transparentes e não ficar restrito à equipe de modelagem.
>
> **b) publicar o código-fonte do modelo e dos scripts de treinamento no portal da transparência, entendendo que o acesso público a esse código atende às demandas de transparência sobre o funcionamento do ranqueador.**
>
> **ERRADO**
>
> Vamos partir do princípio que uma pessoa que não possui conhecimento técnico sobre programação de computadores teve acesso ao código. Será que ela consegue saber como o ranqueador funciona? Muito provavél que não, portanto, o simples fato de publicar o código-fonte não atinge o que se pede.
>
> **c) documentar modelo e dados (model card, variáveis de risco, limitações), manter logs das decisões automatizadas e fornecer explicações compreensíveis para auditores e resumos explicativos aos contribuintes afetados.**
>
> **CORRETO**
>
> Ao documentar o modelo e os dados, da forma como descrita entre parênteses, traz transparência ao modelo. Quando se tem explicações compreensíveis para os auditores e resumos explicativos aos contribuintes, temos explicabilidade. Por fim, a manutenção de logs das decisões automatizadas nos permitem a prestações de contas de forma automática.
>
> Dessa forma, o caminho proposto acima é o mais indicado para alinhar o ranqueador de risco fiscal aos princípios e diretrizes de governança de IA.
>
> **d) manter o modelo como "caixa-preta" para preservar segredo industrial e reduzir o risco de manipulação pelos contribuintes, complementando essa abordagem com uma nota institucional informando que algoritmos de IA são utilizados na seleção de contribuintes.**
>
> **ERRADO**
>
> Ao manter o modelo "fechado", pode até preservar o segredo industrial, no entanto, não se tem transparência de como é feito o ranqueamento dos contribuintes. Além disso, emitir uma nota informando que se utiliza IA também não torna o processo de classificação dos clientes transparentes.
>
> **e) concentrar a responsabilidade pela explicabilidade na área de TI, que poderá responder às demandas apresentando consultas SQL, logs técnicos e descrições das regras lógicas, recorrendo à área tributária ou de gestão de riscos somente em situações excepcionais.**
>
> **ERRADO**
>
> Um analista da área de fiscal, sem conhecimento de programação, recebe um código SQL indicando as demandas, será que ele terá condições de entender o que está ali? Nesta afirmativa, estamos diante de instruções muito técnicas e praticamente restritivas a uma área específica.

### Q4 · #3357930 · FCC Analista (Pref SP) 2025 · sem resposta

Uma cidade enfrenta desafios constantes para melhorar sua mobilidade urbana. Recentemente, soluções baseadas em Inteligência Artificial (IA), como sistemas preditivos para controle de tráfego e algoritmos de roteamento inteligente para transporte público, começaram a ser implementadas. No entanto, essas tecnologias também levantam questões éticas e legais, como a privacidade dos dados dos cidadãos, a responsabilidade por decisões automatizadas e o impacto no mercado de trabalho. Ao implementar sistemas de IA para otimizar a mobilidade urbana, o principal desafio ético e legal que deve ser priorizado para garantir um equilíbrio entre inovação tecnológica e direitos dos cidadãos é

- **A)** implementar sanções financeiras severas a todas as empresas que coletam dados dos usuários.
- **B)** centralizar o controle dos algoritmos em uma única autoridade municipal.
- **C)** garantir que as decisões automatizadas sejam explicáveis e auditáveis. ✅
- **D)** restringir o uso de IA apenas a aplicações que não envolvam dados pessoais.
- **E)** priorizar a redução de custos operacionais em detrimento de preocupações éticas.

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito: Letra C**
>
> Nesta questão precisamos identificar uma forma de utilizar recursos de inteligência artificial e ainda assim manter a ética e a legalidade no uso desta ferramente, afinal de contas, não é porque estamos utilizando sistemas computacionais inteligentes que estamos liberados para fazer o que quisermos.
>
> **a) implementar sanções financeiras severas a todas as empresas que coletam dados dos usuários.**
>
> **ERRADO**
>
> A coleta de dados por parte das organizações é coberta pela LGPD, ou seja, o simples fato de haver coleta dos dados dos usuários pelas empresas não deve gerar multa (sanções financeiras). No entanto, podem existir organizações que não coletam os dados de acordo com o que preconiza a legislação. Para estas organizações sim, pode haver sanções, mas para quem faz a coleta dos dados de acordo com a lei, não há porque existir sanções.
>
> **b) centralizar o controle dos algoritmos em uma única autoridade municipal.**
>
> **ERRADO**
>
> Ao centralizar o controle dos algoritmos a uma única autoridade, em algum momento este recurso pode ficar enviesado, ou a curadoria ser falha e deixar passar batido diversos recursos. Em suma, a centralização não garante que o modelo entregue resultados éticos e de acordo com a legislação.
>
> **c) garantir que as decisões automatizadas sejam explicáveis e auditáveis.**
>
> **CORRETO**
>
> Um resultado entregue por uma ferramenta de IA deve ser possível de ser explicado e auditado, ou seja, deve ser possível embasar o motivo pelo qual a ferramenta entregou aquela resposta, já a auditoria consiste em saber se a resposta dada pela ferramenta está correta e de acordo com os parâmetros definidos na ética e na legislação.
>
> A explicabilidade da IA é "um conjunto de técnicas (e ferramentas) utilizadas para ajudar aos desenvolvedores a adicionar uma camada de transparência na demonstração de como os algoritmos fazem suas previsões ou produzem suas saídas**".
>
> **d) restringir o uso de IA apenas a aplicações que não envolvam dados pessoais.**
>
> **ERRADO**
>
> Não há motivos para restringir o uso da ferramenta se ela for construída e treinada devidamente dentro dos padrões éticos e legais, logo, a restrição pode ser aplicada caso o modelo não cumpra com os objetivos legais.
>
> **e) priorizar a redução de custos operacionais em detrimento de preocupações éticas.**
>
> **ERRADO**
>
> A ideia de reduzir custos sem se preocupar com os desafios éticos é uma situação que não faz sentido, ou seja, a alternativa passa como assunto principal o seguinte: se você construir um modelo barato, não é necessário se preocupar com as questões éticas. E isso é completamente errado, ou seja, mesmo que o modelo seja mais barato, ainda assim é necessário se preocupar com questões éticas.

### Q5 · #3324060 · CEBRASPE (CESPE) Especialista em Recursos Minerais (ANM) 2025 · sem resposta

No que se refere a inteligências artificiais (IAs) generativas e discriminativas, julgue o item seguinte.

Uma IA generativa cujo aprendizado é realizado a partir da distribuição de probabilidade conjunta p(x,y), em que x é o dado de entrada e y é o rótulo que se queira classificar, pode gerar mais amostras por si só artificialmente, com base em suposições a respeito da distribuição de dados.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> **Gabarito**:** Correta**
>
> A questão trata de IAs do tipo generativa, ou seja, aquelas capazes de gerar novas percepções, conteúdos a partir do dado original. É como uma criança que começa a aprender sobre determinado assunto e depois passa a sonhar, ter novas ideias e fantasias sobre determinada situação a que está exposta. Para esse trabalho, realmente utiliza-se probabilidade conjunta p(x,y), em que x é o dado de entrada e y é o rótulo que se queira classificar. O seu diferencial é justamente a interpretação de como se chega em determinada classificação. A partir daí, a IA pode "embaralhar os dados", criando novos conjuntos.
>
> Dessa maneira, ela realmente pode gerar mais amostras por si só artificialmente, com base em suposições a respeito da distribuição de dados aprendida. Vejamos abaixo uma descrição sobre isso:
>
> Como funcionam os modelos de IA generativa?
>
> Os modelos tradicionais de machine learning eram discriminativos ou focados na classificação de pontos de dados. Eles tentaram determinar a relação entre fatores conhecidos e desconhecidos. Por exemplo, eles analisam imagens (dados conhecidos como arranjo de pixels, linha, cor e forma) e as mapeiam em palavras: o fator desconhecido. Matematicamente, os modelos funcionaram identificando equações que poderiam mapear numericamente fatores desconhecidos e conhecidos como variáveis x e y.
>
> **Os modelos generativos levam isso um passo adiante. Em vez de prever um rótulo com alguns recursos, eles tentam prever recursos com um determinado rótulo. Matematicamente, a modelagem generativa calcula a probabilidade de x e y ocorrerem juntos. **Ele aprende a distribuição de diferentes recursos de dados e seus relacionamentos.
>
> Por exemplo, modelos generativos analisam imagens de animais para registrar variáveis como diferentes formatos de orelhas, formatos de olhos, características da cauda e padrões de pele. Eles aprendem características e suas relações para entender como são os diferentes animais em geral. Eles podem então recriar novas imagens de animais que não estavam no conjunto de treinamento.
>
> **fonte: https://aws.amazon.com/pt/what-is/generative-ai/#:~:text=com%20os%20humanos.-,Como%20funciona%20a%20**

### Q6 · #3598806 · CEBRASPE (CESPE) Analista Judiciário (TJ PA) 2025 · sem resposta

Acerca dos tipos de aprendizado, da inteligência artificial generativa e das redes neurais, julgue o item subsequente.

A inteligência artificial generativa inclui modelos como as redes generativas adversárias e os modelos baseados em transformadores, os quais são capazes de criar novos conteúdos, como imagens, textos ou áudios.

- **A)** Certo ✅
- **B)** Errado

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: CERTO**
>
> Em um artigo da PUC PR, encontramos a seguinte definição para IA Generativa:
>
> A IA generativa é uma categoria de algoritmos de inteligência artificial que geram novos conteúdos a partir dos dados com os quais foram treinados. Esses dados podem ser textos, imagens, sons, vídeos e código.
>
> Seguindo um pouco mais, as Redes Adversariais, que são modelos generativos que podem gerar imagens a partir de um comando de texto. Para falar sobre os transformadores (transformer), precisamos pontuar brevemente sobre LLM.
>
> Os modelos de linguagem de grande escala, também conhecidos como LLMs, são modelos com capacidade de reconhecer e gerar textos e para o seu treinamento são utilizados grandes quantidades de dados.
>
> As LLMs são construídas com base em uma arquitetura conhecida como Transformer, que possui a seguinte definição:
>
> conjunto de redes neurais em que cada uma consiste em um codificador e um decodificador com recursos de autoatenção. O codificador e o decodificador extraem significados de uma sequência de texto e compreendem as relações entre palavras e frases nela contidas.
>
> Os Transformer LLMs são capazes de treinamento não supervisionado**, embora uma explicação mais precisa seja que os transformadores realizam autoaprendizagem. É por meio desse processo que os transformadores aprendem a entender a gramática, os idiomas e o conhecimento básicos.
>
> Portanto, toda a afirmativa do item é **CORRETA**.
>
> Referências:**
>
> Russell, Stuart J. (Stuart Jonathan), 1962- Inteligência artificial – Rio de Janeiro: Elsevier, 2013.
>
> Desvendando a IA generativa

### Q7 · #3324058 · CEBRASPE (CESPE) Especialista em Recursos Minerais (ANM) 2025 · sem resposta

No que se refere a inteligências artificiais (IAs) generativas e discriminativas, julgue o item seguinte.

Um prompt é um conjunto de instruções que o modelo generativo utiliza para prever a resposta desejada.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> **Gabarito**; **Correta**
>
> A questão trata do prompt, a instrução utilizada para que o modelo consiga realizar o processamento correto, conforme o desejado, de forma que consiga entregar a resposta desejada pelo usuário. É como as entradas do "chat GPT", em que se busca detalhar o que deseja para que a resposta seja precisa.
>
> Vejamos abaixo:
>
> **Prompt **é uma forma simples de **pedir algo para a inteligência artificial**. É o comando que você escreve para a IA entender o que você quer e trazer uma resposta sob medida. No dia a dia, usamos prompts para criar textos, gerar imagens e até para organizar dados que parecem soltos.
>
> O prompt serve como o **ponto de partida** em qualquer interação com inteligência artificial. Ele é a frase ou pergunta que você escreve para que a IA entenda o que precisa entregar. Em outras palavras, o prompt funciona como um tradutor entre o que você quer e o que a máquina vai produzir.
>
> **fonte: https://www.docusign.com/pt-br/blog/o-que-e-prompt**

### Q8 · #3657443 · FGV Analista de Gestão (AgSUS) 2025 · sem resposta

Um analista de dados da AgSUS sabe que a detecção de anomalias, ou detecção de valores discrepantes, é a identificação de uma observação, evento ou ponto de dados que se desvia do que é padrão ou esperado, tornando-o inconsistente em relação ao resto do conjunto de dados. Relacione os tipos de anomalias de dados às suas respectivas definições.

1. Anomalias não intencionais.

2. Anomalias pontuais.

3. Anomalias contextuais.

4. Anomalias coletivas.

( ) Essas anomalias, também conhecidas como valores discrepantes globais, são pontos de dados individuais que estão muito fora do restante do conjunto de dados. Um exemplo desses tipo anomalia é um saque de conta bancária que é significativamente maior do que qualquer um dos saques anteriores do usuário;

( ) Essas anomalias envolvem um conjunto de instâncias de dados que juntas se desviam da norma, mesmo que as instâncias individuais possam parecer normais. Um exemplo desse tipo de anomalia seria um conjunto de dados de tráfego de rede que mostra um aumento repentino no tráfego de vários endereços IP ao mesmo tempo;

( ) Essas anomalias são pontos de dados que se desviam da norma devido a erros ou ruído no processo de coleta de dados. Esses erros podem ser sistemáticos ou aleatórios, originados por problemas como sensores defeituosos ou erro humano durante a entrada de dados. Esse tipo de anomalia pode distorcer o conjunto de dados, dificultando a obtenção de insights precisos;

( ) Essas anomalias são pontos de dados que se desviam da norma dentro de um contexto específico. Essas anomalias não são necessariamente valores discrepantes quando consideradas isoladamente, mas se tornam anômalas quando vistas dentro de seu contexto específico. Por exemplo, considere o uso de energia. Se houver um aumento repentino no consumo de energia ao meio-dia, quando normalmente nenhum membro da família está em casa. Este dado pode não ser um valor discrepante quando comparado ao consumo de energia pela manhã ou à noite (quando as pessoas geralmente estão em casa), mas é anômalo em relação ao horário em que ocorreu.

A relação **correta**, na ordem dada, é:

- **A)** 4 – 3 – 1 – 2.
- **B)** 2 – 4 – 1 – 3. ✅
- **C)** 3 – 2 – 4 – 1.
- **D)** 1 – 2 – 3 – 4.
- **E)** 3 – 4 – 1 – 2.

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: Letra B**
>
> Uma anomalia é qualquer coisa que esteja fora dos padrões normais, ou seja, é um elemento que apresenta algum tipo de irregularidade. Quando seguimos para o processo de análise de dados com ferramentas de machine learning, precisamos detectar esse tipo de elemento para evitarmos que haja valores discrepantes.
>
> Existem dois tipos de anomalias: **não intencional** e **intencional**. Nesta última categoria temos uma subdivisão em: **anomalias pontuais**, **anomalias contextuais** e **anomalias coletivas**.
>
> A questão traz as definições dessas anomalias e nós precisamos fazer a associação. Então, vamos observar os conceitos e por fim faremos a associação.
>
> **Anomalias não intencionais** → são pontos de dados que se desviam da norma devido a erros ou ruído no processo de coleta de dados. Esses erros podem ser sistemáticos ou aleatórios, originados por problemas como sensores defeituosos ou erro humano durante a entrada de dados. Anomalias não intencionais podem distorcer o conjunto de dados, dificultando a obtenção de insights precisos.
>
> **Anomalias intencionais** → são pontos de dados que se desviam da norma devido a ações ou eventos específicos.
>
> Essas anomalias podem fornecer insights valiosos sobre o conjunto de dados, pois podem destacar ocorrências ou tendências exclusivas. Por exemplo, um aumento repentino nas vendas durante uma época festiva pode ser considerado uma anomalia intencional, pois se desvia do padrão de vendas típico, mas é esperado devido a um evento do mundo real.
>
> **Anomalias pontuais** → conhecidas como valores discrepantes globais, são pontos de dados individuais que estão muito fora do restante do conjunto de dados. Eles podem ser intencionais ou não intencionais e podem resultar de erros, ruídos ou ocorrências únicas. Um exemplo de anomalia pontual é um saque de conta bancária que é significativamente maior do que qualquer um dos saques anteriores do usuário.
>
> **Anomalias contextuais** → são pontos de dados que se desviam da norma dentro de um contexto específico. Essas anomalias não são necessariamente valores discrepantes quando consideradas isoladamente, mas se tornam anômalas quando vistas dentro de seu contexto específico. Por exemplo, considere o uso de energia doméstica. Se houver um aumento repentino no consumo de energia ao meio-dia, quando normalmente nenhum membro da família está em casa, a anomalia seria contextual. Este dado pode não ser um valor discrepante quando comparado ao consumo de energia pela manhã ou à noite (quando as pessoas geralmente estão em casa), mas é anômalo no contexto da hora do dia em que ocorreu.
>
> **Anomalias coletivas **→ envolvem um conjunto de instâncias de dados que juntas se desviam da norma, mesmo que as instâncias individuais possam parecer normais. Um exemplo desse tipo de anomalia seria um conjunto de dados de tráfego de rede que mostra um aumento repentino no tráfego de vários endereços IP ao mesmo tempo.
>
> Agora que vimos cada uma das anomalias, podemos fazer a associação.
>
> **(2. Anomalias pontuais) Essas anomalias, também conhecidas como valores discrepantes globais, são pontos de dados individuais que estão muito fora do restante do conjunto de dados. Um exemplo desses tipo anomalia é um saque de conta bancária que é significativamente maior do que qualquer um dos saques anteriores do usuário;**
>
> ** **
>
> **(4. Anomalias coletivas) Essas anomalias envolvem um conjunto de instâncias de dados que juntas se desviam da norma, mesmo que as instâncias individuais possam parecer normais. Um exemplo desse tipo de anomalia seria um conjunto de dados de tráfego de rede que mostra um aumento repentino no tráfego de vários endereços IP ao mesmo tempo;**
>
> ** **
>
> **(1. Anomalias não intencionais) Essas anomalias são pontos de dados que se desviam da norma devido a erros ou ruído no processo de coleta de dados. Esses erros podem ser sistemáticos ou aleatórios, originados por problemas como sensores defeituosos ou erro humano durante a entrada de dados. Esse tipo de anomalia pode distorcer o conjunto de dados, dificultando a obtenção de insights precisos;**
>
> ** **
>
> **(3. Anomalias contextuais) Essas anomalias são pontos de dados que se desviam da norma dentro de um contexto específico. Essas anomalias não são necessariamente valores discrepantes quando consideradas isoladamente, mas se tornam anômalas quando vistas dentro de seu contexto específico. Por exemplo, considere o uso de energia. Se houver um aumento repentino no consumo de energia ao meio-dia, quando normalmente nenhum membro da família está em casa. Este dado pode não ser um valor discrepante quando comparado ao consumo de energia pela manhã ou à noite (quando as pessoas geralmente estão em casa), mas é anômalo em relação ao horário em que ocorreu.**
>
> Portanto, a sequência correta é: **2 – 4 – 1 – 3**, logo, nosso gabarito é **LETRA B**.
>
> **Referência:** O que é detecção de anomalia?

### Q9 · #3340934 · CEBRASPE (CESPE) Analista de Desenvolvimento (BDMG) 2025 · sem resposta

Acerca de LLM, IA generativa e data science, julgue o item subsequente.

No contexto da IA generativa, o conceito de latent space refere-se a um espaço vetorial multidimensional em que características abstratas de dados de entrada são representadas e manipuladas para gerarem novos dados.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> **Gabarito**: **Correta**
>
> A questão trata da IA do tipo generativa e de seus conceitos. Esse tipo de IA é aquela que consegue aprender a chegar no resultado almejado e modificá-lo para criar diversos cenários. Nessa linha, o conceito de espaço latente se alinha a essa visão, apresentando realmente o espaço vetorial multidimensional em que características abstratas de dados de entrada são representadas e manipuladas para gerarem novos dados.
>
> Vamos conferir abaixo uma descrição do conceito:
>
> O que é espaço latente?
>
> **Espaço latente** é um conceito de aprendizado de máquina que se refere a **uma representação abstrata e compactada de dados.** Em vez de trabalhar com informações brutas e de alta dimensionalidade (como cada pixel em uma imagem), os **algoritmos de aprendizado de máquina usam o espaço latente para se concentrar nas características essenciais, descobrindo padrões ou relações ocultas. **
>
> Para que serve o espaço latente?
>
> **O espaço latente é usado principalmente para compressão e simplificação de dados, o que significa que ele frequentemente ajuda os algoritmos a interpretar grandes volumes de dados complexos.** Por exemplo, imagine que você está organizando uma coleção de fotos de rostos e deseja que o algoritmo classifique cada expressão. Em vez de analisar cada pixel das fotos, o espaço latente reduz a complexidade representando as características principais que importam, como "sorriso", "posição dos olhos" ou "formato do nariz". Esses pontos de dados simplificados ajudam o algoritmo a identificar e classificar expressões com mais eficácia, sem ser sobrecarregado por detalhes desnecessários.
>
> Modelagem generativa
>
> Os modelos generativos usam o espaço latente para gerar novas informações (por exemplo, texto, imagens) que se assemelham ao conjunto de dados original. Por exemplo, os modelos generativos podem criar imagens, vídeos ou textos realistas mapeando os dados originais para o espaço latente e usando essa amostra para criar novos exemplos semelhantes.
>
> **fonte: https://www.coursera.org/articles/what-is-latent-space?utm_medium=sem&utm_source=gg&utm_campaign=b2c_latam_x_multi_ftcof_career-academy_cx_dr**

### Q10 · #3456085 · CEBRASPE (CESPE) Técnico de Tecnologia da Informação (BANRISUL) 2025 · sem resposta

De acordo com os conceitos que dão base à inteligência artificial (IA), existe uma entidade autônoma que se caracteriza por perceber seu ambiente através de sensores, atuar sobre esse ambiente por meio de atuadores, processar internamente dados percebidos e conhecimentos armazenados, e selecionar ações específicas que maximizam sua medida de desempenho esperada, conforme definido pela sequência de percepções e seu conhecimento interno. Essa entidade é definida na IA como

- **A)** processo de decisão sequencial.
- **B)** rede neural.
- **C)** agente racional. ✅
- **D)** algoritmo evolutivo.
- **E)** modelagem cognitiva.

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito: Letra C**
>
> O enunciado traz para nós a definição de **agente autônomo**. Este tipo de recurso de IA tem a missão de realizar ações com base em suas percepções e conhecimento. Os componentes mais básicos de um agende racional é percepção, conhecimento, tomada de decisão e ação.
>
> A percepção lida em como o agente percebe o ambiente através de sensores. Um agente racional tem a capacidade de realizar alguma ação com base em atuadores. A sua base de conhecimento permite que ele possa obter informações sobre e também sobre o ambiente. E por meio de regras, ele pode realizar ações espefícas. Portanto, o gabarito é **LETRA C**. Vejamos as demais alternativas.
>
> **a) processo de decisão sequencial.**
>
> **ERRADO**
>
> Um processo de decisão sequencial é um recurso que permite a tomada de decisões em etapas previamente definidas.
>
> **b) rede neural.**
>
> **ERRADO**
>
> Uma rede neural artificial tem a intenção de reproduzir, por meio de padrões matemáticos, o funcionamento do cérebro humano. Cada rede neural tem algumas unidades de processamento em que cada uma delas recebe um sinal de entrada que está relacionada a um peso. O fato de termos uma rede neural "inteligente" se dá pelo fato de termos interações entre as unidades de processamento de redes.
>
> **d) algoritmo evolutivo.**
>
> **ERRADO**
>
> Um algoritmo evolutivo é um recurso que permite resolver determinadas situações com base em um recurso de evolução parecido com o que acontece na natureza.
>
> **e) modelagem cognitiva.**
>
> **ERRADO**
>
> A modelagem cognitiva é um recurso que permite às máquinas representar os processos de forma parecida com a mente humana.

### Q11 · #3343511 · CEBRASPE (CESPE) Analista Judiciário (TRT 10ª Região) 2025 · sem resposta

A inteligência artificial (IA) é uma das mais relevantes novas tecnologias de comunicação. A respeito da IA, julgue o item seguinte.

Como os dados usados para treinar as inteligências artificiais provêm predominantemente de fontes confiáveis, os modelos generativos produzem informações majoritariamente precisas e imparciais.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> Segundo Amazon, inteligência artificial generativa pode ser descrita como:
>
> A **inteligência artificial generativa**, também conhecida como IA generativa, ou simplesmente gen AI, é um tipo de IA que **pode criar novos conteúdos e ideias**, incluindo conversas, histórias, imagens, vídeos e músicas. Ele pode aprender linguagem humana, linguagens de programação, arte, química, biologia ou qualquer assunto complexo. Ele **reutiliza o que sabe para resolver novos problemas**.
>
> Por exemplo, ele pode aprender vocabulário em inglês e criar um poema a partir das palavras que processa.
>
> Sua organização pode usar a IA generativa para várias finalidades, como chatbots, criação de mídia e desenvolvimento e design de produtos.
>
> **A QUESTÃO ESTÁ ERRADA**: **nem sempre **os dados usados para treinar intelgências artificiais provêm "predominantemente de fontes confiáveis" (pois os dados provêm de muitas fontes diferentes e muitas delas não são atualizadas), o que pode fazer com que os resultados gerados sejam **imprecisos e parciais**. Para evitar que isto aconteça, é preciso garantir que as fontes usadas no treinamento ofereçam **material de boa qualidade**, como informa o site Shaip, como vemos a seguir:
>
> **Por que é essencial ter conjuntos de dados de treinamento precisos?**
>
> Todos os algoritmos de aprendizado de máquina aprendem com os dados que você fornece. Dados rotulados e anotados ajudam os modelos a encontrar relações, entender conceitos, tomar decisões e avaliar seu desempenho. É essencial treinar seu modelo de aprendizado de máquina em **conjuntos de dados sem erros** sem se preocupar com o custos associados ou o tempo necessário para o treinamento. Como no longo prazo, o tempo gasto na aquisição de dados de qualidade melhorará o resultado de seus projetos de IA.
>
> **Treinar seus modelos com dados precisos permitirá que seus modelos façam previsões precisas e aumentem** **desempenho do modelo**. A qualidade, a quantidade e os algoritmos usados ​​determinam o sucesso do seu projeto de IA.

### Q12 · #2877420 · CEBRASPE (CESPE) Analista de Planejamento e Orçamento (MPO) 2024 · sem resposta

No que se refere à qualidade e visualização de dados, julgue o item a seguir.

Para a identificação de outliers, deve-se calcular o intervalo interquartil (IQR) e identificar dados que estão a mais de 1,5 vezes o IQR abaixo do primeiro quartil ou acima do terceiro quartil.

- **A)** Certo ✅
- **B)** Errado

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: CERTO**
>
> Vamos partir do princípio que outlier é uma discrepância, ou seja, são observações que estão fora do conjunto de observações. Eles podem ser identificados de diversas formas, tais como gráficos, histogramas e também através do intervalo interquartil (IQR).
>
> Neste ponto, precisamos "invadir" a seara da estatística. Por intervalo interquartil precisamos ter a ideia de que é a distância que se percorre do elemento do "meio para trás" e do elemento do "meio para frente". O elemento do meio é a mediana de um conjunto, quando "andamos" para trás temos o primeiro quartil (Q1) e quando andamos para frente temos o terceiro quartil (Q3).
>
> A partir da definição dos quartís, podemos definir o intervalo interquartil (IQR), que é a diferença entre Q3 e Q1, ou seja, IQR = Q3 - Q1.
>
> Seguindo um pouco mais, para identificar se um elemento é considerado um outlier, existe um valor de referência, que é um 1.5 vez abaixo de Q1 ou 1.5 vez acima de Q3. O que estiver abaixo ou acima do intervalo é considerado uma discrepância.
>
> **Podemos usar o método IQR para identificar outliers e estabelecer uma "barreira" entre Q1 e Q3. Quaisquer valores que estejam fora dessa barreira são considerados outliers**. **Para construir essa barreira, multiplicamos o IQR por 1,5, subtraímos esse valor de Q1 e adicionamos o resultado a Q3**. Isso nos dá os valores mínimo e máximo da barreira, com os quais comparamos cada observação. Quaisquer observações que estejam mais de 1,5 IQR abaixo de Q1 ou mais de 1,5 IQR acima de Q3 são consideradas outliers. Este é o método que o Minitab usa por padrão para identificar outliers.
>
> A título de exemplo, vamos pensar no seguinte: temos um grupo de 21 pessoas e foi perguntado a cada pessoa quantas balas cada uma delas possuía. Eles responderam assim: 0, 0, 2, 5, 8, 8, 8, 9, 9, 10, **10**, 10, 11, 12, 12, 12, 14, 15, 20, 25 e 27. A partir deste conjunto, precisamos definir os quartis, encontrar os intervalos e analisar quais elementos serão considerados outliers.
>
> A primeira coisa é definir a mediana do conjunto. Como estamos com um número ímpar de elementos, a mediana é o elemento do meio, que no nosso exemplo é 10. Dessa forma, temos dois conjuntos: **0, 0, 2, 5, 8, 8, 8, 9, 9, 10** e **10, 11, 12, 12, 12, 14, 15, 20, 25, 27**.
>
> Precisamos, em segundo lugar, definir os quartís de cada um dos conjuntos acima. No primeiro conjunto Q1 é a média aritmética entre os elementos centrais, visto que temos quantidades pares. Como os elementos centrais são 8, Q1 = 8. Do outro lado fazemos a mesma coisa, assim obteremos Q3 = 12.
>
> Portanto, temos o seguinte: Q1 = 8, e Q3 = 12. Agora, precisamos obter o intervalo interquartil, que é dado pela diferença entre Q3 e Q1.
>
> IQR = 12 - 8
>
> IQR = 4
>
> Precisamos obter o valor que é 1.5 vez o IRQ, para definir quantos pontos abaixo de Q1 e acima de Q3 teremos, logo, temos que **limite = 1.5 * 4**, assim, o limite é 6.
>
> Por fim, vamos definir os limites:
>
> **Q1 = 8 - 6**
>
> **Q1 = 2**
>
> **Q3 = 12 + 6**
>
> **Q3 = 18**
>
> Portanto, quaisquer valores abaixo de 2 e acima de 18 serão considerados outliers. Concluímos, portanto, que quando utilizamos o IQR para calcular os outliers, precisamos considerar os valores que estão 1.5 abaixo do primeiro quartil e 1.5 acima do terceiro quartil, logo, o item é **CORRETO**.
>
> **Referência:** Identifying Outliers: IQR Method

### Q13 · #3052983 · FGV Auditor de Controle Externo (TCE-PA) 2024 · sem resposta

O desenvolvimento de algoritmos de Inteligência Artificial generativa está relacionado a aspectos éticos com impactos sociais, culturais e econômicos. Entre as diretrizes presentes em diversos instrumentos regulatórios relacionados à IA generativa, destaca-se a priorização de abordagens considerando os aspectos que formam a matriz FAT.

O acrônimo FAT é formado pelos seguintes princípios éticos relacionados ao desenvolvimento de algoritmos:

- **A)** Feedback, Algorithm e Training.
- **B)** Framework, Agents e Tasks.
- **C)** Fairness, Accountability e Transparency. ✅
- **D)** Freedom, Autonomy e Trust.
- **E)** Fidelity, Altruism e Truthfulness.

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito: Letra C**
>
> A questão trata do acrônimo FAT, relacionados aos princípios éticos no desenvolvimento de algoritmos que utilizam Inteligência Artificial. Esses princípios surgiram da necessidade de enxergar o desenvolvimento de uma maneira que a coletividade não seja prejudicada, já que a IA é um universo bem complexo que pode acabar gerando prejuízos sociais, culturais e também econômicos. Vejamos abaixo uma descrição dessa matriz FAT:
>
> Preocupada com uma prática mais responsável e com a regulação da utilização da linguagem algorítmica dos sistemas de Inteligência Artificial, um grupo acadêmico conhecido como **FAT-ML (sigla para Fairness, Accountability and Transparency in Machine Learning Organization)** relacionou uma lista com uma série de princípios chave, que devem ser observados pelo governo nas suas relações com o setor privado. Apesar de ser um estudo voltado à governança corporativa, isto não afasta a possibilidade de tais princípios serem aplicados e observados nas relações entre o Poder Judiciário e os jurisdicionados. Dentre eles, destaca-se, aqui, o princípio-chave “responsabilidade”.
>
> Para a FAT-ML, “responsabilidade (ou accountability) está ligada à ideia de que, ao projetar sistemas algorítmicos, é preciso ter em mente que pessoas serão afetadas pelo processo decisório e que, dessa forma, é necessário, em certa medida, oferecer alternativas para eventual reparação de danos – tanto a nível individual quanto a nível coletivo”
>
> **fonte: https://www.cidp.pt/revistas/rjlb/2022/6/2022_06_0919_0946.pdf **
>
> **Portanto, nós conseguimos visualizar acima que o acrônimo significa c) Fairness, Accountability e Transparency, respectivamente Justiça, Responsabilidade e Transparência.**

### Q14 · #3104377 · FGV Professor de Ensino Fundamental e Médio (SEDUC SP) 2024 · sem resposta

A Inteligência Artificial (IA) basicamente é classificada em duas vertentes, as IAs fracas e as IAs fortes. Assistentes virtuais como Alexa, Siri e Bixby são exemplos de IAs fracas.

Analise as possíveis justificativas para a classificação de assistentes virtuais como IAs fracas.

**I. **Porque dependem de dados treinados e não podem aprender ou evoluir de maneira autônoma após o treinamento inicial.

**II. **Porque utilizam o ChatGPT como base de conhecimentos.

**III. **Porque utilizam apenas infraestrutura e serviços proprietários das empresas que os desenvolvem.

**IV. **Porque apenas simulam a inteligência.

**V. **Porque tem dificuldade em generalizar seu conhecimento para novas situações ou contextos.

As justificativas corretas são:

- **A)** **I**, **IV **e **V**, apenas. ✅
- **B)** **I **e **V**, apenas.
- **C)** **I **e **IV**, apenas.
- **D)** **II**, **III **e **IV**, apenas.
- **E)** **III**, **IV **e **V**, apenas.

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito:**** Letra A**
>
> A nossa questão trata da classificação das Inteligências Artificiais em fracas. Vamos verificar abaixo um apanhado sobre o assunto para depois examinar as afirmações sobre as suas características:
>
> **O que é IA Fraca (Estreita)? **
>
> Algoritmos que alimentam IA fraca modelam a inteligência humana e trabalham para realizar tarefas específicas em vez de possuir habilidades cognitivas completas como o cérebro humano. Por fim, os algoritmos são treinados para classificar dados com base em como foram treinados. Não há desvio do caminho programado; a IA estreita é programada para operar dentro de um conjunto de funções predefinidas. Por exemplo, máquinas criadas para escolher itens em um depósito não são capazes de virar hambúrgueres em um restaurante sem intervenção humana para alterar a programação. A IA estreita modela o comportamento inteligente para tarefas específicas.
>
> **8 Exemplos práticos de IA fraca/estreita **
>
> Praticamente qualquer IA que você possa imaginar que seja usada hoje — não representações da tela do cinema ou de páginas de romances de ficção científica que mostram robôs dominando o mundo, no entanto — são exemplos de IA estreita. Aqui estão oito exemplos práticos:
>
> **Assistentes de voz digitais (Siri, Alexa) **
>
> Frequentemente chamados de os melhores exemplos de IA fraca, assistentes de voz digitais como Siri e Alexa são exemplos de IA fraca em que confiamos todos os dias. Para trabalhar efetivamente, a IA classifica dados e responde a consultas incrivelmente rápido.
>
> **Motores de recomendação **
>
> Quer a Netflix esteja lhe dizendo qual filme você deve assistir em seguida ou a Amazon ou outros sites de varejo estejam lhe oferecendo conselhos úteis sobre o que mais você pode estar interessado em comprar, esses mecanismos de recomendação são exemplos de IA restrita.
>
> **Motores de busca**
>
> O Google e outros mecanismos de busca também são exemplos de IA fraca. Quando você digita sua pergunta, o algoritmo começa a trabalhar para executar essa pergunta em seu vasto banco de dados para classificá-la e retornar com respostas.
>
> **Chatbots**
>
> Se você já falou em chat com uma organização, seja sua instituição financeira, provedor de serviços de internet ou loja de e-commerce favorita, você provavelmente estava falando com IA. Na maioria das vezes, os recursos de chat são um algoritmo de IA que cuida de responder perguntas comuns para liberar os humanos que costumavam fazer esse trabalho para concluir tarefas de nível superior.
>
> **fonte: https://bernardmarr.com/what-is-weak-narrow-ai-here-are-8-practical-examples/**
>
> **Agora, vamos as afirmações:**
>
> **I. **Porque dependem de dados treinados e não podem aprender ou evoluir de maneira autônoma após o treinamento inicial.
>
> **Correta**. IAs fracas modelam a inteligência humana e trabalham para realizar tarefas específicas em vez de possuir habilidades cognitivas completas como o cérebro humano, sendo assim não podem evoluir de maneira autônoma. Elas tem essa deficiência.
>
> **II. **Porque utilizam o ChatGPT como base de conhecimentos.
>
> **Errada**. O GPT é apenas uma das LLMs que existem, sendo assim não faz sentido utilizar ela de parâmetros para essa classificação. Não tem nenhuma relação.
>
> **III. **Porque utilizam apenas infraestrutura e serviços proprietários das empresas que os desenvolvem.
>
> **Errada. **A fraqueza não tem relação com a estrutura proprietária dos recursos, mas sim com a limitação que as IAs possuem. Elas não tem autonomia na formulação da inteligência.
>
> **IV. **Porque apenas simulam a inteligência.
>
> **Correta**. Sim, de fato é isso que acontece quando estamos tratando das IAs fracas. Elas simulam para tarefas específicas e não expandem esse conhecimento.
>
> **V. **Porque tem dificuldade em generalizar seu conhecimento para novas situações ou contextos.
>
> **Correta**. Essa é realmente a limitação da IA fraca ,conforme vimos acima.
>
> **Portanto, ficamos com I, IV e V corretas.**

### Q15 · #3076779 · CEBRASPE (CESPE) Analista de Tecnologia da Informação (TCE AC) 2024 · sem resposta

Em relação à inteligência artificial (IA), julgue o item a seguir.

Os modelos de difusão são focados na classificação de pontos de dados para determinar a relação entre fatores conhecidos e desconhecidos.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> **Gabarito**: **Errada**
>
> O erro da nossa questão está na associação dos modelos de difusão as tarefas tradicionais de machine learning, como a classificação, a qual vai verificar a relação entre os fatores para atribuir uma classe a um conjunto de dados. Por outro lado, modelos de difusão estão no âmbito da IA generativa.
>
> O foco dela está na geração de dados novos a partir de ruídos e da sua modificação. É um processo mais complexo, portanto. Vamos conferir abaixo um artigo sobre o tema para verificar esse conceito:
>
> Como interpretar modelos de difusão em IA?
>
> Os modelos de difusão são modelos generativos profundos que funcionam adicionando ruído (ruído Gaussiano) aos dados de treinamento disponíveis (também conhecido como processo de difusão direta) e, em seguida, invertendo o processo (conhecido como redução de ruído ou processo de difusão reversa) para recuperar os dados. O modelo aprende gradualmente a remover o ruído. Este processo de redução de ruído aprendido gera novas imagens de alta qualidade a partir de sementes aleatórias (imagens com ruído aleatório), conforme mostrado na ilustração abaixo.
>
> [imagem: https://www.unite.ai/wp-content/uploads/2023/03/image4-2-300x54.png]
>
> Processo de difusão reversa: Uma imagem ruidosa é eliminada para recuperar a imagem original (ou gerar suas variações) por meio de um modelo de difusão treinado.
>
> **Fonte: https://www.unite.ai/pt/diffusion-models-in-ai-everything-you-need-to-know/#:~:text=Como%20interpretar%20modelos%20de%20difus%C3%A3**

### Q16 · #2876500 · CEBRASPE (CESPE) Analista de Planejamento e Orçamento (MPO) 2024 · sem resposta

Acerca de inteligência artificial, julgue o próximo item.

A geração de imagens por meio de descrição de textos, sem a necessidade de inserir outras figuras ou ilustrações, é um dos recursos da inteligência artificial generativa.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

### Q18 · #3027674 · FGV Auditor Federal de Finanças e Controle (STN) 2024 · sem resposta

No estudo avançado da Inteligência Artificial (IA), pesquisadores e desenvolvedores exploram as nuances e os potenciais futuros da tecnologia, distinguindo entre Inteligência Artificial Estreita (ANI), Geral (AGI) e Superinteligente (ASI). Cada uma dessas categorias representa um marco distinto no desenvolvimento da IA, com implicações profundas para a sociedade, economia e filosofia.

Acerca do tema, avalie se as seguintes afirmações são verdadeiras (V) ou falsas (F).

( ) ANI, embora seja a forma mais comum de IA atualmente, possui capacidades de aprendizado e adaptação que permitem a transição natural para AGI sem intervenção humana direta, já que se baseia em algoritmos que podem evoluir autonomamente.

( ) AGI representa um ponto de inflexão teórico na pesquisa de IA, onde máquinas adquirem a habilidade de realizar qualquer tarefa cognitiva humana, incluindo aquelas que exigem compreensão emocional e social, algo que ainda não foi alcançado devido às limitações atuais da tecnologia e compreensão da consciência.

( ) ASI, como conceito, introduz a possibilidade de uma IA com capacidades que transcendem amplamente a inteligência humana, incluindo a habilidade de gerar inovações científicas e tecnológicas de forma independente, levantando preocupações éticas e existenciais sobre o controle humano sobre tais entidades.

As afirmações são, respectivamente,

- **A)** F – V – V. ✅
- **B)** V – F – F.
- **C)** V – V – F.
- **D)** F – F – V.
- **E)** F – V – F.

Gabarito: **A**

> [!quote]- Comentário do TEC
> **Gabarito: Letra A**
>
> A nossa questão trata dos tipos de Inteligência Artificial conforme o seu grau de evolução e pede que se assinale quais afirmativas estão corretas sobre esses tipos. Vejamos abaixo uma descrição desses conceitos:
>
> Os principais tipos de inteligência artificial
>
> Inteligência artificial estreita: definições e exemplos
>
> Inteligência artificial estreita, também conhecida como Inteligência artificial fraca, é focada em realizar tarefas específicas com alto nível de competência. Ao contrário da inteligência artificial geral, que visa replicar a capacidade humana em quase todas as áreas, a IA estreita é especializada em uma única função.
>
> **Definição de inteligência artificial estreita**
>
> **A IA estreita refere-se a sistemas criados para resolver um problema específico ou realizar uma operação singular.** Esses sistemas são amplamente utilizados em diversas indústrias, desde atendimento ao cliente até diagnósticos médicos. Sua principal característica é a capacidade de realizar tarefas de forma eficiente e precisa, dentro do escopo limitado para o qual foram projetados.
>
> Exemplos de inteligência artificial estreita
>
> Alguns exemplos notáveis de **IA estreita **incluem:
>
> - **Assistentes virtuais: Google Assistant, Siri e Alexa são exemplos de IA projetadas para ajudar os usuários em tarefas específicas, como fazer chamadas telefônicas, enviar mensagens ou obter informações da internet.**
>
> - Recomendações de produtos: Plataformas como Amazon e Netflix usam algoritmos de IA para sugerir produtos e conteúdos baseados no histórico de preferências do usuário.
>
> - Sistemas de detecção de fraudes: Bancos e instituições financeiras utilizam IA para monitorar transações e identificar atividades suspeitas.
>
> - Diagnóstico médico: Ferramentas de IA são usadas em diagnósticos por imagem, como a detecção de câncer em mamografias. Elas são treinadas para identificar características sutis em exames médicos, ajudando os profissionais de saúde na tomada de decisões.
>
> Inteligência artificial geral: conceito e desafios
>
> **Inteligência artificial geral (IAG) é um campo dentro da IA que busca desenvolver sistemas de inteligência que possam realizar qualquer tarefa cognitiva humana. Difere-se substancialmente da inteligência artificial estreita, que é projetada para executar funções específicas, como reconhecimento de voz ou análise de dados. A IAG almeja criar máquinas que não apenas igualem, mas também potencialmente superem as capacidades intelectuais humanas em uma vasta gama de atividades.**
>
> Definições e fundamentos
>
> IAG é frequentemente descrita como uma forma de IA que pode entender, aprender e aplicar conhecimentos de maneira ampla e em diferentes contextos, semelhante ao raciocínio humano. Em contraste com as IAs estreitas, que são limitadas a tarefas específicas pré-programadas, a IAG é adaptável. Isso significa que ela pode transferir habilidades adquiridas em uma área para resolver problemas em outros domínios.
>
> **fonte; https://www.eniac.edu.br/blog/os-principais-tipos-de-inteligencia-artificial#:~:text=Intelig%C3%AAncia%20artificial%20estreita%2C%20**
>
> **3. ASI: Superinteligência Artificial**
>
> a **Superinteligência Artificial** (ou Artificial Superintelligence, em inglês) é uma suposição futura do tipo mais avançado de IA. Inclusive, o termo “Superinteligência” se refere a uma máquina com o poder de superar a capacidade e a inteligência humana em praticamente qualquer área.
>
> Assim como a Inteligência Artificial Geral (AGI), a Superinteligência Artificial só existe no campo teórico e, por enquanto, é apenas um objeto de estudo. E dada suas capacidades teóricas, a ASI também faz parte do grupo chamado de IA forte.
>
> Quais as capacidades esperadas da ASI?
>
> Espera-se que uma máquina com ASI seja totalmente autoconsciente, com inteligência superior à de um ser humano, e com potencial para aprimorar-se e tomar decisões próprias, sem intervenção humana. E devido às capacidades e velocidades de processos, a Superinteligência Artificial revolucionaria o funcionamento do mundo.
>
> Importante mencionar que a ASI é apenas uma projeção para o futuro, e dependeria da concretização e desenvolvimento da AGI para, de fato, sair do papel. Afinal, se a AGI poderia replicar capacidades humanas, a ASI executaria qualquer tarefa ainda melhor do que uma pessoa.
>
> **fonte: https://tecnoblog.net/responde/quais-sao-os-tipos-de-inteligencia-artificial/**
>
> **Com base nisso, vamos as afirmações:**
>
> ( F ) ANI, embora seja a forma mais comum de IA atualmente, possui capacidades de aprendizado e adaptação que permitem a transição natural para AGI sem intervenção humana direta, já que se baseia em algoritmos que podem evoluir autonomamente.
>
> **Errada**. Para haver a transição para uma AGI é necessário intervenção humana direta, já que a ANI é criada para tarefas específicas e não tem uma abordagem ampla. São criadas para reconhecimento de voz, jogar xadrez, entre outras atividades menos dinâmicas. Portanto, precisam de injeção de treino e redes para serem capazes de realizar tarefas mais complexas.
>
> ( V ) AGI representa um ponto de inflexão teórico na pesquisa de IA, onde máquinas adquirem a habilidade de realizar qualquer tarefa cognitiva humana, incluindo aquelas que exigem compreensão emocional e social, algo que ainda não foi alcançado devido às limitações atuais da tecnologia e compreensão da consciência.
>
> **Correta**. AGI realmente é uma grande evolução como vimos, a ideia é tornas as máquinas com conhecimento igual ou maior que o dos humanos.
>
> ( V ) ASI, como conceito, introduz a possibilidade de uma IA com capacidades que transcendem amplamente a inteligência humana, incluindo a habilidade de gerar inovações científicas e tecnológicas de forma independente, levantando preocupações éticas e existenciais sobre o controle humano sobre tais entidades.
>
> **Correta. **Aqui, temos um nível ainda mais utópico que o passado que designa uma inteligência muito superior a humana e que pode ficar fora de controle.
>
> **Logo, podemos assinalar a sequência F - V - V.**

### Q19 · #2851378 · FGV Analista Legislativo (CAM DEP) 2024 · sem resposta

Acerca do tratamento de dados pessoais por inteligência artificial (IA) e sua regulação no Brasil, assinale a afirmativa correta.

- **A)** A IA pode tratar dados sensíveis sem restrições, tendo em vista a ausência de interferência humana.
- **B)** A IA deve ser programada para seguir as leis de proteção de dados do país onde for utilizada e comercializada, independentemente do país de seu desenvolvimento e fabricação. ✅
- **C)** As leis de proteção de dados não se aplicam a relações que envolvam IA, tendo em vista não ser ela agente de tratamento de dados, ou seja, pessoa natural ou jurídica que realiza tratamento de dados pessoais.
- **D)** A IA deve coletar o maior número de dados pessoais sem consentimento dos titulares, visando a melhorar seu próprio sistema.
- **E)** A IA deve seguir normas globais de proteção de dados, independente das peculiaridades da legislação local.

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: Letra B**
>
> **a) A IA pode tratar dados sensíveis sem restrições, tendo em vista a ausência de interferência humana.**
>
> **ERRADO**
>
> Um dado é considerado sensível quando está relacionado ao dado pessoal sobre:
>
> - origem racial ou étnica
>
> - convicção religiosa
>
> - opinião política
>
> - filiação a sindicato
>
> - filiação a organização de caráter religioso, filosófico ou político
>
> - dado referente à saúde ou à vida sexual
>
> - dado genético ou biométrico (quando vinculado a uma pessoa natural)
>
> Independente do tipo de dado pessoal, deve ter autorização da pessoa para sua coleta, o mesmo se aplica aos dados sensíveis. Logo, a IA não vai sair por aí recolhendo informações de todos sem o mínimo de restrição. Caso isso aconteça, há medidas legais a serem tomadas.
>
> **b) A IA deve ser programada para seguir as leis de proteção de dados do país onde for utilizada e comercializada, independentemente do país de seu desenvolvimento e fabricação.**
>
> **CORRETO**
>
> Em cada país existe uma particularidade e devido a isso é mais útil programar a IA para ser aplicada em cada local. O que vale no Brasil pode não valer na Índia. O que vale no Sudão pode não valer nos EUA e assim por diante. Portanto, uma IA deve ser programada para seguir as leis locais independente de onde tenha sido desenvolvida.
>
> **c) As leis de proteção de dados não se aplicam a relações que envolvam IA, tendo em vista não ser ela agente de tratamento de dados, ou seja, pessoa natural ou jurídica que realiza tratamento de dados pessoais.**
>
> **ERRADO**
>
> A LGPD é aplicável a qualquer ente federativo e vale para proteção de diversos tipos de dados e em qualquer tipo de relação, por isso, é aplicável no desenvolvimento de IA. Por exemplo, não é porque estamos construindo uma IA que poderemos burlar as regras do jogo.
>
> **d) A IA deve coletar o maior número de dados pessoais sem consentimento dos titulares, visando a melhorar seu próprio sistema.**
>
> **ERRADO**
>
> Qualquer dado pessoal deve ser coletado com o consentimento do seu dono.
>
> **e) A IA deve seguir normas globais de proteção de dados, independente das peculiaridades da legislação local.**
>
> **ERRADO**
>
> Mesmo que tenha sido desenvolvida em um país, quando aplicado em outro, a IA deve seguir as regras legais daquele país.

### Q20 · #2854398 · CEBRASPE (CESPE) Especialista em Regulação de Serviços de Transportes Terrestres (ANTT) 2024 · sem resposta

Em relação à inteligência artificial e a suas técnicas, bem como aos sistemas de recomendação, julgue o item subsequente.

Os sistemas de recomendação utilizam vários algoritmos, entre os quais estão os embasados em conteúdo, cuja abordagem consiste em analisar as interações passadas dos usuários com os produtos.

- **A)** Certo
- **B)** Errado ✅

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: ERRADO**
>
> Um sistema de recomendação é um recurso de IA que permite identificar padrões para sugerir algo de relevância para um determinado usuário.
>
> Estes sistemas podem ser de dois tipos: filtragem baseada em conteúdo e filtragem colaborativa*. Uma filtragem baseada em conteúdo NÃO realiza recomendações com base nas interações dos usuários, mas sim nas características dos metadados.
>
> Obs. Antes de continuarmos, vamos ponderar uma informação importante:
>
> A filtragem colaborativa subdividi-se em tipos: baseado na memória e baseado no modelo. Além disso, o primeiro modelo (baseado em memória) também se subdivide em dois: filtragem baseada em usuários e filtragem baseada em itens.
>
> A filtragem baseada em usuários calcula as semelhanças entre um usuário específico e todos os outros usuários na matriz. As funções de similaridade baseadas em usuários são calculadas entre as linhas da matriz usuário-item.
>
> **A filtragem baseada em itens calcula a similaridade entre itens com base no comportamento do usuário (como os usuários interagem com os itens e não pelas características dos itens)**. As funções de similaridade baseadas em itens são calculadas entre as colunas da matriz usuário-item.
>
> Quando partimos para filtragem colaborativa, a interação do usuário é levada em conta, ou seja, a recomendação nesta categoria é feita com base naquilo que o usuário interagiu. O nome deste tipo de recomendação é **Filtragem Colaborativa Baseada em Itens**.
>
> Portanto, quando o item afirma que na abordagem baseada em conteúdo há recomendação com base na interação do usuário é **ERRADO**, pois neste tipo de sistema de recomendação, as indicações são feitas com base nas características dos metadados e NÃO na interação do usuário.
>
> Por fim, podemos reescrever o item assim:
>
> **Os sistemas de recomendação utilizam vários algoritmos, entre os quais estão ~~os embasados em conteúdo~~ as filtragens colaborativas baseada em itens, cuja abordagem consiste em analisar as interações passadas dos usuários com os produtos.**
>
> **Referência:** O que são sistemas de recomendação?

### Q21 · #2208942 · CEBRASPE (CESPE) Profissional em Atividade de Nível Superior (ANP) 2022 · sem resposta

Em relação a aprendizado não supervisionado, julgue o item que se seguem.

O algoritmo random forest é um algoritmo de aprendizado de máquina supervisionado em que se agrupam os resultados de várias árvores de decisão de cada nó para se obter uma conclusão própria e aumentar a precisão do modelo, não sendo o referido algoritmo adequado para grandes conjuntos de dados.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

> [!quote]- Comentário do TEC
> **Gabarito:**** Errada**
>
> De fato, a random forest é um algoritmo supervisionado.** Porém temos erros nas descrições seguintes que afirmam que os resultados são agrupados em cada nó**. Vejamos abaixo um artigo sobre o tema para nos auxiliar no julgamento da nossa questão:
>
> Algoritmo Random Florest
>
> O algoritmo de floresta aleatória, é uma extensão entre o método conhecido por escaneamento e também o de aleatoriedade, juntos essa combinação formam uma variação tão grande de dados que podem ser usados, que isso reduz o risco de causar overfiting, bias e outras variações criando assim um resultado mais preciso
>
> Como Funciona
>
> Algoritmos de floresta aleatória precisam de três hiperparâmetros que devem ser passados antes do treinamento. Esses hiperparâmetros são:
>
> **O tamanho dos nós: **determina o número de amostras necessárias para dividir um nó. Um tamanho de nó menor resulta em árvores mais complexas, enquanto um tamanho de nó maior resulta em árvores mais simples.
>
> **A quantidade de árvores aleatórias: **determina o número de árvores que serão treinadas. Um número maior de árvores resulta em um modelo mais robusto, mas também requer mais tempo de treinamento.
>
> **O tamanho da amostra: **determina o número de amostras que serão usadas para treinar cada árvore. Um tamanho de amostra maior resulta em árvores mais robustas, mas também requer mais memória. Cada amostra de dados é extraída de um conjunto de treinamento com reposição, chamada de amostra bootstrap. Essa amostra de treinamento é então dividida em duas partes:
>
> A primeira parte é usada para treinar a árvore de decisão. A segunda parte é reservada como dados de teste, conhecido como amostra fora do saco (oob). Outra instância de aleatoriedade é então injetada por meio do bagging de recursos. O bagging de recursos é um processo que seleciona aleatoriamente um subconjunto de recursos para cada árvore de decisão. Isso ajuda a reduzir a correlação entre as árvores de decisão, o que pode melhorar a generalização do modelo. Dependendo do tipo de problema, a determinação da previsão varia.
>
> Para uma tarefa de regressão, as árvores de decisão individuais são calculadas a média. Para uma tarefa de classificação, um voto majoritário — ou seja, a variável categórica mais frequente — produzirá a classe prevista. Finalmente, a amostra oob é então usada para validação cruzada. A validação cruzada é um processo que usa dados de teste para avaliar a performance do modelo. Nesse caso, a amostra oob é usada para estimar a generalização do modelo.
>
> Press enter or click to view image in full size [imagem: https://miro.medium.com/v2/resize:fit:1050/1*kUTlm2wqmcRGJwfqBuuU-w.png]
>
> ** fonte: https://medium.com/@viniciussegatto11/floresta-aleat%C3%B3ria-01f3fe9c5c1b**
>
> Através da imagem acima, veja que os resultados não estão aglutinados em cada nó. O que existe é uma ponderação de resultados ao final. Além disso, quanto a adequação a grandes conjuntos, vimos que ele é bem flexível. Talvez não seja o mais adequado a depender do tamanho, porém é flexível e o resultado depende da subjetividade do que seria "grandes conjuntos de dados".** Portanto, o item realmente está errado.**

## LLM (Large Language Models) (3)

### Q22 · #3603104 · FGV Auditor de Controle Externo (TCE-PE) 2025 · sem resposta

Com o avanço do deep learning, redes neurais profundas e grandes modelos de linguagem (LLMs) vêm sendo amplamente utilizados em aplicações como tradução automática, geração de texto, reconhecimento de imagens e assistentes virtuais.

A respeito de redes neurais profundas, deep learning e grandes modelos de linguagem (LLMs), assinale a afirmativa correta.

- **A)** Redes neurais profundas possuem apenas uma camada oculta entre a entrada e a saída e são ideais para tarefas simples de classificação linear.
- **B)** O termo deep learning refere-se a técnicas que dispensam o uso de redes neurais artificiais, utilizando apenas algoritmos estatísticos tradicionais.
- **C)** Os grandes modelos de linguagem (LLMs) são caracterizados por seu tamanho reduzido, pois dependem de poucos parâmetros para evitar sobrecarga computacional.
- **D)** Os grandes modelos de linguagem (LLMs) utilizam arquiteturas de redes neurais profundas, como os transformadores, para processar sequências de texto e aprender padrões complexos.
- **E)** Redes neurais profundas são indicadas exclusivamente para reconhecimento de imagens e não são aplicadas em processamento de linguagem natural.

Gabarito: sem gabarito confiável

### Q23 · #3600987 · FGV Auditor de Controle Externo (TCE-PE) 2025 · sem resposta

Com relação aos Grandes Modelos de Linguagens (LLMs), avalie as afirmativas a seguir e assinale (V) para verdadeira e (F) para falsa.

**( )** LLMs são capazes de fazer inferências a partir de um contexto, gerar respostas contextualmente relevantes, traduzir documentos para outros idiomas, resumir textos, responder a perguntas ou mesmo auxiliar em tarefas de redação criativa ou geração de código.

**( )** Os LLMs representam um avanço considerável no processamento de linguagem natural (PNL) e tornaram-se facilmente acessíveis ao público por meio de interfaces como o Chat GPT-3 e o GPT-4. Outros exemplos de LLMs são os modelos Llama e as representações de codificadores bidirecionais, como BERT e RoBERTa.

**( )** LLM é um modelo de aprendizado de máquina que pode ser usado na inteligência artificial generativa, capaz de executar diferentes funções. Os LLM são treinados a partir de grandes volumes de dados.

As afirmativas são, segundo a ordem apresentada,

- **A)** V – F – V.
- **B)** V – F – F.
- **C)** V – V – V. ✅
- **D)** F – V – V.
- **E)** F – V – F.

Gabarito: **C**

> [!quote]- Comentário do TEC
> **Gabarito**:** Letra C**
>
> A nossa questão trata dos Grandes Modelos de Linguagem (LLMs) que ganham cada vez mais aplicações na atualidade. São modelos como o GPT, Gemini, Llama, Claude, dentre outros. Vamos examinar cada um dos itens sobre eles:
>
> **( V )** LLMs são capazes de fazer inferências a partir de um contexto, gerar respostas contextualmente relevantes, traduzir documentos para outros idiomas, resumir textos, responder a perguntas ou mesmo auxiliar em tarefas de redação criativa ou geração de código.
>
> **Correta**. Sim, as LLMs realmente são capazes de realizar todas essas ações que foram descritas, como fazer inferências a partir de um contexto, gerar respostas. Isso ocorre porque elas são treinadas com uma quantidade massivas de dados e podem fazer associações baseadas em vários critérios estatísticos que determinam respostas, garantindo inclusive variações de textos, geração de resumos, respostas a perguntas. Vamos conferir abaixo um pequeno trecho sobre essa capacidade:
>
> Os LLMs têm visto uma série de avanços significativos nos últimos anos. Por exemplo, o GPT-3 da OpenAI, lançado em 2020, tem 175 bilhões de parâmetros e ficou famoso ao gerar texto preciso a partir de entradas feitas no ChatGPT. Outras melhorias incluem avanços na compreensão de contexto de longo alcance, a capacidade de gerar respostas mais coerentes e relevantes e a capacidade de entender e responder a uma variedade maior de entradas de texto.
>
> Há uma série de aplicações potenciais para LLMs. Eles são frequentemente usados para tarefas como responder perguntas, escrever redações, traduzir texto, resumir documentos, gerar código em linguagem de programação e muito mais. Eles também são usados em chatbots, assistentes digitais e em muitas outras aplicações onde a geração ou compreensão de texto é necessária.
>
> **fonte: https://blog.dsacademy.com.br/o-que-sao-large-language-models-llms/#:~:text=Os%20Modelos%20de%20Linguagem%20de%20Grande%20Escala,as%20palavras**
>
> **( V )** Os LLMs representam um avanço considerável no processamento de linguagem natural (PNL) e tornaram-se facilmente acessíveis ao público por meio de interfaces como o Chat GPT-3 e o GPT-4. Outros exemplos de LLMs são os modelos Llama e as representações de codificadores bidirecionais, como BERT e RoBERTa.
>
> **Correta. **Os LLMs realmente avançaram muito na área de processamento de linguagem natural, o que é visivelmente perceptível na infinidade de tarefas que podemos realizar com o GPT, Llama, auxiliando muito na criação de textos, respostas e tarefas complexas de inferências. BERT e RoBERTa também estão nesse escopo. Vamos conferir:
>
> Tanto o BERT quanto o RoBERTa se beneficiaram de sua natureza de código aberto, o que permitiu que a comunidade em geral contribuísse para o seu desenvolvimento. Esse ambiente colaborativo levou ao rápido avanço do PNL (Processamento de Linguagem Natural), com ambos os modelos sendo adaptados e aprimorados pela comunidade. A acessibilidade desses modelos democratizou o PNL, permitindo que pequenas startups e pesquisadores acadêmicos implementassem tecnologia de ponta sem precisar desenvolvê-la do zero. Isso impulsionou a inovação e a aplicação em diversas áreas, como saúde, direito e educação.
>
> **fonte; https://www.dsstream.com/post/roberta-vs-bert-exploring-the-evolution-of-transformer-models**
>
> **( V )** LLM é um modelo de aprendizado de máquina que pode ser usado na inteligência artificial generativa, capaz de executar diferentes funções. Os LLM são treinados a partir de grandes volumes de dados.
>
> **Correta. **LLM realmente são treinados com um grande volumo de dados, da ordem de trilhões de tokens. Realmente são modelos de aprendizado de máquina e podem ser utilizados na IA generativa. Vamos conferir:
>
> Large Language Models
>
> **LLMs são modelos de linguagem de grande escala, que também são um tipo específico de IA generativa.** Eles são treinados em grandes quantidades de texto de fontes diversas, como a internet, e podem gerar textos sobre qualquer assunto, em qualquer estilo ou tom. Eles também podem responder a perguntas, resumir textos, traduzir idiomas e realizar outras tarefas relacionadas à linguagem natural.
>
> **fonte: https://medium.com/@hugojose1602/a-diferen%C3%A7a-entre-ia-generativa-llms-e-machine-learning-f6a068cba7fa**
>
> **Portanto, ficamos com V - V- V**

### Q24 · #3436756 · CEBRASPE (CESPE) Analista (EMBRAPA) 2025 · sem resposta

Acerca dos algoritmos de machine learning, deep learning, de técnicas de inteligência artificial generativa e LLM e dos softwares MAKER e Trinity, julgue o item a seguir.

LLM é uma rede neural artificial baseada em aprendizado profundo, com treinamento em grandes quantidades de dados textuais, o que lhe permite reconhecer, traduzir, prever e gerar dados.

- **A)** Certo
- **B)** Errado

Gabarito: sem gabarito confiável

## Redes Neurais (1)

### Q17 · #2965707 · FGV Analista da Comissão de Valores Mobiliários (CVM) 2024 · sem resposta

Considere uma estrutura específica de rede neural recorrente, conhecida como Long Short-Term Memory (LSTM). Essa estrutura é projetada para enfrentar desafios como capturar dependências de longo prazo e mitigar o problema do gradiente que desaparece. A inovação arquitetônica distintiva da LSTM é(são):

- **A)** o recorte de gradiente;
- **B)** as células de memória com mecanismos de gating; ✅
- **C)** os mecanismos de atenção;
- **D)** as conexões de salto;
- **E)** as camadas de Max-pooling.

Gabarito: **B**

> [!quote]- Comentário do TEC
> **Gabarito: Letra B**
>
> A questão trata da rede neural do tipo LSTM e pede que se assinale qual dos itens contempla o elemento dessa arquitetura que é considerado uma inovação arquitetônica. Vejamos abaixo uma descrição sobre ela para verificar isso:
>
> Arquitetura da LSTM
>
> **A LSTM é uma arquitetura de rede neural recorrente (RNN) que “lembra” valores em intervalos arbitrários**. A LSTM é bem adequada para classificar, processar e prever séries temporais com intervalos de tempo de duração desconhecida. A insensibilidade relativa ao comprimento do gap dá uma vantagem à LSTM em relação a RNNs tradicionais (também chamadas “vanilla”), Modelos Ocultos de Markov (MOM) e outros métodos de aprendizado de sequências.
>
> A estrutura de uma RNN é muito semelhante ao Modelo Oculto de Markov. No entanto, a principal diferença é como os parâmetros são calculados e construídos. Uma das vantagens da LSTM é a insensibilidade ao comprimento do gap. RNN e MOM dependem do estado oculto antes da emissão / sequência. Se quisermos prever a sequência após 1.000 intervalos em vez de 10, o modelo esqueceu o ponto de partida até então. **Mas um modelo LSTM é capaz de “lembrar” por conta de sua estrutura de células, o diferencial da arquitetura LSTM.**
>
> A LSTM possui uma **estrutura em cadeia que contém quatro redes neurais e diferentes blocos de memória chamados células.**
>
> [imagem: https://www.deeplearningbook.com.br/wp-content/uploads/2019/08/lstmcell.png]
>
> A informação é retida pelas células e as manipulações de memória são feitas pelos portões (gates). Existem três portões:
>
> **Forget Gate**: As informações que não são mais úteis no estado da célula são removidas com o forget gate. Duas entradas: x_t (entrada no momento específico) e h_t-1 (saída de célula anterior) são alimentadas ao gate e multiplicadas por matrizes de peso, seguidas pela adição do bias. O resultante é passado por uma função de ativação que fornece uma saída binária. Se para um determinado estado de célula a saída for 0, a informação é esquecida e para a saída 1, a informação é retida para uso futuro.
>
> **Input Gate**: A adição de informações úteis ao estado da célula é feita pelo input gate. Primeiro, a informação é regulada usando a função sigmoide que filtra os valores a serem lembrados de forma similar ao forget gate usando as entradas h_t-1 e x_t. Então, um vetor é criado usando a função tanh que dá saída de -1 a +1, que contém todos os valores possíveis de h_t-1 e x_t. Os valores do vetor e os valores regulados são multiplicados para obter as informações úteis
>
> **Output Gate**: **A tarefa de extrair informações úteis do estado da célula atual para ser apresentadas como uma saída é feita pelo output gate. **Primeiro, um vetor é gerado aplicando a função tanh na célula. Então, a informação é regulada usando a função sigmóide que filtra os valores a serem lembrados usando as entradas h_t-1 e x_t. Os valores do vetor e os valores regulados são multiplicados para serem enviados como uma saída e entrada para a próxima célula.
>
> **fonte: https://www.deeplearningbook.com.br/arquitetura-de-redes-neurais-long-short-term-memory/#:~:text=Output%20Gate%3A%20A%20tarefa%20de**
>
> **Portanto, podemos assinalar que a vantagem da rede LSTM é o fato de conter ** **as células de memória com mecanismos de gating, permitindo uma ampla persistência de memória.**
>
> Por fim, vejamos a que se refere os demais itens:
>
> **a) ** o recorte de gradiente;
>
> **Errada. **O recorte de gradiente surge como uma **técnica essencial no treinamento de redes neurais, projetada especificamente para combater o problema do gradiente explosivo**. Esse problema não só causa instabilidade numérica, mas também dificulta severamente a convergência da rede durante o treinamento.
>
> **fonte: https://deepgram.com/ai-glossary/gradient-clipping**
>
> **c) ** os mecanismos de atenção;
>
> **Errada. **O mecanismo de atenção **é uma invenção fundamental em inteligência artificial e aprendizado de máquina, redefinindo as capacidades dos modelos de aprendizado profundo**.
>
> **fonte: https://www.freecodecamp.org/news/what-are-attention-mechanisms-in-deep-learning/**
>
> **d) ** as conexões de salto;
>
> **Errada**. Pular conexões (ou conexões de atalho), como o nome sugere, pula algumas camadas na rede neural e alimenta a saída de uma camada como entrada para as próximas camadas .
>
> **fonte: https://www.analyticsvidhya.com/blog/2021/08/all-you-need-to-know-about-skip-connections/#h-why-skip-connections**
>
> **e) ** as camadas de Max-pooling.
>
> **Errada**. Podemos pensar em** Max-Pooling como uma forma de a rede perguntar se um determinado recurso é encontrado em qualquer lugar de uma região da imagem.** Em seguida, elimina a informação posicional exata. A intuição é que, uma vez que um recurso tenha sido encontrado, sua localização exata não é tão importante quanto sua localização aproximada em relação a outros recursos
>
> **fonte: https://www.deeplearningbook.com.br/camadas-de-pooling-em-redes-neurais-convolucionais/**
