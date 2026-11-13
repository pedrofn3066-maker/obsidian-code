---
disciplina: Raciocínio Lógico
bloco: Mat. Fin./Estat./RLM
revisado:
prova: I
peso: 2
pontos: 14
origem: BA 2019 · CE 2026 (com Mat. Financeira e RL)
prioridade: importante
---

# RACLOG

## Percentual de cobrança (VINTEUM Fiscal 4.0)

*Fonte: Guia de Estudo Regular Fiscal 4.0 (VINTEUM) — bancas FCC, FGV e CEBRASPE. Disciplina "Raciocínio Lógico-Matemático" no guia.*

| Tópico | % |
| --- | --- |
| Equivalências Lógicas | 15,0% |
| Associação de Informações | 8,2% |
| Raciocínio Crítico | 8,0% |
| Tabela Verdade das Proposições Compostas | 7,4% |
| Sequências de Números, Figuras, Letras e Palavras | 6,6% |
| Conjuntos e suas operações, diagramas | 6,5% |
| Argumentos — Métodos Decorrentes da Tabela Verdade | 6,0% |
| RL envolvendo problemas matemáticos | 6,0% |
| Orientação no Plano, no Espaço e no Tempo | 5,7% |
| Porcentagem | 5,2% |
| Proporções. Grandezas Proporcionais | 5,1% |

## Checklist por importância (VINTEUM)

- [ ] Equivalências Lógicas [dom:: 3] [peso:: 15.0]
- [ ] Associação de Informações [dom:: 3] [peso:: 8.2]
- [ ] Raciocínio Crítico [dom:: 4] [peso:: 8.0]
- [ ] Tabela Verdade das Proposições Compostas [dom:: 2] [peso:: 7.4]
- [ ] Sequências de Números, Figuras, Letras e Palavras [dom:: 3] [peso:: 6.6]
- [ ] Conjuntos e suas operações, diagramas [dom:: 0] [peso:: 6.5]
- [ ] Argumentos — Métodos Decorrentes da Tabela Verdade [dom:: 2] [peso:: 6.0]
- [ ] RL envolvendo problemas matemáticos [dom:: 0] [peso:: 6.0]
- [ ] Orientação no Plano, no Espaço e no Tempo [dom:: 0] [peso:: 5.7]
- [ ] Porcentagem [dom:: 0] [peso:: 5.2]
- [ ] Proporções. Grandezas Proporcionais [dom:: 0] [peso:: 5.1]


Matéria de **acúmulo lento** — a que mais se beneficia de tempo longo e a que o candidato mais adia por parecer menos urgente que a legislação.

---

> [!info]- Como preencher
> Cada `- [ ]` é um tópico. Ajuste `[dom:: N]` de 0 a 5 ao estudar; acrescente `[rev:: AAAA-MM-DD]` para
> o painel te cobrar. Escreva o conteúdo logo abaixo do cabeçalho do tópico, no formato que quiser.


**Bloco A**

### - Lógica de Proposição e Lógica de Argumentação.
- [ ] status [dom:: 3] [peso:: 2] [prova:: 4]

**Proposição simples × composta: contar os verbos**

> [!tip]- Bizu do Guruja: quantos verbos tem a frase?
> - Um verbo: proposição **simples**. Dois ou mais: proposição **composta**. Segundo o bizu, na maioria das vezes isso resolve a questão.
> - **Cuidado com sujeito composto**, como "Neymar e Pedro fizeram gols contra a Croácia". Segundo o bizu, **a maioria das bancas** trata como composta (equivale a "Neymar fez gol… e Pedro fez gol…"), mas **a CESPE** a trata como proposição simples. O bizu não cita prova nem norma: é orientação do curso, não regra confirmada para a FCC.
> **Lastro:** bizu Guruja, atividade RLOG.3849.108813 · `inbox/guruja-meta-20261020-1648.md`

**Leis do pensamento**

