---
name: absorver-caderno
description: 'Absorve um turno de caderno do TEC (JSON do favorito 📚): confere se a lei de cada questão ainda vale, extrai os pontos cobrados e registra os erros no caderno de erros. Digite /absorver-caderno.'
disable-model-invocation: true
---

# Absorver caderno (do caderno do TEC ao ponto cobrado)

Paths relativos à raiz do cofre (`nexus/`). Um caderno rende cinco registros:

| Registro | Onde | Quem grava |
| --- | --- | --- |
| caderno inteiro (texto do TEC) | `Questoes/Cadernos/` | `PY/tec-caderno-nota.py`, sem pedir aprovação |
| turno do QuestFlow (total do dia) | `Questoes/Diario/` | `PY/qf-diario.py`, depois do "sim" |
| cada questão no heading dela (treino e fila) | `Questoes/Aula/` | `PY/tec-log.py`, depois do "sim" |
| pontos cobrados e vigência | `Questoes/Pontos/` | a skill, depois do "sim" |
| erros | `Erradas/ERRO <MATÉRIA>.md` | a skill, depois do "sim" |

**Ponto cobrado:** uma questão grande vira uma linha, *o que a banca testou* + *o detalhe que ela troca*. Cinco questões do mesmo ponto são **um** ponto com contagem.

**Vigência:** gabarito e comentário do TEC são retratos da data deles. Nada entra no cofre como regra antes de o dispositivo ser lido **como vale hoje**.

## Passo 1 — fonte e turno

- **JSON (Mac):** o arquivo que o Pedro apontar, ou o `tec-caderno-*.json` mais novo de `~/Downloads`. Leia pelos scripts, nunca o JSON inteiro. `parcial` ou com `avisos`: diga o que faltou.
- **Só as notas já gravadas** (nuvem, sem Downloads): não há o que absorver; vá ao Passo 8.
- **Matéria:** pelo **nome do caderno**, como no Passo 1 do `/tec-erros`. Sem casamento confiável, `AskUserQuestion`.
- **Turno:** as questões que ele disser (`Q31 a 40`). Não disse: as respondidas que nenhuma nota do Diario com o mesmo `tec: <idCaderno>` cobre em `questoes:`. O turno vai em `--questoes` em todos os comandos.

Rode juntos:

```bash
python3 PY/tec-caderno-nota.py <json> --materia "<matéria>"
python3 PY/tec-pontos.py <json> --questoes <turno>
python3 PY/vigencia.py <json> --questoes <turno>
python3 PY/qf-diario.py <json> "<exceções>" --slot <slot> --questoes <turno>
```

O último só para **bloco do QuestFlow** (`<MATÉRIA> - Bloco … VINTEUM`, `Suprassumo …`), sem `--gravar`: é a prévia. Exceções são as do chat (`Q3 ?, Q7 d, Q12 !`); sem nenhuma, passe `""`. O TEC manda o tempo zerado: se ele não disse os minutos, peça na proposta (Passo 5) e passe `--tempo <min>`; sem resposta, fica vazio, nunca estimado. Se o nome não disser o curso, ele pede `--disciplina <id>`.

**Concluído** quando o caderno disse `gravado` com o `total` do JSON, e matéria e turno estão definidos.

## Passo 2 — conferir a vigência

Vale para **todas** as questões do turno, também as certas (todas ficam no banco e podem ser sorteadas), e para as de fora do turno que o `vigencia.py` listar com sinal. Confira **por norma**, não por questão: o script já as agrupa.

1. **Data de referência:** o ano da prova. A data do comentário não prova nada: o TEC corrige texto antigo sem mudar a data, e comentário de 2020 não conhece lei de 2023. Ausência de sinal também não prova.
2. **Leia o dispositivo na nota** (`python3 PY/achar-heading.py "MATERIAS/<nota>.md" "<assunto>"`) e compare com o gabarito.
3. **Leia também na fonte oficial**, no texto compilado (Planalto, Receita, STF, STJ), quando houver qualquer um destes:
   - sinal do `vigencia.py`, ou gabarito que não bate com a nota;
   - dispositivo que não está na nota;
   - regra com valor, alíquota, percentual ou prazo;
   - matéria que muda muito: legislação tributária e aduaneira, Reforma Tributária, Direito Tributário, Previdenciário, comércio exterior, e qualquer artigo da CF emendado.

   No compilado, procure `(Redação dada…)`, `(Incluído…)` e `(Revogado…)` com data **posterior à prova**. Em súmula ou tema, procure cancelamento, superação ou modulação.
