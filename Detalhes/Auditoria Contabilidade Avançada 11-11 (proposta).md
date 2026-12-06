---
tipo: auditoria
data: 2026-11-27
nota: "[[P2 - Contabilidade Avançada e de Custos]]"
status: aplicada em 27/11 (seções 1, 2, 3 e 5), sem commit
---

# Auditoria da reescrita de 11/11 em Contabilidade Avançada (e notas menores)

> [!success] Aplicado em 27/11 (sem commit)
> Backup (tirado depois da primeira parte da seção 1 e antes do resto): `/tmp/claude-501/backup-auditoria-ca-122728/`. O estado de antes de tudo é o do último commit (`git show HEAD:"MATERIAS/P2 - Contabilidade Avançada e de Custos.md"`).
> - **Seção 1 (completa):** CPC 08 virou "Resumo (sem conferência literal)", sem o item 6 (a)/(b); a Ponte da Reorganização Societária foi corrigida; o **resumo "Custos de Transação na Emissão…"** e a **Lupa do CPC 08** agora põem os custos em conta redutora destacada e o ágio bruto na reserva de capital (Lei 6.404, art. 182, § 1º, "a"); o CPC 18, itens 33 a 36, foi trocado pela transcrição da aula 26, com aviso sobre o prazo (3 × 2 meses); o "39A" saiu do literal e virou aviso; o ICPC 10, item 46, foi trocado pelo texto da aula 24.
> - **Seção 2:** voltaram os 5 literais do CPC 47 (73–81, B29–B30, B34–B37, 106–107, 113), com os bullets de garantias e divulgação e seus grifos; o passivo de restituição; o BNDES fora do AVP (lastro: aula 31); o art. 222, parágrafo único, e o art. 228, § 2º (conferidos na Lei 6.404), mais a fusão direta × indireta rotulada como doutrina; a Lupa de prova da DVA e 2 avisos; a nota "Continua em tópico consignação". Cada trecho devolvido traz "⚠️ Devolvido na auditoria de 27/11".
> - **Não devolvido, porque já estava coberto:** a tabela da reavaliação (voltou reescrita em "Custo Atribuído… e Reavaliação"), o esquema do método indireto ("Roteiro em Três Etapas") e o "IRPJ diferido sem AVP" (item 1 dos itens vedados). **Sem lastro:** o "mútuo sem data de vencimento" do AVP. **Não pedido:** as 2 Lupas antigas do CPC 47 e o aviso "Possível tensão com CPC 26".
> - **Checagens:** `PY/checar-markdown.py` OK; `PY/checar-pontes.py` OK. Reauditoria por script: os 5 literais do CPC 47 devolvidos dão 100 contra o `CPC_47_Rev_13.md`; nos callouts corrigidos, só ficaram abaixo de 90 as linhas de aviso da auditoria, a nota editorial do item 79 e o corte "(...)" do item 38.
> - **Seção 3:** o art. 179, II (nos 2 callouts que o citam) foi trocado pelo texto da Lei 6.404 (Planalto, vigente), e o CPC 47, itens 22 e 27, pelo `CPC_47_Rev_13.md`, os dois extraídos por script. **32 callouts** de 11/11 que não conferem foram renomeados de "Texto literal" para "Resumo (sem conferência literal)" (lista: CPC 26 item 56; CPC 01 33/44/50 e 104/124; CPC 27 20/20A, 22, 12–14, 54; CPC 04; CPC 25 (3); CPC 28 61/63; CPC 15 3/B7, 23, 34; CPC 18 20/22, 28/29/37 c/ art. 248, 10/23/24; Lei 9.249 art. 9º; CPC 26 69/73/74, 82…104, 106/109, 7/10A/10B/82A; CPC 09; CPC 03 (6); CPC 16 13 e 33). O texto deles não mudou. O "ICPC 10, itens 46 e 47" continua literal: só ficou abaixo de 90 por causa do corte "(...)".
> - **Seção 5:** a SV 41 em `P2 - Direito Tributário` (2 ocorrências: o callout e o bullet do heading, que repetia a mesma paráfrase) virou "O serviço de iluminação pública não pode ser remunerado mediante taxa."; em `P1 - Língua Portuguesa`, 10 callouts passaram de "Texto literal:" a "Resumo da aula:" ("As funções do SE" continua literal, porque confere).
> - **Reauditoria final:** todos os callouts de 11/11 que continuam como "Texto literal" dão 90 ou mais, com duas exceções: o CPC 18, itens 33–36, e o ICPC 10, itens 46/47. Os trechos abaixo de 90 nesses dois são só o aviso da auditoria ou o corte "(...)". O art. 179, II dá 100, e o CPC 47, itens 22/27, dá 99–100. `checar-markdown` e `checar-pontes` dão OK nas 3 notas.
> - **Fora do escopo, achado na reauditoria:** 26 literais de **outros commits** têm trechos abaixo de 90 (CPC 00, ITG 2000, CPC 12, CPC 08/Lei 6.404 art. 184 e art. 55, CPC 48, CPC 32, IN RFB 1.234, Perguntas e Respostas IRPJ, CPC 31, CPC 29, CPC 26 de outra data, TEC/Eliseu Martins e CPC 16 item 13 do caderno de custeio). Parte pode ser só a falta da fonte no corpus do script (a IN RFB e o P&R não estavam nele). Não foram mexidos.

Mesmo método da [[Auditoria Reforma 11-11 (proposta)]]: diff do commit `1384de6` na nota, cada callout "Texto literal" novo comparado por script (rapidfuzz `partial_ratio`, texto normalizado, trechos de até ~200 caracteres) com as fontes do cofre, e conferência à mão dos fatos de número e de competência nos que ficaram abaixo de 90.

## Diagnóstico