- **Identidade:** uma proposição verdadeira é sempre verdadeira, e uma falsa é sempre falsa.
- **Não contradição:** uma proposição não pode ser verdadeira e falsa ao mesmo tempo.
- **Terceiro excluído:** uma proposição ou é verdadeira ou é falsa; não existe um terceiro valor ("talvez").

> [!info]- Lastro
> Bizu Guruja, atividade RLOG.3849.108813 (1.3 Leis do Pensamento) · `inbox/guruja-meta-20261020-1648.md`

**1.4 Sentenças Abertas e Fechadas**

- **Sentença fechada** — já pode ser classificada como verdadeira ou falsa (ex.: 3 + 8 = 11 → falsa).
- **Sentença aberta** — contém incógnita; não pode ser julgada V/F até que o valor seja atribuído (ex.: x + 4 = 12).

**1.5** **Tabela Verdade**

|   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
|p|q|~p|p ^ q|p v q|p  ➜ q|p ⇿ q|p **v** q|
|V|V|F|V|V|V|V|F|
|V|F|F|F|V|F|F|V|
|F|V|V|F|V|V|F|V|
|F|F|V|F|F|V|V|F|

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q19 (gab. A · preliminar) e IBAM 2025 · Mauá · Q13 (gab. A · preliminar)
> **Trecho usado:** "Tabela Verdade: p, q, ~p, p ^ q, p v q, p ➜ q, p ⇿ q"
> **Q19 (Guarulhos, 2026) — como cobrou:** conceito — com P verdadeira e Q falsa, pede o valor de "(P ^ ¬Q) v (¬P ^ Q)". A certa é "(A) O valor lógico é verdadeiro, pois a primeira conjunção é verdadeira"; a "(B)" diz "falso, pois P e Q possuem valores lógicos diferentes" e a "(C)", "falso, pois a disjunção exige que as duas conjunções sejam verdadeiras".
> **Q13 (Mauá, 2025) — como cobrou:** conceito — quatro afirmações sobre quando cada proposição composta é falsa ou verdadeira, com p = "O sistema foi atualizado" e q = "O relatório foi validado". Gab. A: V, F, V, V. Por exemplo, "A proposição p → q é falsa quando p é verdadeira e q é falsa" (V).
> **Lastro:** Q19: PDF p. 10 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q19]] · Q13: PDF p. 3 · [[IBAM 2025 - Mauá - AFTM#Q13]]

> [!tip]- Lupa de prova: (P ^ ¬Q) v (¬P ^ Q) é o ou exclusivo
> **O padrão:** dá P e Q com valores diferentes (P verdadeira, Q falsa) e pede o valor de (P ^ ¬Q) v (¬P ^ Q); a composta só vale quando P e Q diferem, ou seja, é a disjunção exclusiva (a coluna p v q em negrito da tabela). (padrão de 1 prova, não confirmado)
> **A armadilha:** "(B) O valor lógico é falso, pois P e Q possuem valores lógicos diferentes" tem premissa verdadeira (P e Q de fato diferem) e conclusão trocada; "(C) O valor lógico é falso, pois a disjunção exige que as duas conjunções sejam verdadeiras" trata a disjunção como se fosse conjunção.
> **Como resolver:** monte a linha da tabela com P = V e Q = F: ¬Q = V, então P ^ ¬Q = V; ¬P = F, então ¬P ^ Q = F. Pela tabela, a disjunção p v q é V se ao menos uma das duas for V (a conjunção p ^ q é que exige as duas), logo V v F = V.

<mark>Número de linhas da tabela verdade = 2ⁿ</mark>, onde n é a quantidade de proposições simples **diferentes** (não importa se se repetem na fórmula).

**Negação da Condicional**:

 >**~(P→Q)** **=** **P ^~Q** 
  Mantém a primeira **E**negue a segunda (regra do MANÉ)
 ”se tenho febre então não vou trabalhar”.
 B: tenho febre e vou trabalhar

**Condição necessária e Suficiente**
**❗****Atenção**, você deve identificar qual proposição simples é a suficiente e qual é a necessária: ⚠️ **Bancas já fizeram essa cobrança.**
**Se** **eu for à festa,** **então** **ficarei solteiro” (p****→→****q)**
- **p** é condição **suficiente** para **q;**
- **q** é condição **necessária** para **p.**
**⚠️ Quando houver o "Se...então..." fica fácil identificar a proposição suficiente:**
**S**uficiente: **S**e eu for à festa...

> [!tip]- Bizu do Guruja: o condicional nem sempre vem com "se… então"
> Identifique o **sentido** condicional da frase, não o operador. O bizu dá dois exemplos: "Quando eu for à festa, ficarei solteiro" equivale a "Se eu for à festa, então ficarei solteiro", e "Penso, logo existo" equivale a "Se penso, então existo".
> **Lastro:** bizu Guruja, atividade RLOG.3849.108813 · `inbox/guruja-meta-20261020-1648.md`

>O quantificador **TODOS** se relaciona a uma condição suficiente e o quantificador **NENHUM** se relaciona a uma condição suficiente para a negação
- Todo A é B : _A → B_
- Nenhum A é B: _A → ~ B_

**Negação de Quantificadores**
- <mark class="prova" style="background:rgba(0,170,170,0.28)">**Todo** se nega por **Algum / Existe um / Pelo menos um** (nunca por "nenhum")</mark> — nega-se o quantificador **e** o predicado.

> [!example]- Prova anterior: IBAM 2026 · Bragança Paulista · Q11 (gab. D · oficial)
> **Trecho usado:** "Todo se nega por Algum / Existe um / Pelo menos um (nunca por "nenhum")"
> **Como cobrou:** conceito — pede a negação de "Todos os contratos analisados apresentaram conformidade documental". A certa é "(D) Ao menos um contrato analisado não apresentou conformidade documental"; "(A) Nenhum dos contratos analisados apresentou conformidade documental" é a troca clássica.
> **Lastro:** Caderno tipo 3, p. 7 · [[IBAM 2026 - Bragança Paulista - AFTM Jr#Q11]]

Ex.: "Todo funcionário daquela loja é atencioso" → "Existe pelo menos um funcionário daquela loja que não é atencioso."

Ex. (quantificador + disjunção exclusiva): "Todas as empresas têm filiais no Brasil ou no exterior" (universal afirmativa, disjunção exclusiva) → negação: "Existe empresa que tem filial no exterior se, e somente se, tem filial no Brasil" (particular negativa; a negação da disjunção exclusiva vira bicondicional).

**1.6 Equivalências Lógicas  Fundamentais**
- <mark class="prova" style="background:rgba(0,170,170,0.28)">_p → q_ _≡_ _~q →_ _~__p_ (Contrapositiva)</mark>
- <mark class="prova" style="background:rgba(0,170,170,0.28)">_p → q_ _≡_ _~__p ∨ q_ (Transformação da condicional em disjunção inclusiva)</mark>
- _p ∨ q_ _≡_ _~__p → q_ (Transformação da disjunção inclusiva em condicional)
- _<mark class="prova" style="background:rgba(0,170,170,0.28)">p ↔ q_ _≡_ _(p → q) ∧ (q → p</mark>)_ (Transformação da bicondicional em condicional/conjunção)

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q20 (gab. C · preliminar)
> **Trecho usado:** "p → q ≡ ~q → ~p (Contrapositiva); p → q ≡ ~p ∨ q (Transformação da condicional em disjunção inclusiva)"
> **Como cobrou:** troca de termo — cinco afirmações sobre P → Q: I "é equivalente a ¬P v Q" e II "é equivalente a ¬Q → ¬P" (certas); III "A proposição ¬P → ¬Q é equivalente a P → Q" e IV "P → Q é equivalente a Q → P" (erradas: trocam a contrapositiva por inversa e recíproca); V "A negação de P → Q é equivalente a P ^ ¬Q" (certa, ver 1.7 "Negação da condicional"). A certa é "(C) I, II e V, apenas".
> **Lastro:** PDF p. 10 · [[IBAM 2026 - Guarulhos - Auditor Fiscal VI Manhã#Q20]]

> [!tip]- Lupa de prova: contrapositiva não é inversa nem recíproca
> **O padrão:** a prova lista formas de P → Q e pede quais são equivalentes: valem a disjunção (¬P v Q), a contrapositiva (¬Q → ¬P) e a negação (P ^ ¬Q). (padrão de 1 prova, não confirmado)
> **A armadilha:** "¬P → ¬Q é equivalente a P → Q" (inversa) e "P → Q é equivalente a Q → P" (recíproca) trocam a contrapositiva por formas que só negam ou só invertem a ordem.
> **Como resolver:** confira cada afirmação com a lista de 1.6: só valem ~q → ~p (nega e inverte os dois lados) e ~p ∨ q; ¬P → ¬Q mantém a ordem e Q → P não nega nada, então nenhuma das duas aparece ali. A nota ainda não diz em palavras que inversa e recíproca não são equivalentes à condicional (lacuna registrada na prova resolvida).

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q13 (gab. D · preliminar)
> **Trecho usado:** "p ↔ q ≡ (p → q) ∧ (q → p)"
> **Como cobrou:** condicionais e bicondicional — cinco anotações com exatamente uma falsa; a certa é «(D) Carla e Denise estavam de folga»
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q13]]

**Aplicação:** "Se todas as bancas estão no lugar correto, então não há motivo para reclamação" (todo B → ¬M) ≡ M → algum B ≡ algum ¬B ∨ ¬M → "Pelo menos uma banca não está no lugar correto ou não há motivo para reclamação."

> [!warning]- Pendência de autoria
> A captura original tem "M → ALGUM B" no passo intermediário (sem negar B), o que não bate com o resultado final "ALGUM ¬B v ¬M". Conferir a derivação.

**1.7** **Negação de proposições**
- _~(~p)_ _≡_ _p_ (Dupla negação da proposição simples)
- _~ (__p ^ q)_ _≡_ _~__p ∨ ~q_ (Negação da conjunção)
- _~ (__p ∨ q)_ _≡_ _~__p ^ ~q_ (Negação da disjunção inclusiva)
- <mark class="prova" style="background:rgba(0,170,170,0.28)">_~(p → q)_ _≡_ _p ^ ~q_ (Negação da condicional)</mark>
- _~(p ↔ q)_ _≡_ _p v q_ (Negação da bicondicional)
- _~(p v q)_ _≡_ _p ↔ q_ (Negação da disjunção exclusiva)

> [!tip]- Bizu do Guruja: propriedade comutativa
> Todos os conectivos, **exceto o condicional** "se… então", têm propriedade comutativa.
> **Lastro:** bizu Guruja, atividade RLOG.3849.108813 (1.11.1) · `inbox/guruja-meta-20261020-1648.md`



**Bloco B**

### - Sequência de Números, Figuras, Letras;
- [ ] status [dom:: 3] [peso:: 2]

> [!tip]- Bizu do Guruja: sequências lógicas
> Podem envolver letras, números e outros elementos. Segundo o bizu, **não existe regra específica**: as técnicas e os macetes vêm da resolução de questões. Muitas questões pedem conceitos de PA (ver o heading de PA e PG, abaixo). O bizu indica o vídeo do prof. Fellipe Loreira: https://www.youtube.com/watch?v=RM4Sv5jZ9B4
> **Lastro:** bizu Guruja, atividade RLOG.3849.108815 (Bloco B) · `inbox/guruja-meta-20261020-1648.md`
### - Orientação no Plano/Espaço/Tempo;
- [ ] status [dom:: 3] [peso:: 2]
### - Datas e Calendários;
- [ ] status [dom:: 3] [peso:: 2]
### - Problemas diversos de lógica;
- [ ] status [dom:: 3] [peso:: 2] [prova:: 1]

> [!tip]- Bizu do Guruja: associações lógicas (correlação de elementos)
> Não há forma específica de resolver, mas um passo a passo cobre a esmagadora maioria:
> 1. identificar os grupos que contêm as informações;
> 2. construir uma tabela para relacionar os dados do enunciado;
> 3. preencher a tabela com o que o enunciado dá;
> 4. identificar os resultados alcançados a partir da relação dos dados;
> 5. completar automaticamente o que faltar na tabela (daí saem as afirmações que respondem a questão).
>
> O bizu cita a questão #1643045 do TEC como modelo ("de banca menor, mas o raciocínio se repete em muitas outras"); o quadro dela era imagem e não veio.
> **Lastro:** bizu Guruja, atividade RLOG.3849.108815 (Bloco B) · `inbox/guruja-meta-20261020-1648.md`

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q11 e Q18 (gab. C e E · preliminar)
> **Trecho usado:** "construir uma tabela para relacionar os dados do enunciado"
> **Q11 (SEFAZ-MT, Gerais) — como cobrou:** cálculo — cursos em turmas com restrições; a certa é «(C) 3»: T4 só pode ter C3 e C4, T2 tem C1 e C3 e o resto fecha por eliminação
> **Q18 (SEFAZ-MT, Gerais) — como cobrou:** associação — região, nº de funcionários e pares de pessoas; a certa é «(E) Caio, Ivo e Nina»
> **Lastro:** Q11: PDF p. 4 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q11]] · Q18: PDF p. 6 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q18]]

