---
tipo: indice
---

# Cadernos de erros

Um botão por caderno de erros (`ERRO <matéria>`). Clique para abrir; Cmd+clique abre em outra aba. A lista se monta lendo a pasta, então caderno novo aparece sozinho.

Para filtrar os erros por matéria, heading, causa ou situação, abra o [[Banco.base|Banco de erros]] (gerado por `PY/erros-banco.py`).

```dataviewjs
// Índice da pasta Erradas: botões em 3 colunas, em ordem alfabética. Só a raiz: Erradas/Banco/ é o banco gerado.
const paginas = dv.pages('"Erradas"').where((p) => p.file.folder === "Erradas" && p.file.name !== "Erradas").array()
  .sort((a, b) => a.file.name.localeCompare(b.file.name, "pt"));
dv.header(3, `${paginas.length} cadernos`);
const caixa = dv.container.createEl("div", { cls: "indice-botoes" });
for (const p of paginas) {
  caixa.createEl("a", {
    text: p.file.name.replace(/^ERRO (P[12] - )?/, ""),
    cls: "internal-link botao",
    attr: { href: p.file.path, "data-href": p.file.path },
  });
}
```
