# Modelos de tabela, callouts e relatório

## 1. Tabela de distribuição (a proposta que o Pedro aprova)

Antes da tabela, em ordem curta: onde está o trecho (heading, linhas, nº de palavras), **o que o cofre tem** sobre ele (provas, erros do Pedro, backlinks) e **o que a conferência com o texto oficial mostrou** (palavra trocada, redação antiga, claim sem fonte).

| # | Localizador | Assunto | Destino (heading) | Ação | Recurso | Ponte |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | CP art. 316, caput (L3917) | Concussão: exigir, para si ou para outrem, vantagem indevida | "Concussão, excesso de exação e..." | Reescrever | Literal com a pena; consumação formal como doutrina | [[#Consumação e exaurimento]] |
| 2 | Súm. 599 do STJ | Insignificância nos crimes contra a Administração | idem | **Pendência** | Texto fora do cofre; confirmar no site do STJ | — |
| 3 | Q23 da FCC SP | Diagnóstico em palavras próprias | idem | Callout "Prova anterior" | Diagnóstico e link, sem alternativas | Prova |

Colunas: **Ação** = reescrever, novo, apagar, preservar, mover, pendência. **Recurso** = texto literal / lupa / "—" (doutrina). **Ponte** = só heading real, link conferido, ou prova do cofre.

Depois da tabela, nesta ordem: *Não distribuído* (o que sai e por quê, incluindo exemplos de curso), *Decisões e cuidados* (nome do heading, `dom::`, frases a preservar, provas a editar), *Pendências novas* (lista curta) e *Onde estudar primeiro* (cruzando peso, erros e provas). Feche perguntando se aprova.

## 2. Callouts

Texto literal (sempre com a linha do arquivo da inbox no título):

```
> [!quote]- Texto literal: Art. 316 do CP (Planalto, compilado, inbox L3917)
> Art. 316 - Exigir, ...
>
> Pena - reclusão, de 2 (dois) a 12 (doze) anos, e multa.
```

Lupa (só em tópico difícil):

```
> [!tip]- Lupa: tema em poucas palavras
> **A ideia em uma frase:** ...
>
> **O passo a passo:** (1) ... (2) ... (3) ...
>
> *Exemplo ilustrativo (sem lastro):* ...
>
> **O erro clássico:** como a banca troca o termo.
```

Prova anterior (só com questão que esteja no cofre e que você leu):

```
> [!example]- Prova anterior: FCC 2025 · SEFAZ-SP (AFRE) · Q23 (gab. C · oficial)
> **Diagnóstico:** em palavras próprias o que a questão testa e quais distratores usa. Sem as alternativas.
> **Padrão:** visto em 1 prova; não confirmado como recorrente.
> **Lastro:** [[FCC 2025 - SEFAZ-SP - Auditor Fiscal da Receita Estadual (Básicos)#Q23]]
```

Pendência (um callout por heading, listando pistas sem afirmar):

```
> [!warning]- Pendência: jurisprudência e leis fora do cofre
> - **REsp 1.745.410/SP (STJ):** a versão anterior registrava ...; o acórdão não está no cofre; confirmar no site do STJ antes de citar.
> - **Lei 8.137/1990, art. 3º, II:** ... o texto da lei não está no cofre.
> Confirmar nos sites oficiais antes de citar qualquer item; aqui só ficam como pistas.
```

Ponte (só o que existe, com heading verificado):

```
> [!info]- Ponte
> - [[P1 - Penal#Moeda falsa (arts. 289 a 292 do CP)]]: o art. 291 é o gêmeo do art. 294.
> - [[#Iter criminis]]: ... (link da mesma nota: conferir à mão)
```

Doutrina e exemplo no corpo do texto: `(doutrina, sem lastro em lei)` e `*Exemplo ilustrativo (sem lastro):*`. Núcleo da regra: `<mark style="background:#fff88f">...</mark>`. Pegadinha: `⚠️`.

## 3. Edição de prova ("Na matéria")

O bloco original, quando a nota não cobria o tema:

```
> > [!info] 🔗 Na matéria
> > [[P1 - Penal#- Crimes contra a fé pública]] — vizinho · tema mais próximo; sem marca (...)
> > **Fonte:** resolução própria (o cofre não decide)
```

Depois de reescrever, vira:

```
> > [!info] 🔗 Na matéria
> > [[P1 - Penal#Concussão, excesso de exação e corrupção passiva (arts. 316 e 317 do CP)]] — marcado (callout `Prova anterior`)
> > **Fonte:** cofre `MATERIAS/P1 - Penal.md` (heading acima; o trecho está no callout `Prova anterior` da nota)
```

Com dois headings, uma linha de link por heading e a fonte no plural. Se a resposta da questão disser "não conferi o texto do artigo", troque a frase pela conferência com o arquivo da inbox. Não altere gabarito nem "Minha resolução".

## 4. Relatório final de cada bloco

1. Título "Gravado: <bloco>" e onde (arquivo, heading, linha, variação de linhas da nota).
2. Tabela do que entrou (parte, linha, o que entrou).
3. Correções contra a lei e o que saiu de propósito.
4. Provas editadas (antes e depois, em uma linha cada).
5. **Verificação com os números reais**: linhas antigas sem equivalente nesta rodada, nenhum `dom::`/`prox::`/`prova::` perdido, `checar-markdown`, `checar-pontes` (explique falsos positivos), git (modificado, sem commit). Diga o que não foi verificado.
6. Pendências novas, placar do capítulo e **o próximo passo com uma ação recomendada**.
