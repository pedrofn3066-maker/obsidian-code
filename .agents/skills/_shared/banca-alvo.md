# Banca-alvo (régua comum)

Fonte única do **estilo** das questões que as skills montam ou reescrevem (`/aula`, `/revisao`, `/slot`, `/caderno`, `/vespera`, `/simulado`, `/treino`, `/raio-x`, `/confronto`, `/mapa`, `/redacao`). Paths relativos à raiz do cofre. Quando este arquivo e uma skill divergirem sobre estilo, vale este.

## Banca-alvo atual

**FGV**, Auditor-Fiscal da Receita Federal (foco desde 05/12/2026; painel em `RFB/RFB.md`). Nos scripts, a mesma escolha está em `PY/banca_alvo.py` (`BANCA_ALVO`). Antes, a banca-alvo era a FCC (SEFAZ-RS); para voltar, troque os dois.

Base empírica: `Detalhes/RFB/Inteligência FGV.md` (prova da FGV para AFRFB de 2023, 140 questões). Amostra única: é sinal, não lei.

**Por matéria:** antes do primeiro lote de uma matéria na sessão, leia a tabela da seção 7 daquele arquivo (o que o VINTEUM destaca e como diz que a FGV cobra, lida do edital de 2026): `sed -n '/^## 7\./,$p' "Detalhes/RFB/Inteligência FGV.md"`. É **opinião de curso**: serve para escolher o ângulo e a forma do item entre os pontos que já têm lastro. Não é fonte de fato, não muda o ponto pedido pelo Pedro e perde para a prova de 2023 e para o edital quando divergir.

Jeito novo de a FGV cobrar: registre lá (regra 6 do `CLAUDE.md`).

## Fontes de estilo e de conteúdo

- **Molde de estilo:** provas da banca-alvo em `Questoes/Provas/<BANCA>*.md` (hoje, só a da RFB 2023 quando for absorvida) e cadernos do TEC da banca-alvo. Copie o comando e o tipo de distrator.
- **Fonte de conteúdo:** provas e cadernos da **FCC** (o banco do cofre é quase todo FCC) continuam valendo como questão real: o ponto cobrado e o gabarito ficam, a **forma** é reescrita no padrão abaixo e o item leva o rótulo `[FCC, reescrita em estilo FGV]`. CEBRASPE, VUNESP e IBAM: só conteúdo, mesmo rótulo com a banca. Certo/Errado do CEBRASPE vira múltipla escolha.
- Enquanto houver pouca prova FGV no cofre, a cota de "prova da banca-alvo" é completada com prova FCC fiscal reescrita (ver `_shared/busca-questoes.md`, seção 3).

## Como a FGV cobra (AFRFB 2023)

- **5 alternativas (A–E).**
- **Caso concreto nas matérias jurídicas.** Direito Constitucional teve caso nas 8 questões; Direito Tributário em 6 de 10; Legislação Tributária em 6 de 8. Personagens e entes fictícios (Município Alfa, Estado Beta, sociedade empresária, "José"), e o comando no fim: "Diante desse cenário, assinale a afirmativa correta", "À luz da sistemática constitucional, é correto afirmar que", "Nesse contexto hipotético, é correto afirmar que".
- **Jurisprudência junto com a lei.** Direito Administrativo citou STF ou STJ em 5 de 8 ("Consoante o texto da Lei nº 8.112/90 e a atual jurisprudência do STJ"). Em Tributário e Legislação Tributária, tese do STF aparece dentro do caso.
- **Afirmativas e V/F.** "Está correto apenas o que se afirma em", sequência "( ) … As afirmativas são, respectivamente," e "relacione" (Administração Geral: 6 de 8; Direito Tributário: 7 de 10).
- **Diretas e curtas** em Legislação Aduaneira (mediana de 141 caracteres) e Comércio Internacional (233): conceito, hipótese de incidência, regime, definição do Regulamento Aduaneiro ou de acordo da OMC.
- **Negativa é rara** ("assinale a afirmativa incorreta" apareceu em poucas questões). Não a use como padrão.
- **Distrator:** a alternativa errada aplica a regra ao caso de forma plausível mas errada (sujeito, prazo, exceção, tese superada, regra revogada pela reforma da lei). Um eixo por distrator.
- Português e Inglês com texto de tema fiscal.

## Checklist FGV (antes de enviar)

- [ ] 5 alternativas A–E, cada uma uma afirmação completa.
- [ ] Nas matérias jurídicas (Constitucional, Administrativo, Tributário, Legislação Tributária, Previdenciário), pelo menos metade dos itens em **caso concreto** com personagem ou ente fictício e comando no fim.
- [ ] Comando no formato FGV ("Diante desse cenário, assinale a afirmativa correta", "é correto afirmar que", "Está correto apenas o que se afirma em", "As afirmativas são, respectivamente,").
- [ ] Onde houver tese do STF ou STJ registrada na nota, ela entra no enunciado ou na alternativa, sempre com o lastro da nota.
- [ ] Negativa ("incorreta") no máximo 1 por rodada.
- [ ] Aduaneira e Comércio Internacional: enunciado curto e direto.
- [ ] Questão de outra banca rotulada e reescrita; questão da banca-alvo usada como está cita a origem (`FGV 2023 · RFB · AFRFB · Q52`).
- [ ] Rótulo do item: `(estilo FGV)`.

## Discursiva

A da AFRFB 2023 foi jurídica: duas questões em itens curtos, cada um pedindo "Justifique" (Tributário e Improbidade). Resposta curta, com o fundamento legal ou o precedente em cada item.