- O commit `1384de6` mexeu em 3.694 linhas da nota (+2.762 / −932). Acrescentou **68 callouts "Texto literal"**, 40 Lupas e 36 Pontes; apagou 6 literais, 3 Lupas, 7 Pontes e 1 aviso.
- **Fontes no cofre.** Texto oficial só da **Lei 6.404** (Planalto) e do **CPC 47** (`CPC_47_Rev_13.md`). Dos outros CPCs (01, 03, 04, 08, 09, 15, 16, 18, 25, 26, 27, 28 e ICPC 10) o cofre só tem as aulas do Estratégia em `.vault-meta/pdf-md/`, que transcrevem parte dos itens. Lei 9.249/95 e RIR não estão no cofre.
- **Resultado do script:** dos 68 literais, **28 conferem** (nenhum trecho abaixo de 90) e **40 não conferem**: são reconstruções de memória. Na maioria a substância está certa e só a redação é outra (ex.: CPC 47 em "obrigação de *desempenho*", quando a Rev. 13 diz "obrigação de *performance*"; CPC 27 item 13 com "peça de reposição" e "desreconhecimento desta norma", quando o texto é "peça reposta" e "baixa deste pronunciamento"). Ou seja: rotulados como literais sem serem.
- **Erros de conteúdo confirmados à mão** (detalhe na seção 1): CPC 08 "item 6 (a)/(b)" inventado e contraditório; CPC 18 itens 33–36 com numeração trocada e prazo divergente ("dois meses" × "três meses"); ICPC 10 item 46 em duas versões diferentes na mesma nota, uma inventada; CPC 18 "item 39A" sem lastro.
- **Apagado de verdade:** dos 585 trechos com texto que saíram, 148 sobrevivem quase iguais e a maior parte do resto voltou reescrita com outro título. Perdas reais na seção 2, entre elas **5 literais do CPC 47 que conferiam 100%** com a norma oficial e **29 grifos seus**.
- **Treino:** desde 11/11 foram **499 itens** da `/aula` em Contabilidade Avançada. Nenhum se apoiou nos fatos errados acima (seção 4). **Nada a corrigir em log nem em caderno de erros.**
- **Por que não reverter como na Reforma:** 248 dos 499 itens estão em 67 headings que só existem desde 11/11. Reverter o commit quebraria os links dos logs, do Diario e da fila. A proposta é corrigir de forma pontual.

## 1. Erros de conteúdo (gravado em 27/11)

Feito: o CPC 08 virou "Resumo (sem conferência literal)", sem o item 6; a Ponte foi corrigida; o CPC 18, itens 33 a 36, foi trocado pela transcrição da aula 26, com aviso sobre o prazo; o "39A" saiu do literal e virou aviso; o ICPC 10, item 46, foi trocado pelo texto da aula 24. **Pendente:** o resumo logo acima do CPC 08 ("Ordem de absorção", item 2) e a Lupa "Custos de Transação na Emissão de Ações" ainda ensinam a descontar os custos do ágio. A aula 15 só diz "redutor do PL, na conta Custo com a emissão de Ações".

| Linha atual | Callout | Problema | Proposta |
| --- | --- | --- | --- |
| 4038 | Texto literal: CPC 08 (R1), Itens 5 e 6 | O "item 5" confere em substância (custos de transação em conta redutora do PL, destacada, líquidos de efeitos fiscais). O "item 6 (a)/(b)" (custo na reserva de capital quando há ágio; em retificadora do capital quando não há) **não aparece em nenhuma fonte do cofre** e contradiz o próprio item 5. | Tirar o "item 6". Rotular o restante como resumo, sem número de item, até haver o CPC 08 oficial. Nenhum item treinado usou a regra (a)/(b). |
| 5651 | Itens 33, 34, 35 e 36 do CPC 18 | Na transcrição do CPC 18 (aula 26): o **34** trata dos ajustes por eventos entre as datas **e** da defasagem máxima; o **35** trata das práticas uniformes; o **36** trata dos ajustes por práticas diferentes. Na nota, o 35 virou "ajustes" e o 36 virou "práticas uniformes". A nota diz que a defasagem "não deve ser superior a **dois meses**"; a transcrição diz **três meses**. O CPC 36, item B93, diz dois meses para a consolidação; o CPC 18 precisa ser conferido no texto oficial. | Trocar pelo texto da aula 26 (linhas 970–976 de `26. CPC 18 (R3) Investimento em Coli.md`) e marcar o prazo como **pendente de conferência no CPC 18 oficial**. Nenhum item treinado cobrou o prazo. |
| 6377 | Texto literal: CPC 28, item 5 e ICPC 10, itens 46 e 47 | O "ICPC 10, item 46" daqui ("necessidade ou conveniência temporária, ou atividade secundária ou acessória") **não existe**. O verdadeiro (que aparece certo na linha 4512 e na aula 24) fala do aluguel **vinculado a ativo complementar** (ex.: residências da fazenda para funcionários). | Trocar o item 46 pelo da linha 4512. O CPC 28, item 5, e o ICPC 10, item 47, conferem. |
| 5297 | Ponte da Reorganização Societária | Repete o erro do CPC 08: "custos de emissão de ações deduzidos de reservas de capital". | Trocar por "custos de emissão de ações em conta redutora do PL, destacada". |
| 5669 | Itens 38, 39 e 39A do CPC 18 | Os itens 38 e 39 conferem (cortados com "(...)"). O "39A" não está na transcrição. A regra (no balanço individual, a controladora continua reconhecendo prejuízo da controlada depois de zerar o investimento, com passivo) existe na aula 26, ligada à ICPC 09 e ao art. 248, mas não como "item 39A". | Manter 38 e 39; tirar o rótulo "39A" e citar a regra como da aula, **sem lastro de item** até conferir no CPC 18 e na ICPC 09 oficiais. |

## 2. O que foi apagado e não voltou

A tabela PPI × não PPI (itens 8 e 9 do CPC 28) e os casos peculiares de provisões (perdas operacionais futuras, contrato oneroso, reestruturação, lei "praticamente certa") voltaram reescritos e não entram aqui. Os headings que "sumiram" (Método de Aquisição, Aquisição Reversa, Data das Demonstrações, Devolução, Abatimento, Descontos etc.) voltaram com outro título e outro texto, com a mesma substância. Perdas reais:

