# Busca de questões (protocolo comum)

Protocolo compartilhado pelas skills `/aula`, `/revisao`, `/slot`, `/caderno` e `/simulado` para **escolher questões já salvas no cofre** (provas FCC e cadernos do TEC). Paths relativos à raiz do cofre (`nexus/`). Este arquivo não é uma skill; cada skill o segue no passo em que monta questões.

**Objetivo:** cada bateria com (1) **diversidade** de fonte, órgão, tópico e comando, (2) **dificuldade** calibrada e (3) **estilo FCC** de prova fiscal. Questão inventada só quando o banco não cobre o tópico, e isso é dito.

Origem: auditoria de 30/11/2026 (Claude Code + Perplexity), com cotas e pesos corrigidos.

## 1. Ordem de fontes

Preencha a bateria na ordem abaixo até bater as cotas da seção 3.

1. **Fila e erros do Pedro** (`aula-fila.py`, `erros-recentes.py`, ERRO, S1). O conceito volta, mas sempre num **ângulo novo**, nunca a mesma questão.
2. **Prova FCC de cargo fiscal** (`Questoes/Provas/FCC*.md`), com gabarito oficial ou preliminar. É a referência máxima de estilo.
3. **TEC FCC de cargo fiscal** (`Questoes/Cadernos/`), com gabarito confiável.
4. **TEC FCC de outros cargos.**
5. **Outras bancas** (CEBRASPE, FGV, VUNESP) **e IBAM**: entram só como conteúdo, rotuladas e **reescritas em estilo FCC**.
6. **Questão de nota (inédita)**: só quando as fontes 1 a 5 não têm nada para o sub-heading. Diga a falta numa linha. Como montar o item gerado, com que insumos: seção 10.

Quando `PY/banco-questoes.py` existir, use o índice dele em vez de abrir arquivos um a um. Até lá, use `pontos-heading.py`, `bloco-banco.py`, `simulado-banco.py` e `grep -l "Nota#Heading" Questoes/Provas/FCC*.md`.

## 2. Filtros

- **Banca:** FCC define o estilo. Questão de outra banca sempre leva o rótulo `[outra banca, reescrita]`.
- **Cargo fiscal:** campo `cargo_fiscal` do índice. Na falta dele, use a regex no título `Auditor|Fiscal|Receita|SEFAZ|SEFIN|Tributos|AFTM|AFRE|Tributári|ISS|Fazenda`. A regex também pega CGM, TCE e CGE; nesses casos, confira o cargo.
- **Legislação de outro estado:** fora, como no `FORA` do `simulado-banco.py`. Só entra a parte de CTN ou LC nacional.
- **Gabarito:**
  - `/simulado`: só gabarito oficial ou confiável.
  - `/caderno`, `/slot`, `/aula` e `/revisao`: questão "sem resposta" pode entrar no modo **resolver na nota**, com a linha do lastro lida agora. Sem lastro, a questão sai.
- **Ano:** é um peso, não um corte (seção 4).

## 3. Cotas de mistura (por bateria de 15 a 25)

| Fonte | Cota |
| --- | --- |
| Prova FCC fiscal | 30% |
| TEC FCC fiscal | 35% |
| TEC FCC de outros cargos | 15% |
| Fila e erros do Pedro (ângulo novo) | 15% |
| Outras bancas, reescritas | até 5% |

- Arredonde para baixo nas fontes 1 e 5 e passe a sobra para o TEC FCC fiscal.
- Quando uma fonte esgota no tópico, a cota passa para a próxima da ordem da seção 1. Diga isso na ficha ("prova FCC: 2 de 6, o resto veio do TEC").
- Em matérias com pouco banco (Dir. Tributário, Reforma Tributária, LTE-RS, Cont. Avançada), **diga a falta** em vez de completar com inédita sem aviso.
- Cada skill pode deslocar até 10 pontos entre as cotas, se a regra dela pedir (por exemplo, `/simulado` com mais prova). Registre o desvio.

## 4. Prioridade dentro de cada fonte

`prioridade = peso_ano × peso_incidência × peso_pessoal`

