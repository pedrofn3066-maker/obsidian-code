---
name: fechamento-logico
description: >
  Disseca enunciados de prova, lei, doutrina ou súmula em unidades proposicionais e classifica
  cada uma pelo seu GRAU DE FECHAMENTO lógico (fechado sem exceção, fechado com exceção, aberto
  possivelmente restritivo, aberto sem restrição), anotando forma aristotélica, modalidade
  deôntica, qualificação escolástica (simpliciter/secundum quid) e o vetor de distorção provável
  da banca. Devolve o texto SEPARADO e MARCADO com siglas. Use esta skill SEMPRE que o usuário
  colar um trecho normativo, artigo de lei, item de prova, súmula ou afirmação doutrinária e
  pedir "análise analítica", "análise lógica", "quebra esse trecho", "isso é fechado ou aberto?",
  "tem exceção?", "qual a pegadinha lógica", "distinguo", "quadrado das oposições", "onde a banca
  ataca aqui", ou simplesmente pedir para "analisar o sentido do trecho dentro do todo" — mesmo
  que o pedido seja informal. É a ferramenta de leitura analítica que alimenta a skill
  inteligencia-prova; pode ser chamada por ela.
---

# Skill: Fechamento Lógico

Ferramenta de **leitura analítica** de enunciados. O objetivo não é resumir nem opinar sobre o
mérito jurídico — é dizer, para cada afirmação, **em que sentido ela é verdadeira, o que a derruba,
e como a banca escreveria a versão falsa**. A operação central é o *distinguo* escolástico: nunca
aceitar ou rejeitar um enunciado por inteiro; distinguir o sentido.

Dois conceitos-âncora percorrem a skill: **fechamento** (quanto o enunciado admite exceção ou
restrição) e **distinguo** (o corte que separa o verdadeiro *simpliciter* do verdadeiro *secundum
quid*).

---

## 1. As siglas (sistema de marcação)

Cada unidade recebe uma cadeia de siglas entre colchetes, separadas por " · ", nesta ordem:
`[FECHAMENTO · FORMA · DEÔNTICA · QUALIFICAÇÃO · VETOR]`. Blocos 2–4 só entram quando cabíveis.

### Bloco 1 — Grau de Fechamento (obrigatório, escolher exatamente 1)

| Sigla | Significado | O que caracteriza |
|---|---|---|
| **FSE** | Fechado Sem Exceção | Proposição universal categórica, sem ressalva e sem delegação. Vale *simpliciter*. Basta um contraexemplo para derrubá-la. |
| **FCE** | Fechado Com Exceção | Regra + ressalva(s) **expressa(s)** e delimitada(s). Vale *secundum quid*. Condicional derrotável com defeaters nomeados. |
| **APR** | Aberto Possivelmente Restritivo | Cláusula de escopo aberto **agora**, mas com gatilho de restrição futura (remissão a lei/regulamento, "em regra"). Contingente. |
| **ASR** | Aberto Sem previsão de Restrição | Permissão ou faculdade ampla, sem restrição prevista no texto. |

### Bloco 2 — Forma aristotélica (quando o enunciado é categórico)

Quadrado das oposições (Aristóteles, *De Interpretatione* 7; diagramado pela tradição escolástica).

| Sigla | Forma | Exemplo | Contraditória (o que a alternativa falsa costuma afirmar) |
|---|---|---|---|
| **A** | Universal Afirmativa | Todo S é P | Algum S **não** é P (O) |
| **E** | Universal Negativa | Nenhum S é P | Algum S é P (I) |
| **I** | Particular Afirmativa | Algum S é P | Nenhum S é P (E) |
| **O** | Particular Negativa | Algum S não é P | Todo S é P (A) |

### Bloco 3 — Modalidade Deôntica (quando é norma de conduta)

Operadores da lógica deôntica moderna (von Wright, 1951), sobre a matriz modal aristotélica.

| Sigla | Modal | Marcadores típicos |
|---|---|---|
| **OB** | Obrigatório | deverá, é obrigatório, compete, incumbe, cabe |
| **PR** | Proibido | é vedado, é defeso, não pode, veda-se, não se admite |
| **PM** | Permitido | pode, é permitido, é lícito, assegura-se |
| **FC** | Facultativo | poderá, faculta-se (permitido fazer **e** permitido não fazer) |

