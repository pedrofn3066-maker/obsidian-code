# Busca de questões (protocolo comum)

Protocolo compartilhado pelas skills `/aula`, `/revisao`, `/slot`, `/caderno` e `/simulado` para **escolher questões já salvas no cofre** (provas resolvidas e cadernos do TEC). Paths relativos à raiz do cofre (`nexus/`). Este arquivo não é uma skill; cada skill o segue no passo em que monta questões.

**Objetivo:** cada bateria com (1) **diversidade** de fonte, órgão, tópico e comando, (2) **dificuldade** calibrada e (3) **estilo da banca-alvo** (hoje FGV; régua em `_shared/banca-alvo.md`) de prova fiscal. Questão inventada só quando o banco não cobre o tópico, e isso é dito.

Origem: auditoria de 30/11/2026 (Claude Code + Perplexity), com cotas e pesos corrigidos.

## 1. Ordem de fontes

Preencha a bateria na ordem abaixo até bater as cotas da seção 3.

1. **Fila e erros do Pedro** (`aula-fila.py`, `erros-recentes.py`, ERRO, S1). O conceito volta, mas sempre num **ângulo novo**, nunca a mesma questão.
2. **Prova de cargo fiscal** com gabarito oficial ou preliminar: primeiro da banca-alvo (`Questoes/Provas/FGV*.md`, referência máxima de estilo), depois FCC fiscal (`Questoes/Provas/FCC*.md`), que é o grosso do banco e entra como conteúdo, **reescrita em estilo FGV**.
3. **TEC de cargo fiscal** (`Questoes/Cadernos/`), com gabarito confiável: banca-alvo primeiro, depois FCC reescrita.
4. **TEC de outros cargos** (banca-alvo ou FCC).
5. **Outras bancas** (CEBRASPE, VUNESP): entram só como conteúdo, rotuladas e **reescritas em estilo FGV**.
6. **Questão de nota (inédita)**: só quando as fontes 1 a 5 não têm nada para o sub-heading. Diga a falta numa linha. Como montar o item gerado, com que insumos: seção 10.

Use o índice do `PY/banco-questoes.py`, não arquivos um a um. **Pelo tópico primeiro:** `--bateria <N> --headings "<Nota#H1>; <Nota#H2>"` procura no heading e em todos os sub-headings dele, reparte as vagas entre os tópicos e diz qual esgotou. `--materias` serve para completar.

**Caderno novo (AFRFB, VINTEUM):** resolva primeiro no TEC, porque a questão vista aqui deixa de medir lá. Depois 📚 → `qf-diario.py` (se for bloco do QuestFlow) → `/absorver-caderno`, que grava o caderno e liga cada questão a um heading. **Sem essa ligação a questão não é sorteada.** Confira com `python3 PY/banco-questoes.py --saldo`: a coluna *sem heading* da matéria não pode crescer.

## 2. Filtros

- **Banca:** a banca-alvo (FGV, `_shared/banca-alvo.md`) define o estilo. Questão de outra banca, FCC inclusive, leva o rótulo `[<banca>, reescrita em estilo FGV]`.
- **Cargo fiscal:** campo `cargo_fiscal` do índice. Na falta dele, use a regex no título `Auditor|Fiscal|Receita|SEFAZ|SEFIN|Tributos|AFTM|AFRE|Tributári|ISS|Fazenda`. A regex também pega CGM, TCE e CGE; nesses casos, confira o cargo.
- **Legislação de outro estado:** fora, como no `FORA` do `simulado-banco.py`. Só entra a parte de CTN ou LC nacional.
- **Gabarito:**
  - `/simulado`: só gabarito oficial ou confiável.
  - `/caderno`, `/slot`, `/aula` e `/revisao`: questão "sem resposta" pode entrar no modo **resolver na nota**, com a linha do lastro lida agora. Sem lastro, a questão sai.
- **Ano:** é um peso, não um corte (seção 4).

## 3. Cotas de mistura (por bateria de 15 a 25)

A tabela reparte **as questões que vêm do banco**. O mínimo de questão real na bateria é outra conta e está em `questao-nucleo.md`: 1 em 3 na `/slot` e na `/caderno`, 1 em 5 na `/revisao`.

