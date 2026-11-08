---
tipo: pontos-tec
data: 2026-11-01
idCaderno: 107442295
caderno: C02. TINFO [CD] (Ninja) - Guruja
materia: Fluência de Dados CD
banca: misto (CEBRASPE 12, FCC 8, FGV 4)
questoes: 24
nota_caderno: "[[Questoes/Cadernos/Fluência de Dados CD/2026-11-01 C02 TINFO CD (Ninja) - Guruja]]"
---
# Pontos cobrados — C02. TINFO [CD] (Ninja) - Guruja (01/11/2026)

Extraídos do caderno 107442295 pela `/absorver-caderno`. Sem texto de questão do TEC: só o ponto, em palavras do cofre, e o `#idQuestao` para achar a questão de novo no TEC. O caderno estava **todo sem resposta** quando foi baixado, exceto a #3847051 (acertada). Lastro = `MATERIAS/P2 - Fluência de Dados CD.md:linha` (linhas de 01/11/2026). Mini-itens saem em estilo FCC, qualquer que seja a banca da questão.

| # | Heading | Ponto cobrado | Detalhe que a banca troca | Vezes | Pedro | Ref. TEC | Lastro |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados CD#CRISP-DM: as seis fases]] | Business Understanding define objetivos, critérios de sucesso e restrições. O ciclo é **iterativo**, e Data Understanding vem antes de Data Preparation | modelagem antes do entendimento de dados; fluxo "estritamente linear"; negócio "encerrado de forma imutável" | 2 | acertou 1, sem resposta 1 | #3847051 #3883449 | 364–377 (parcial: "preparação consome mais esforço" está fora da nota) |
| 2 | [[P2 - Fluência de Dados CD#JSON]] | Vários valores ou vários objetos vão em **array `[ ]`**, não em chaves repetidas | chave repetida; objeto com chaves numéricas; string única com tudo; array só com números | 2 | sem resposta | #2817050 #2822483 | 452 |
| 3 | [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]] | Cesta de compras. **Suporte** = % das transações com X e Y; **confiança** = P(Y dado X), denominador só de quem levou X | chamar de regressão, classificação ou clusterização (suporte 50% e confiança 66,7% fecham com a fórmula da nota) | 2 | sem resposta | #2050322 #3446805 | 684–700 |
| 4 | [[P2 - Fluência de Dados CD#- Business Intelligence e Analytics]] e [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]] | A análise **preditiva** responde "o que vai acontecer?" com estatística, mineração e ML. O processo para obter padrões que explicam tendências futuras é **data mining** | distratores de DW e OLAP (snowflake, star schema, drill over, slice across) | 2 | sem resposta | #942852 #3148393 | 315, 1011 |
| 5 | [[P2 - Fluência de Dados CD#XML]] | O **XML Schema (XSD)** valida estrutura **e** valores | "DTD é mais moderno que o XSD"; "XSD não valida valores"; "só verifica sintaxe" | 1 | sem resposta | #3383853 | 454 |
| 6 | [[P2 - Fluência de Dados CD#XML]] | `<xs:pattern value="[a-z]"/>` restringe a letras minúsculas de a a z | sintaxe inventada: `enumeration BETWEEN`, `accept`, `min/max` | 1 | sem resposta | #2296535 | 429–431 |
| 7 | [[P2 - Fluência de Dados CD#XML]] | XML é linguagem de **marcação**, não de programação | "linguagem de programação voltada para transferência de dados" | 1 | sem resposta | #3186889 | 427 |
| 8 | [[P2 - Fluência de Dados CD#JSON]] | JSON é leve, de pares chave-valor, e dominante em APIs REST. Sintaxe: `"nome": "valor"`, com os dois pontos **fora** das aspas | XML "mais compacto e legível"; "equivalentes em expressividade"; dois pontos dentro das aspas | 2 | sem resposta | #3171184 #3238590 | 439–450 (a parte do XSLT é parcial: 427 só diz que ele "estila" o XML) |
| 9 | [[P2 - Fluência de Dados CD#Data Mining: fases do KDD (Knowledge Discovery in Databases)]] | Gerar vetores a partir de texto é a fase de **transformação/codificação** | seleção, limpeza, mineração, enriquecimento | 1 | sem resposta | #2965767 | 314 (parcial: word2vec e vetores não estão na nota) |
| 10 | [[P2 - Fluência de Dados CD#Bloco B: Data mining, CSV, XML, JSON, CRISP-DM]] | **Discretização** transforma atributo contínuo em categorias ou faixas | redução, imputação, overfitting, undersampling | 1 | sem resposta | #2724829 | 305, 356 |
| 11 | [[P2 - Fluência de Dados CD#Aprendizado de máquina: tipos de aprendizado e tipos de problema]] | Regressão prevê valor numérico **contínuo** | associação no lugar de regressão (#3446805); os "objetivos" sumariação, predição, controle e estimação (#1390310) não estão no cofre | 1 | sem resposta | #1390310 | 554, 625 (parcial) |

## Padrão da FCC neste caderno

- **Cenário → fase ou técnica.** Descreve uma situação e pede o nome. Os distratores vêm de outro domínio (DW e OLAP numa questão de data mining).
- **Sintaxe literal em XML e JSON.** As erradas trazem sintaxe inventada ou um colchete no lugar errado. Troca de capacidade ("XSD não valida valores") é o segundo recurso.

## Divergência na nota

A discretização aparece em dois lugares de `P2 - Fluência de Dados CD.md`: a linha 305 a põe dentro da *redução*; as linhas 314 e 356 a põem na *transformação* (KDD). Questão que pergunte a fase pode quebrar.

## Fora do cofre (sem item até entrarem)

Candidatos a `/triar-inbox` ou `/absorver-pdf`:

- análise exploratória de dados: a nota só tem os tipos de variável (#2589018);
- correlação assíncrona (#1390281);
- GraphQL (#3548337);
- ontologias e OWL (#2798153);
- JWT (#3384047);
- comentários em JSON (#2589467);
- DTD (#1010255) e o XML Schema como linguagem com tipos e namespaces (#2590800).
