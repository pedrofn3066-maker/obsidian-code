---
disciplina: Raciocínio Lógico
bloco: Mat. Fin./Estat./RLM
revisado:
prova: I
peso: 2
pontos: 8
origem: BA 2019 · CE 2026 (com Mat. Financeira e RL)
prioridade: importante
pontos_rs: 14
peso_rs: 2
prioridade_rs: importante
prova_rs: I
foco: RFB 2023 (FGV) · desde 2026-12-05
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
- [ ] status [dom:: 3] [peso:: 2] [prova:: 6]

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

> [!example]- Prova anterior: FGV 2023 · SEFAZ-MG (Gerais) · Q14 (gab. C · oficial)
> **Trecho usado:** "p → q ≡ ~q → ~_p (Contrapositiva)"
> **Como cobrou:** troca de termo — Equivalentes da condicional; a certa é "(C) F, F e V."
> **Lastro:** PDF p. 4 · [[FGV 2023 - SEFAZ-MG - AFRE Tributação (Gerais)#Q14]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q11 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** conceito — Silogismo com 'alguns'; a certa é "(D) Se um homem não vai à livraria então não gosta de ler."
> **Lastro:** PDF p. 4 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q11]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q18 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** conceito — Encadeamento de condicionais; a certa é "(D) Quem é maratonista não tem azar."
> **Lastro:** PDF p. 5 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q18]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q19 (gab. C · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** conceito — Condicional falsa e disjunção verdadeira; a certa é "(C) Paulo não é carioca, Bernardo é paulista, Sérgio é amazonense."
> **Lastro:** PDF p. 5 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q19]]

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



**Proposição — definição formal e o que NÃO é proposição** (Estratégia LDI — Estruturas Lógicas I, p. 4–26)

- Proposição = oração **declarativa** **E** que admite **um, e apenas um**, dos dois valores lógicos (V ou F). Faltou qualquer um dos três requisitos → não é proposição.
- **Não são proposições:** frase exclamativa, interrogativa, imperativa (ordem/pedido), optativa (desejo), sentença aberta (incógnita), paradoxo (ex.: "esta frase é falsa") e opinião subjetiva.
- ⚠️ A banca joga frases subjetivas e com pronome ("Ainda é cedo", "Você estudou…") como se fossem proposição — a maioria das bancas, inclusive a FCC, relaxa essa exigência na prática.

> [!quote]- Texto literal: proposição (Estratégia LDI — Estruturas Lógicas I, p. 4)
> "Uma proposição deve ser uma oração; deve ser declarativa; e deve admitir um, e apenas um, dos dois possíveis valores lógicos."

**Sentença × expressão** (p. 27–29)

- **Sentença** tem sentido completo (possui verbo). **Expressão** não tem verbo. A proposição é um caso particular de sentença.
- ⚠️ A banca usa "expressão" como sinônimo de "sentença" em muitas questões.

**Quantificadores** (p. 13–22) — complementa o que já está acima

- Símbolos: **∀** (todo/para todo), **∃** (existe/algum), **∄** (nenhum/não existe), **∃!** (existe um único).
- "Ninguém" é variante de "nenhum". Pronome ("ele", "ela", "essa cidade") funciona como variável de sentença aberta, sem precisar ser expressão matemática.

**Negação da proposição simples** (p. 43–55)

- **~p tem valor oposto a p.** Formas: "não…", "não é verdade que…", "é falso que…". Negar uma declarativa negativa = remover o "não".
- ⚠️ **NUNCA negar por antônimo:** "O Grêmio venceu" → negação é "O Grêmio **não** venceu" (perdeu ou empatou), **não** "O Grêmio perdeu". "Frio" não nega "quente".
- ⚠️ Em período composto por subordinação, nega-se a **oração principal**, nunca a subordinada: "Pedro respondeu que estudou" → "Pedro **não** respondeu que estudou".
- Várias negações em sequência: quantidade **par** = equivalente à original; **ímpar** = a negação (generaliza ~(~p) ≡ p).
- Descompasso língua × lógica: "não vou comer nada" ≡ "vou comer" (dupla negação coloquial).

> [!tip]- Lupa: negação por antônimo é a armadilha
> **A ideia em uma frase:** negar é inverter o valor lógico, não buscar a palavra "contrária" no dicionário.
> **Passo a passo:** identifique o verbo principal → anteponha o "não" (ou "não é verdade que") → confira que a negação cobre todos os desfechos que não são o original. Ex.: "venceu" se nega com "não venceu", que inclui "perdeu" **e** "empatou".
> **O erro clássico:** a banca põe "perdeu" como negação de "venceu" — perdeu é só UM dos casos de "não venceu".

**Conectivos — símbolos alternativos e conversão** (E1 p. 69–88; E2 p. 9–12)

- "~" é **operador**, não conectivo. Símbolos alternativos: conjunção **∧ / & / ∩**; disjunção inclusiva **∨ / ∪**; disjunção exclusiva **⊻ / ⊕**; condicional **→ / ⊃**.
- **"mas", "entretanto", "embora" = conjunção "e" (∧)** — não são adversativas na lógica.
- **"nem" = "e não"** (∧ com negação): "não estudo nem trabalho" = "não estudo E não trabalho".
- Disjunção exclusiva: "**ou… ou…**" e "…ou…, **mas não ambos**". O "ou" sozinho só vira exclusivo quando as proposições não podem ser simultaneamente V (último recurso).

**Ordem de precedência** (E2 p. 3–6)

1. **~** (negação abrangendo o **menor** enunciado possível);
2. **∧** e **∨** (na ordem em que aparecerem);
3. **⊻**;
4. **→**;
5. **↔**.

- ⚠️ **Vírgula = parênteses:** sem vírgula vale a precedência ("Se p então q e r" → p→(q∧r)); com vírgula força outro agrupamento ("(Se p então q), e r" → (p→q)∧r).

