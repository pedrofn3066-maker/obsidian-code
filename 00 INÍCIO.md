---
tipo: painel
cssclasses:
  - inicio
atualizado: 2026-12-17
---

# 00 INÍCIO

<div class="botoes-painel"><a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=planodia01">📅 Plano do dia</a> <a class="botao" href="obsidian://open?vault=nexus&amp;file=Revisar%20hoje">🔁 Revisar hoje</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=leitura01">📖 Leitura do dia</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=s1ontem01">🧠 Revisão de ontem</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=fechasemana01">📊 Fechamento da semana</a> <a class="botao" href="https://claude.ai/artifact/6Gf6nFPVSjm5NCjZu71nfA">📈 Progresso</a></div>

```dataviewjs
// Cards do topo (06/11/2026): lê Questoes/Diario e a linha "Hoje" do Painel/Fila de revisão por tópico.
const iso = (d) => d.toFormat ? d.toFormat("yyyy-MM-dd") : String(d).slice(0, 10);
// Olho (19/11/2026): oculta os números de questões feitas (hoje, 7 dias, 14 dias e a Meta da semana), para estudar
// pelo aprendizado e não pela contagem. Oculto por padrão; o estado fica no localStorage deste aparelho e vale para os dois blocos.
const OLHO_ABERTO = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3.2"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/></svg>`;
const OLHO_FECHADO = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 9.5c2.5 3.2 5.6 4.8 9 4.8s6.5-1.6 9-4.8"/><path d="M6.4 12.6 5 15M9.9 14l-.6 2.7M12 14.3v2.9M14.1 14l.6 2.7M17.6 12.6l1.4 2.4"/></svg>`;
const NX_CHAVE = "nx-ocultar-qhoje";
const nxOculto = () => localStorage.getItem(NX_CHAVE) !== "0";
const sens = (v) => `<span class="nx-sens"><span class="v">${v}</span><span class="m">•••</span></span>`;
const nxAplicar = () => {
  const o = nxOculto();
  document.body.classList.toggle("nx-oculto", o);
  document.querySelectorAll(".nx-olho").forEach((b) => { b.innerHTML = o ? OLHO_FECHADO : OLHO_ABERTO; b.title = o ? "Mostrar números de questões" : "Ocultar números de questões"; });
  document.querySelectorAll(".nx-dia[data-q]").forEach((d) => { d.title = o ? d.dataset.d : `${d.dataset.d}: ${d.dataset.q} questões`; });
};
const nxLigar = (raiz) => raiz.querySelectorAll(".nx-olho").forEach((b) => b.addEventListener("click", (e) => {
  e.preventDefault(); e.stopPropagation(); localStorage.setItem(NX_CHAVE, nxOculto() ? "0" : "1"); nxAplicar();
}));
const hojeD = dv.date("today");
const hoje = iso(hojeD);
const cad = dv.pages('"Questoes/Diario"').where((p) => p.tipo === "caderno" && p.data && !p.file.name.startsWith("_"));
const porDia = {};
for (const p of cad) { const k = iso(p.data); (porDia[k] ??= { t: 0, a: 0 }); porDia[k].t += Number(p.total) || 0; porDia[k].a += Number(p.acertos) || 0; }
const dias = (n) => [...Array(n)].map((_, i) => iso(hojeD.minus({ days: n - 1 - i })));
const ult7 = dias(7);
let t7 = 0, a7 = 0; for (const k of ult7) if (porDia[k]) { t7 += porDia[k].t; a7 += porDia[k].a; }
const pct7 = t7 ? Math.round((100 * a7) / t7) : null;
let seq = 0; for (let i = 0; ; i++) { const k = iso(hojeD.minus({ days: i })); if (porDia[k]?.t) seq++; else if (i === 0) continue; else break; }
const qHoje = porDia[hoje]?.t ?? 0;

