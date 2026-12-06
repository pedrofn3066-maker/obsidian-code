---
tipo: auditoria
data: 2026-11-27
nota: "[[P2 - Legislação Tributária Estadual (RS)]]"
status: aplicada em 27/11, sem commit
---

# Auditoria dos literais da LTE do RS

> [!success] Aplicado em 27/11 (sem commit)
> - **CE-RS:** art. 145, § 7º, II, "a" ("excluídos os semielaborados") e "d" ("microempresas e microprodutores"), e art. 67, § 2º ("tratam"), com o texto extraído do PDF da `inbox/` e um aviso. O **quadro da não incidência** (§ 7º, II), fora do callout, repetia as duas trocas e também foi corrigido. Na alínea "a", ele agora diz que os semielaborados **não** entram na não incidência.
> - **LC 192, art. 2º:** aviso de que a redação da LC 227/2026 (incisos I e II e §§ 1º a 3º) está sem conferência literal.
> - **ADI 6.152:** saiu o grifo de dentro.
> - `checar-markdown` e `checar-pontes` OK. Backup de antes: scratchpad da sessão (`backup/lte-antes.md`).

Primeira auditoria dos callouts "Texto literal" de `Detalhes/SEFAZ RS/P2 - Legislação Tributária Estadual (RS).md`. Ela começou na reauditoria de 11/11 (seção "Reauditoria da LTE do RS sem o HTML" da [[Auditoria Contabilidade Avançada 11-11 (proposta)]]). Ali, **95 dos 139** callouts tinham trechos abaixo de 90.

## Método

Foi o mesmo das outras auditorias (rapidfuzz, texto normalizado, trechos de até ~200 caracteres). Fontes: as leis e os decretos do RS em `.vault-meta/pdf-md/` (portal da Receita e `LEIN…doc`), a CF, a LC 87, a LC 24 e o CTN. Quatro ajustes foram necessários porque o resultado bruto estava cheio de falsos alarmes:

1. **Tirar o HTML dos grifos**, como nas outras reauditorias.
2. **Tirar as anotações de redação.** A nota abrevia "(Redação Lei 10.908/96)", e a fonte traz "(Redação dada pelo art. 1° da Lei 10.908, de 30/12/96. (DOE…) - Efeitos a partir de…)". Era o que mais derrubava a nota, e não é texto da lei. O filtro só pega parênteses de até 200 caracteres na mesma linha. A primeira versão atravessava linhas e apagava texto da fonte (foi assim que a Lei 14.020, art. 3º, apareceu com 57).
3. **Quebrar os trechos nos cortes** "(...)" e "[...]".
4. **Conferir por substring exata** no texto normalizado, e não por `partial_ratio` no arquivo inteiro. No RICMS (4,4 MB), o `partial_ratio` errava a janela, e o índice antigo descartava as sequências comuns do RICMS (limite de 200 ocorrências).

Os scripts estão no scratchpad da sessão: `compare3.py`, `recheck.py` e `sidebyside.py`.

## Resultado

| Situação | Callouts | O que há |
| --- | --- | --- |
| **Conferem** | 129 | Todos os trechos dão 100 por substring, ou só ficam abaixo pelos motivos da próxima linha. |
| ↳ abaixo de 90 sem ser erro | (dentro dos 129) | Linhas que são só anotação ("(Transformado Lei 15.576/20)", "(Substituída Decreto 48.882/12)"); cabeçalhos de tabela; notas editoriais ("[Fora desta citação: …]", "(quadro de destinação: ver tabela acima)"); "Efeitos a partir de…" colado no texto; e o RE 194.300, cuja aula repete uma frase por defeito de OCR ("inexiste circulação no inexiste circulação"). |
| **Sem fonte no cofre** | 10 → 1 | Constituição do RS (5 callouts) e LC 192/2022 (5 callouts). Com os PDFs da `inbox/`: os 4 da LC 192 sem alteração conferem, os 5 da CE-RS conferem fora 3 trocas de palavra (1 muda o sentido) e sobra o art. 2º da LC 192 (redação da LC 227/2026). Detalhe abaixo. |
| **Erro** | 0 nas fontes do cofre; 3 trocas na CE-RS | Nenhum número, prazo, percentual ou competência trocado. Na CE-RS, ver abaixo. |

**Conferidos à mão** (números, porque linhas curtas e tabelas escapam do script):
- tabelas do ITCD: Lei 8.821, arts. 18 e 19, e Decreto 33.156, arts. 22 e 23. *Causa mortis*: 0% até 2.000 UPF-RS, 3% até 10.000, 4% até 30.000, 5% até 50.000 e 6% acima. Doação: 3% até 10.000 e 4% acima. Batem com a Lei 14.741/15, a Lei 8.821 e o Decreto 33.156 (portal);
- Lei 8.820, art. 12, II: 25%, 18% e 12%, com as listas. Batem com o portal (vigente 2026). A nota já avisa, na linha 2191, que o RICMS suspendeu os 25% para energia e combustíveis;
- Lei 14.020, arts. 3º, 10 e parágrafo único; Lei 11.400, inciso I do bom condutor (5%); Lei 14.634 e Lei 15.016 (Taxa Única de Serviços Judiciais): 100.