> [!tip]- Bizu do Guruja: verdades e mentiras
> 1. Procure **afirmações que não podem ser verdadeiras ao mesmo tempo**.
> 2. **Se achou:** suponha que um dos dois mente e veja as implicações; se elas contrariam o enunciado, a suposição está errada e quem mentia na verdade diz a verdade; se batem, a suposição está certa. Sabendo quem mentiu e quem falou a verdade, conclua.
> 3. **Se não achou:** escolha qualquer pessoa como mentirosa e verifique as implicações da mesma forma; se ainda não der para marcar alternativa, faça nova suposição e repita.
>
> O bizu cita a questão #1658689 do TEC como exemplo.
> **Lastro:** bizu Guruja, atividade RLOG.3849.108815 (Bloco B) · `inbox/guruja-meta-20261020-1648.md`

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q19 (gab. D · preliminar)
> **Trecho usado:** "suponha que um dos dois mente e veja as implicações"
> **Como cobrou:** verdades e mentiras — os dois maiores mentem e os outros três falam a verdade; a certa é «(D) Aldo e Elvis»
> **Lastro:** PDF p. 7 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q19]]
### - Progressão Aritmética e Progressão Geométrica.
- [ ] status [dom:: 3] [peso:: 2] [prova:: 1]

> [!tip]- Bizu do Guruja: progressão aritmética (PA)
> - **PA** é a sequência cujos termos diferem entre si por um valor constante, a **razão** `r` (diferença entre termos consecutivos, `a2 − a1`).
> - **Termo geral:** `an = a1 + (n − 1)·r`.
> - **Casos particulares:** PA de 3 termos = `(x − r, x, x + r)`; PA de 5 termos = `(x − 2r, x − r, x, x + r, x + 2r)`.
> - **Termo médio:** em PA com número **ímpar** de termos, o termo central é a média aritmética de `a1` e `an`. Entre três termos consecutivos, o do meio é a média do antecessor e do sucessor.
> - **Soma dos termos:** o bizu traz duas fórmulas (com `a1` e `an`; e com `a1` e a razão), mas elas eram imagem e **não vieram na captura**.
> **Lastro:** bizu Guruja, atividade RLOG.3849.108815 (Bloco B) · `inbox/guruja-meta-20261020-1648.md`

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Gerais e Básicos) · Q17 e Q20 (gab. B e A · preliminar)
> **Trecho usado:** "Termo geral: an = a1 + (n − 1)·r"
> **Q17 (SEFAZ-MT, Gerais) — como cobrou:** cálculo — três PAs intercaladas (razões +4, −9 e +6), n = 751; a certa é «(B) 7»
> **Q20 (SEFAZ-MT, Gerais) — como cobrou:** sequência — algarismos de duas PAs intercaladas; a certa é «(A) 1 ou 3» (300º algarismo)
> **Lastro:** Q17: PDF p. 6 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q17]] · Q20: PDF p. 7 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Gerais e Básicos)#Q20]]

