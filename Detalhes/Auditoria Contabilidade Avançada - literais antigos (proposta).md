---
tipo: auditoria
data: 2026-11-27
nota: "[[P2 - Contabilidade Avançada e de Custos]]"
status: aplicada em 27/11 (itens 1 a 7 e 9 da proposta), sem commit
---

# Auditoria dos literais antigos em Contabilidade Avançada (fora do commit 1384de6)

> [!success] Aplicado em 27/11 (sem commit)
> Backup de antes: scratchpad da sessão (`backup/`); o estado de antes de tudo é o último commit mais as correções da auditoria de 11/11. Script: `apply.py` (extrai da Lei 6.404 Planalto vigente e das aulas 21, 23 e 31).
> - **Lei 6.404, arts. 184, II e 55, § 4º:** texto do Planalto, com aviso; os trechos do CPC 08 viraram 2 callouts "Resumo (sem conferência literal)". No `ERRO CONTABILIDADE AVANÇADA`, os 2 callouts "📜 Texto literal" foram trocados pelo texto da lei, e a explicação de 19/11 passou a dizer "condições previstas no título".
> - **CPC 26:** cada um dos 3 callouts virou um literal com o que a aula 23 transcreve com número (32, 33, 36; 66, 69, 74, 75; 82, 99, 102, 103, 104) e um resumo com o resto (9, 15, 16, 19, 40A; 56, 73; 87). O 69(d) ficou sem o "incondicional", também no bullet fora do callout; o 36(b) ganhou o "inteiramente".
> - **CPC 12:** literal com os itens 1, 7, 8, 10 e 21 da aula 31 (o 21 diz "datas originais"); o alcance e a taxa antes dos impostos viraram resumo sem número de item, com a frase da aula.
> - **750/93, art. 3º:** V revogado, VI Competência, VII Prudência.
> - **ITG 2000, 36–38:** virou resumo, com o item 36 e os elementos mínimos da aula 05; saiu o "mensalmente".
> - **CPC 00, ITG 2000 31–35, CPC 48 e CPC 29:** renomeados para "Resumo (sem conferência literal)", com aviso (no CPC 48, sobre o número B3.2.16; no CPC 29, sobre "baixa" × "venda").
> - Os grifos dos trechos trocados foram reaplicados onde a frase continua; o do item 104 foi ajustado a "divulgar informação adicional sobre a natureza das despesas" (a transcrição diz "devem").
> - **Checagens:** `checar-markdown` OK na nota e no ERRO; `checar-pontes` OK.
> - **Reauditoria da nota inteira sem HTML (item 9):** dos 98 callouts "Texto literal" que ficaram, os trechos abaixo de 90 são só avisos da auditoria e notas editoriais, com 2 exceções já conhecidas da auditoria de 11/11 e não mexidas aqui: o ICPC 10, item 47 (73, corte "(...)") e o CPC 18, item 38 (76, corte "(...)").

Continua a [[Auditoria Contabilidade Avançada 11-11 (proposta)]]. Lá ficaram 26 callouts "Texto literal" de **outros commits** com trechos abaixo de 90. Aqui eles foram conferidos, e a nota inteira passou de novo pelo script.

## Método

- Extraí os **105** callouts `[!quote] Texto literal…` da nota (versão em disco de 27/11, com as correções da auditoria anterior).
- Cada callout foi quebrado em trechos de até ~200 caracteres, com o texto normalizado (sem acento, sem markdown, sem HTML). Cada trecho foi comparado por rapidfuzz `partial_ratio` com **todo** o `.vault-meta/pdf-md/` (390 arquivos), inclusive `instrucao_normativa_1234_rfb_2012.md` e `capitulo-xiii-irpj-lucro-presumido-2019.md`. Os trechos abaixo de 90 foram alinhados de novo contra os arquivos de Contabilidade e de lei, e conferidos à mão.
- A origem de cada callout veio do `git blame` (cabeçalho e linhas fracas).
- Os scripts estão no scratchpad desta sessão: `compare.py` e `show.py`.

> [!warning] Por que a lista de 26 encolheu
> A rodada anterior contava os **grifos** como texto: `<mark style="background:#fff88f">` virava "mark style background fff88f" depois de normalizado, e isso derrubava a nota de todo trecho grifado. Quando o HTML sai antes da comparação, **9 dos 26** passam de 90 (Congresso de 1924, CPC 32 itens 5/7, IN RFB arts. 2º/3º e 13/14, P&R IRPJ, os 4 do CPC 31, TEC/Eliseu Martins). Os 11 literais da Lei 6.404 de 04/10 (arts. 182 e 189 a 202), que também caíam por esse motivo, dão 100.
> Isso afeta também a **reauditoria final da auditoria de 11/11**. Quando ela diz que um callout de 11/11 grifado ficou abaixo de 90, pode ser só o grifo. Nenhuma correção daquela auditoria foi feita por esse motivo, mas convém rodar a reauditoria de novo sem o HTML.