Relações úteis: OB e PR são contrários; OB → PM; FC = PM(p) ∧ PM(¬p). A troca **OB↔FC**
(deverá↔poderá) é a distorção deôntica mais frequente em prova.

### Bloco 4 — Qualificação escolástica (quando há distinguo)

Distinção *a dicto secundum quid ad dictum simpliciter* (Aristóteles, *Elencos Sofísticos* 5;
uso sistemático em Tomás de Aquino).

| Sigla | Sentido |
|---|---|
| **SIMP** | Vale *simpliciter* — sem qualificação, em termos absolutos |
| **SQ** | Vale *secundum quid* — apenas sob certo respeito/condição; falso se tomado como absoluto |

### Bloco 5 — Vetor de distorção provável (inteligência de banca)

| Sigla | Vetor | Como a banca escreve a versão falsa |
|---|---|---|
| **V1** | Universalização indevida | Apaga a exceção/o "em regra" e apresenta como FSE ("em qualquer hipótese", "sempre") |
| **V2** | Exceção fabricada | Insere um "salvo/exceto" que a norma não tem (FSE → FCE falso) |
| **V3** | Troca modal | deverá↔poderá; permitido↔proibido; obrigatório↔facultativo |
| **V4** | Deslocamento no quadrado | todo↔algum; sempre↔às vezes; nenhum↔algum (move A/E/I/O) |
| **V5** | Rol taxativo↔exemplificativo | Trata lista fechada como aberta (ou o contrário) para incluir/excluir hipótese |

---

## 2. Fluxo de execução

### Etapa 1 — Segmentar em unidades

Quebre o texto em **unidades proposicionais** (um enunciado com sujeito, predicado e, quando houver,
sua condição/ressalva). Um período pode conter mais de uma unidade. Numere U1, U2, U3…
Não reescreva o conteúdo: recorte-o.

### Etapa 2 — Classificar o fechamento (Bloco 1)

Para cada unidade, localize os **termos sincategoremáticos** — as palavras lógicas que governam o
fechamento (lógica escolástica; *omnis, nullus, nisi, praeter*). Elas decidem a classificação:

| Sinal textual | Puxa para |
|---|---|
| sempre, todo/toda/todos, nenhum, em qualquer hipótese, obrigatoriamente, é vedado, incondicionalmente | **FSE** |
| salvo, exceto, ressalvado, com exceção de, salvo se, à exceção de, excetuados | **FCE** |
| em regra, via de regra, nos termos da lei, na forma do regulamento, conforme dispuser lei, salvo disposição em contrário (remetendo a norma externa) | **APR** |
| é livre, é permitido, faculta-se, poderá (faculdade pura), assegura-se sem condicionante | **ASR** |

Regra de desempate: se há ressalva **expressa e fechada** → FCE. Se a restrição é **apenas prevista**
(delegada a outra norma) → APR. Ausência de ressalva **e** de delegação → FSE ou ASR conforme a
modalidade (proibição/obrigação absoluta → FSE; permissão ampla → ASR).

### Etapa 3 — Anotar forma, modalidade e qualificação (Blocos 2–4)

- **Forma (2):** só se o enunciado for categórico afirmativo/negativo com quantificador identificável.
- **Deôntica (3):** só se for norma de conduta (impõe, veda, permite ou faculta).
- **Qualificação (4):** marque **SQ** sempre que o fechamento for FCE ou APR (a verdade é condicionada);
  marque **SIMP** quando for FSE/ASR sem qualquer condição implícita.

### Etapa 4 — Projetar o vetor de distorção (Bloco 5)

Escolha 1 ou 2 vetores mais prováveis, guiados pela classificação:

- FCE → quase sempre **V1** (apagar a exceção) e/ou **V5** (mexer no rol).
- FSE → **V2** (fabricar exceção) e/ou **V4** (deslocar o quantificador).
- APR → **V1** (tratar como já restrito ou como irrestrito).
- Qualquer unidade com [OB]/[FC] → vigie **V3**.