// Fila de revisão (gerada por PY/revisao-fila.py)
let voltam = null, ilusao = null, reler = 0, refazer = 0, gerado = "";
try {
  const fila = await dv.io.load("Painel/Fila de revisão por tópico.md");
  gerado = (fila.match(/^gerado:\s*(.+)$/m) || [])[1] || "";
  const linha = (fila.match(/^\*\*Hoje \(.+$/m) || [""])[0];
  voltam = Number((linha.match(/(\d+) conceito\(s\) voltam hoje/) || [])[1] ?? NaN);
  ilusao = Number((linha.match(/(\d+) ilusão\(ões\) de saber/) || [])[1] ?? NaN);
  reler = Number((linha.match(/(\d+) tópico\(s\) para reler/) || [])[1] ?? 0);
  refazer = Number((linha.match(/(\d+) para refazer/) || [])[1] ?? 0);
} catch (e) {}
const selo = (p) => p == null ? "—" : `<span class="nx-selo ${p < 60 ? "ruim" : p < 80 ? "medio" : "bom"}">${p}%</span>`;
const el = (html) => { const d = dv.el("div", ""); d.innerHTML = html; return d; };

const filaHoje = gerado.startsWith(hojeD.toFormat("dd/MM/yyyy"));
if (!filaHoje) el(`<div class="nx-alerta"><div><b>Fila de revisão desatualizada</b><small>Gerada em ${gerado || "?"}. Os números de revisão abaixo são dessa data.</small></div><a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=filarevisao01">🔁 Regerar</a></div>`);

el(`<div class="nx-cards">
<a class="nx-card" href="obsidian://open?vault=nexus&amp;file=Revisar%20hoje" style="text-decoration:none;color:inherit"><div class="nx-num ${(ilusao + reler + refazer) > 0 ? "alerta" : ""}">${Number.isFinite(ilusao) ? ilusao + reler + refazer : "—"}</div><div class="nx-rot">Para revisar hoje →</div></a>
<div class="nx-card nx-card-olho"><button class="nx-olho" aria-label="Mostrar ou ocultar números de questões"></button><div class="nx-num">${sens(qHoje)}</div><div class="nx-rot">Questões hoje</div></div>
<div class="nx-card"><div class="nx-num">${selo(pct7)}</div><div class="nx-rot">Acerto 7 dias · ${sens(t7)} questões</div></div>
<div class="nx-card"><div class="nx-num">${seq}</div><div class="nx-rot">Dias seguidos</div></div>
</div>`);

const q14 = dias(14).map((k) => `<div class="nx-dia ${porDia[k]?.t ? "cheio" : ""} ${k === hoje ? "hoje" : ""}" data-d="${k.slice(8)}/${k.slice(5, 7)}" data-q="${porDia[k]?.t ?? 0}"></div>`).join("");
el(`<div class="nx-seq"><div class="nx-rot">Últimos 14 dias</div><div class="nx-dias">${q14}</div></div>`);
nxLigar(dv.container);
nxAplicar();
```

## Hoje

```dataviewjs
// Lê a grade da semana (Painel/Slots) e mostra só a linha de hoje.
const txt = await dv.io.load("Painel/Slots (Grade Semanal).md");
const linhas = txt.split("\n");
const i0 = linhas.findIndex((l) => /^## Grade semanal.*RFB/.test(l));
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
  const slots = cab.slice(1).map((h, k) => [h, dia[k + 1]]).filter(([, m]) => m);  // domingo não tem S6
  const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  const linhasHoje = [["S1 · 30 min", "Revisar o que errei ontem"], ...slots];
  dv.el("div", "").innerHTML = `<div class="nx-linhas">${linhasHoje.map(([q, o]) => `<div class="nx-linha"><span class="q">${esc(q.replace(/(\d)min/, "$1 min"))}</span><span class="t">${esc(o)}</span></div>`).join("")}</div>`;
}
```

## Semana

```dataviewjs
// Meta da semana do cofre (14/11/2026, no lugar da meta do Guruja): lê o bloco json de Painel/Fechamento da semana
// (meta_semana, gravada por PY/fechamento-semana.py) e soma o Questoes/Diario da semana corrente por `bloco`.
const iso = (d) => d.toFormat ? d.toFormat("yyyy-MM-dd") : String(d).slice(0, 10);
// Olho (19/11/2026): oculta os números de questões feitas (hoje, 7 dias, 14 dias e a Meta da semana), para estudar
// pelo aprendizado e não pela contagem. Oculto por padrão; o estado fica no localStorage deste aparelho e vale para os dois blocos.
const OLHO_ABERTO = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3.2"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/></svg>`;
const OLHO_FECHADO = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 9.5c2.5 3.2 5.6 4.8 9 4.8s6.5-1.6 9-4.8"/><path d="M6.4 12.6 5 15M9.9 14l-.6 2.7M12 14.3v2.9M14.1 14l.6 2.7M17.6 12.6l1.4 2.4"/></svg>`;
const NX_CHAVE = "nx-ocultar-qhoje";
const nxOculto = () => localStorage.getItem(NX_CHAVE) !== "0";
const sens = (v) => `<span class="nx-sens"><span class="v">${v}</span><span class="m">•••</span></span>`;
const nxAplicar = () => {
  const o = nxOculto();
  document.body.classList.toggle("nx-oculto", o);
  document.querySelectorAll(".nx-olho").forEach((b) => { b.innerHTML = o ? OLHO_FECHADO : OLHO_ABERTO; b.title = o ? "Mostrar números de questões" : "Ocultar números de questões"; });
  document.querySelectorAll(".nx-dia[data-q]").forEach((d) => { d.title = o ? d.dataset.d : `${d.dataset.d}: ${d.dataset.q} questões`; });
};
const nxLigar = (raiz) => raiz.querySelectorAll(".nx-olho").forEach((b) => b.addEventListener("click", (e) => {
  e.preventDefault(); e.stopPropagation(); localStorage.setItem(NX_CHAVE, nxOculto() ? "0" : "1"); nxAplicar();
}));
const hojeD = dv.date("today");
const seg = hojeD.minus({ days: hojeD.weekday - 1 });
const dom = seg.plus({ days: 6 });
let ms = null, inicio = "";
try {
  const txt = await dv.io.load("Painel/Fechamento da semana.md");
  const dados = JSON.parse((txt.match(/```json\n([\s\S]*?)\n```/) || [])[1]);
  ms = dados.meta_semana; inicio = dados.semana_inicio;
} catch (e) {}
if (!ms) {
  dv.paragraph("Sem meta gravada. Rode o [[Fechamento da semana]] (botão 📊 no topo).");
} else {
  const feito = {};
  let total = 0;
  for (const p of dv.pages('"Questoes/Diario"').where((p) => p.tipo === "caderno" && p.data)) {
    const k = iso(p.data);
    if (k < iso(seg) || k > iso(dom)) continue;
    const q = Number(p.total) || 0;
    feito[p.bloco] = (feito[p.bloco] || 0) + q; total += q;
  }
  const pct = ms.total ? Math.round((100 * total) / ms.total) : 0;
  const diaSem = hojeD.weekday; // 1 = segunda
  const esperado = Math.round((ms.total * Math.min(diaSem, 6)) / 6);
  const aviso = inicio === iso(seg) ? "" : inicio > iso(seg)
    ? ` · meta calculada para a semana de ${inicio.slice(8)}/${inicio.slice(5, 7)}, usada aqui como referência`
    : " · fechamento de semana anterior: rode o 📊 Fechamento da semana";
  const el = (html) => { const d = dv.el("div", ""); d.innerHTML = html; return d; };
  el(`<div class="nx-cards" style="grid-template-columns:1fr 1fr">
<div class="nx-card nx-card-olho"><button class="nx-olho" aria-label="Mostrar ou ocultar números de questões"></button><div class="nx-num ${total < esperado ? "alerta" : ""}">${sens(total)} / ${ms.total}</div><div class="nx-rot">Questões na semana · ${sens(pct + "%")}</div></div>
<div class="nx-card"><div class="nx-num">${sens(Math.max(0, Math.ceil((ms.total - total) / Math.max(1, 7 - diaSem))))}</div><div class="nx-rot">Por dia para fechar</div></div>
</div>`);
  const linhas = Object.entries(ms.blocos).filter(([, m]) => m.questoes > 0)
    .map(([b, m]) => [b, feito[b] || 0, m.questoes]).sort((a, b) => (a[1] - a[2]) - (b[1] - b[2]))
    .map(([b, f, m]) => `<div class="nx-linha"><span class="t">${b}</span><span class="d">${sens(f)} de ${m}</span></div>`);
  el(`<details class="nx-mais"><summary>Por matéria, da mais atrasada para a mais adiantada${aviso}</summary><div class="nx-linhas">${linhas.join("")}</div></details>`);
  nxLigar(dv.container);
  nxAplicar();
}
```

> [!abstract]- Ordem do dia: qual ferramenta em cada momento
> | Passo | Faça | Com |
> | --- | --- | --- |
> | 1 | Revisar o que errei ontem (S1 em texto) e o que ficou devendo: o passo a passo está no [[Revisar hoje]] | `/revisao` |
> | 2 | Cada slot da tabela acima, na ordem e no tempo do plano | `/slot` · [[Plano do dia]] |
> | 3 | Caderno do TEC no assunto que o plano indicou (chip **TEC**); erro entra na hora | [[Plano do dia]] · `/tec-erros` (no Mac) |
> | 4 | Fechar o dia: cadernos do TEC no Diario | `/importar-tec` (no Mac) |
> | Domingo | Simulado, correção e balanço da semana | [[Fechamento da semana]] |
>
> **Sob demanda, fora da ordem:** `/aula` (um trecho que eu escolho), `/tutor` (entender ou memorizar), `/tirar-duvida` (uma pergunta), `/absorver-caderno` (pontos de um caderno do TEC).

```dataviewjs
// Semana inteira, lida da grade RFB de Painel/Slots (nada copiado à mão: mudou a grade, muda aqui).
const txt = await dv.io.load("Painel/Slots (Grade Semanal).md");
const linhas = txt.split("\n");
const i0 = linhas.findIndex((l) => /^## Grade semanal.*RFB/.test(l));
const tab = [];
for (let i = i0 + 1; i0 >= 0 && i < linhas.length; i++) {
  const l = linhas[i];
  if (/^## /.test(l)) break;
  if (l.startsWith("|") && !/^\|\s*-/.test(l)) tab.push(l.split("|").slice(1, -1).map((c) => c.trim()));
}
const esc = (s) => (s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;");
if (!tab.length) {
  dv.paragraph("Não achei a grade RFB. Abra o [[Slots (Grade Semanal)]].");
} else {
  const [cab, ...dias] = tab;
  const th = cab.map((c) => `<th>${esc(c.replace(/(\d)min/, "$1 min"))}</th>`).join("");
  const trs = dias.map((r) => `<tr>${cab.map((_, k) => `<td>${esc(r[k] || "—")}</td>`).join("")}</tr>`).join("");
  dv.el("div", "").innerHTML = `<details><summary>Semana inteira (grade RFB)</summary><table><thead><tr>${th}</tr></thead><tbody>${trs}</tbody></table></details>`;
}
```

> [!pilulas] Quando o plano mandar
> [[Revisar hoje|🔁 Revisar hoje]] [[Agenda|🗓️ Agenda]] [[Flashcards|🃏 Flashcards]] [[RFB|🏛️ RFB]] [[Plano de ação RFB|🗺️ Plano de ação]] [[Capturas|📥 Capturas]] [[Duvidas|❓ Dúvidas]]

> [!note]- Consultar (não é para estudar agora)
> Abrir só para **procurar uma coisa específica**, nunca para "dar uma olhada".
>
> - Matérias: [[MATERIAS]] · Cadernos de erros: [[Erradas]]
> - Revisão em detalhe (o [[Revisar hoje]] já resume): [[Fila de revisão por tópico]] · [[Agenda de releitura]] · [[S1 - Revisão de ontem]]
> - Aulas já feitas: [[Questoes/Aula/Aula|Aula]] · [[Claude - Controle de Estudos Diários]]
> - Questões feitas, dia a dia (mais novo no topo): [[Diário por dia]]
> - PDFs a absorver: pasta `inbox/` · Biblioteca: `MATERIAL/`, `wiki/concepts`
> - Provas resolvidas e análise da FGV: [[Provas]] · [[Inteligência FGV]] · [[RFB]]
> - Painéis do domingo e de consulta: [[Fila de reforço]] · [[Diagnóstico de erro]] · [[Detalhes/Painel/Hoje|Feito hoje]] · [[Dia]] (em `Detalhes/Painel/`)
> - Análise quantitativa (TRI, Bayes, Brier): [[Análise]] (em `Detalhes/Análise/`)
> - Tudo o que não é do estudo diário: [[Detalhes/Detalhes|Detalhes]] (o que não é da RFB saiu em 18/12/2026 e está na tag `arquivo-pre-rfb` do git)