## Resultado

Dos **17** callouts fora do `1384de6` que continuam abaixo de 90 sem o HTML:

- **5 conferem.** O que fica abaixo de 90 é só uma nota editorial do próprio callout, como "(o item 26 continua…)" ou "(a anotação do inciso V está cortada…)".
- **4 sem fonte oficial no cofre.** A substância confere com a aula ou o curso. A redação não tem como ser conferida, porque o cofre só tem a aula, que resume.
- **5 com erro.** Têm número, palavra ou redação errados, e em 3 deles a fonte oficial está no cofre.
- **3 paráfrases** do CPC 26: a aula 23 transcreve a Rev. 23 com o número dos itens, e a nota diz a mesma coisa com outras palavras.

Origem: commit `b39a027` (11/11, tarde, "nota expandida: aspectos introdutórios, CPC 00, princípios e escrituração"), com 12 dos 17; `00e6b7c` (05/11), com 3; `79d516d` (24/10) e `5d27840` (04/10), com 1 cada. Nenhum vem do `1384de6`.

## Tabela por callout

Linha = posição na nota hoje. Nota = pior trecho (0–100) depois de tirar o HTML.

| Linha | Callout | Commit | Nota | Veredito | O que há |
| --- | --- | --- | --- | --- | --- |
| 595 | Resolução CFC 750/93 c/ 1.282/10, arts. 3º a 10 | b39a027 (11/11) | 84 | **erro** | A numeração do art. 3º está trocada. Na redação da 1.282/10, o inciso **V** (Atualização Monetária) está **revogado**, a Competência é o **VI** e a Prudência é o **VII**. A nota põe "V – Competência; VI – Prudência". Os arts. 4º a 10 conferem com a aula 21. |
| 1222 | ITG 2000 (R1), itens 36 a 38 (balancete) | b39a027 | 67 | **erro** | O "item 38" ("levantado, no mínimo, mensalmente") **não tem lastro**: a aula 05 diz que o balancete **não é obrigatório** e que "recomenda-se" fazê-lo todo mês. O "item 37" é a lista de **elementos mínimos**, que na aula vem sem número e mais completa (são 6 alíneas, e o balancete para fins externos leva também a assinatura e o CRC do contabilista). O item 36 confere em substância. |
| 1493 | CPC 12, itens 1, 2, 7, 8, 10, 21 e 26 | b39a027 / ad17172 | 63 | **erro** | A aula 31 transcreve o CPC 12. O **item 7** da nota ("reside na identificação do momento… (a) reconhecimento inicial; ou (b) mensuração subsequente") **não é o item 7**, que trata das diretrizes gerais e das metas, não da enumeração de ativos. O **item 8** ("tempestividade, custo/benefício…") também **não confere**: o 8 fala do valor do dinheiro no tempo e das incertezas. O **item 2** da nota não confere com o 2 transcrito (valor preditivo, correção de julgamentos). Os itens 1, 10 e 21 conferem em substância. A regra do "26" (taxa **antes dos impostos**) está certa, mas a aula a dá como texto sem número. |
| 3150 | CPC 08, itens 5 e 12 c/ Lei 6.404, art. 184, II | b39a027 / ad17172 | 64 | **erro** | O **art. 184, II** não é o da lei. A nota diz "os **recursos** em moeda estrangeira com **paridade estabelecida pelo órgão competente**"; a Lei 6.404 (Planalto) diz "as **obrigações** em moeda estrangeira, com **cláusula de paridade cambial**, serão convertidas em moeda nacional à taxa de câmbio em vigor na data do balanço". A mesma redação errada foi copiada para o `ERRO CONTABILIDADE AVANÇADA` (questão de câmbio FCC SEF-SC, cujo gabarito está certo). O CPC 08, itens 5 e 12, fica **sem fonte oficial**, com substância de acordo com as aulas 14 e 17. |
| 3265 | Lei 6.404, art. 55, § 4º c/ CPC 08, itens 5, 8 e 14 | b39a027 | 57 | **erro** | O **art. 55, § 4º** foi reescrito. A lei diz: "A companhia poderá emitir debêntures cujo vencimento somente ocorra nos casos de inadimplência da obrigação de pagar juros e dissolução da companhia, ou de outras condições previstas no título." A nota diz "A debênture poderá ser emitida sem vencimento fixado, caso em que o seu resgate só se tornará exigível… previstas na **escritura de emissão**". A substância está certa, mas a lei diz "no **título**". A redação foi copiada para o `ERRO CONTABILIDADE AVANÇADA` (19/11). Os itens do CPC 08 ficam **sem fonte oficial**. |
| 6073 | CPC 26 (R1), itens 9, 15, 16, 19, 32, 33, 36 e 40A | b39a027 | 61 | **paráfrase + 1 erro de detalhe** | Item 36(b): a aula 23 traz "o fato de que não são **inteiramente** comparáveis"; a nota tira o "inteiramente", e a FCC cobra esse advérbio (há questão no `ERRO CONTABILIDADE GERAL`). Item 15: "devem **representar** apropriadamente a posição **financeira e patrimonial**", e a nota diz "apresentar" e "patrimonial e financeira". Os itens 16, 19 e 40A são paráfrase, sem o texto do item na aula. |
| 6118 | CPC 26 (R1), itens 56, 66, 69, 73, 74 e 75 | b39a027 / bd4f57d | 76 | **erro (vigência)** | O **item 69(d)** diz "não tem o direito **incondicional**". A **Revisão de Pronunciamentos Técnicos nº 23** (transcrita na aula 23) **tirou o "incondicional"**: "não tem o direito na data do balanço de diferir a liquidação…". O mesmo erro aparece fora do callout, na **linha 6111** (o bullet (d) da lista do passivo circulante). A linha 6464 já está certa. Os itens 74 e 75 são paráfrase da Rev. 23 (ela diz "descumprir um covenant… ao término ou antes do término do período de reporte" e "dilação de prazo"). O item 73 não está na aula: sem fonte. |
| 6148 | CPC 26 (R1), itens 82, 87, 99, 102, 103 e 104 | b39a027 / 57903d3 | 77 | **paráfrase** | A aula 23 transcreve o item 82: "(b) custos de **financiamento**" (a nota diz "custos financeiros"), e o "resultado líquido do período" é a alínea **(f)(vi)**, não a (f). O item 103 diz "custo dos produtos e serviços vendidos", e a nota diz "custo das vendas". O item 87 tem a ordem das demonstrações trocada. Nenhum número, prazo ou competência está errado. |
| 237 | CPC 00 (R2), SP1.1 e SP1.2 | b39a027 | 79 | **sem fonte oficial** | A aula 22 parafraseia o SP1.2 ("não é um pronunciamento propriamente dito e não se sobrepõe…"). A substância confere. |
| 723 | ITG 2000 (R1), itens 31 a 35 | b39a027 | 86 | **sem fonte oficial** | Só o item 32 ficou abaixo de 90: a aula 04 diz "em qualquer das formas citadas acima"; a nota, "em qualquer das modalidades mencionadas no item 31". A substância confere. |
| 3218 | CPC 48, itens 3.2.4 e B3.2.16 | b39a027 | 58 | **sem fonte no cofre** | O cofre não tem o CPC 48 oficial e a aula 32 não traz essa lista. **Desconfiança sobre o número** (de memória, sem lastro no cofre): na IFRS 9, a lista de exemplos de retenção de riscos e benefícios é o B3.2.5, não o B3.2.16. A alínea (d) (desconto com direito de regresso) também precisa ser conferida no CPC 48. |
| 5000 | CPC 29, itens 10, 12, 13, 25 e 30 | b39a027 | 56 | **sem fonte oficial** | Só o item 30 ficou abaixo de 90. A aula 33 dá a regra em comentário de professor, não como texto do item: a presunção só pode ser refutada no reconhecimento inicial, e quem mediu a valor justo continua assim "até a sua **venda**". A nota diz "até a sua **baixa**", detalhe a conferir no CPC 29 oficial. Os itens 10, 12, 13 e 25 conferem. |
| 3389 | CPC 32, itens 15 a 26(b) | 00e6b7c (05/11) | 64 | **confere** | Só a nota editorial "(o item 26 continua…)" fica abaixo de 90. Os itens dão 88–100 contra o `CPC_32_rev_12.md`; o 88 é um grifo cortando a frase. |
| 3518 | P&R IRPJ 2019, cap. XIII, pergs. 014 a 019 | 00e6b7c | 62 | **confere** | Só a nota "(a perg. 014 continua…)". O resto dá 100 contra o `capitulo-xiii-irpj-lucro-presumido-2019.md`. |
| 3615 | IN RFB 1.234/2012, art. 9º | 00e6b7c | 63 | **confere** | Só a nota "(a anotação do inciso V está cortada…)". O resto confere com a `instrucao_normativa_1234_rfb_2012.md`. |
| 8184 | CPC 16, item 13 (caderno de custeio) | 79d516d (24/10) | 62 | **confere** | Só a nota "(O negrito é o grifo do PDF…)". |
| 3998 | Lei 6.404, art. 195-A | 5d27840 (04/10) | 80 | **confere** | É um corte de trecho no meio de "art. 202 desta Lei). (Incluído pela Lei nº 11.638, de 2007)". Contra a Planalto consolidada dá 100. |