4. **Carimbe** cada questão:

| Carimbo | Quando | Efeito |
| --- | --- | --- |
| vigente | a regra de hoje dá o mesmo gabarito, pelo mesmo dispositivo | segue |
| 🔁 | mudou o dispositivo ou o número do artigo, e o gabarito se mantém | segue, com o dispositivo **novo** |
| ⛔ | pela regra de hoje o gabarito seria outro, ou nenhum | fora do sorteio; o ponto só entra se for escrito com a regra de hoje |
| ❔ | há suspeita e a fonte oficial não abriu | fora do sorteio até confirmar |

5. **A nota também pode estar velha.** Se a fonte oficial contradiz `MATERIAS/`, a linha vai para a tabela de correções do Passo 5.

**Concluído** quando toda questão do turno e toda questão com sinal tem um carimbo, e cada 🔁 e ⛔ tem a fonte oficial lida agora, com o endereço.

## Passo 3 — extrair o ponto cobrado

Entram: a **errada**; a **sem resposta** do turno; a **certa** só se o ponto aparece em 2 ou mais questões do caderno. Ficam de fora anulada, sem gabarito confiável, ❔ e ⛔ sem regra de hoje para ensinar: diga quantas.

Para cada uma, de **cabeça própria, nunca copiando o TEC**:
- **Conceito:** a regra vigente, em até ~25 palavras.
- **Detalhe trocado:** o que os distratores ou a marcada mexem (prazo, sujeito, abrangência, exceção, periodicidade).
- **Heading:** o achado no Passo 2, ou `não está no cofre` (candidato a `/triar-inbox` ou `/absorver-pdf`).
- **Lastro:** linha da nota e dispositivo lidos no Passo 2, nunca o comentário do TEC.

Ponto que já está na nota de pontos do caderno: some as vezes e os IDs na linha existente, em vez de criar outra.

**Concluído** quando toda questão do turno virou ponto ou foi descartada com motivo.

## Passo 4 — preparar os erros

Uma entrada por **errada** do turno, menos as `[no ERRO]` do `tec-pontos.py`. `[só citada no ERRO]` ainda **não** está registrada: ganha entrada. Siga os Passos 2 a 5 e a conferência final do `.agents/skills/tec-erros/SKILL.md`, com duas trocas:
- a **Resposta** e o **Texto literal** saem do dispositivo lido no Passo 2, não do `comentario`;
- questão 🔁 cita o dispositivo novo e diz, em uma linha, o que mudou desde a prova.

⛔ e ❔ **não viram erro**: ele pode ter acertado pela lei de hoje. Se foi o caso, diga na proposta.

**Concluído** quando toda errada tem entrada preparada, `[no ERRO]` ou carimbo ⛔/❔.

## Passo 5 — propor tudo de uma vez (sem gravar)

Uma mensagem, um "sim" para tudo ou para as partes que ele escolher:

1. **Turno:** placar e a prévia do Diario em uma linha, com a pergunta do tempo, se faltar.
2. **Vigência:** `N conferidas, N vigentes`, e uma linha para cada 🔁, ⛔ e ❔: o que valia na prova → o que vale hoje, com a fonte.
3. **Pontos**, mais repetido primeiro:

   | # | Heading | Ponto cobrado | Detalhe trocado | Vezes | Pedro | Ref. TEC | Lastro |
   | --- | --- | --- | --- | --- | --- | --- | --- |

4. **Erros:** questão, regra que faltou em uma linha e caderno de destino.
5. **Correções na matéria**, só se houver: linha, antes, depois, fonte oficial.
6. **Lacunas da matéria:** cada ponto `não está no cofre`, com a norma ou o PDF que o cobre e se o edital o pede. Pergunte quais absorver: vão para o Passo 7, depois de gravar o turno.
7. **Padrão da banca** neste turno, em até 2 linhas.

**Concluído** quando ele respondeu sobre cada parte.

## Passo 6 — gravar o aprovado