> [!warning]- Pendente: fórmula da soma da PA
> Gerar o PDF do bizu RLOG.3849.108815 (favorito 📄) e transcrever as duas fórmulas da soma. O bizu avisa que PG e os demais assuntos virão na próxima atividade do bloco B (#12 é a primeira parte).

**Bloco C**

### - Problemas Aritméticos;
- [ ] status [dom:: 3] [peso:: 2]
### - Teoria dos Conjuntos;
- [ ] status [dom:: 3] [peso:: 2]
### Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)
- [ ] status [dom:: 3] [peso:: 2] [prova:: 1]

Primeiro passo em toda questão: perguntar **a ordem importa?** (trocar a ordem gera outro resultado?) e **pode repetir?**. Os dois erros do caderno de 01/10 foram decidir isso errado.

| Situação | Fórmula | Exemplo |
| --- | --- | --- |
| Etapas em sequência, uma escolha em cada | **multiplica** as possibilidades de cada etapa (princípio fundamental) | 3 camisas × 2 calças = 6 conjuntos |
| Casos que não acontecem juntos ("ou") | **soma** os casos | 3 voos ou 2 ônibus = 5 caminhos |
| **Todos** os elementos, só trocando de lugar | permutação simples **n!** | 4 pessoas em fila: 4! = 24 |
| Permutação com elementos repetidos | **n! / (a! × b! × …)** | anagramas de ARARA: 5! / (3! × 2!) = 10 |
| Escolher **p** de **n**, **ordem importa** | arranjo **A(n,p) = n! / (n − p)!** | presidente e vice entre 5: 5 × 4 = 20 |
| Escolher **p** de **n**, **ordem não importa** | combinação **C(n,p) = n! / [p! × (n − p)!]** | comitê de 2 entre 5: 10 |
| Escolher **p** com repetição permitida, ordem importa | **n^p** | senha de 3 algarismos de 1 a 5: 5³ = 125 |

> [!example]- Prova anterior: FCC 2026 · SEFAZ-CE (Gerais) · Q17 (gab. E · preliminar)
> **Trecho usado:** "Escolher p de n, ordem não importa | combinação C(n,p) = n! / [p! × (n − p)!]"
> **Como cobrou:** cálculo — "Sete processos de auditoria devem ser distribuídos entre três auditores" (3, 2 e 2); a certa é "(E) 210" (C(7,3)·C(4,2)·C(2,2))
> **Lastro:** PDF p. 5 · [[FCC 2026 - SEFAZ-CE - Auditor Fiscal 1ª Classe (Gerais)#Q17]]

Relação que ajuda a conferir: **A(n,p) = C(n,p) × p!**. Se a ordem importa, arranjo é a combinação vezes as p! formas de ordenar o grupo escolhido.

**Combinação (caderno de 01/10, #3912759).** Comitê de 4 professores entre 11, e "a ordem dos escolhidos não influencia": C(11,4) = (11 × 10 × 9 × 8) / (4 × 3 × 2 × 1) = 7.920 / 24 = **330**. Dividir por 4! é o que tira a ordem; esquecer a divisão dá 7.920 (arranjo).

Propriedades para simplificar a conta: C(n,p) = C(n, n − p); C(n,0) = 1; C(n,1) = n. Por exemplo, C(11,4) = C(11,7).

**Grupos "juntos" (caderno de 01/10, #3732047).** "Devem estar juntos" transforma cada grupo em um **bloco**. Conta-se o que há dentro de cada bloco, multiplica-se e permutam-se os **blocos**.

Senha de 7 caracteres: 2 letras distintas de A a E, 2 símbolos distintos entre 4, 3 algarismos de 1 a 5 (podem repetir); cada grupo junto, grupos em qualquer ordem.
- letras: 5 × 4 = 20 (distintas, a posição conta)
- símbolos: 4 × 3 = 12
- algarismos: 5 × 5 × 5 = 125 (repetem)
- ordem dos 3 blocos: 3! = 6
- total: 20 × 12 × 125 × 6 = **180.000**

⚠️ Numa senha a **posição** de cada caractere conta. Letras distintas pedem arranjo (5 × 4), não combinação (C(5,2) = 10 daria 90.000), e só os algarismos admitem repetição. Permutar os 7 caracteres (7!) em vez dos 3 blocos é o outro erro típico.

Dois recursos que aparecem junto:
- **Elemento obrigatório:** comitê de 4 entre 11 com um professor X sempre incluído: C(10,3) = 120. Sem X: C(10,4) = 210. Soma 120 + 210 = 330, que fecha com o total.
- **"Pelo menos um":** conte o total e **tire o caso "nenhum"**. Comitê de 4 entre 7 homens e 4 mulheres com pelo menos 1 mulher: C(11,4) − C(7,4) = 330 − 35 = **295**.

Probabilidade com contagem: P = casos favoráveis / casos possíveis, e os dois se contam por combinação. Ver [[P1 - Estatística#Cálculo de Probabilidades Usando Análise Combinatória]].

> [!tip]- Tópicos complementares: Casa dos Pombos, Permutação Circular, Combinação Completa e Jogos
> - **Princípio da Casa dos Pombos (Gavetas de Dirichlet):** para **garantir** pelo menos $k$ elementos em uma mesma categoria dentre $m$ categorias possíveis, simule o **pior cenário ("caso azarado")** — preencha cada categoria com $k - 1$ elementos e some $1$:
>   $$n_{\min} = m(k - 1) + 1$$
>   *Ex.:* 4 cargos, garantir 4 funcionários no mesmo cargo $\implies 4 \times 3 + 1 = 13$.
> - **Contagem de Jogos ($n$ times):**
>   - **Turno único (todos contra todos, 1 vez):** $C_{n,2} = \frac{n(n - 1)}{2}$.
>   - **Turno e returno (ida e volta):** $A_{n,2} = n(n - 1)$.
>   - **Mata-mata (eliminatória simples):** $n - 1$ jogos (cada jogo elimina exatamente 1 time, até sobrar o campeão).
> - **Permutação Circular ($PC_n$):** sem posição fixa (mesa redonda / roda), fixa-se 1 elemento como referência e permutam-se os $n - 1$ restantes:
>   $$PC_n = (n - 1)!$$
> - **Combinação Completa (com Repetição) e Soluções Inteiras:** escolher $p$ objetos indistinguíveis dentre $n$ tipos (ou distribuir $p$ itens idênticos entre $n$ pessoas, equivalente ao nº de soluções inteiras não negativas de $x_1 + x_2 + \dots + x_n = p$):
>   $$CR_{n, p} = C_{n + p - 1,\ p} = \frac{(n + p - 1)!}{(n - 1)!\ p!}$$
>   - **Com mínimo obrigatório ($x_i \ge m$):** entregue $m$ unidades a cada um dos $n$ recipientes **primeiro** e aplique $CR$ apenas no saldo restante $p' = p - n \cdot m$. (Caso clássico $x_i \ge 1$: $C_{p - 1,\ n - 1}$).
> **Lastro:** Estratégia Concursos LDI Estatística, Aula 7 (Análise Combinatória), p. 16–22, 58–60 e 93–101.

### - Porcentagem;
- [ ] status [dom:: 3] [peso:: 2]
### - Regra de 3;
- [ ] status [dom:: 3] [peso:: 2]
### - Proporcionalidade.
- [ ] status [dom:: 3] [peso:: 2]

**Bloco D**

### - Equações e Sistemas Lineares;
- [ ] status [dom:: 3] [peso:: 2]
### - Geometria Plana e Espacial;
- [ ] status [dom:: 3] [peso:: 2]
### - Matrizes;
- [ ] status [dom:: 3] [peso:: 2]
### - Plano Cartesiano.
- [ ] status [dom:: 3] [peso:: 2]