| Fonte | Cota |
| --- | --- |
| Prova fiscal (FGV primeiro, FCC reescrita depois) | 30% |
| TEC fiscal (FGV primeiro, FCC reescrita depois) | 35% |
| TEC de outros cargos (FGV ou FCC) | 15% |
| Fila e erros do Pedro (ângulo novo) | 15% |
| Outras bancas, reescritas | até 5% |

- Arredonde para baixo nas fontes 1 e 5 e passe a sobra para o TEC fiscal.
- Quando uma fonte esgota no tópico, a cota passa para a próxima da ordem da seção 1. Diga isso na ficha ("prova: 2 de 6, 1 FGV e 1 FCC; o resto veio do TEC").
- Em matérias com pouco banco (Legislação Tributária Federal, Aduaneira, Comércio Internacional, Previdenciário, Reforma Tributária), **diga a falta** em vez de completar com inédita sem aviso.
- Cada skill pode deslocar até 10 pontos entre as cotas, se a regra dela pedir (por exemplo, `/simulado` com mais prova). Registre o desvio.

## 4. Prioridade dentro de cada fonte

`prioridade = peso_ano × peso_incidência × peso_pessoal`

| Fator | Valor |
| --- | --- |
| Ano ≥ 2024 | ×1,5 |
| Ano 2020–2023 | ×1,0 |
| Ano antes de 2020 | ×0,6 |
| Heading cobrado em 2 ou mais provas da banca-alvo ou FCC (`provas-recorrencia.py`) | ×1,5 |
| Ponto que o Pedro errou (`pedro`/`gab` no `Pontos/Banco` ou no log) | ×1,5 |
| Ponto que ele acertou nos últimos 14 dias | ×0,7 |

Empate: questão não coberta antes de coberta; depois, mais `vezes` no `Pontos/Banco`; depois, sorteio.

## 5. Diversificação (por bateria)

- No máximo **2 questões do mesmo sub-heading** e nunca duas seguidas do mesmo heading.
- No máximo **3 questões do mesmo órgão/prova** (ex.: SEFAZ-SP 2025).
- Pelo menos **3 comandos FGV diferentes** na bateria: caso concreto ("Diante desse cenário…"), "é correto afirmar", "Está correto apenas o que se afirma em", sequência V/F, cálculo. Negativa no máximo 1.
- Em matéria de cálculo (contabilidade, custos, matemática financeira, estatística), pelo menos 1 questão de **conta** e 1 de **conceito**.
- Pelo menos 2 faixas de ano diferentes quando o tópico tiver.
- Matérias do slot **intercaladas**, como numa prova.

## 6. Anti-repetição

- **Chave da questão:** `<idCaderno>:Q<n>` (TEC) ou `<prova>#Q<n>` (prova), a mesma da coluna `Questão` do log em `Questoes/Aula/`.
- `ultima_vez` = data mais recente da chave nos logs de `Questoes/Aula/*.md` (ou o campo do índice).
- **A mesma questão** só volta depois de 30 dias. Antes disso, o conceito volta pela fila, em ângulo novo.
- Questão respondida errada pode voltar **igual** só uma vez, de 7 a 30 dias depois, como teste de retenção. Marque `(reprise)`.

## 7. Dificuldade (nota de 1 a 5)

Enquanto não houver % de acerto do TEC, use esta escala. Comece em 2 e some os pontos:

| Sinal | Pontos |
| --- | --- |
| Pedro errou este ponto antes | +1 |
| Formato múltiplo (I/II/III/IV) ou comando "incorreta/exceto" | +1 |
| Exige conta ou caso com jurisprudência ou súmula | +1 |
| Enunciado grande (tamanho do `simulado-banco.py`) | +1 |
| Pedro acertou este ponto 2 ou mais vezes seguidas | −1 |

O resultado vai de 1 a 5, com 1 como mínimo e 5 como máximo.