| Fator | Valor |
| --- | --- |
| Ano ≥ 2024 | ×1,5 |
| Ano 2020–2023 | ×1,0 |
| Ano antes de 2020 | ×0,6 |
| Heading cobrado em 2 ou mais provas FCC (`provas-recorrencia.py`) | ×1,5 |
| Ponto que o Pedro errou (`pedro`/`gab` no `Pontos/Banco` ou no log) | ×1,5 |
| Ponto que ele acertou nos últimos 14 dias | ×0,7 |

Empate: questão não coberta antes de coberta; depois, mais `vezes` no `Pontos/Banco`; depois, sorteio.

## 5. Diversificação (por bateria)

- No máximo **2 questões do mesmo sub-heading** e nunca duas seguidas do mesmo heading.
- No máximo **3 questões do mesmo órgão/prova** (ex.: SEFAZ-SP 2025).
- Pelo menos **3 comandos FCC diferentes** na bateria: "correta", "incorreta/exceto", "I, II e III", caso concreto, cálculo.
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

## 8. Checklist de conformidade FCC (antes de enviar)

- [ ] Comando típico FCC: "Considere...", "É correto afirmar", "assinale a incorreta", "Está correto o que se afirma em".
- [ ] 5 alternativas (A–E) de tamanho parecido. Distratores trocam **um eixo** (prazo, competência, exceção, sujeito, base de cálculo).
- [ ] Distratores reais da banca ou erros que o Pedro já cometeu, nunca alternativas absurdas.
- [ ] Letra certa embaralhada na bateria, sem padrão.
- [ ] Teste do endereço: sem o número do artigo, a questão ainda tem resposta.
- [ ] Lastro lido agora (nota e lei): nenhum artigo, prazo ou alíquota de memória.
- [ ] Área fiscal: priorize CTN, LC 87/96, LC 123, Reforma Tributária (EC 132, LC 214 e LC 227), LTE-RS, contabilidade aplicada e caso concreto, que é como a FCC cobra a parte específica.
- [ ] Questão de outra banca: rotulada e reescrita. Certo ou errado do CEBRASPE vira múltipla escolha FCC.
- [ ] Questão de prova ou TEC usada como está: mantenha o enunciado e cite a origem (`FCC 2026 · SEFAZ-GO · AFRE · Q37`).

## 9. Ficha da bateria (uma linha no fechamento)

`Fontes: prova FCC n · TEC FCC fiscal n · TEC outros n · fila n · outras bancas n · inéditas n | anos AAAA–AAAA | dificuldade média x,x | faltas: <tópicos sem banco>`

Nas inéditas e combinadas, acrescente a **Ficha de insumos**: `Insumos: caderno n · prova n · nota n · externa n`, com o que de fato alimentou os itens gerados (seção 10).

Essa linha mostra se as cotas foram cumpridas e onde falta questão para importar do TEC.

## 10. Questões geradas (inéditas e combinadas)

Vale para todo item que você **escreve** (inédito, combinado, leve sem questão pronta). Antes de escrever, rode `python3 PY/insumos-questao.py --heading "<Nota#Heading>" --n <N>` (`--json` e `--semente X` opcionais) e use o que ele devolver, nesta ordem de insumos:

- **A. Cadernos absorvidos** (`Questoes/Pontos/*.md`, `Questoes/Cadernos/`): ponto cobrado, "detalhe que a banca troca" e distratores reais.
- **B. Provas antigas absorvidas** (`Questoes/Provas/*.md`): ponto, distratores e estilo do comando.
- **C. Trecho literal de `MATERIAS/`** (ou `SEFAZ RS/` na LTE-RS): é o **lastro** do gabarito, lido agora.
- **D. Fonte externa** (lei no Planalto, site do tribunal): só em último caso, quando A a C não cobrem. Sempre marcada `[externa]` com a URL.

Regras de diversificação:
- Em cada bateria, use cadernos de origem **diferentes** e um **detalhe trocado diferente** por item (prazo, sujeito, exceção, competência, base).
- Varie o comando (afirmativa correta, incorreta, "está correto o que se afirma em", caso concreto) e os anos de referência.
- Anti-repetição de **30 dias**: não repita ponto + detalhe já usado no log nesse período (seção 6).
- A questão gerada **nunca copia** enunciado de prova ou do TEC: reaproveita só o ponto, os distratores e o lastro, com enunciado novo. Cópia fiel é a fonte 2 ou 3 da seção 1, com a origem citada.
- O checklist FCC da seção 8 continua obrigatório.