**Da lista dos 26 que passam de 90 sem o HTML (confere):** Resolução do 1º Congresso (93), CPC 32 itens 5/7 (96), 27–82 e 47/49 (100), P&R pergs. 002–010, 021–023 e 029 (100), IN RFB arts. 2º/3º (93) e 13/14 (100), CPC 31 itens 1, 2/5A, 6–8 e 32 (100), CPC 29 itens 1–3 e 5–5C (99–100), TEC/Eliseu Martins (92, 100, 100).

## Treino afetado

Procurei as redações erradas nos logs da `/aula` (`Questoes/Aula/`), nos `ERRO *.md` e em `Claude/`. Nenhum gabarito se apoiou no detalhe errado:

- **Art. 55, § 4º:** 4 itens de "debênture perpétua" (19, 20 e 22/11). Todos cobraram a substância ("resgate só por falta de juros, dissolução ou condição"), que está certa. O conceito do log diz "condição **da escritura**", e a lei diz "**do título**". A redação errada está na explicação da entrada de 19/11 do `ERRO CONTABILIDADE AVANÇADA`.
- **Art. 184, II:** 1 questão de câmbio (FCC SEF-SC). O gabarito está certo; a redação errada está no callout "📜 Texto literal" da entrada.
- **CPC 26, 69(d) "incondicional", 36(b), balancete mensal, 750/93, CPC 12 itens 7/8:** nenhum item encontrado.