| Onde estava (10/11) | O que se perdeu | Proposta |
| --- | --- | --- |
| CPC 47 (Receita) | 5 literais **corretos** da norma oficial: itens 73–77, 79 e 81 (alocação do preço); B29–B30; B34–B37 (principal × agente); 106–107 (ativo e passivo de contrato); 113. Mais 2 Lupas (alocação; principal ou agente?) e o aviso "Possível tensão com CPC 26". | Devolver os 5 literais (vêm do `git show 1384de6~1`) sob os headings novos equivalentes. As Lupas e o aviso voltam se você quiser. |
| CPC 47 | **Passivo de restituição** (venda com direito de devolução): a nota de hoje não tem mais o termo. | Devolver o parágrafo de 10/11. |
| CPC 47 | Tabela "Contraprestação esperada (−) valores de terceiros" e o bloco da contraprestação variável restrita ("altamente provável que não haja reversão significativa"). | O conceito voltou reescrito; conferir a redação contra o CPC 47 oficial (itens 47–58) na mesma passada dos literais. |
| AVP (CPC 12) | "IRPJ diferido, ativo ou passivo, não é passível de AVP" (com grifo) e a lista do que não sofre AVP (adiantamentos em bens e serviços; BNDES com taxa diferente da de mercado). | Devolver as 2 linhas. |
| Imobilizado: Reavaliação | Tabela de lançamentos (aumento em AAP; reversão; queda sem AAP, com AAP suficiente, maior que a AAP). | Devolver a tabela. |
| Reorganização societária | Voltou como tabela (arts. 220 a 234). Ficaram de fora: o parágrafo único do art. 222 (falência da sociedade transformada), a vedação de o sócio votar o laudo da própria sociedade e a distinção doutrinária fusão direta × indireta (com os benefícios fiscais). | Devolver essas 3 linhas, conferindo os artigos na Lei 6.404 do cofre. |
| DFC: método indireto | Esquema "(+) despesas sem efeito caixa / (−) receitas sem efeito caixa / origens e aplicações do FCO". | Devolver o esquema. |
| DVA | Lupa de prova (padrão de 1 prova) e 3 avisos (CMV líquido, tributos recuperáveis pelo valor devido, fechamento distribuição = valor a distribuir). | Devolver. |
| Operações com mercadorias | Sua nota "Continua em tópico consignação". | Devolver. |
| Em toda a nota | **29 grifos seus** (amarelo e `prova`) em trechos que saíram, ex.: "IRPJ diferido... não é passível de AVP", "controla o bem ou serviço antes da transferência", "Início: quando o ativo está disponível para uso", "o custo fixo por unidade não pode subir por baixo volume", "a mercadoria já foi entregue ao cliente". | Reaplicar onde o trecho voltar. |

## 3. Tabela dos 68 literais criados em 11/11

Nota = semelhança com a fonte (0–100), pior trecho do callout. "Não conferem" = trechos abaixo de 75. Linha = posição na nota hoje.

Proposta para os 40 que não conferem:
- **Lei 6.404 e CPC 47:** trocar pelo texto extraído por script da fonte oficial que já está no cofre.
- **Demais CPCs:** o melhor que o cofre tem é a transcrição das aulas. A regra 3 do CLAUDE.md pede fonte oficial, então a proposta é você baixar os PDFs oficiais (cpc.org.br) para a `inbox/` e eu extrair por script. Até lá, renomear o callout de "Texto literal" para "Resumo (sem conferência literal)", para não ficar com cara de lei.