1. **Pontos:** `Questoes/Pontos/<mesmo nome da nota do caderno>.md`, com frontmatter `tipo: pontos-tec`, `data`, `idCaderno`, `caderno`, `materia`, `banca`, `questoes`, `nota_caderno: "[[Questoes/Cadernos/<Matéria>/<nome>]]"`; a tabela, com `Ref. TEC` = `#idQuestao`; o padrão da banca. Turno seguinte **atualiza** a mesma nota.
2. **Vigência**, na mesma nota, em **lista** (tabela seria lida como ponto). O sorteio lê estas linhas, então mantenha o começo exato `- ⛔ #<id>`:

   ```
   ## Vigência
   Conferida em DD/MM/AAAA: Q1 a Q15, <normas lidas>.
   - ⛔ #179576 (ESAF 2014): <regra da prova> → <regra de hoje>. Fonte: <dispositivo e endereço>
   - ❔ #123456 (FGV 2021): <o que falta confirmar>
   - 🔁 #234567 (FGV 2022): <dispositivo antigo> → <novo>; gabarito mantido. Fonte: …
   ```

3. **Erros:** nos `Erradas/ERRO <MATÉRIA>.md`, com o `PY/erros-dias.py` uma vez por caderno.
4. **Diario:** o mesmo `qf-diario.py` da prévia, com `--gravar`.
5. **Log por heading**, depois dos pontos e dos erros, e **também quando o Diario já existia**:

   ```bash
   python3 PY/tec-log.py <json> "<exceções>" --questoes <turno> --data <data do turno> --mapa <mapa.json> --gravar
   ```

   Sem isto o heading fica como nunca treinado e o erro não volta na fila. O script pega heading e conceito na nota de pontos; o que ele pedir (certa sem ponto, errada em mais de um ponto) vai no `--mapa`, `{"3": ["Nota#Heading", "conceito"]}`, com o heading do Passo 2. Não soma de novo no Diario.
6. **Correções em `MATERIAS/`:** só as aprovadas, trocando só o trecho; depois `python3 PY/grifos.py "MATERIAS/<nota>.md"`.
7. **Derivados:** `python3 PY/pontos-banco.py` e `python3 PY/erros-banco.py`; se houve ⛔ ou ❔, também `python3 PY/tec-caderno-nota.py <json> --materia "<matéria>"` (põe o aviso na questão) e `python3 PY/vigencia.py --fora`.

Jeito novo de a banca cobrar vai em `Detalhes/RFB/Inteligência FGV.md`.

8. **Conferência:** `python3 PY/absorver-conferir.py <idCaderno>` cruza os cinco registros. Corrija todo `✗` deste turno; o `·` você explica no relato (certa sem heading na RFB, sem tempo, lacuna).

**Concluído** quando cada parte aprovada está no disco, a conferência não tem `✗` deste turno, e toda ⛔ e ❔ aparece no `vigencia.py --fora`.

## Passo 7 — fechar as lacunas

Só as que ele escolheu no Passo 5. Sem nenhuma, pule.

1. Proponha o conteúdo como no Passo 4 da `/absorver-pdf`, com a fonte oficial lida agora. Nada entra em `MATERIAS/` antes do "sim".
2. Gravado o conteúdo, **religue** o que apontava para o heading geral ou para `não está no cofre`:
   - nota de pontos: `Heading` e `Lastro` da linha;
   - `Erradas/ERRO <MATÉRIA>.md`: o link em *Na matéria*;
   - log: `python3 PY/tec-log.py <json> --mover --mapa <{"8": "Nota#Heading"}> --gravar`.
3. Rode de novo os derivados e a conferência do Passo 6.

Sem religar, o heading novo aparece como nunca treinado e o erro não volta nele.

**Concluído** quando a conferência só lista como lacuna os pontos que ele deixou para depois.

## Passo 8 — treinar

Ofereça em uma linha seguir com a `/caderno` neste caderno, ou parar.

## Regras

- Texto do TEC entra no cofre só pela nota do caderno e pelo enunciado da errada no caderno de erros; nunca em `MATERIAS/` nem na nota de pontos.
- Sem dispositivo lido, sem ponto e sem erro. Nunca invente artigo, número, prazo ou exceção.
- Não edita as notas do Diario à mão. Nunca commita nem apaga arquivo.
