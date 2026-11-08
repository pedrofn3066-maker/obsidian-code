---
tipo: painel
---

# Hoje

<div class="botoes-painel"><a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=planodia01">📅 Plano do dia</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=s1ontem01">🧠 S1 - Revisão de ontem</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=fechasemana01">📊 Fechamento da semana</a></div>

```dataviewjs
// Cadernos de hoje com selo de % (06/11/2026; antes era DQL). Selo: .nx-selo do painel.css.
const selo = (a, t) => {
  if (!t) return "—";
  const p = Math.round((1000 * a) / t) / 10, s = document.createElement("span");
  s.className = "nx-selo " + (p < 60 ? "ruim" : p < 80 ? "medio" : "bom");
  s.textContent = p.toFixed(1).replace(".", ",") + "%";
  return s;
};
const hoje = dv.date("today").toFormat("yyyy-MM-dd");
const cad = dv.pages('"Questoes/Diario"')
  .where((p) => p.materia && p.data && dv.date(p.data)?.toFormat("yyyy-MM-dd") === hoje)
  .sort((p) => String(p.slot ?? ""), "asc");

// Total do dia em cima do quadro por matéria (pedido do Pedro, 08/11/2026).
dv.header(2, "Total do dia");
const T = cad.array().reduce((x, p) => x + (Number(p.total) || 0), 0);
const A = cad.array().reduce((x, p) => x + (Number(p.acertos) || 0), 0);
dv.table(["Questões", "Acertos", "% acerto"], [[T, A, selo(A, T)]]);

dv.el("hr", "");   // linha separando o total do quadro por matéria (08/11/2026)

dv.table(["Matéria", "Assuntos", "Slot", "Q", "Ac", "%", "Observação"],
  cad.map((p) => [p.materia, p.assuntos, p.slot, p.total, p.acertos, selo(Number(p.acertos) || 0, Number(p.total) || 0), p.tec]));
```
