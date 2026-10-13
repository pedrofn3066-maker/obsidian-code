---
name: vespera
description: 'Modo véspera: rodadas curtas e mistas, de todas as matérias, só com conceitos já vistos na /aula; registra tudo no log, no caderno de erros e no painel de véspera. Digite /vespera quando for revisar para a prova.'
disable-model-invocation: true
---

# Vespera (revisão mista, rápida, sem conteúdo novo)

Paths relativos à raiz do cofre (`nexus/`). Premissa do Pedro: os conceitos mais importantes foram vistos **antes, um a um, na `/aula`**. Aqui o objetivo é **fixar e misturar**: rodadas curtas, várias matérias por rodada, sem aula. Ninguém aprende matéria nova na véspera; o que nunca foi coberto não vira questão a frio.

Reaproveita a `/aula` em vez de repetir: **estilo da banca, regra do endereço, ângulo e correção** são os do Passo 4 e do Passo 5 de `.agents/skills/aula/SKILL.md` (leia esses dois passos antes da primeira rodada). **Registro** é o `.agents/skills/aula/registro.md`, com uma diferença: o `Lote` das rodadas é `V1`, `V2`… (assim "lotes diferentes" do critério de dominado continua valendo).

## Passo 0 — situar

1. Rode `python3 PY/revisao-vespera.py` (atualiza o painel com o log mais recente) e leia `REVISAO DE VESPERA/00 Painel de revisão.md`: quantos dias faltam, qual a matéria do dia na "Sequência sugerida" e quais pesam mais.
2. Pergunte, em uma linha e com opção clicável, quanto tempo ele tem (padrão: **30 min = 3 rodadas de 5 itens**) e se quer o dia inteiro misturado ou só a matéria do dia do painel.

**Concluído** quando você sabe os dias que faltam, o tempo e o recorte (misturado ou matéria do dia).

## Passo 1 — o baralho

Rode `python3 PY/aula-fila.py --vespera --n 12` (e acrescente a nota como argumento se ele quis só uma matéria). Cada **carta** é um heading, em rodízio entre matérias, os 🔴 primeiro, com os conceitos da `/aula` (voltam hoje, voltam depois, dominados) e os erros do caderno.

Escolha o conceito de cada carta nesta ordem:
1. conceito que **volta hoje** ou que errou na última vez;
2. erro **reincidente do caderno** (2 ou mais no mesmo heading);
3. conceito **dominado**, só como manutenção: no máximo 1 item em cada 4.

Carta sem conceito e sem erro ("nenhum registrado na /aula"): **não cobre a frio**. Diga quais são e que dá para cobri-las depois com a `/aula`; pule.
**Faltando 1 dia ou menos:** só o que errou e os reincidentes, sem dominados, rodadas curtas.

**Concluído** quando cada item da rodada tem um conceito escolhido com o motivo (volta hoje, reincidente, manutenção) e nenhum é de ponto nunca visto.

## Passo 2 — a rodada

**5 itens por rodada, de matérias diferentes**, no chat, numerados, sem gabarito. Siga o Passo 4 da `/aula`: múltipla escolha no estilo da banca (IBAM A–D, FCC A–E), distrator real, **ângulo diferente do último** daquele conceito (a fila sugere), `drill` Certo/Errado no máximo 1 por rodada, regra do endereço e teste dos números.

O lastro é **enxuto**: para cada item leia só a linha da nota e o dispositivo exato no PDF (Passo 1 da `/aula`, sem o levantamento completo). Fonte só na correção; sem fonte lida, sem item. Nada de explicação antes. Termine com a linha de resposta compacta (`1 B, 2 D, 3 A, 4 certo, 5 C`) e lembre que ele pode medir uns ~90 s por item.

**Concluído** quando os 5 itens são de 5 matérias (ou menos, se faltarem cartas), cada um com linha lida e ângulo, e a linha de resposta está no fim.

## Passo 3 — corrigir e registrar

**Correção primeiro, ferramentas depois** (Passo 5 da `/aula`): a primeira saída depois da resposta é o texto da correção, antes de qualquer Read, Bash, Edit ou pergunta clicável. Curta: acertou, uma linha; errou, **conceito** em uma frase, `X → Y` e a pegadinha. Sem relatório parcial longo: só o placar da rodada (`3 de 5`) e quais matérias falharam.

Só depois, **sem pedir**, o registro do `registro.md`: log (`Lote` = `V1`…), errados no caderno e `python3 PY/revisao-vespera.py`. Se ele disser "não lembro desse conceito", dê 3 linhas no máximo, marque o item como `errada` e indique `/aula` para depois: véspera não é lugar de aula longa.

**Concluído** quando o log tem uma linha por item da rodada e cada errado tem entrada no caderno.

## Passo 4 — repetir ou fechar

Se sobra tempo, ofereça com opção clicável: **outra rodada** (recomendada), com o baralho refeito (rode a fila de novo; o que errou volta com outro ângulo) ou **fechar**.

## Passo 5 — ficha de véspera (ao fechar)

No chat, curta:
- placar total e por matéria;
- até **10 conceitos que ainda falharam hoje**, cada um com `[[Nota#Heading]]` e a regra em uma frase (conceito, não artigo);
- o que **ficou dominado** hoje;
- uma ação para amanhã (ex.: reler os 🔴 de tal matéria, ou fazer `/aula` nos pontos nunca cobertos).

Pergunte se quer gravar a ficha em `REVISAO DE VESPERA/Ficha de véspera AAAA-MM-DD.md` e só grave com o "sim".

## Regras

- Só lê o cofre; escreve apenas o registro (como na `/aula`) e a ficha, esta só com o "sim". Nunca edita `MATERIAS/`, `Questoes/Diario/` nem `Agenda.md`.
- Sem conteúdo novo, sem matéria sem lastro: "está no cofre" só depois de ler. Nunca invente artigo, número, prazo ou exceção.
- Legislação específica não se mistura (Santos × Bahia): em dúvida, pergunte.
- Português do Brasil, direto. Nunca commita nem apaga arquivo.