## Proposta (aguarda o seu "sim")

1. **Lei 6.404, arts. 55, § 4º e 184, II** (linhas 3152 e 3266): trocar pelo texto da `Lei 6.404-1976 S.A. (Planalto, vigente).md`, extraído por script, e dizer "previstas no título". Fazer a mesma troca nos 2 callouts do `ERRO CONTABILIDADE AVANÇADA` (19/11, debênture perpétua; questão de câmbio SEF-SC). Os trechos do CPC 08 desses dois callouts viram "Resumo (sem conferência literal)".
2. **CPC 26, item 69(d)** (linhas 6121 e 6111): tirar o "incondicional", com o texto da Rev. 23 tirado da aula 23 por script. Pôr um aviso curto de que a Rev. 23 tirou a palavra, porque é pegadinha possível.
3. **CPC 26, itens 15 e 36(b)** (linha 6073–6080): trocar pela transcrição da aula 23 ("representar… posição financeira e patrimonial"; "não são **inteiramente** comparáveis"). Os outros itens dos 3 callouts do CPC 26 (6073, 6118, 6148): trocar pelo texto da aula 23 onde ela transcreve o item com número (69, 74, 75, 82, 87, 99, 102–104). Onde ela não transcreve (16, 19, 40A, 73), renomear para "Resumo (sem conferência literal)".
4. **CPC 12** (linha 1493): trocar os itens 1, 7, 8 e 21 pela transcrição da aula 31. Os itens 2 e 26, e o 10 se não houver texto exato, viram resumo. A regra "taxa antes dos impostos" continua, sem número de item.
5. **Resolução 750/93, art. 3º** (linha 596): corrigir a numeração ("V – (revogado); VI – o da Competência; VII – o da Prudência"), pela transcrição da aula 21.
6. **ITG 2000, itens 36–38** (linha 1222): ficam o 36 e a lista de elementos mínimos da aula 05, sem número de item, como resumo. Sai o "levantado, no mínimo, mensalmente" como norma; se quiser, ele volta numa Lupa: "não é obrigatório; recomenda-se mensal (aula 05)".
7. **Sem fonte oficial** (CPC 00 SP1.2, ITG 2000 item 32, CPC 48 B3.2.16, CPC 29 item 30): renomear para "Resumo (sem conferência literal)", como foi feito com os 32 de 11/11. No CPC 48, pôr aviso sobre o número B3.2.16 (provavelmente B3.2.5). No CPC 29, sobre "baixa" × "venda". Para fechar de vez, baixe os PDFs oficiais (CPC 00, 08, 12, 26, 29, 48 e ITG 2000, em cpc.org.br e cfc.org.br) para a `inbox/`, e eu extraio por script.
8. **Os 5 que conferem** e os 9 da lista que passaram de 90: não mexer.
9. **Reauditoria de 11/11:** rodar de novo sem o HTML, para ver se algum callout de 11/11 caiu só por causa de grifo.
