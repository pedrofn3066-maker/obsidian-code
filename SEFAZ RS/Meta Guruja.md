---
tipo: meta-guruja
ativa: não
meta: Meta 4
captura: inbox/guruja-meta-20261110-1009.md
inicio: 2026-11-10
fim: 2026-11-16
feitas: 1, 12, 18
atualizado: 2026-11-14
---

# Meta Guruja

> [!warning] Desligada em 14/11/2026
> O Pedro saiu do Guruja e estuda só pelo cofre. `ativa: não` no frontmatter faz o [[Plano do dia]] ignorar esta nota; nada foi apagado. A meta da semana agora é a do [[Fechamento da semana]]. Para religar, troque para `ativa: sim`.

Estado da meta semanal do Guruja que o [[Plano do dia]] (`PY/plano-dia.py`) lê. O plano põe cada atividade pendente no topo do slot em que ela cai (bloco **Meta Guruja**, com o caderno do TEC, o link e o tempo), e o que o cofre pede vem depois, no tempo que sobra.

**O que manter aqui (só isto):**

- `captura`: a captura mais recente da meta (favorito 🗓️ Guruja Meta, em `PY/guruja-bookmarklet.html`), salva em `inbox/`. Desde 10/11/2026 o favorito baixa um JSON; `python3 PY/guruja-meta-json.py ~/Downloads/guruja-meta-<data>.json` o converte na captura em Markdown que o plano lê (os reforços vão numa seção à parte). Dela saem disciplina, título, caderno, link, questões, tempo e assuntos.
- `inicio` e `fim`: a janela da meta. A semana fecha no `fim`.
- `feitas`: os números (`#`) das atividades com a bolinha verde no Guruja. Atualize quando fechar uma.
- **Agenda** (tabela abaixo): onde cada pendente entra. Atividade pendente fora da agenda vai sozinha para o primeiro slot da janela cuja matéria bate com a disciplina; se nenhum slot bate, o plano avisa no topo ("sem slot").

Na meta nova: troque `captura`, `meta`, `inicio`, `fim`, zere `feitas` e limpe a agenda.

## Agenda

A coluna **Troca** diz o que o slot deixa de fazer naquele dia para caber a meta (vazia: o slot mantém o roteiro do cofre no tempo que sobra).

| Data | Slot | Atividades | Troca |
| --- | --- | --- | --- |
| 2026-11-10 | S2 | 12 | |
| 2026-11-10 | S3 | 2, 6 | |
| 2026-11-10 | S4 | 11 | |
| 2026-11-10 | S5 | 1, 18 | 90 min de TI do Guruja: o roteiro de Fluência de Dados do cofre sai hoje |
| 2026-11-11 | S3 | 7, 25 | |
| 2026-11-11 | S4 | 3 | |
| 2026-11-11 | S5 | 17 | |
| 2026-11-12 | S2 | 24, 13 | Mat. Financeira #13 não cabe no S4: o roteiro de Contabilidade Avançada do cofre sai hoje |
| 2026-11-12 | S4 | 4 | |
| 2026-11-12 | S5 | 5, 22 | 90 min de Auditoria do Guruja: o roteiro EFD/NF-e do cofre sai hoje |
| 2026-11-13 | S3 | 19 | RLM #19 (50 min) entra no slot de D. Tributário: sobram 35 min para o cofre |
| 2026-11-13 | S4 | 23 | |
| 2026-11-13 | S5 | 10 | |
| 2026-11-14 | S2 | 15 | |
| 2026-11-14 | S4 | 16 | |
| 2026-11-14 | S5 | 14 | Civil #14 (45 min) entra no slot da Discursiva: sobram 45 min para o cofre |
| 2026-11-16 | S3 | 8 | Micro #8 (50 min) entra no slot de Contabilidade Avançada: sobram 35 min para o cofre |
| 2026-11-16 | S4 | 20 | |
| 2026-11-16 | S5 | 9, 21 | 80 min de Estatística e Administrativo do Guruja: D. Tributário do cofre sai hoje |