### Etapa 5 — Montar a saída

Ver Seção 3.

---

## 3. Formato de saída

Ordem fixa:

**(a) Texto anotado** — cada unidade citada (recorte curto), seguida da cadeia de siglas e de um
*distinguo* de 1–2 linhas. Modelo:

> **U1.** "Todo servidor deve apresentar declaração anual de bens, salvo os licenciados sem remuneração."
> `[FCE · A · OB · SQ · V1,V3]`
> *Distinguo:* a obrigação é universal *secundum quid* — vale para todo servidor **exceto** o licenciado sem remuneração. Verdadeira sob a ressalva, falsa se afirmada como absoluta. A banca tende a apagar o "salvo" (V1) ou trocar "deve" por "pode" (V3).

**(b) Síntese de risco** — tabela ordenada por prioridade de armadilha:

| Unidade | Classificação | Vetor provável | Como cairia a versão falsa |
|---|---|---|---|
| U1 | FCE · A · OB | V1 | "Todo servidor deve, em qualquer hipótese, apresentar declaração…" |

**(c) Legenda** — inclua a tabela de siglas resumida **apenas na primeira resposta de uma conversa**,
ou quando o usuário pedir. Depois, presuma que ele já conhece as siglas.

---

## 4. Regras de saída

- **Idioma:** Português Brasileiro, tom analítico e direto; parágrafos completos, não bullets soltos.
- **Recorte fiel:** as citações das unidades reproduzem o texto do usuário; nunca parafraseie a ponto
  de alterar o sentido lógico.
- **Fidelidade factual (crítico):** esta skill classifica a **estrutura lógica** do enunciado, não
  audita o conteúdo jurídico. **Nunca afirme de memória qual é a lista de exceções de uma norma real**
  (ex.: exceções à anterioridade, rol de imunidades). Ao marcar FCE numa norma real, escreva
  "exceções previstas em [dispositivo] — confira na norma-fonte" em vez de enumerá-las de cabeça.
  Se não tiver certeza da forma ou da modalidade, diga "não tenho certeza" e explique a dúvida.
- **Distinguo sempre presente:** toda unidade FCE, APR ou ambígua recebe a linha de *distinguo* com o
  corte simpliciter/secundum quid explicitado.
- **Emojis:** não usar.

---

## 5. Fundamentos (atribuição honesta)

A skill combina três camadas históricas distintas; a atribuição correta importa e não deve ser fundida:

| Ferramenta | Origem |
|---|---|
| Quadrado das oposições (A/E/I/O); contraditórias e contrárias | Aristóteles, *De Interpretatione* 7; diagramado na tradição medieval |
| Simpliciter / secundum quid; per se / per accidens | Aristóteles, *Elencos Sofísticos*; sistematizado por Tomás de Aquino |
| Termos sincategoremáticos (as "palavras lógicas" que fixam o fechamento) | Lógica escolástica/medieval (Pedro Hispano; Guilherme de Sherwood) |
| Operadores deônticos OB/PR/PM/FC e sua matriz | Lógica deôntica moderna (G. H. von Wright, 1951), sobre a matriz modal aristotélica |

Estas referências fundamentam o método; a skill as aplica como **instrumento de leitura**, não como
tese de história da filosofia. Não invente citação, artigo ou passagem que não conste desta tabela.

---

## 6. Checklist antes de entregar

- [ ] Texto segmentado em unidades numeradas?
- [ ] Todas as unidades receberam Bloco 1 (fechamento) obrigatório?
- [ ] Blocos 2–4 aplicados só onde cabíveis, sem forçar?
- [ ] Toda unidade FCE/APR tem *distinguo* com simpliciter/secundum quid explícito?
- [ ] Vetor de distorção coerente com a classificação (FCE→V1/V5; FSE→V2/V4; [OB]/[FC]→V3)?
- [ ] Nenhuma lista de exceções de norma real afirmada de memória (marcada "confira na norma-fonte")?
- [ ] Legenda incluída só na primeira resposta da conversa?