- Correspondência com os níveis das skills: 1–2 = iniciante, 3 = intermediário, 4–5 = avançado.
- Se o `importar-tec` passar a gravar o % de acerto do TEC, ele **substitui** os sinais de formato e tamanho: acima de 70% = 1–2, de 40% a 70% = 3, abaixo de 40% = 4–5. O histórico do Pedro continua somando.
- A incidência em prova muda a **prioridade** (seção 4), não a dificuldade.
- Perfil padrão de bateria: 30% fácil, 45% média e 25% difícil (como o `simulado-banco.py`). A `/aula` sobe a régua conforme o Pedro acerta.

## 8. Checklist de conformidade (antes de enviar)

O checklist de **estilo** é o da banca-alvo, em `_shared/banca-alvo.md`. Os itens abaixo valem para qualquer banca.

- [ ] 5 alternativas (A–E) de tamanho parecido. Distratores trocam **um eixo** (prazo, competência, exceção, sujeito, base de cálculo).
- [ ] Distratores reais da banca ou erros que o Pedro já cometeu, nunca alternativas absurdas.
- [ ] Letra certa embaralhada na bateria, sem padrão.
- [ ] Teste do endereço: sem o número do artigo, a questão ainda tem resposta.
- [ ] Lastro lido agora (nota e lei): nenhum artigo, prazo ou alíquota de memória.
- [ ] Área fiscal: priorize CTN, legislação tributária federal (IR, IPI, IOF, ITR, CIDE, PIS/COFINS), Regulamento Aduaneiro, Lei 8.212/91, Reforma Tributária (EC 132, LC 214 e LC 227), contabilidade aplicada e caso concreto, que é como a FGV cobra a parte específica.
- [ ] Questão de outra banca (FCC inclusive): rotulada e reescrita em estilo FGV. Certo ou errado do CEBRASPE vira múltipla escolha.
- [ ] Questão de prova ou TEC usada como está: mantenha o enunciado e cite a origem (`FGV 2023 · RFB · AFRFB · Q52`; FCC usada como está só no `/simulado` de conteúdo).

## 9. Ficha da bateria (uma linha no fechamento)

`Fontes: prova FGV n · prova FCC n · TEC fiscal n (FGV n) · TEC outros n · fila n · outras bancas n · inéditas n | anos AAAA–AAAA | dificuldade média x,x | faltas: <tópicos sem banco>`

Nas inéditas e combinadas, acrescente a **Ficha de insumos**: `Insumos: caderno n · prova n · nota n · externa n`, com o que de fato alimentou os itens gerados (seção 10).

Essa linha mostra se as cotas foram cumpridas e onde falta questão para importar do TEC.

## 10. Questões geradas (inéditas e combinadas)

Vale para todo item que você **escreve** (inédito, combinado, leve sem questão pronta). Antes de escrever, rode `python3 PY/insumos-questao.py --heading "<Nota#Heading>" --n <N>` (`--json` e `--semente X` opcionais) e use o que ele devolver, nesta ordem de insumos:

- **A. Cadernos absorvidos** (`Questoes/Pontos/*.md`, `Questoes/Cadernos/`): ponto cobrado, "detalhe que a banca troca" e distratores reais.
- **B. Provas antigas absorvidas** (`Questoes/Provas/*.md`): ponto, distratores e estilo do comando.
- **C. Trecho literal de `MATERIAS/`**: é o **lastro** do gabarito, lido agora.
- **D. Fonte externa** (lei no Planalto, site do tribunal): só em último caso, quando A a C não cobrem. Sempre marcada `[externa]` com a URL.

Regras de diversificação:
- Em cada bateria, use cadernos de origem **diferentes** e um **detalhe trocado diferente** por item (prazo, sujeito, exceção, competência, base).
- Varie o comando (afirmativa correta, incorreta, "está correto o que se afirma em", caso concreto) e os anos de referência.
- Anti-repetição de **30 dias**: não repita ponto + detalhe já usado no log nesse período (seção 6).
- A questão gerada **nunca copia** enunciado de prova ou do TEC: reaproveita só o ponto, os distratores e o lastro, com enunciado novo. Cópia fiel é a fonte 2 ou 3 da seção 1, com a origem citada.
- O checklist da seção 8 e o de `_shared/banca-alvo.md` continuam obrigatórios.
