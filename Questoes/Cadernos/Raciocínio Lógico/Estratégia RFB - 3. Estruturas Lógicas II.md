---
tipo: caderno-estrategia
data: 2026-12-13
idCaderno: 932123455
caderno: "Estratégia RFB · 3. Estruturas Lógicas II"
materia: Raciocínio Lógico
questoes: 2
banca: "FGV"
bancas: {"FGV": 2}
ano_min: 2023
ano_max: 2024
fiscal_pct: 0
fonte: "inbox/RFB/Raciocinio-Logico-Matematico/md/3. Estruturas Lógicas II.md"
pontos: "[[Questoes/Cadernos/Raciocínio Lógico/Estratégia RFB - 3. Estruturas Lógicas II]]"
---
# Caderno — Estratégia RFB · 3. Estruturas Lógicas II

Questões FGV do PDF do curso (`inbox/RFB/Raciocinio-Logico-Matematico/md/3. Estruturas Lógicas II.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 2. No mapa de headings: 1.

## (sem heading) (1)

### Q1 · #4001571957 · FGV Analista Administrativo - Administrativa (DNIT) 2024 · sem resposta ⚠️ fórmula/texto misturado

*Departamento Nacional de Infraestrutura de Transportes* · p. 51

Considere a sentença:
“Se André é vascaíno ou Beto é botafoguense, então Cadu é flamenguista e Beto não é botafoguense”.
Sabendo-se que a sentença dada é verdadeira, é correto concluir que

- **A)** André é vascaíno.
- **B)** Beto é botafoguense. Logo, a última coluna da tabela-verdade apresenta valores V ou F, tomados de cima para baixo, na seguinte sequência: V V V F F F F F. O gabarito, portanto, é ERRADO. Gabarito: ERRADO. ​ ​ P ​ Q ​ R ​ Q ∨R ​ (Q ∨R) ∧P V V V V V V V F V V V F V V V V F F F F F V V V F F V F V F F F V V F F F F F F ​ Questões Comentadas - FGV Tabela-verdade
- **C)** Cadu é flamenguista.
- **D)** André não é vascaíno.
- **E)** Beto não é botafoguense. ✅

Gabarito: **E**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA E.
> Sejam as proposições simples:
> a: "André é vascaíno."
> b: "Beto é botafoguense."
> c: "Cadu é flamenguista"
> Note que a sentença do enunciado corresponde a (a∨b)→(c∧~b):
> (a∨b)→(c∧~b): "Se [(André é vascaíno) ou (Beto é botafoguense)], então [(Cadu é flamenguista) e (Beto não é
> botafoguense)]."
> Observe que, como a condicional é verdadeira, só não podemos ter o caso V→F. Logo, podemos ter os casos V→V,
> F→V ou F→F. Perceba, portanto, que não conseguimos analisar individualmente o valor lógico das três
> proposições simples a, b e c. Devemos, portanto, avaliar as três proposições compostas em conjunto.
> Vamos, então, construir uma tabela-verdade com a condicional (a∨b)→(c∧~b) e obter as linhas da tabela-verdade
> em que ela é verdadeira.
> Passo 1: determinar o número de linhas da tabela-verdade.
> Temos um total de 3 proposições simples distintas. Portanto, o número de linhas da tabela-verdade é:
> Passo 2: desenhar o esquema da tabela-verdade.
> Para determinar (a∨b)→(c∧~b), precisamos obter (a∨b) e (c∧~b);
> Para determinar (a∨b) precisamos obter a e b;
> Para determinar (c∧~b), precisamos obter c e ~b;
> Para determinar ~b, precisamos obter b
> Logo, temos o seguinte esquema da tabela-verdade:
> 2 =
> 3
> 8
>
> Passo 3: atribuir V ou F às proposições simples de maneira alternada.
> Passo 4: obter o valor das demais proposições.
> ~b apresenta valor lógico contrário a b.
> (a∨b) é falso somente quando a e b são ambos falsos.
>
> (c∧~b) é verdadeiro somente quando c e ~b são ambos verdadeiros.
> (a∨b)→(c∧~b) é falsa somente quando o antecedente (a∨b) é verdadeiro e o consequente (c∧~b) é falso.
> Observe que a condicional (a∨b)→(c∧~b) é verdadeira somente nas linhas 3, 7 e 8.
>
> Nessas três linhas que respeitam a condição do enunciado, temos que a proposição b é falsa. Portanto, é correto
> concluir a negação de b, que é necessariamente verdadeira:
> ~b: "Beto não é botafoguense."

## Lógica de Proposição e Lógica de Argumentação (1)

### Q2 · #4001333429 · FGV Técnico Bancário (BANESTES) 2023 · sem resposta

*Banco do Estado do Espírito Santo* · p. 55

Sejam p, q e r proposições simples e ∼p, ∼q e ∼r, respectivamente, as suas negações. As seguintes proposições compostas
têm valor lógico verdadeiro:
p∨q
q∨ ∼r
r∨ ∼p
Pode-se concluir que o conjunto de proposições simples logicamente verdadeiras é dado por

- **A)** {p}.
- **B)** {q}. ✅
- **C)** {r}.
- **D)** {p, q}.
- **E)** {q, r}.

Gabarito: **B**

> [!quote]- Comentário do professor (Estratégia)
> GABARITO: LETRA B.
> A questão apresenta três disjunções inclusivas verdadeiras: p∨q, q∨~r e r∨~p.
> Sabemos que a disjunção inclusiva "ou" é falsa somente quando ambas as parcelas são falsas (caso F∨F). Nos
> outros três casos, V∨V, V∨F e F∨V, a disjunção inclusiva é verdadeira.
>
> Note que, analisando individualmente cada uma das proposições compostas p∨q, q∨~r e r∨~p, não conseguimos
> determinar os valores lógicos das proposições simples p, q e r. Devemos, portanto, avaliar as três proposições
> compostas em conjunto.
> Vamos então construir uma tabela-verdade com as três disjunções inclusivas p∨q, q∨~r e r∨~p e obter as linhas
> da tabela-verdade em que as três proposições compostas são simultaneamente verdadeiras.
> Passo 1: determinar o número de linhas da tabela-verdade.
> Temos um total de 3 proposições simples distintas. Portanto, o número de linhas da tabela-verdade é:
> Passo 2: desenhar o esquema da tabela-verdade.
> Proposição p∨q:
> Para determinar p∨q, precisamos obter p e q.
> Proposição q∨~r:
> Para determinar q∨~r, precisamos obter q e ~r.
> Para determinar ~r, precisamos obter r.
> Proposição r∨~p:
> Para determinar r∨~p, precisamos obter r e ~p.
> Para determinar ~p, precisamos obter p.
> Logo, temos o seguinte esquema da tabela-verdade:
> Passo 3: atribuir V ou F às proposições simples de maneira alternada.
> 2 =
> 3
> 8
>
> Passo 4: obter o valor das demais proposições.
> ~p apresenta o valor lógico contrário a p, e ~r apresenta valor lógico contrário a r.
> p∨q é falso somente quando p e q são ambos falsos. Nos outros casos, p∨q é verdadeiro.
> q∨~r é falso somente quando q e ~r são ambos falsos. Nos outros casos, q∨~r é verdadeiro.
>
> r∨~p é falso somente quando r e ~p são ambos falsos. Nos outros casos, r∨~p é verdadeiro.
> Note que as três disjunções inclusivas p∨q, q∨~r e r∨~p são simultaneamente verdadeiras na primeira linha, na
> quinta linha e na sexta linha da tabela-verdade:
> Isso significa que p∨q, q∨~r e r∨~p são simultaneamente verdadeiras para os seguintes casos:
>
> Primeira linha: p verdadeiro, q verdadeiro e r verdadeiro;
> Quinta linha: p falso, q verdadeiro e r verdadeiro; e
> Sexta linha: p falso, q verdadeiro e r falso.
> Note que, para que p∨q, q∨~r e r∨~p sejam simultaneamente verdadeiras, p e r podem ser V ou F. Apesar disso,
> sabemos que q é necessariamente verdadeiro.
> Logo, pode-se concluir que o conjunto de proposições simples logicamente verdadeiras é dado por {q}.
> 3.3 Tautologia, contradição e contingência
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> 
> […]

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
| 2 | [[P1 - Raciocínio Lógico#- Lógica de Proposição e Lógica de Argumentação.]] | #4001333429 | página |
