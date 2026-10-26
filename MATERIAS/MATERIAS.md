---
tipo: indice
---

# Matérias

Um botão por nota de matéria. Clique para abrir; Cmd+clique abre em outra aba. A lista se monta lendo a pasta, então matéria nova aparece sozinha.

```dataviewjs
// Índice da pasta MATERIAS: botões em 3 colunas, agrupados por bloco.
const porNome = (a, b) => a.file.name.localeCompare(b.file.name, "pt");
const todas = dv.pages('"MATERIAS"').where((p) => p.file.name !== "MATERIAS").array();
// A LTE do RS mora em SEFAZ RS/, mas é matéria do Bloco 2 e a mais importante do foco atual.
const lteRS = dv.page("SEFAZ RS/P2 - Legislação Tributária Estadual (RS)");

const grupos = [
  ["Bloco 1 (P1)", "P1 - ", todas.filter((p) => p.file.name.startsWith("P1 - "))],
  ["Bloco 2 (P2)", "P2 - ", todas.filter((p) => p.file.name.startsWith("P2 - ")).concat(lteRS ? [lteRS] : [])],
  ["Mapas (MOC)", "MOC - ", todas.filter((p) => p.file.name.startsWith("MOC - "))],
];

for (const [titulo, prefixo, paginas] of grupos) {
  if (!paginas.length) continue;
  dv.header(3, `${titulo} · ${paginas.length}`);
  const caixa = dv.container.createEl("div", { cls: "indice-botoes" });
  for (const p of paginas.sort(porNome)) {
    caixa.createEl("a", {
      text: p.file.name.replace(prefixo, ""),
      cls: "internal-link botao",
      attr: { href: p.file.path, "data-href": p.file.path },
    });
  }
}
```
