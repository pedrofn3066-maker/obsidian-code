---
tipo: painel
atualizado: 2026-10-26
---

# 00 INÍCIO

Foco: **SEFAZ-RS (FCC)**, edital pendente. Sentar, abrir esta nota e seguir a ordem. Nada além do que está aqui precisa ser aberto durante o estudo.

<div class="botoes-painel"><a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=planodia01">📅 Plano do dia</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=s1ontem01">🧠 Revisão de ontem</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=fechasemana01">📊 Fechamento da semana</a></div>

## Hoje

```dataviewjs
// Lê a grade da semana (Painel/Slots) e mostra só a linha de hoje.
const txt = await dv.io.load("Painel/Slots (Grade Semanal).md");
const linhas = txt.split("\n");
const i0 = linhas.findIndex((l) => /^## Grade semanal.*SEFAZ-RS/.test(l));
const tab = [];
for (let i = i0 + 1; i0 >= 0 && i < linhas.length; i++) {
  const l = linhas[i];
  if (/^## /.test(l)) break;
  if (l.startsWith("|") && !/^\|\s*-/.test(l)) tab.push(l.split("|").slice(1, -1).map((c) => c.trim()));
}
const nomes = ["Domingo", "Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado"];
const hoje = nomes[new Date().getDay()];
const cab = tab[0];
const dia = tab.find((r) => r[0].normalize("NFC") === hoje.normalize("NFC"));
if (!dia) {
  dv.paragraph("Não achei a linha de hoje na grade. Abra o [[Slots (Grade Semanal)]].");
} else {
  const slots = cab.slice(1).map((h, k) => [h, dia[k + 1]]);
  dv.paragraph(`**${hoje}**`);
  dv.table(["Ordem", "Quando", "O que"], [
    [1, "S1 · 30 min", "Revisar o que errei ontem"],
    ...slots.map(([h, m], k) => [k + 2, h, m]),
    [slots.length + 2, "Depois de cada slot", "Registrar os erros (leitura, lacuna ou exceção)"],
  ]);
}
```

## Ordem do dia

| Passo | Faça | Abra |
| --- | --- | --- |
| 1 | Revisar o que errei ontem | [[S1 - Revisão de ontem]] |
| 2 | Para cada slot da tabela acima: ver o item, estudar e treinar com `/aula` | [[Plano do dia]] |
| 3 | Atividade do Guruja da semana | [[Meta Guruja]] |
| 4 | Fechar o dia: conferir se todos os cadernos entraram | [[Dia]] |
| Domingo | Simulado, correção e balanço da semana | [[Fechamento da semana]] |

**Não sei o que fazer agora:** peça ao Claude "plano de hoje" e vá um passo de cada vez.

## O que fazer na próxima sessão de cada matéria

[[Agenda]] traz a tabela viva, uma linha por matéria que já treinei.

> [!abstract]- Semana inteira (grade SEFAZ-RS)
> Fonte: [[Slots (Grade Semanal)]]. Cada dia tem no máximo 4 matérias; nada fica esquecido, só não é hoje.
>
> | Dia | S2 · 90 min | S3 · 90 min | S4 · 60 min | S5 · 90 min |
> | --- | --- | --- | --- | --- |
> | Segunda | LTE gaúcha (RS) | Contabilidade Avançada | Constitucional e Administrativo | Direito Tributário |
> | Terça | LTE nacional | Contabilidade Avançada e Custos | Rodízio: Empresarial, Civil, Penal | Fluência de Dados |
> | Quarta | LTE gaúcha (RS) | Direito Tributário | Economia e Finanças Públicas | Reforma Tributária |
> | Quinta | Contabilidade Avançada | LTE (RS): ITCD, IPVA, PAT | Mat. Financeira, Estatística, RLM | Auditoria fiscal (EFD/NF-e) |
> | Sexta | LTE gaúcha (RS) | Direito Tributário | Português, Inglês e Administração | Fluência de Dados e TI |
> | Sábado | Contabilidade de Custos | LTE: questões FCC | Direito Financeiro e CASP | Discursiva |
> | Domingo | Simulado FCC | Simulado FCC | Correção com caderno de erros (2 h) | Fechamento da semana (1 h) |

> [!note]- Quando o plano mandar
> | O quê | Nota |
> | --- | --- |
> | Fila do que revisar | [[Fila de revisão]] · [[Fila de reforço]] · [[Agenda de releitura]] |
> | Onde está o ponto | [[Ganho potencial]] · [[Diagnóstico de erro]] |
> | O que já fiz hoje | [[Hoje]] |
> | Concurso: o que se sabe e o plano | [[SEFAZ RS]] · [[Plano de ação SEFAZ RS]] |
> | Anotações rápidas | [[Capturas]] · [[Duvidas]] |
> | Progresso do cofre, em gráfico (só no domingo) | [Progresso do Nexus](https://claude.ai/artifact/6Gf6nFPVSjm5NCjZu71nfA) · para atualizar, peça "atualiza o painel" |

> [!note]- Consultar (não é para estudar agora)
> Abrir só para **procurar uma coisa específica**, nunca para "dar uma olhada".
>
> - Matérias: [[MATERIAS]] · Cadernos de erros: [[Erradas]]
> - Aulas já feitas: [[Questoes/Aula/Aula|Aula]] · [[Claude - Controle de Estudos Diários]]
> - PDFs a absorver: pasta `inbox/` · Biblioteca: `MATERIAL/`, `wiki/concepts`
> - Provas e cobertura: [[Leitura de provas anteriores]] · [[Cobertura VINTEUM]]
> - Tudo o que não é do estudo diário: [[Detalhes/Detalhes|Detalhes]] (nada foi apagado)
