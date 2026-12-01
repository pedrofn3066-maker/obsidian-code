---
tipo: painel
---
# Diário por dia

Índice vivo de `Questoes/Diario/`: um callout por dia, **mais novo no topo** (o de hoje vem aberto). Não precisa editar: cada nota nova do Diario aparece sozinha. As notas continuam soltas na pasta porque os scripts (`plano-dia`, `qf-diario`, `fechamento-semana`…) leem uma por uma.

```dataviewjs
const PASTA = "Questoes/Diario";
const MESES = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"];
const SEMANA = ["dom","seg","ter","qua","qui","sex","sáb"];
let setIcon = null;
try { setIcon = require("obsidian").setIcon; } catch (e) {}

const iso = p => {
  const d = p.data;
  if (d && d.toISODate) return d.toISODate();
  if (d) return String(d).slice(0, 10);
  const m = p.file.name.match(/^\d{4}-\d{2}-\d{2}/);
  return m ? m[0] : null;
};
const num = v => (typeof v === "number" ? v : parseInt(v)) || 0;
const pct = (a, t) => (t ? Math.round(100 * a / t) + "%" : "—");

const dias = {};
for (const p of dv.pages(`"${PASTA}"`)) {
  if (p.file.folder !== PASTA) continue;
  const d = iso(p);
  if (!d || !/^\d{4}-\d{2}-\d{2}$/.test(d)) continue;
  (dias[d] = dias[d] || []).push(p);
}
const ordem = Object.keys(dias).sort().reverse();
const hoje = moment().format("YYYY-MM-DD");

function abrir(el, path) {
  el.addEventListener("click", ev => {
    ev.preventDefault();
    app.workspace.openLinkText(path, "", ev.ctrlKey || ev.metaKey);
  });
}

function callout(pai, titulo, aberto) {
  const box = pai.createDiv({ cls: "callout is-collapsible" + (aberto ? "" : " is-collapsed") });
  box.setAttr("data-callout", "calendar");
  const tt = box.createDiv({ cls: "callout-title" });
  const ic = tt.createDiv({ cls: "callout-icon" });
  if (setIcon) setIcon(ic, "calendar");
  tt.createDiv({ cls: "callout-title-inner", text: titulo });
  const fold = tt.createDiv({ cls: "callout-fold" + (aberto ? "" : " is-collapsed") });
  if (setIcon) setIcon(fold, "chevron-down");
  const ct = box.createDiv({ cls: "callout-content" });
  ct.style.display = aberto ? "" : "none";
  tt.style.cursor = "pointer";
  tt.addEventListener("click", () => {
    const fechar = ct.style.display !== "none";
    ct.style.display = fechar ? "none" : "";
    box.toggleClass("is-collapsed", fechar);
    fold.toggleClass("is-collapsed", fechar);
  });
  return ct;
}

const raiz = dv.container;
let mesAtual = null;
for (const [i, d] of ordem.entries()) {
  const [y, m, dd] = d.split("-").map(Number);
  const mes = `${MESES[m - 1]} de ${y}`;
  if (mes !== mesAtual) {
    raiz.createEl("h2", { text: mes.charAt(0).toUpperCase() + mes.slice(1) });
    mesAtual = mes;
  }
  const notas = dias[d].sort((a, b) =>
    String(a.slot || "~").localeCompare(String(b.slot || "~")) || a.file.name.localeCompare(b.file.name));
  const tot = notas.reduce((s, p) => s + num(p.total), 0);
  const ac = notas.reduce((s, p) => s + num(p.acertos), 0);
  const sem = SEMANA[new Date(y, m - 1, dd).getDay()];
  const titulo = `${String(dd).padStart(2, "0")}/${String(m).padStart(2, "0")} (${sem}) · ${notas.length} nota(s) · ${ac}/${tot} (${pct(ac, tot)})`;
  const ct = callout(raiz, titulo, d === hoje || i === 0);

  const tb = ct.createEl("table");
  const hr = tb.createEl("thead").createEl("tr");
  for (const h of ["Nota", "Slot", "Origem", "Acertos", "%", "QuestFlow"]) hr.createEl("th", { text: h });
  const body = tb.createEl("tbody");
  for (const p of notas) {
    const tr = body.createEl("tr");
    const a = tr.createEl("td").createEl("a", { cls: "internal-link", text: p.file.name.replace(/^\d{4}-\d{2}-\d{2}\s*/, "") });
    a.setAttr("href", p.file.path);
    abrir(a, p.file.path);
    tr.createEl("td", { text: p.slot ? String(p.slot) : "" });
    tr.createEl("td", { text: p.origem ? String(p.origem) : "" });
    tr.createEl("td", { text: `${num(p.acertos)}/${num(p.total)}` });
    tr.createEl("td", { text: pct(num(p.acertos), num(p.total)) });
    tr.createEl("td", { text: p.bloco_qf ? String(p.bloco_qf) : "" });
  }
}
if (!ordem.length) dv.paragraph("Nenhuma nota com data em " + PASTA + ".");
```