Fora da agenda, de propósito: **#14 Direito Civil** (Família e Sucessões, relevância 2 de 5, 45 min). É o primeiro corte; o plano do dia avisa "sem slot" enquanto ela estiver pendente. Se sobrar tempo, entra no S4 de terça seguinte (rodízio) ou no lugar de uma atividade cortada.

## Reforços (fora da distribuição)

A Meta 4 trouxe 16 **reforços** (Guruja: "refaça as questões incorretas e veja se os erros se concentram num assunto"). São cadernos de blocos já feitos, então ficam fora dos slots: use no **S1** ou numa sobra de slot, depois do que a agenda manda. Caderno, link e assuntos estão na captura, seção `## Reforços`.

| R | Disciplina | Bloco | Caderno TEC | Tempo ideal |
| --- | --- | --- | --- | --- |
| 1 | Direito Constitucional | Bloco A (Teoria Geral; Princípios; Direitos) | 92505 · 26 q | 40 min |
| 2 | Auditoria Privada | Bloco B (Materialidade, Risco, Evidência, Fraude e Erro) | 91201 · 25 q | 50 min |
| 3 | Direito Administrativo | Bloco A (Organização, Princípios, Poderes, Atos, Processo) | 92925 · 28 q | 40 min |
| 4 | Português | Resolução de Provas | 92727 · 26 q | 50 min |
| 5 | Matemática Financeira | Bloco A (Juros e Descontos Simples) | 90955 · 15 q | 45 min |
| 6 | Direito Civil | Bloco A (LINDB e Parte Geral) | 92249 · 25 q | 45 min |
| 7 | AFO e Direito Financeiro | Bloco A (Introdução, funções, orçamento) | 91557 · 25 q | 40 min |
| 8 | Contabilidade Geral e Avançada | Bloco C (Passivo e Patrimônio Líquido) | 91607 · 18 q | 40 min |
| 9 | Legislação Tributária Estadual | ICMS na Constituição Federal | 99529 · 20 q (Geral) | 40 min |
| 10 | Direito Penal | Bloco A (Princípios; Lei Penal; Teoria do Crime; Erros) | 91644 · 18 q | 50 min |
| 11 | Direito Tributário | Bloco D (Simples e impostos em espécie) | 92316 · 20 q | 40 min |
| 12 | Direito Empresarial (Comercial) | Bloco A (Empresa e sociedades, exceto Ltda. e S.A.) | 92946 · 21 q | 140 min |
| 13 | Direito Tributário | Jurisprudência (Blocos A e B) | 92322 · 19 q | 40 min |
| 14 | Economia e Finanças Públicas | [MACRO] Bloco A (Contas Nacionais, BP, Clássico) | 92582 · 21 q | 45 min |
| 15 | AFO e Direito Financeiro | Bloco B (PPA, LDO, LOA, emendas, ciclo) | 91668 · 21 q | 35 min |
| 16 | Direito Administrativo | Bloco B (Responsabilidade Civil; LAI; LGPD; Bens) | 93005 · 28 q | 40 min |

Por onde começar, se houver sobra: **R8** (Passivo e PL, onde está a DMPL que falhou 5 vezes em 10/11), **R13** (Jurisprudência tributária: denúncia espontânea e Súmula 653) e **R9** (ICMS na CF).

Contexto e decisões: [[Plano de ação SEFAZ RS#Meta 4 do Guruja (10/11 a 16/11)]] e, das anteriores, [[Plano de ação SEFAZ RS#Meta 3 do Guruja (03/11 a 09/11)]], [[Plano de ação SEFAZ RS#Meta 2 do Guruja (27/10 a 02/11)]] e [[Plano de ação SEFAZ RS#Meta 1 do Guruja (20/10 a 27/10)]].