> [!tip]- Lupa: ordem de precedência
> **A ideia em uma frase:** é a "hierarquia das operações" da lógica — decide qual conectivo se liga primeiro quando não há parênteses.
> **Passo a passo:** ① resolva a negação do menor pedaço; ② ∧ e ∨ na ordem; ③ ⊻; ④ →; ⑤ ↔. Ex.: "não é verdade que p ou q" = ~(p∨q), porque a negação pega a composta inteira.
> **O erro clássico:** tratar "Se p então q e r" como (p→q)∧r — sem vírgula, o "e" liga q e r dentro do consequente: p→(q∧r).

**"não é verdade que" / "é falso que"** (E2 p. 11–12)

- Em regra, negam a proposição **composta inteira** (~(…)), não só o primeiro termo.

**Condicional — formas alternativas e nomenclatura** (E1 p. 94–109; E2 p. 14–17)

- Formas alternativas de p→q: "Se p, q"; "Como p, q"; "p, logo q"; "p implica q"; "Quando p, q"; "Toda vez que p, q"; "p **somente se** q"; "q, se p"; "q, **pois** p"; "q **porque** p" (as duas últimas **invertem a ordem**: "q, pois p" = p→q).
- Nomenclatura: p = antecedente/precedente/**condição suficiente**; q = consequente/subsequente/**condição necessária**.
- ⚠️ **"somente se" = condicional** (p somente se q = p→q), **não** é bicondicional.
- ⚠️ **"condição necessária e suficiente" = bicondicional** (↔).

**Bicondicional — formas** (E1 p. 104–106)

- p↔q também se escreve: "p **assim como** q"; "p se e só se q"; "se p então q e se q então p"; "p somente se q e q somente se p".

**Resumo verbal dos 5 conectivos** (E1 p. 109)

- Conjunção ∧: V **só** se ambas V.
- Disjunção inclusiva ∨: F **só** se ambas F.
- Disjunção exclusiva ⊻: F **só** se as duas têm o mesmo valor.
- Condicional →: F **só** no caso V→F.
- Bicondicional ↔: V **só** se as duas têm o mesmo valor.

**Tabela-verdade — construção e nº de linhas** (E2 p. 33–41)

- <mark>Nº de linhas = 2ⁿ</mark>, n = proposições simples **distintas**; a negação **não** altera o nº de linhas.
- Construção em 4 passos: ① listar as linhas; ② montar o "esqueleto" (engenharia reversa da fórmula); ③ preencher V/F alternando; ④ calcular os valores por coluna.

> [!tip]- Lupa: montar a tabela-verdade
> **A ideia em uma frase:** a tabela lista todas as combinações de V/F das simples e calcula o valor da composta em cada uma.
> **Passo a passo:** conte as simples **distintas** (n) → desenhe 2ⁿ linhas → alterne V/F nas colunas das simples (a 1ª alterna 1 a 1, a 2ª de 2 em 2, a 3ª de 4 em 4…) → calcule dos conectivos mais internos para os mais externos.
> **O erro clássico:** contar proposição repetida como se fosse nova (faz 2³ virar 2⁴) ou esquecer que "~" não muda o nº de linhas.

**Tautologia, contradição e contingência** (E2 p. 87–115)

- **Tautologia** = sempre V; **contradição** = sempre F; **contingência** = tem V e F.
- <mark>p ∨ ~p é tautologia; p ∧ ~p é contradição.</mark> Símbolos: **⊤** (tautologia/t) e **⊥** (contradição/c).
- Classificação pela última coluna: só V = tautologia; só F = contradição; misto = contingência.
- **Prova por absurdo:** para mostrar que é tautologia, tente torná-la F; se isso gerar contradição, é tautologia.
- **Implicação:** <mark>p ⇒ q significa que p → q é uma **tautologia**</mark> (a banca usa ⇒ como →).

**Álgebra das proposições** (Equivalências, p. 4–24)

- **Associativa:** (p∧q)∧r ≡ p∧(q∧r); (p∨q)∨r ≡ p∨(q∨r). ⚠️ a associativa **não mistura** "e" com "ou" na mesma expressão.
- **Distributiva:** p∧(q∨r) ≡ (p∧q)∨(p∧r); p∨(q∧r) ≡ (p∨q)∧(p∨r). Reconhecer "de trás pra frente" = colocar termo em evidência.
- **Identidade** (t = tautologia, c = contradição): p∧t ≡ p; p∧c ≡ c; p∨t ≡ t; p∨c ≡ p.
- **Absorção:** p∨(p∧q) ≡ p; p∧(p∨q) ≡ p.
- **Idempotência:** p∧p ≡ p; p∨p ≡ p.
- A **comutativa** já está acima (todos os conectivos, exceto →).

**Bicondicional como critério de equivalência** (Equivalências, p. 25–33)

- <mark>Se X e Y são **equivalentes**, X↔Y é **tautologia**. Se uma é a **negação** da outra, X↔Y é **contradição**.</mark>
- Ex.: (P→Q) ↔ (~P∨Q) é tautologia; (P∧Q) ↔ (~P∨~Q) é contradição.

> [!tip]- Lupa: De Morgan só gera "ou" inclusivo
> **A ideia em uma frase:** negar "e" vira "ou" (inclusivo), nunca "ou…ou…".
> **Passo a passo:** ~(p∧q) ≡ ~p ∨ ~q — o conectivo resultante é a disjunção **inclusiva**.
> **O erro clássico:** a banca põe a alternativa com "ou…ou…" (⊻) para pegar quem confunde "ou" com "ou exclusivo". "nem" em "ou nem" é só ênfase (= "ou não"), não "e não".

**Proposições categóricas e quadrado das oposições** (Diagramas Lógicos, p. 25–29)

- Formas: **A** (Todo S é P) · **E** (Nenhum S é P) · **I** (Algum S é P) · **O** (Algum S não é P).
- Quadrado das oposições: A e E = **contrárias** (não podem ser ambas V, mas podem ser ambas F); I e O = **subcontrárias** (não podem ser ambas F); A e O, E e I = **contraditórias** (uma V e outra F sempre); A→I e E→O = **subalternas**.
- <mark>Todo A é B ≡ A → B ≡ ~B → ~A</mark> (via contrapositiva).

**Negação de proposições quantificadas** (Diagramas Lógicos, p. 3–46)

- **Nenhum** → nega por **Algum/Pelo menos um** (nunca "todo"); **Algum** → nega por **Nenhum**.
- Termos adicionais ("com óculos", "à noite") **não mudam** a negação.
- De Morgan em quantificadas: negação de "todo…ou…algum…" troca "ou" por "e".
- Sentença aberta que vira proposição ao simplificar: 3x+4−x−3−2x=0 → 1=0 (a variável some → é proposição falsa).

**Questões clássicas de conectivos — 4 etapas** (Lógica de Argumentação, p. 3–32)

- Etapa 1: identificar as afirmações em "formato fácil"; Etapa 2: desconsiderar o contexto e passar para a linguagem proposicional; Etapa 3: obter os valores lógicos das simples sempre que possível; Etapa 4: verificar qual alternativa é verdadeira.
- **Formatos fáceis:** proposição simples (V ou F); conjunção **V**; disjunção inclusiva **F**; condicional **F**.
- As afirmações são V, salvo o enunciado dizer que alguma é F. Nem sempre dá para fechar todos os valores — siga para a etapa 4 mesmo assim.
- ⚠️ Condicional com consequente V **não** decide o antecedente. ⚠️ "todos não são" **não** é a negação de "todos são" (é "alguém não é").

> [!tip]- Lupa: questões clássicas de conectivos
> **A ideia em uma frase:** com afirmações V, "ancore" numa proposição simples ou num formato fácil e propague os valores.
> **Passo a passo:** ① ache a afirmação de formato fácil; ② use-a para fixar valores das simples; ③ regrida pelas condicionais (consequente F ⇒ antecedente F); ④ marque a alternativa que combina os valores.
> **O erro clássico:** tentar "ler" a resposta sem fechar os valores, ou tratar conjunção/disjunção como se sempre dessem valor às simples (conjunção V dá as duas V; disjunção F dá as duas F — é só aí que decide).

**Cartão de Wason** (E1 p. 136–189)

- Para verificar "se é par, então tem vogal", vira-se o cartão que pode tornar a regra **falsa**: o **antecedente V** (o "par") e o **consequente F** (a "consoante"). Virar o "vogal" ou o "ímpar" é inútil.
- FCC 2025 SEFAZ-PI e FCC 2018 SEFAZ-SC já cobraram esse padrão.


#### Equivalências Lógicas
- [ ] status [dom:: 0] [peso:: 2]

As fórmulas fundamentais (contrapositiva, →∨, ∨→, De Morgan, negação da condicional) estão acima, em **1.6** e **1.7**. Este heading junta o método e as equivalências da ⊻ e da ↔ (Estratégia RFB, RLM aula 4, *Equivalências e Negações Lógicas*).

**O que é equivalência** (aula 4, p. 4–5)

- A e B são equivalentes quando têm o **mesmo valor lógico em todas as linhas** da tabela-verdade. Símbolos: **⇔** ou **≡**.
- ⚠️ **⇔ não é o conectivo ↔.** ⇔ é a relação entre duas proposições; ↔ é o conectivo de uma proposição só.
- Negação também é equivalência: ~(p∧q) **é equivalente** a ~p∨~q, e ~p∨~q tem sempre o valor oposto de p∧q (p. 28–29).

**A condicional só tem duas equivalentes** (aula 4, p. 20)

- <mark>p→q ≡ ~q→~p e p→q ≡ ~p∨q. Logo, uma condicional só pode ser equivalente a **outra condicional** ou a uma **disjunção inclusiva**.</mark> Alternativa com "e" ou "ou…ou" está fora.
- ⚠️ p→q **não** equivale a ~p→~q: se não choveu, nada se sabe da barba do João (p. 9–10).

**Os procedimentos, passo a passo** (aula 4, p. 9, 16, 25, 30–37)

| Transformação | Passos |
| --- | --- |
| Contrapositiva p→q ≡ ~q→~p | inverte as posições **e** nega os dois termos |
| p→q ≡ ~p∨q | nega o 1º, troca → por ∨, mantém o 2º |
| p∨q ≡ ~p→q | nega o 1º, troca ∨ por →, mantém o 2º |
| ~(p∧q) ≡ ~p∨~q | nega as duas, troca "e" por "ou" |
| ~(p∨q) ≡ ~p∧~q | nega as duas, troca "ou" por "e" |
| ~(p→q) ≡ p∧~q | **mantém** o 1º, troca → por "e", **nega** o 2º |

- <mark>Não confundir a **equivalência** da condicional (~p∨q) com a sua **negação** (p∧~q)</mark> (p. 38–39).
- Termo que já vem negado: aplique a regra e **elimine a dupla negação**. Ex. do PDF: p→~a ≡ ~(~a)→~p ≡ a→~p, "Se Antônio for aprovado, então a prova não está difícil" (p. 14).

> [!tip]- Lupa: escolher a regra pelo formato das alternativas
> **A ideia:** a questão de equivalência é resolvida olhando primeiro **o conectivo das alternativas**, não o enunciado.
> **Passo a passo:** ① escreva a frase em símbolos, guardando o "não" dentro da letra (c→~l). ② Olhe as alternativas: só condicionais → contrapositiva; "ou" → nega o 1º e mantém o 2º; "e" → só pode ser **negação** (p∧~q), nunca equivalência. ③ Aplique os passos da tabela e elimine a dupla negação. Exemplo do PDF (p. 23–24): "Se Marcos cozinha, então ele não lava a louça" = c→~l; a contrapositiva (l→~c) não estava nas alternativas; a →∨ deu ~c∨~l, "Marcos não cozinha ou não lava a louça".
> **O erro clássico:** marcar a inversa ~p→~q (a mais "natural" no dia a dia) ou trocar equivalência por negação, respondendo "p e não q" quando o pedido era a equivalente.

**Negação da conjunção em forma condicional** (aula 4, p. 84–88)

- Além de De Morgan: <mark>~(p∧q) ≡ p→~q ≡ q→~p</mark>. Ex. do PDF: a negação de "Corro e não fico cansado" (c∧~f) pode ser "Se corro, então fico cansado" (c→f) (p. 87–88).
- Caminho: De Morgan dá ~p∨~q; a ∨→ dá p→~q; a contrapositiva dá q→~p (p. 86).

**Conjunção de condicionais** (aula 4, p. 88–93)

- <mark>Consequente comum → **"ou"** no antecedente: (p→r)∧(q→r) ≡ (p∨q)→r.</mark>
- <mark>Antecedente comum → **"e"** no consequente: (p→q)∧(p→r) ≡ p→(q∧r).</mark>
- ⚠️ (P∨Q)→S **não** equivale a (P→S)∨(Q→S): as equivalências são **conjunções** de condicionais (p. 92–93).
- Na dúvida, a tabela-verdade sempre decide (p. 90).

> [!tip]- Lupa: conjunção de condicionais
> **A ideia:** juntar duas regras com a mesma ponta. Se dois caminhos levam ao mesmo lugar, basta um **ou** outro; se um ponto de partida leva a dois lugares, leva a um **e** a outro.
> **Passo a passo:** ① confira que as duas condicionais estão ligadas por **"e"**. ② Ache o termo comum. ③ Comum à direita (r) → junte os antecedentes com "ou"; comum à esquerda (p) → junte os consequentes com "e". Exemplo do PDF (p. 90): "Se há carência de recursos, o trabalho fica prejudicado" e "Se há carência de recursos, os beneficiários são mal atendidos" ≡ "Se há carência, então o trabalho fica prejudicado **e** os beneficiários são mal atendidos".
> **O erro clássico:** trocar "ou" por "e" no antecedente comum, ou partir de duas condicionais ligadas por "ou" (P→S)∨(Q→S), que não tem a mesma tabela (p. 93).

**Disjunção exclusiva (⊻) e bicondicional (↔): equivalências e negações** (aula 4, p. 84–85, 93–109)

| | Equivalentes | Negações |
| --- | --- | --- |
| **p⊻q** ("ou…ou") | (~p)⊻(~q) · (~p)↔q · p↔(~q) | p↔q · (~p)⊻q · p⊻(~q) |
| **p↔q** ("se e somente se") | (p→q)∧(q→p) · (~p)↔(~q) · (~p)⊻q · p⊻(~q) | p⊻q · (~p)↔q · p↔(~q) · (p∧~q)∨(q∧~p) |

- **Ir e voltar:** p↔q ≡ (p→q)∧(q→p). Aplicando a contrapositiva na volta: p↔q ≡ (p→q)∧(~p→~q) (p. 101 e 104).
- A **⊻ é comutativa**: (~a)⊻g = g⊻(~a) (p. 104).
- A negação da ↔ só com "e" e "ou" sai de negar o "ir e voltar": ~(p↔q) ≡ ~(p→q)∨~(q→p) ≡ (p∧~q)∨(q∧~p) (p. 107).
- A negação da ⊻ **não pode** ser condicional, conjunção nem disjunção inclusiva; a equivalente da ↔ **não pode** ser conjunção simples (p. 99 e 104).
- O próprio PDF diz que esses itens têm "baixa incidência" (p. 85).

> [!tip]- Lupa: negar uma parcela × negar as duas
> **A ideia:** na ⊻ e na ↔, cada "não" inverte o resultado. Negar **uma** parcela inverte uma vez (dá a negação); negar **as duas** inverte duas vezes (volta à equivalente).
> **Passo a passo** (atalho de leitura do quadro, sem lastro): conte os "nãos" que você acrescentou e se trocou o conectivo (⊻ ↔ ↔ também inverte). Número **ímpar** de inversões → negação; **par** → equivalência. Ex.: p⊻q → (~p)⊻(~q): dois "nãos" = equivalente. p⊻q → p↔q: troca de conectivo = negação. p⊻q → (~p)↔q: um "não" + troca = equivalente.
> **O erro clássico:** marcar (~p)⊻(~q) como negação de p⊻q. Foi a alternativa errada da questão do Flávio (servidor público × empresa privada): ela é equivalente, não negação (p. 99–100).

> [!example]- Padrão FGV no PDF (aula 4, p. 45–82 e 110–112)
> O PDF traz 29 questões FGV comentadas (2021–2024: SEFAZ-MG 2023 AFRE, Senado 2022, TRT-16, Câmara dos Deputados 2023, MP-SP 2023, entre outras). Pelos enunciados, o pedido se divide entre **negação** e **equivalente**, quase sempre a partir de uma **condicional** com termo negativo ou composto ("Se a TV não está ligada, então eu estou dormindo ou estou lendo"). A prova da RFB de 2023 não teve questão de lógica proposicional (RLM foi probabilidade, combinatória, porcentagem e geometria).

> [!info]- Ponte
> - [[#- Lógica de Proposição e Lógica de Argumentação.]]: as fórmulas de **1.6** e **1.7**, a lupa "contrapositiva não é inversa nem recíproca", a lupa "De Morgan só gera ou inclusivo" e "Bicondicional como critério de equivalência", todas acima neste `###`.
> - [[FGV 2023 - SEFAZ-MG - AFRE Tributação (Gerais)#Q14]]: equivalentes da condicional, já marcada acima.
> - [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q18]]: encadeamento de condicionais, vizinho da conjunção de condicionais.


**Bloco B**

### - Sequência de Números, Figuras, Letras;
- [ ] status [dom:: 3] [peso:: 2] [prova:: 2]

> [!example]- Prova anterior: FGV 2023 · SEFAZ-MG (Gerais) · Q10 (gab. C · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Poligonal periódica no plano; a certa é "(C) (673, 0)."
> **Lastro:** PDF p. 4 · [[FGV 2023 - SEFAZ-MG - AFRE Tributação (Gerais)#Q10]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q20 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Sequência recorrente; a certa é "(D) 21."
> **Lastro:** PDF p. 5 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q20]]

**Conceito e lei de formação** (Estratégia LDI — Raciocínio Sequencial, p. 3–4)

- Sequência = lista de números/figuras cujos termos obedecem a uma **regra de sucessão**. Notação a₁, a₂, a₃… (índice = ordem do termo).
- **Lei de formação** expressa o termo em função da posição (ex.: aₙ = 3n gera 3, 6, 9, 12…).

**Fibonacci** (p. 6–8, 30–40)

- 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144… com F₁=F₂=1 e <mark>Fₙ = Fₙ₋₁ + Fₙ₋₂</mark>.
- Fórmula de Binet: Fₙ = [((1+√5)/2)ⁿ − ((1−√5)/2)ⁿ] / √5.
- ⚠️ Pegadinhas: começar a sequência em 0 desloca o índice (o termo pedido vira o "n+1"); e trocar √5 por √3 na Binet.

**Lei de formação recursiva / reconhecimento de padrões** (p. 5–6, 18–42)

- Padrões comuns: termo = antecessor **+ 2×anteantecessor**; termo = **produto dos dois anteriores** (1,2,2,4,8,32,256); termo = **produto de todos os anteriores** (FCC SEFAZ-RS 2018); **2ⁿ−1** (0,1,3,7,15,31,63); raiz do anterior (vira PG de expoentes); lei por **paridade**.

**Sequências intercaladas** (p. 12–13, 27–29)

- Duas ou mais sequências independentes na mesma linha → separar por **posição par/ímpar**. Ex. PRF 2019: 25,75,50,150,100,300,200,600,400,1200,800… = duas PGs de razão 2; lei aₙ = 2·aₙ₋₂.
- É o padrão FCC já registrado: SEFAZ-MT Q17 e Q20 (abaixo).

**Diferenças sucessivas** (p. 44–46)

- Quando não é PA nem PG: calcular as **diferenças** entre termos; se as diferenças crescem em PA, a **2ª diferença** é constante. Ex. FGV TJ-RO: 4,10,18,28 → dif 6,8,10 (+2).

> [!tip]- Lupa: diferenças sucessivas
> **A ideia em uma frase:** quando a sequência "acelera", olhe a diferença entre termos — e a diferença da diferença.
> **Passo a passo:** ① subtraia cada termo do seguinte (1ª diferença); ② se a 1ª diferença não for constante, subtraia de novo (2ª diferença); ③ se a 2ª diferença for constante, a sequência é "quadrática" — prossiga somando.
> **O erro clássico:** forçar PA quando a 1ª diferença já não é constante, sem descer para a 2ª diferença.

**Sequências cíclicas/periódicas** (p. 24–25, 35–60)

- Padrão que se repete a cada k termos → usar o **resto da divisão** da posição por k. Ex.: período 3 (3,5,1) → a posição n tem o valor da posição n mod 3.

**Sequências de figuras** (p. 46–58)

- Figuras cuja contagem (quadrados, triângulos, palitos) cresce em PA → aplicar termo geral e soma da PA.

> [!tip]- Bizu do Guruja: sequências lógicas
> Podem envolver letras, números e outros elementos. Segundo o bizu, **não existe regra específica**: as técnicas e os macetes vêm da resolução de questões. Muitas questões pedem conceitos de PA (ver o heading de PA e PG, abaixo). O bizu indica o vídeo do prof. Fellipe Loreira: https://www.youtube.com/watch?v=RM4Sv5jZ9B4
> **Lastro:** bizu Guruja, atividade RLOG.3849.108815 (Bloco B) · `inbox/guruja-meta-20261020-1648.md`
### - Orientação no Plano/Espaço/Tempo;
- [ ] status [dom:: 3] [peso:: 2] [prova:: 1]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q16 (gab. B · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Horário de chegada; a certa é "(B) 18h12min."
> **Lastro:** PDF p. 5 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q16]]

**Mesa (posições ao redor)** (Estratégia LDI — Problemas de Lógica, p. 35–38)

- Em mesa (hexagonal etc.), fixar uma pessoa de referência e alocar as demais pelas restrições de **vizinho à esquerda/direita**, lugar **oposto** e lugar **vazio**. Testar cada posição possível até a única que satisfaz tudo.

### - Datas e Calendários;
- [ ] status [dom:: 3] [peso:: 2]

**Calendário/minicalendário** (Problemas de Lógica, p. 30–31)

- Montar o minicalendário a partir dos dados (ex.: lê X páginas por dia, domingo Y) e preencher os dias por eliminação.
### - Problemas diversos de lógica;
- [ ] status [dom:: 3] [peso:: 2] [prova:: 2]

**Sudoku e similares** (Estratégia LDI — Problemas de Lógica, p. 3–9)

- <mark>Regra: preencher com os números (1–9 no tradicional, 1–4 no 4×4) **sem repetir** em cada **linha**, **coluna** e **bloco** (3×3 ou 2×2).</mark>
- Método: achar a linha/coluna/bloco **mais completa** (menos casas vazias) e completar por eliminação.
- Ex. do PDF (FCC-style, sudoku 4×4): preenchido o tabuleiro, X + Y + Z = **8**.

**Quadrado mágico** (p. 33–35)

- Número mágico = soma de cada linha = coluna = diagonal. Com os números de 1 a n², o número mágico = **soma total ÷ nº de linhas**.

**Quadriculados numéricos com soma fixa** (p. 26–30)

- Tabela 3×3 par/ímpar, 4×4 somando 34, 4×4 com soma igual por coluna: preencher por eliminação a partir das casas já dadas.

**Parentesco / árvore genealógica** (p. 9–10)

- Montar a árvore a partir das relações dadas (irmão, primo, sobrinho, "irmãos por parte de pai") e testar cada alternativa.

> [!info]- Ponte
> [[P1 - Direito Civil#- Direito de Família;|Direito de Família]] — traz os graus de parentesco (linha reta/colateral, 1º/2º grau) que as questões de "árvore" às vezes pedem para nomear.

**Palitos** (p. 10–11)

- Dois tipos: **reorganizar** a figura (mover k palitos para formar outra) ou **contar em sequência** (nº de palitos cresce em PA).

**Balança de pratos** (p. 12–13)

- <mark>Balança equilibrada ⇔ peso do lado esquerdo = peso do lado direito</mark> → montar uma **equação**. Funciona com duas balanças também (sistema de equações).

**Formação de conceitos e discriminação de elementos** (p. 15–20)

- Formação de conceitos: completar a sentença com a palavra certa (**baixa incidência**, estilo antigo).
- Discriminação: achar o item que **não** tem a característica comum do grupo (letras/pares de números).

**Gavetas, caminho lógico, contagem e tabelas** (p. 25–45)

- **Gavetas:** retirar 1 peça de cada e resolver por eliminação (o item que só existe numa gaveta).
- **Caminho lógico/registros:** água passa se "A aberto OU (B e C abertos)" — traduzir o necessário × suficiente em conectivos.
- **Contagem de figuras:** contar o nº de quadrados (etc.) dentro de uma figura.
- **Tabela de dupla entrada** (camisetas × diretoria): montar a tabela e resolver por equações.

**Autorreferência** (Problemas de Lógica II, p. 97–98)

- "A resposta certa é B" — só uma alternativa é logicamente coerente; testar a consistência de cada uma.

**Associação lógica — subtipos** (Problemas de Lógica II, p. 3–35) — complementa o bizu acima

- Identificação: série de afirmações sobre um grupo de pessoas → associar tudo numa **tabela multi-atributo** (nome × esporte × cabelo × altura).
- Subtipos: **fila/ordenação** (desenhar a ordem) e **corrida/ultrapassagens** (tabela de posições) e **código letra↔algarismo** (ex.: armários).

**Verdades e mentiras — padrões além do bizu** (Problemas de Lógica II, p. 36–68) — complementa o bizu acima

- **"Só uma é verdadeira":** testar cada suposição e achar a única que fecha o enunciado.
- **Quem mente/fala nas duas:** cruzar o que cada um afirma nas duas frases.
- **Personagem-tipo** (SEFAZ-RS 2018): auditor sempre diz a verdade, sonegador sempre mente → classificar por contradição.
- Negar proposição **composta** (De Morgan) é passo recorrente nesses problemas.

> [!tip]- Lupa: associação lógica pela tabela
> **A ideia em uma frase:** a tabela cruza pessoa × atributo e elimina o que não pode ser, até sobrar uma combinação por linha/coluna.
> **Passo a passo:** ① liste os grupos; ② monte a tabela (pessoas × atributos); ③ marque com ✓ o que o enunciado afirma e ✗ o que exclui; ④ complete por eliminação cruzada (um ✓ numa linha elimina a coluna nas demais).
> **O erro clássico:** marcar combinação "possível" como certa antes de esgotar as eliminações — a resposta é a combinação **forçada**.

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

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q13 (gab. E · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Mesa circular: lugar sem vizinhos; a certa é "(E) 10."
> **Lastro:** PDF p. 4 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q13]]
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

**Soma da PA** (Estratégia LDI — Raciocínio Sequencial, p. 10–11) — resolve a pendência da soma acima

- <mark>Sₙ = (a₁ + aₙ) · n / 2</mark>. Ex.: 1 + 2 + … + 100 = (1+100)·100/2 = **5050**.

**Progressão Geométrica (PG)** (p. 12–17)

- **Razão q** (cada termo **multiplica** pelo anterior, ≠ somar). Termo geral: <mark>aₙ = a₁ · q^(n−1)</mark>.
- Soma dos n primeiros termos (finita): <mark>Sₙ = a₁·(qⁿ − 1) / (q − 1)</mark>.
- Soma infinita (só converge se <mark>|q| < 1</mark>): <mark>S∞ = a₁ / (1 − q)</mark>.
- Ex.: (2, 4, 8, 16…) tem q = 2; S₁₁ = 4094.

**Bloco C**

### - Problemas Aritméticos;
- [ ] status [dom:: 3] [peso:: 2] [prova:: 1]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q14 (gab. C · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Intervalo da diferença; a certa é "(C) 2 ≤𝑥−𝑦≤7."
> **Lastro:** PDF p. 4 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q14]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q15 (gab. E · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Operação definida e múltiplo de 5; a certa é "(E) 21."
> **Lastro:** PDF p. 5 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q15]]

**Propriedades das operações** (Estratégia LDI — Raciocínio Matemático, p. 6–17)

- **Adição:** elemento neutro **0**; comutativa; associativa; fechamento.
- **Subtração:** ⚠️ **não tem** neutro, comutativa nem associativa.
- **Multiplicação:** elemento neutro **1**; inverso **1/x**; distributiva em relação à adição.

**Relação fundamental da divisão** (p. 19)

- <mark>D = Q · d + R</mark> (dividendo = quociente × divisor + resto). Divisão **exata** quando R = 0.

**Decomposição em base 10** (p. 23–24)

- <mark>abcd = a·10³ + b·10² + c·10¹ + d</mark> — base das questões de algarismos.

**Ranking/posição** (Problemas de Lógica, p. 22–23)

- Posição no topo + posição do fim − 1 = total (⚠️ subtrair a pessoa contada duas vezes; somar sem subtrair a intersecção é o erro clássico).

### - Potenciação e Radiciação;
- [ ] status [dom:: 0] [peso:: 2]

**Potenciação** (Raciocínio Matemático, p. 41–46)

- a⁰ = 1 (a ≠ 0) · a¹ = a · 0ⁿ = 0 · 1ⁿ = 1 · a⁻ⁿ = 1/aⁿ.
- P1: aᵐ · aⁿ = a^(m+n) · P2: aᵐ / aⁿ = a^(m−n) · P3: (aᵐ)ⁿ = a^(m·n).
- P4: (a·b)ⁿ = aⁿ · bⁿ · P5: (a/b)ⁿ = aⁿ / bⁿ.

**Radiciação** (p. 48–51)

- P6: <mark>ⁿ√(aᵐ) = a^(m/n)</mark> — "quem está por dentro, por cima; por fora, por baixo".
- P7: ⁿ√a · ⁿ√b = ⁿ√(a·b) · P8: ⁿ√a / ⁿ√b = ⁿ√(a/b).
- P9: (ⁿ√a)ᵐ = ⁿ√(aᵐ) · P10: ᵐ√(ⁿ√a) = ᵐⁿ√a.

> [!warning]- Pegadinhas de potenciação/radiciação
> ⚠️ (a+b)² ≠ a² + b² (não "distribui" o expoente na soma). ⚠️ √2 + √3 **não** simplifica (não vira √5). Racionalização de denominadores é passo recorrente.

### - MMC e MDC;
- [ ] status [dom:: 0] [peso:: 2] [prova:: 1]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q17 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Resto na divisão por 9; a certa é "(D) 6."
> **Lastro:** PDF p. 5 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q17]]

**Múltiplos, divisores e divisibilidade** (Raciocínio Matemático, p. 60–73)

- "a é divisível por b" = "a é múltiplo de b". <mark>Regras de divisibilidade</mark>: por 2 (par), 3 (soma dos algarismos ÷ 3), 4 (2 últimos ÷ 4), 5 (termina 0/5), 6 (÷2 e ÷3), 8 (3 últimos ÷ 8), 9 (soma ÷ 9), 10 (termina 0), 11 (soma alternada ÷ 11), e as compostas 12, 15, 18.
- **Primos:** fatorar até a raiz; **quantidade de divisores** = (e₁+1)(e₂+1)… (expoentes da fatoração + 1); divisores **inteiros** (com negativos) = 2× esse valor.
- **Nº de múltiplos num intervalo:** (último − primeiro)/n + 1.

**MMC × MDC** (p. 135–143)

- <mark>MMC</mark>: decomposição simultânea, pega os **maiores** expoentes (de todos os fatores). <mark>MDC</mark>: só os primos **comuns**, com os **menores** expoentes.
- Atalhos: se a é múltiplo de b, o MMC é a e o MDC é b; sem fator comum, MMC = produto e MDC = 1.
- ⚠️ Regra prática: resultado **MAIOR** → MMC; **MENOR** → MDC.
- Aplicações: **reencontro periódico** (ônibus/medicamentos) → MMC; **sobras iguais** → x − r é múltiplo comum.

> [!tip]- Lupa: MMC ou MDC?
> **A ideia em uma frase:** MMC junta os ciclos para achar o próximo encontro; MDC divide em grupos iguais o maior possível.
> **Passo a passo:** "a cada X dias se repetem" (reencontro) → MMC; "dividir em grupos iguais / maior pacote comum" → MDC; "sobra r em duas divisões" → trabalhe com (x − r).
> **O erro clássico:** trocar os dois — o problema de reencontro pede MMC (resultado grande), o de dividir pede MDC (resultado pequeno).

### - Teoria dos Conjuntos;
- [ ] status [dom:: 3] [peso:: 2] [prova:: 1]

> [!example]- Prova anterior: FGV 2023 · SEFAZ-MG (Gerais) · Q11 (gab. B · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — União de três conjuntos; a certa é "(B) 43."
> **Lastro:** PDF p. 4 · [[FGV 2023 - SEFAZ-MG - AFRE Tributação (Gerais)#Q11]]

**Diagramas de Venn das 4 proposições categóricas** (Estratégia LDI — Diagramas Lógicos, p. 46–48)

| Proposição | Diagrama |
| --- | --- |
| **Todo** A é B | círculo de A **dentro** de B (A é **subconjunto** de B) |
| **Nenhum** A é B | dois círculos **totalmente separados** (conjuntos **disjuntos**) |
| **Algum** A é B | círculos com **intersecção** (pelo menos um elemento em comum) |
| **Algum** A **não** é B | parte do círculo de A **fora** da intersecção com B |

> [!quote]- Texto literal: "Todo engenheiro é responsável" (Diagramas Lógicos, p. 47)
> "…representar os engenheiros como um círculo menor, que está dentro de outro círculo maior… 'todo engenheiro é responsável' NÃO é o mesmo que dizer que 'todo responsável é engenheiro'."

**Validade de argumentos por diagramas** (p. 51–85)

- <mark>A conclusão tem de ser **necessariamente verdadeira**</mark> dadas as premissas.
- Se existir um **diagrama alternativo** que satisfaça as premissas mas **negue** a conclusão ⇒ argumento **inválido**.
- ⚠️ Marcar alternativa que é apenas **possível** (mas não obrigatória) é o erro clássico.

> [!tip]- Lupa: o diagrama só prova o obrigatório
> **A ideia em uma frase:** o diagrama mostra o que as premissas **forçam**; tudo que admite mais de um desenho ainda não está provado.
> **Passo a passo:** ① desenhe as premissas; ② teste se a conclusão é obrigatória em todo desenho; ③ procure um desenho alternativo que mantenha as premissas e quebre a conclusão — achou, o argumento cai.
> **O erro clássico:** inverter "Todo A é B" em "Todo B é A" (o círculo grande não cabe no pequeno), e negar "todo" por "nenhum".
### Análise Combinatória (Princípio Fundamental da Contagem, Arranjos, Combinações, Permutações)
- [ ] status [dom:: 3] [peso:: 2] [prova:: 4]

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q23 (gab. C · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Anagramas com vogais e consoantes juntas; a certa é "(C) 7200."
> **Lastro:** PDF p. 7 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q23]]

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q20 (gab. A · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Combinação: Mega-Sena com 3 bolas já sorteadas; a certa é "(A) 29.260."
> **Lastro:** PDF p. 7 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q20]]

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

> [!example]- Prova anterior: FGV 2023 · SEFAZ-MG (Gerais) · Q16 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Carros em vagas com restrição de vizinhança; a certa é "(D) 120."
> **Lastro:** PDF p. 5 · [[FGV 2023 - SEFAZ-MG - AFRE Tributação (Gerais)#Q16]]

> [!example]- Prova anterior: FGV 2022 · SEFAZ-AM (Prova I) · Q12 (gab. D · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Partições de 10 em parcelas distintas; a certa é "(D) 9."
> **Lastro:** PDF p. 4 · [[FGV 2022 - SEFAZ-AM - AFTE (Prova I)#Q12]]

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
- [ ] status [dom:: 3] [peso:: 2] [prova:: 1]

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q24 (gab. A · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Percentual de votos válidos; a certa é "(A) 50,0%."
> **Lastro:** PDF p. 7 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q24]]

**Conceito e cálculo** (Estratégia LDI — Raciocínio Matemático, p. 277–293)

- <mark>Porcentagem = razão de denominador 100: k% = k/100</mark>. Três formas: **percentual** (k%), **fracionária** (k/100) e **unitária** (k/100 em decimal).
- <mark>"de" → multiplicação</mark>. Ex.: 20% de 60 = 0,20 × 60 = 12.
- **% sobre %:** 10% de 60% não é 10% do total — é 0,10 × 60% = 6% do total.
- ⚠️ **% sobre outra base:** lucro/prejuízo pode ser calculado sobre o **preço de venda** (não o custo) — ler a base que o enunciado fixa.

> [!info]- Ponte
> [[P2 - Matemática Financeira#- Juros Simples e Compostos;|Juros Simples e Compostos]] — a forma unitária (k/100) é a "taxa unitária" da MF; o desconto comercial/racional é o mesmo "% sobre uma base", só que em regime de juros (outro objeto, não duplicar aqui).

**Transformação fração ↔ %** (p. 293, 317–322)

- Multiplicar por 100: 4/5 = 80%; 7/8 = 87,5%; 15/12 = 125%. <mark>% > 100% existe</mark>.

> [!tip]- Lupa: porcentagem sobre porcentagem
> **A ideia em uma frase:** a porcentagem é sempre "de alguma base" — mudou a base, mudou o número.
> **Passo a passo:** ① identifique a base de cada "%" (do total? do restante? do preço de venda?); ② converta para a forma unitária; ③ multiplique pela base correta, sem misturar bases diferentes.
> **O erro clássico:** somar porcentagens de bases diferentes, ou calcular "10% dos 60% da manhã" como se fosse 10% do total.

### - Regra de 3;
- [ ] status [dom:: 3] [peso:: 2]

**Regra de três simples** (Raciocínio Matemático, p. 249–253)

- <mark>Grandezas **diretamente** proporcionais → multiplica **cruzado**. **Inversamente** proporcionais → multiplica **em linha**.</mark>
- O coração da questão é **identificar direta × inversa**: mais pessoas ⇒ menos dias (inversa); mais km ⇒ mais litros (direta).

**Regra de três composta** (p. 265–276)

- Montar a tabela, comparar **cada** grandeza com a de referência (que contém a incógnita), <mark>inverter as grandezas inversamente proporcionais</mark> e equacionar.
- Padrão FCC: funcionários × tempo × fração da obra (ou porcentagem). Trabalho conjunto: somar produtividades (1/4 + 1/6 = 5/12).

> [!tip]- Lupa: regra de três composta
> **A ideia em uma frase:** compare cada grandeza com a da incógnita e inverta só as que "andam ao contrário".
> **Passo a passo:** ① coloque a grandeza da incógnita à esquerda; ② para cada outra grandeza, pergunte: se ela sobe, a incógnita sobe (direta) ou desce (inversa)? ③ inverta as frações das inversas; ④ multiplique cruzado.
> **O erro clássico:** inverter uma grandeza direta, ou esquecer de inverter uma inversa — o resultado sai "espelhado".

### - Proporcionalidade.
- [ ] status [dom:: 3] [peso:: 2] [prova:: 1]

> [!example]- Prova anterior: FGV 2023 · SEFAZ-MG (Gerais) · Q13 (gab. C · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Proporção direta e inversa ao quadrado; a certa é "(C) 27."
> **Lastro:** PDF p. 4 · [[FGV 2023 - SEFAZ-MG - AFRE Tributação (Gerais)#Q13]]

**Razão e proporção** (Raciocínio Matemático, p. 185–186)

- Razão = A/B. Proporção: igualdade de razões; <mark>produto dos meios = produto dos extremos</mark>.

> [!info]- Ponte
> [[P1 - Estatística#Distribuição de frequências|Distribuição de frequências]] — a frequência relativa (parte/todo) é a mesma mecânica da razão/proporção.

**Escala, velocidade e vazão** (p. 186)

- Escala = medida representada / medida real. <mark>Velocidade média = distância / tempo</mark> (km/h ↔ m/s divide/multiplica por **3,6**). Vazão = volume / tempo (vazões se somam).

**Grandezas direta × inversamente proporcionais** (p. 251–253)

- <mark>Direta: razão constante k = M/P</mark> (crescem juntas). <mark>Inversa: produto constante k = P·T</mark> (uma sobe, a outra desce).

> [!tip]- Lupa: direta × inversa
> **A ideia em uma frase:** direta = o quociente é fixo; inversa = o produto é fixo.
> **Passo a passo:** dobre uma grandeza — se a outra dobra, direta; se cai pela metade, inversa.
> **O erro clássico:** aplicar "multiplica cruzado" nas inversas (é o oposto) — daí a importância de classificar antes de equacionar.

**Bloco D**

### - Equações e Sistemas Lineares;
- [ ] status [dom:: 3] [peso:: 2]
### - Geometria Plana e Espacial;
- [ ] status [dom:: 3] [peso:: 2] [prova:: 1]

> [!example]- Prova anterior: FGV 2023 · RFB (Gerais) · Q26 (gab. C · oficial)
> **Trecho usado:** — (a nota não traz o ponto decisivo; ver a prova resolvida)
> **Como cobrou:** cálculo — Área de triângulos com mesma altura; a certa é "(C) 18."
> **Lastro:** PDF p. 8 · [[FGV 2023 - RFB - Auditor-Fiscal (Gerais)#Q26]]

### - Matrizes;
- [ ] status [dom:: 3] [peso:: 2]
### - Plano Cartesiano.
- [ ] status [dom:: 3] [peso:: 2]