| Linha | Callout "Texto literal" | Trechos | Não conferem | Pior nota | Fonte mais próxima no cofre | Proposta |
| --- | --- | --- | --- | --- | --- | --- |
| 1957 | CPC 47, itens 22 e 27 | 6 | 0 | 84 | CPC 47 oficial, aula 29 (Estratégia) | trocar pelo texto da fonte |
| 2120 | Art. 179, II da Lei 6.404/76 (LDI Contabilidade Aula 07, p. 51-53) | 2 | 0 | 88 | Lei 6.404 (Planalto) | trocar pelo texto da fonte |
| 2125 | CPC 26 (R1), item 56 (Classificação de Impostos Diferidos) | 1 | 1 | 68 | aula 23 (Estratégia) | trocar pelo texto da fonte |
| 2424 | CPC 01 (R1), itens 33, 44 e 50 (Fluxos de Caixa e Taxa no Valor em Uso) | 9 | 3 | 68 | aula 10 (Estratégia), aula 19 (Estratégia) | trocar pelo texto da fonte |
| 2435 | CPC 01 (R1), itens 104 e 124 (Alocação em UGCX e Vedação de Reversão de Goodwill) | 4 | 2 | 61 | CPC 32 oficial, aula 10 (Estratégia) | trocar pelo texto da fonte |
| 2719 | CPC 27, itens 20 e 20A | 2 | 1 | 57 | CPC 47 oficial, aula 9 (Estratégia) | trocar pelo texto da fonte |
| 2731 | CPC 27, item 22 | 3 | 1 | 62 | aula 9 (Estratégia) | trocar pelo texto da fonte |
| 2745 | CPC 27, itens 12 a 14 | 6 | 1 | 71 | aula 9 (Estratégia) | trocar pelo texto da fonte |
| 2899 | Lei 6.404/1976, art. 179, VI e art. 183, VII | 4 | 0 | 100 | Lei 6.404 (Planalto) | manter (confere) |
| 2905 | CPC 04 (R1), Itens 8, 48, 54, 57, 71 e 97 | 8 | 0 | 79 | aula 11 (Estratégia), aula 25 (Estratégia) | trocar pelo texto da fonte |
| 2964 | CPC 27, item 54 | 1 | 1 | 62 | aula 9 (Estratégia) | trocar pelo texto da fonte |
| 2971 | CPC 27, item 51 | 1 | 0 | 92 | aula 9 (Estratégia) | manter (confere) |
| 3026 | Lei 6.404/1976, art. 183, § 2º, "c" | 1 | 0 | 97 | Lei 6.404 (Planalto) | manter (confere) |
| 4038 | CPC 08 (R1), Itens 5 e 6 | 4 | 2 | 57 | Lei 6.404 (Planalto), aula 15 (Estratégia) | **erro (seção 1)** trocar pelo texto da fonte |
| 4095 | Lei 6.404/1976, art. 182, § 3º | 2 | 0 | 100 | Lei 6.404 (Planalto) | manter (confere) |
| 4152 | Lei 6.404/1976, arts. 30 e 182, § 5º | 7 | 0 | 95 | Lei 6.404 (Planalto), aula 15 (Estratégia) | manter (confere) |
| 4413 | CPC 25, itens 10, 14, 27 e 29 (Definições, Reconhecimento e Solidariedade) | 12 | 3 | 67 | aula 13 (Estratégia), aula 28 (Estratégia) | trocar pelo texto da fonte |
| 4427 | CPC 25, itens 36, 40 e 53-54 (Mensuração e Reembolso) | 6 | 0 | 88 | aula 13 (Estratégia), aula 24 (Estratégia) | trocar pelo texto da fonte |
| 4433 | CPC 25, Apêndice C (Exemplos 1, 6, 11 e 12 — Garantias, Reestruturação e Manutenção) | 7 | 2 | 66 | aula 13 (Estratégia) | trocar pelo texto da fonte |
| 4478 | CPC 28, item 5 | 3 | 0 | 100 | aula 24 (Estratégia) | manter (confere) |
| 4512 | ICPC 10, itens 46 e 47 | 4 | 0 | 82 | aula 24 (Estratégia) | trocar pelo texto da fonte |
| 4559 | CPC 28, itens 33 e 35 | 2 | 0 | 98 | aula 23 (Estratégia), aula 24 (Estratégia) | manter (confere) |
| 4599 | CPC 28, itens 61 e 63 | 2 | 1 | 57 | aula 24 (Estratégia) | trocar pelo texto da fonte |
| 5108 | CPC 15 (R1), itens 3 e B7 | 3 | 3 | 53 | CPC 47 oficial, aula 28 (Estratégia) | trocar pelo texto da fonte |
| 5136 | CPC 15 (R1), item 53 | 2 | 0 | 95 | aula 28 (Estratégia) | manter (confere) |
| 5148 | CPC 15 (R1), item 23 | 2 | 0 | 80 | aula 28 (Estratégia) | trocar pelo texto da fonte |
| 5200 | CPC 15 (R1), item 19 | 2 | 0 | 100 | aula 28 (Estratégia) | manter (confere) |
| 5235 | CPC 15 (R1), item 34 | 1 | 1 | 61 | aula 28 (Estratégia) | trocar pelo texto da fonte |
| 5247 | CPC 15 (R1), item 41 | 1 | 0 | 95 | aula 28 (Estratégia) | manter (confere) |
| 5426 | CPC 36 (R3), itens B86(c) e 22 | 2 | 0 | 99 | aula 27 (Estratégia) | manter (confere) |
| 5503 | Art. 183, III e IV da Lei 6.404/76 (CPC 18, p. 6) | 3 | 0 | 100 | Lei 6.404 (Planalto) | manter (confere) |
| 5508 | Art. 416 do Decreto nº 9.580/2018 - RIR (CPC 18, p. 8) | 1 | 0 | 100 | aula 26 (Estratégia) | manter (confere) |
| 5511 | Item B5.2.3 do CPC 48 - Instrumentos Financeiros (CPC 18, p. 37) | 2 | 0 | 100 | aula 26 (Estratégia) | manter (confere) |
| 5527 | Art. 243, §§ 1º, 4º e 5º da Lei 6.404/76 (CPC 18, p. 26, 47) | 3 | 0 | 100 | Lei 6.404 (Planalto), aula 26 (Estratégia) | manter (confere) |
| 5532 | Itens 5 e 6 do CPC 18 (R3) - Evidências de Influência Significativa (CPC 18, p. 47, 48) | 9 | 0 | 99 | aula 26 (Estratégia) | manter (confere) |
| 5562 | Art. 15, § 2º e Art. 243, § 2º da Lei 6.404/76 (CPC 18, p. 23, 25) | 2 | 0 | 98 | Lei 6.404 (Planalto), aula 26 (Estratégia) | manter (confere) |
| 5616 | Item 10 do CPC 18 (R3) - Definição do Método da Equivalência Patrimonial (CPC 18, p. 12, 50) | 4 | 0 | 100 | aula 26 (Estratégia) | manter (confere) |
| 5637 | Itens 20 e 22 do CPC 18 (R3) - Descontinuidade do MEP (CPC 18, p. 58, 59) | 5 | 2 | 71 | aula 26 (Estratégia) | trocar pelo texto da fonte |
| 5651 | Itens 33, 34, 35 e 36 do CPC 18 (R3) - Demonstrações Contábeis para MEP (CPC 18, p. 83, 84) | 4 | 2 | 68 | aula 26 (Estratégia), aula 27 (Estratégia) | **erro (seção 1)** trocar pelo texto da fonte |
| 5669 | Itens 38, 39 e 39A do CPC 18 (R3) - Prejuízos da Investida Além do Investimento (CPC 18, p. 85, | 5 | 2 | 55 | aula 26 (Estratégia) | **sem lastro (seção 1)** trocar pelo texto da fonte |
| 5722 | Art. 248, I da Lei 6.404/76 e Itens 28, 29 e 37 do CPC 18 (R3) - Lucros Não Realizados (CPC 18, | 5 | 1 | 62 | Lei 6.404 (Planalto), aula 26 (Estratégia) | trocar pelo texto da fonte |
| 5764 | Itens 10, 23 e 24 do CPC 18 (R3) c/c CPC 15 (R1) - Mais-Valia e Goodwill (CPC 18, p. 28, 30, 31 | 6 | 5 | 57 | aula 11 (Estratégia), aula 26 (Estratégia) | trocar pelo texto da fonte |
| 5899 | Lei 9.249/1995, art. 9º, caput e §§ 1º, 2º e 7º | 4 | 3 | 57 | aula 14 (Estratégia), aula 18 (Estratégia) | trocar pelo texto da fonte |
| 6179 | Arts. 175, 176 e 177 da Lei 6.404/76 (LDI Contabilidade Aula 07, p. 3-8) | 5 | 0 | 91 | Lei 6.404 (Planalto) | manter (confere) |
| 6360 | Art. 178 e Art. 179 da Lei 6.404/76 (LDI Contabilidade Aula 07, p. 21-59) | 11 | 0 | 88 | Lei 6.404 (Planalto) | trocar pelo texto da fonte |
| 6377 | CPC 28, item 5 e ICPC 10, itens 46 e 47 (Propriedade para Investimento × Imobilizado) | 7 | 1 | 54 | aula 24 (Estratégia) | **erro (seção 1)** trocar pelo texto da fonte |
| 6443 | Lei 6.404/1976, art. 180 | 1 | 0 | 100 | Lei 6.404 (Planalto) | manter (confere) |
| 6446 | CPC 26 (R1), Itens 69, 73 e 74 | 9 | 1 | 74 | aula 12 (Estratégia), aula 23 (Estratégia) | trocar pelo texto da fonte |
| 6653 | Arts. 187 e 189 da Lei 6.404/76 (LDI Contabilidade Aula 17, p. 6-7, 39-42) | 12 | 0 | 100 | Lei 6.404 (Planalto) | manter (confere) |
| 6667 | CPC 26 (R1), itens 82, 85, 87, 99 e 104 (DRE no CPC 26) | 7 | 0 | 77 | aula 17 (Estratégia), aula 23 (Estratégia) | trocar pelo texto da fonte |
| 6787 | Lei 6.404/1976, art. 188, II | 2 | 0 | 100 | Lei 6.404 (Planalto) | manter (confere) |
| 6791 | CPC 09 (R1), Itens 11, 14, 16 e 19 | 8 | 0 | 79 | aula 20 (Estratégia) | trocar pelo texto da fonte |
| 6890 | CPC 26 (R1), Itens 106 e 109 | 7 | 1 | 55 | aula 18 (Estratégia), aula 23 (Estratégia) | trocar pelo texto da fonte |
| 6959 | Lei 6.404/1976, art. 186 | 6 | 0 | 100 | Lei 6.404 (Planalto) | manter (confere) |
| 7057 | CPC 26 (R1), Itens 7, 10A, 10B e 82A | 8 | 2 | 72 | aula 18 (Estratégia), aula 23 (Estratégia) | trocar pelo texto da fonte |
| 7122 | Art. 176, IV, § 6º e Art. 188, I da Lei 6.404/76 (CPC 03, p. 3, 4) | 5 | 0 | 100 | Lei 6.404 (Planalto) | manter (confere) |
| 7132 | Itens 6, 7 e 8 do CPC 03 (R2) - Caixa e Equivalentes de Caixa (CPC 03, p. 6, 31) | 5 | 2 | 61 | aula 19 (Estratégia), aula 7 (Estratégia) | trocar pelo texto da fonte |
| 7144 | Itens 4 e 5 do CPC 03 (R2) - Benefícios da DFC (CPC 03, p. 21) | 4 | 0 | 100 | aula 19 (Estratégia) | manter (confere) |
| 7157 | Itens 22, 23 e 25 do CPC 03 (R2) - Base Líquida e Câmbio (CPC 03, p. 31, 32, 34) | 8 | 1 | 70 | aula 19 (Estratégia), aula 7 (Estratégia) | trocar pelo texto da fonte |
| 7173 | Itens 43 e 44 do CPC 03 (R2) - Transações que não envolvem Caixa (CPC 03, p. 34, 49) | 6 | 3 | 58 | aula 19 (Estratégia), aula 22 (Estratégia) | trocar pelo texto da fonte |
| 7239 | Itens 12, 14, 16 e 17 do CPC 03 (R2) - As Três Atividades (CPC 03, p. 22, 25, 26) | 9 | 2 | 61 | aula 19 (Estratégia) | trocar pelo texto da fonte |
| 7270 | Itens 31 a 34 do CPC 03 (R2) - Juros e Dividendos (CPC 03, p. 28, 29) | 5 | 1 | 73 | aula 19 (Estratégia) | trocar pelo texto da fonte |
| 7348 | Itens 18, 19 e 20 do CPC 03 (R2) - Métodos Direto e Indireto (CPC 03, p. 12, 18) | 8 | 4 | 62 | aula 19 (Estratégia), aula 20 (Estratégia) | trocar pelo texto da fonte |
| 7439 | CPC 16 (R1), item 6 | 3 | 0 | 100 | aula 24 (Estratégia) | manter (confere) |
| 7481 | CPC 16 (R1), itens 10 e 16 | 7 | 0 | 100 | aula 8 (Estratégia) | manter (confere) |
| 7507 | CPC 16 (R1), item 13 | 2 | 2 | 51 | aula 8 (Estratégia) | trocar pelo texto da fonte |
| 7541 | CPC 16 (R1), item 32 c/c Lei 6.404/1976, art. 183, § 4º | 4 | 0 | 98 | aula 33 (Estratégia), aula 8 (Estratégia) | manter (confere) |
| 7573 | CPC 16 (R1), item 33 | 1 | 0 | 82 | aula 8 (Estratégia) | trocar pelo texto da fonte |

Os 28 com "manter (confere)" batem com a fonte. Lembrete do método: semelhança alta não prova que está certo (troca de sujeito ainda pontua cerca de 70). Por isso os fatos de número e de competência dos 40 abaixo de 90 foram conferidos à mão contra a fonte mais próxima. Nos trechos conferidos, além dos 4 da seção 1, nenhum trocou número, prazo ou competência: o que muda é a redação. Isso não substitui a troca pelo texto oficial, porque a conferência foi feita contra a transcrição das aulas, e não contra o CPC.

## 4. Itens da `/aula` treinados desde 11/11

- 499 itens de Contabilidade Avançada entre 11/11 e 27/11, em 104 headings.
- Procurei os que tocam os pontos da seção 1: custos de emissão de ações (4 itens: "reduzem o PL, sem passar pela DRE", que está certo pela regra verdadeira); prêmio, deságio e custos de transação de debêntures (CPC 08, 18 itens, certos); prejuízo da coligada além do investimento ("para no zero, sem provisão", 4 itens, certo pelos itens 38 e 39); prejuízo da controlada ("reconhece tudo, com provisão no passivo", 1 item de 23/11, certo pela regra da aula 26); transferências da PPI (CPC 28, itens 60 a 63, 4 itens, certos); defasagem de datas do CPC 18 (nenhum item).
- **Nenhum gabarito foi montado sobre o texto falso.** Não há registro a corrigir em `Questoes/Aula/`, `Erradas/ERRO CONTABILIDADE AVANÇADA.md`, `Claude/` nem no Diario.

## 5. Notas menores do mesmo commit

| Nota | O que o commit fez | Conferência | Proposta |
| --- | --- | --- | --- |
| `P2 - Direito Tributário` | 2 literais e 1 callout de teses, 4 Lupas; apagou 2 linhas (um grifo virou grifo vermelho; a linha da base de cálculo do ITBI foi reescrita com a LC 227) | Art. 38 do CTN (LC 227): **100**. Teses dos Temas 1.124 e 796: **96**. Art. 82-A do CTN: confere. O pior trecho (81) é a Súmula Vinculante 41 parafraseada: a nota diz "A iluminação pública não pode ser remunerada mediante taxa"; o enunciado é "O serviço de iluminação pública não pode ser remunerado mediante taxa." | Trocar só a linha da SV 41 pelo enunciado. Resto mantém. |
| `P1 - Língua Portuguesa` | 11 literais "LDI …" e 10 Lupas, nada apagado | 1 confere (funções do SE, 100). Os outros 10 (pior trecho entre 56 e 77) são **condensações da aula do Estratégia**: trechos cortados e emendados, com a substância fiel ao material. Não achei regra trocada. | Renomear os 10 de "Texto literal" para "Resumo da aula (LDI, p. …)" ou trocar pelo trecho exato da aula, extraído por script. Sem erro de conteúdo. |
| `P1 - Macro Economia` | 2 Lupas; as 10 linhas "apagadas" são as mesmas linhas com grifo vermelho de erro acrescentado | Era o assunto do commit (absorver-pdf de Macro). Nada removido de fato. | Nada a fazer. |

## 6. Ordem sugerida (depois do seu "sim")

1. **Seção 1** (4 erros e a Ponte da linha 5297): edição pontual na nota.
2. **Seção 2**: devolver os 5 literais do CPC 47 e os trechos perdidos, tirados de `git show 1384de6~1:"MATERIAS/P2 - Contabilidade Avançada e de Custos.md"`, sob os headings atuais, e reaplicar os grifos.
3. **Seção 3**: trocar os literais da Lei 6.404 e do CPC 47 pelo texto extraído por script. Para os outros CPCs, decidir: baixar os PDFs oficiais para a `inbox/` (recomendado) ou renomear os callouts para "Resumo".
4. **Seção 5**: SV 41 no Tributário; rótulo dos 10 callouts de Português.

Nada foi gravado em `MATERIAS/`. Nada foi commitado.

## Reauditoria de Língua Portuguesa sem o HTML (27/11)

A comparação de antes contava o HTML dos grifos como texto. Foi refeita sem ele nos 11 callouts de `P1 - Língua Portuguesa`: o literal que ficou ("As funções do SE") e os 10 renomeados para "Resumo da aula", para ver se algum deles devia voltar a ser literal.

- **"As funções do SE"** (LDI Correlação Verbal e Vozes Verbais, p. 20): **100**. Continua literal.
- **Os 10 "Resumo da aula"**: o pior trecho fica entre 0 e 88 contra as aulas 2 (Ortografia e Acentuação), 5 (Pronomes) e 7 (Correlação Verbal e Vozes Verbais). Nenhum passou de 90 em todos os trechos. O que derruba a nota é sempre o mesmo: a aula cortada e emendada, com os exemplos e os comentários do professor tirados. Nada de grifo. O rótulo "Resumo da aula" está certo.
- **Conferência à mão** dos trechos mais baixos: as regras batem com as aulas. Os casos olhados foram porque × por que × por quê × porquê, onde × aonde, a × há, oxítonas e paroxítonas, hiato (exceções do NH e do ditongo decrescente; "creem", "voo"), hífen nos prefixos (iguais se repelem, "co-", dobra do S e do R), acentos diferenciais (pôde, pôr, têm/vêm), "se deverão exibir", pronome relativo com preposição, ênclise com corte do S ("alistamo-nos"), correlação "se estudasse, passaria" e "caso estude, passará", e os verbos que não aceitam passiva. Neste último, a nota resume a lista da aula (levar, ganhar, receber, tomar, aguentar, sofrer, pesar, ter de posse, haver impessoal) como "posse (ter), existência (haver) ou semântica passiva (levar, sofrer)": a substância é a mesma.
- **Nada a corrigir.** A nota não foi tocada nesta reauditoria.

## Reauditoria de Direito Tributário sem o HTML (27/11)

Refeita sem o HTML dos grifos nos 3 callouts que o `1384de6` pôs em `P2 - Direito Tributário`. O callout das teses não tem "Texto literal" no título, então foi comparado à parte.

| Linha | Callout | Pior trecho | Veredito |
| --- | --- | --- | --- |
| 749 | Art. 82-A do CTN (LC 227/2026) e Súmula Vinculante 41 | 94 | **confere.** O art. 82-A dá 100 em todos os trechos (CTN compilado e aula 01 da LC 227). A SV 41, já corrigida hoje, é "O serviço de iluminação pública não pode ser remunerado mediante taxa."; o 94 vem só do rótulo "Súmula Vinculante 41 do STF:". |
| 6637 | Art. 38 do CTN com redação da LC 227/2026 | 100 | **confere** (caput, §§ 1º a 4º, incisos I a IV). |
| 6648 | Teses dos Temas 1.124 e 796 do STF | 96 | **confere.** O texto das duas teses é idêntico ao das aulas (aula 01 da LC 227; aula 16, Impostos Municipais); o 96–98 vem dos rótulos "Tema … STF:". |

- **Nada a corrigir** no que veio de 11/11. A nota não foi tocada nesta reauditoria.
- **Fora do escopo, achado na mesma rodada:** dos 192 callouts "Texto literal" da nota, **12 de outros commits** têm trechos abaixo de 90 (CF arts. 149, 159 e ADCT 76; CTN arts. 184–191-A; LC 123 arts. 17, 18, 68–73-A; Res. CGSN 140 arts. 22, 81 e 84; LEF arts. 12–15; Tema 390). Não foram conferidos. Podem ser só corte "(...)" ou falta da fonte no corpus, como aconteceu na Reforma.

### Os 12 literais de outros commits em Direito Tributário (27/11)

Cada trecho abaixo de 90 foi alinhado com a fonte do cofre e conferido à mão.

| Linha | Callout | Commit | Pior | Veredito |
| --- | --- | --- | --- | --- |
| 561 | CF, art. 149, caput e §§ 1º a 4º | `faf8929` (28/09) | 76 | **confere.** Só a nota editorial "(* NE do Senado… EC nº 103/2019)" fica abaixo. |
| 2735 | CTN, arts. 184, 186, 187 e 191-A | `92f16b0` (19/09) | 82 | **confere.** O CTN compilado intercala "(Incluído pela Lcp nº 118, de 2005)" entre os incisos, e a nota não traz essas anotações. |
| 3462 | CF, art. 159, I, "a" a "f" | `4276d32` (25/09) | 88 | **confere.** É um corte de trecho na alínea "f" (1% ao FPM no primeiro decêndio de setembro). |
| 3505 | CF, art. 159, caput, III e §§ 1º a 4º | `faf8929` (28/09) | 55 | **confere.** Só a nota "(Os incisos I e II não aparecem nesta citação…)". |
| 3568 | ADCT, art. 76 | `faf8929` (28/09) | 64 | **confere.** Só a nota "(* NE do Senado… ADI nº 2.031)". |
| 4523 | Res. CGSN 140, art. 22, §§ 1º a 5º | `9916197` (20/09) | 79 | **erro.** O **§ 3º está truncado e emendado**. A nota diz: "para efeito de determinação da alíquota nos 11 (onze) meses meses anteriores ao do período de apuração, multiplicada por 12 (doze)". A resolução diz: "nos 11 (onze) meses **posteriores ao do início de atividade**, o sujeito passivo utilizará a **média aritmética** da receita bruta total auferida nos meses anteriores ao do período de apuração, multiplicada por 12 (doze)." Some a regra da média aritmética, e o "meses meses" denuncia o corte. Não achei esse texto em log, caderno de erros nem `Claude/`. |
| 4628 | LC 123, art. 18, §§ 5º-B a 5º-M | `7b7b6d0` (04/10) | 85 | **confere.** É um trecho curto ("XVI - fisioterapia"), idêntico ao `Lcp 123.md`. |
| 4969 | LC 123, art. 17 | `7b7b6d0` (04/10) | 58 | **confere.** Só as notas "(Alínea b do inciso X, itens vigentes)" e "(Alínea c…)"; as listas batem. |
| 5514 | LC 123, arts. 68, 70, 71, 73 e 73-A | `7b7b6d0` (04/10) | 89 | **confere.** É o corte junto do título "CAPÍTULO XII". |
| 5707 | Res. CGSN 140, arts. 81 e 84 | `9916197` (20/09) | 0 | **confere.** "II - obrigatoriamente, quando:" é curto demais para o índice; alinhado, dá 100. |
| 7293 | LEF, arts. 12 a 15 | `61932b1` (15/11) | 83 | **erro de corte.** No art. 14, a nota traz "com a ordem de registro: I -…", e a lei (`L6830.md`) diz "com a ordem de registro **de que trata o artigo 7º, inciso IV**:". Falta a remissão ao art. 7º, IV, sem "(...)" marcando o corte. |
| 7322 | Tese do Tema 390 (RE 636.562) | `61932b1` (15/11) | 78 | **confere com a aula.** O PDF da aula embaralha a tese (pula de "Lei de Execução" para "Após o decurso"), mas o texto da nota (natureza processual do prazo de 1 ano; depois, 5 anos de prescrição automaticamente) é o da tese. O cofre não tem o acórdão. |

**Proposta (aplicada em 27/11, sem commit; os 2 trechos têm aviso "⚠️ Corrigido na auditoria de 27/11"; `checar-markdown` e `checar-pontes` OK):**
- **Res. CGSN 140, art. 22, § 3º** (linha 4528): trocar pelo texto da `Resolucao_CGSN_1col.docx_588c13.md`, extraído por script, com aviso.
- **LEF, art. 14** (linha 7298): repor "de que trata o artigo 7º, inciso IV" pelo `L6830.md`.
- Os outros 10 não precisam de mudança.

## Reauditoria da LTE do RS sem o HTML (27/11)

Em `Detalhes/SEFAZ RS/P2 - Legislação Tributária Estadual (RS).md`, os commits de 11/11 (`1384de6` e `b39a027`) **não reescreveram texto nenhum**. Pelo diff, eles fizeram duas coisas:
- puseram **grifos vermelhos** (`<mark style="background:rgba(255,0,0,0.25)">`) em trechos que já existiam: CF, art. 155, § 2º, VI; Lei 13.036/08, art. 3º (no resumo e no literal); LC 87/96, art. 32-A, § 1º (citado numa Ponte); 2 bullets de jurisprudência (ADI 6.152 e isenção de veículos para PcD); Lei 6.537/73, art. 13 (no resumo e no literal);
- embutiram o mapa mental da Lei 13.036/08.

Sem o HTML, os trechos mexidos em 11/11 dão:

| Callout | Trecho de 11/11 | Nota |
| --- | --- | --- |
| CF/88, art. 155, § 2º (Planalto) | inciso VI | 100 |
| Lei 13.036/08, arts. 1º a 6º | art. 3º | 100 (callout inteiro 100) |
| Lei 6.537/73, arts. 13 a 15 | art. 13 | 100 |
| Ponte do art. 32-A (LC 87/96, § 1º, I e II) | § 1º | 92 contra a aula 15; 88 contra o `LC87_Kandir_2col` (texto em 2 colunas) |

- **Nada a corrigir.** O único defeito é estético: na linha da ADI 6.152, ficou um grifo dentro de outro (`<mark style=…><mark>convênio</mark></mark>`). A nota não foi tocada nesta reauditoria.
- **Fora do escopo:** a nota tem **139** callouts "Texto literal", e **95** têm algum trecho abaixo de 90 (905 de 4.389 trechos). Em **61** deles o script não acha nenhuma sequência de 4 palavras no corpus, o que indica fonte fora do `.vault-meta/pdf-md/` ou extraída num formato que não casa (RICMS, decretos, IN RE), e não paráfrase. Nenhuma auditoria cobriu essa nota até hoje.

## Contabilidade Geral (27/11)

`P1 - Contabilidade Geral.md` **não tem nada a reauditar**. Nenhum commit de 11/11 (`1384de6`, `b39a027`) mexeu nela: a última alteração é de 09/11 (`0463a40`). A nota tem 493 linhas e **nenhum** callout "Texto literal". Os 15 callouts dela são 12 "Prova anterior", 1 aviso de fronteira da captura, 1 "Como preencher" e 1 aviso de que a nota é a superfície da Prova I.

## Auditoria (27/11)

Em `P1 - Auditoria.md`, **nenhum commit de 11/11 mexeu na nota**. O único toque perto dessa data é de 12/11 (`26fe6a4`): um grifo vermelho em "objetivo da auditoria em si", fora de callout literal. Mesmo assim, os **34** callouts "Texto literal" foram comparados sem o HTML e sem as anotações de redação, cortados nos "(...)" e conferidos por substring:

- **31 conferem.** Os trechos abaixo de 90 que restam são títulos em negrito de uma linha ("**Abstenção de opinião**", "**Assinatura do auditor**"), que dão 100 por substring; o carimbo de data do PDF do TEC no meio da frase (NBC TA 700, item 33: 95; NBC TA 705, título: 86); e a nota editorial do callout dos acórdãos ("O '171' antes de 'margem' é ruído do PDF").
- **3 sem fonte no cofre**, todos citados de **comentário do TEC**, que não está em `.vault-meta/pdf-md/` nem nas entradas do `ERRO AUDITORIA` (elas guardam só a questão):

| Linha | Callout | Commit |
| --- | --- | --- |
| 311 | NBC TA 330, procedimentos de encerramento (comentário do TEC, #3952163) | `e69f52b` (07/10) |
| 1738 | NBC TA 265, definição, A5 e A7 (comentário do TEC, #2893655) | `e69f52b` (07/10) |
| 1804 | NBC TA 570, eventos ou condições (comentário do TEC, #1806342) | `e69f52b` (07/10) |

- **Nada a corrigir.** A nota não foi tocada. Para conferir os 3, falta o texto oficial das NBC TA 265, 330 e 570 (CFC), que o próprio `ERRO AUDITORIA` (linha 20) já registra como "ainda fora do cofre".

## Estatística (27/11)

- **`P2 - Estatística Aplicada.md`:** não tem nada a reauditar. Nenhum commit de 11/11 mexeu nela (a última alteração é de 24/10), e ela não tem callout "Texto literal".
- **`P1 - Estatística.md`:** nenhum commit de 11/11 mexeu nela; as alterações mais próximas são de 12/11 em diante. A nota tem **2** callouts "Texto literal da fonte", os dois de 12/11 (`26fe6a4`):

| Linha | Callout | Sem o HTML | Veredito |
| --- | --- | --- | --- |
| 189 | propriedades do somatório e desvios (aula 2, Médias, p. 12–16 e 34–36) | 0 em todos os trechos | **não é literal.** É resumo em LaTeX com dedução própria (derivada de $f(a)$, $f''(a) = 2n$). A matemática está certa: as quatro propriedades do somatório e o mínimo de $\sum (x_i - a)^2$ em $a = \bar{x}$. |
| 307 | hipóteses de Czuber, King e amplitudes não constantes (aula 4, Moda) | 0 em todos os trechos | **não é literal.** É resumo com fórmulas. Confere em substância: as fórmulas de Czuber e King (em King, $f_{post}$ no numerador) e a troca das frequências pela densidade $d_i = f_i / h_i$ quando as amplitudes diferem, como a aula 4 faz nos exercícios ("a classe modal será dada pela classe com maior densidade de frequência"). |

- **Aplicado em 27/11 (sem commit):** os 2 passaram de "Texto literal da fonte" a "Resumo da aula", como em Língua Portuguesa. O conteúdo não mudou.

## CASP (27/11)

Em `P2 - CASP.md`, **nenhum commit de 11/11 mexeu na nota** (não há commit dela entre 10 e 13/11). Mesmo assim, os **56** callouts "Texto literal" foram comparados sem o HTML e sem as anotações, cortados nos "(...)" e conferidos por substring. O corpus foi o `.vault-meta/pdf-md/` (MCASP 11ª ed., NBC TSP, aulas) mais o bizu do Guruja da `inbox/` e o `ERRO CASP`, que vários callouts citam.

- **Primeira passada:** 15 callouts com trechos abaixo de 90. Na conferência, quase tudo eram tabelas que a nota transcreve de **imagem** (quadros do bizu e do MCASP), que o PDF do MCASP 11ª ed. traz em duas colunas embaralhadas, e notas editoriais ("Códigos conferidos no PDF a 150 dpi", "No bizu o último item aparece como 'ei.'").
- **Conferido à mão contra o MCASP 11ª ed. (2025):**
  - os grupos do PCASP (classes 1 a 8, inclusive 5.3/6.3 Restos a Pagar, 7.5/8.5 Consórcios Públicos e a ausência de 4.7, 4.8, 7.7 e 8.7);
  - os 15 códigos das 4 equações de conferência (6.2.2.1.3.0x, 6.3.1.x, 6.3.2.x, 5.2.2.x, 6.2.2.x, 8.2.1.1.1);
  - o quadro de restos a pagar ("Saldo a Pagar", "Liquidados", "Pagos": 94–96);
  - a Reserva do RPPS (códigos 997 e 999);
  - o quadro dos regimes (receita por arrecadação, despesa por empenho, art. 35 da Lei 4.320; VPA e VPD por competência).
  Tudo bate.
- **Diferenças menores, sem mudar regra:**
  - nas equações, dois nomes de conta estão abreviados em relação ao MCASP 11ª ed.: "Crédito Empenhado Liquidado" (o MCASP diz "Crédito Empenhado Liquidado **a Pagar**") e "Disponibilidade por Destinação de Recursos" (o MCASP diz "… **a Utilizar**"). A nota transcreve o quadro do bizu, que não diz a edição;
  - no "o que não é parte relacionada" (NBC TSP 22, linha 1649, 87 contra a aula 16), falta, sem "(...)", o trecho "apesar de eles restringirem a liberdade de ação da entidade ou participarem no processo de tomada de decisão" e a marca "(b)".
- **Nada a corrigir** no que diz a regra. **Aplicado em 27/11 (sem commit):** os dois nomes de conta ganharam o complemento do MCASP 11ª ed. ("a Pagar" e "a Utilizar"), e o trecho da NBC TSP 22 foi trocado pela transcrição inteira da aula 16 (com o parêntese e as marcas a) e b)), com aviso. `checar-markdown` e `checar-pontes` OK.