**Sem fonte no cofre:**

| Linha | Callout | Por quê |
| --- | --- | --- |
| 58 | CE-RS, arts. 140 a 144 (p. 18) | O cofre não tem a Constituição do RS (em `.vault-meta/pdf-md/` só existe a de SP). |
| 104 | CE-RS, art. 145, caput a § 2º | idem |
| 144 | CE-RS, art. 145, §§ 3º a 7º | idem |
| 200 | CE-RS, art. 145, § 8º | idem |
| 210 | CE-RS, arts. 52, 53, 62 e 67 | idem |
| 356 | LC 192/2022, art. 1º (Planalto, 27/10/2026) | O texto foi lido no Planalto em 27/10 e não foi guardado no cofre. Tentei baixar de novo hoje e o Planalto não respondeu. |
| 361 | LC 192/2022, art. 2º, caput e §§ 1º a 3º | idem |
| 431 | LC 192/2022, arts. 4º e 5º | idem |
| 448 | LC 192/2022, art. 6º, caput e §§ 1º a 3º | idem |
| 467 | LC 192/2022, arts. 7º e 10 | idem |

- **Estético:** na linha da ADI 6.152 há um grifo dentro de outro (`<mark style=…><mark>convênio</mark></mark>`).

## Conferência com os PDFs da `inbox/` (27/11)

Você pôs na `inbox/` a `CONSTITUIÇÃO DO ESTADO DO RIO GRANDE DO SUL.pdf` (179 páginas, com texto) e a `lei-complementar-n-192-2022.pdf` (cópia do MME, 5 páginas, **redação original de 2022**). Extraí as duas com PyMuPDF e comparei linha por linha.

**Constituição do RS (5 callouts): 3 diferenças, 1 de sentido.** 39 das 57 linhas dão 100. Das outras, 15 dão 89–99 só porque o PDF quebra o ordinal ("§ 1 º") ou a nota abrevia a anotação de emenda ("Parágrafo incluído pela Emenda Constitucional nº 21, de 11 de dezembro de 1997", e o PDF traz "Incluído pela Emenda Constitucional nº 21, de 11/12/97"); outra é a nota editorial "(incisos III em diante omitidos)". O diff palavra por palavra achou 3 trocas de texto:
- **art. 145, § 7º, II, "a"** (linha 171, ICMS): a nota diz "produtos industrializados, excluídos **ou semi-elaborados**"; o texto diz "excluídos **os semielaborados**". **Muda o sentido**: na CE-RS, os semielaborados estão **fora** da não incidência na exportação, e a versão da nota os põe dentro. Veio do commit `bb82e25` (21/10). Não achei a frase errada em log, caderno de erros nem `Claude/`.
- **art. 145, § 7º, II, "d"** (linha 177): a nota diz "microempresas **ou** microprodutores rurais"; o texto diz "microempresas **e** microprodutores rurais".
- **art. 67, § 2º** (linha 237): a nota diz "às leis que **tratem** de criação…"; o texto diz "que **tratam**". É uma letra, sem mudar o sentido.

**LC 192/2022 (5 callouts):**
- **Arts. 1º, 4º, 5º, 6º, 7º e 10** (linhas 356, 431, 448 e 467): **100** contra a redação original.
- **Art. 2º, caput, §§ 1º a 3º** (linha 361): **sem fonte no cofre**. O inciso I ("gasolina e suas correntes"), o II ("diesel e suas correntes") e os §§ 1º a 3º (correntes; suspensão por convênio para a petroquímica; quórum de 2/3 das UFs e 1/3 de cada região) têm a redação dada ou incluída pela **LC 227/2026**. O PDF do MME é anterior a ela, e o `LC_227-2026_1col_6a83c7.md` do cofre não traz esse trecho. O inciso III e o caput conferem com o original. Indício a favor da nota: a FCC 2026 (SEFAZ-CE, Q9), já resolvida no cofre, cobrou o quórum do § 3º do mesmo jeito.

## Proposta (aguarda o seu "sim")

1. **CE-RS** (texto extraído por script do PDF da `inbox/`, com aviso):
   - linha 171: "excluídos os semielaborados";
   - linha 177: "microempresas e microprodutores rurais";
   - linha 237: "tratam".
2. **LC 192/2022, art. 2º** (linha 361): pôr aviso "redação da LC 227/2026 sem fonte no cofre (a cópia da `inbox/` é a original de 2022)". Ou baixe a versão compilada do Planalto para a `inbox/`, e eu confiro.
3. **Grifo duplicado da ADI 6.152:** tirar o `<mark>` de dentro.
4. Nada mais a mexer: os outros 138 callouts conferem (129 com as fontes que já estavam no cofre e 4 da LC 192 com o PDF da `inbox/`; os 5 da CE-RS conferem fora as 3 trocas do item 1).
