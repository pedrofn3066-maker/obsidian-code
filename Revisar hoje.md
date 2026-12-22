---
tipo: painel
cssclasses:
  - inicio
atualizado: 2026-12-17
---

# Revisar hoje

De cima para baixo, até onde o tempo der.

```dataviewjs
// Painel único de revisão (23/11/2026). Não calcula nada: lê o que PY/revisao-fila.py e PY/agenda-releitura.py
// já gravaram e mostra em ordem de ação. Mudou o formato desses painéis? Ajuste os regex abaixo.
const hojeD = dv.date("today");
const hojeBR = hojeD.toFormat("dd/MM/yyyy");
const ler = async (p) => { try { return await dv.io.load(p); } catch (e) { return ""; } };
const fila = await ler("Painel/Fila de revisão por tópico.md");
const rel = await ler("Painel/Agenda de releitura.md");

// Seções da fila: "## <título>" -> texto
const secoes = {};
for (const s of fila.split(/^## /m).slice(1)) secoes[s.split("\n")[0]] = s;
const sec = (ini) => Object.entries(secoes).find(([k]) => k.startsWith(ini))?.[1] || "";

// "[[P2 - X#- Heading;]]" -> link curto "Heading (X)"
const link = (alvo, extra = "") => {
  const [nota, h = ""] = alvo.split("#");
  const mat = nota.replace(/^P\d - /, "").replace(/^Legislação Tributária Estadual \(RS\)$/, "LTE RS");
  const tit = (h || nota).replace(/^[-\s]+/, "").replace(/[;.]$/, "").replace(/[\[\]|]/g, "");
  const curto = tit.length > 70 ? tit.slice(0, 70).replace(/\s\S*$/, "") + "…" : tit;
  return `[[${alvo}|${curto}]] · *${mat}*${extra}`;
};
const corta = (t, n) => (t.length > n ? t.slice(0, n).replace(/\s\S*$/, "") + "…" : t);
// Linhas de tabela "| [[alvo]] resto | por quê | peso | dom |"
const linhas = (txt) => txt.split("\n").filter((l) => l.startsWith("| [[")).map((l) => {
  const c = l.replace(/^\|\s*/, "").replace(/\s*\|\s*$/, "").split(/\s*\|\s*/);
  const m = c[0].match(/^\[\[([^\]]+)\]\](.*)$/) || [];
  return { alvo: m[1] || "", resto: (m[2] || "").trim(), pq: c[1] || "", peso: c[2] || "" };
}).filter((r) => r.alvo);

const gerado = (fila.match(/^gerado:\s*(.+)$/m) || [])[1] || "";
const md = [];

const el = (html) => { const d = dv.el("div", ""); d.innerHTML = html; return d; };
if (!gerado.startsWith(hojeBR)) {
  el(`<div class="nx-alerta"><div><b>A fila não é de hoje</b><small>Gerada em ${gerado || "?"}. Atualize e reabra esta nota; até lá a lista é a desse dia.</small></div><a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=filarevisao01">🔁 Atualizar</a></div>`);
}

// 🧱 Travados (PY/destravar.py; o registro de cada lote atualiza)
const trav = linhas(sec("🧱"));
// ① Ilusões de saber
const ilu = linhas(sec("🎯"));
// ② Reler / ③ Refazer / ④ Esquecimento
const reler = linhas(sec("1."));
const refazer = linhas(sec("2."));
// a fila corta cada seção em 25 linhas e diz quantas ficaram de fora: "(+3 tópico(s); rode com …)"
const cortados = (ini) => +((sec(ini).match(/\(\+(\d+) tópico\(s\)/) || [])[1] || 0);
const esq = linhas(sec("3.")).sort((a, b) => parseFloat(b.peso) - parseFloat(a.peso));

const MAX = 6; // ③ mostra os primeiros; o resto fica fechado e volta nos próximos dias
const total = Math.min(2, trav.length) * 10 + ilu.length * 2 + reler.length * 5 + Math.min(MAX, refazer.length) * 5;
const card = (n, rot, alerta) => `<div class="nx-card"><div class="nx-num ${alerta && n ? "alerta" : ""}">${n}</div><div class="nx-rot">${rot}</div></div>`;
el(`<div class="nx-cards">${trav.length ? card(trav.length, "🧱 Travados", true) : ""}${card(ilu.length, "① Ilusões de saber", true)}${card(reler.length, "② Reler antes")}${card(refazer.length + cortados("2."), "③ Refazer questões")}${card("~" + total + " min", "hoje, até o ③")}</div>`);

if (trav.length) {
  const nota = "Painel/Dia/Destravar " + hojeD.toFormat("yyyy-MM-dd");
  const tem = app.vault.getAbstractFileByPath(nota + ".md");
  const item = (r) => `${link(r.alvo)}: ${corta(r.pq, 110)}`;
  md.push(`> [!passo|agora] 🧱 Destravar primeiro · ~10 min cada, no máximo 2 hoje\n> Errei 3 das últimas 6. Mais questão não resolve: peça **me destrava em** e o tópico, no \`/revisao\` ou no \`/slot\`.${tem ? ` Já explicados hoje: [[${nota}|abrir a nota]].` : ""}\n>\n` +
    trav.slice(0, 2).map((r) => `> - ${item(r)}`).join("\n") +
    (trav.length > 2 ? `\n>\n> > [!passo|ignorar]- Mais ${trav.length - 2}, para os próximos dias\n` + trav.slice(2).map((r) => `> > - ${item(r)}`).join("\n") : ""));
}

if (ilu.length) {
  md.push(`> [!passo|agora] ① Agora · ~${ilu.length * 2} min · digite \`/revisao\`\n> Errei achando que sabia.${trav.length ? "" : " A \`/revisao\` começa por estes."}\n>\n` +
    ilu.map((r) => `> - ${link(r.alvo)}: ${corta(r.resto.replace(/^—\s*/, ""), 90)}`).join("\n"));
} else {
  md.push("> [!passo|agora] ① Nenhuma ilusão de saber esperando. Pode ir direto ao ②.");
}

if (reler.length) {
  md.push(`> [!passo|agora] ② Reler antes de treinar · ~${reler.length * 5} min\n> Errei por não saber. Ler o trecho primeiro, questões depois.\n>\n` +
    reler.map((r) => `> - ${link(r.alvo)}${/sem conteúdo escrito/.test(r.pq) ? " · ⚠️ ainda sem texto" : ""}`).join("\n"));
}

if (refazer.length) {
  const resto = refazer.slice(MAX);
  md.push(`> [!passo|agora] ③ Refazer questões · ~${Math.min(MAX, refazer.length) * 5} min · no \`/slot\` ou no TEC\n> O erro foi de atenção e a correção já está escrita. Só refazer.\n>\n` +
    refazer.slice(0, MAX).map((r) => `> - ${link(r.alvo)}`).join("\n") +
    (resto.length ? `\n>\n> > [!passo|ignorar]- Mais ${resto.length + cortados("2.")}, para os próximos dias\n` + resto.map((r) => `> > - ${link(r.alvo)}`).join("\n") : ""));
}

// ④ Flashcards vencidos (Flashcards.md: baralhos .json de Detalhes/Anki e o estado-flashcards.json)
let fcVenc = 0;
const fcPorMat = {};
try {
  const ad = app.vault.adapter, PASTA = "Detalhes/Anki";
  const est = JSON.parse(await ad.read(PASTA + "/estado-flashcards.json")).cards || {};
  const hojeISO = hojeD.toFormat("yyyy-MM-dd");
  for (const f of (await ad.list(PASTA)).files.filter((f) => f.endsWith(".json") && !f.endsWith("estado-flashcards.json"))) {
    const d = JSON.parse(await ad.read(f));
    if (!Array.isArray(d.cards)) continue;
    const mat = String(d.baralho || "").split("::")[0].replace(/^P\d - /, "") || "Sem matéria";
    for (const c of d.cards) {
      const s = est[f.split("/").pop() + "|" + c.frente];
      if (s && s.p <= hojeISO) { fcVenc++; fcPorMat[mat] = (fcPorMat[mat] || 0) + 1; }
    }
  }
} catch (e) {}
if (fcVenc) {
  md.push(`> [!passo|depois] ④ Flashcards vencidos · ~${Math.ceil(fcVenc / 2)} min · abra os [[Flashcards]]\n> **${fcVenc} cards** voltam hoje.`);
}

if (esq.length) {
  const top = esq.slice(0, 5);
  md.push(`> [!passo|depois]- ⑤ Se sobrar tempo: tópicos esfriando (${esq.length + cortados("3.")})\n> Os 5 de maior peso. O resto o \`/slot\` puxa aos poucos.\n>\n` +
    top.map((r) => `> - ${link(r.alvo)}`).join("\n"));
}

// ⑤ Notas inteiras (Agenda de releitura)
const notas = [...rel.matchAll(/^\| \[\[([^\]]+)\]\] \|[^|]*\|[^|]*\|[^|]*\|[^|]*\| ([^|]+) \|/gm)]
  .map((m) => ({ nota: m[1], sit: m[2].trim() }))
  .filter((n) => /vencida|vence hoje/.test(n.sit));
if (notas.length) {
  md.push(`> [!passo|depois]- ⑥ Nota inteira para reler esta semana (${notas.length})\n> Releitura corrida da nota (não questões), numa janela livre da semana. Depois de reler, ponha \`revisado: ${hojeD.toFormat("yyyy-MM-dd")}\` no frontmatter da nota.\n>\n` +
    notas.map((n) => `> - [[${n.nota}]]: ${n.sit}`).join("\n"));
}


dv.paragraph(md.join("\n\n"));
```

> [!passo|ignorar]- O que é cada coisa
> - **Travado:** 3 erros nas últimas 6 respostas do tópico, sem contar desatenção. Sai da lista quando é explicado; volta se os erros continuarem.
> - **Ilusão de saber:** você respondeu com `!` (certeza) e errou. Vai primeiro porque, sem treino, você repete o erro com a mesma confiança na prova.
> - **Reler × refazer:** a diferença está no tipo do erro. Errou por **não saber** (`desconhecimento`, ou menos de 60% de acerto) → reler o heading antes. Errou por **atenção**, com a correção já escrita → só refazer questões.
> - **Esfriando:** tópico que passou do intervalo da escada (1/2/4/7/15/30/60 dias, de `PY/espacamento.py`) sem ser visto.
> - **Peso:** quanto o tópico vale no edital, pelo checklist VINTEUM da nota.
> - **Cores:** dourado é para fazer agora (🧱 a ③), oliva é para quando der (④ a ⑥), cinza não precisa abrir.
> - **Tempo (~):** estimativa grosseira deste painel: 10 min por destravada (até 2), 2 min por ilusão e 5 min por tópico de ② e ③.
> - **De onde vem:** tudo sai da [[Fila de revisão por tópico]] e da [[Agenda de releitura]], que os scripts regeram (o 📅 Plano do dia regera as duas quando são de outro dia). A **[[Agenda]]** é outra coisa: o recado da última aula de cada matéria, para quando a matéria cair no slot.

> [!pilulas] Ir para
> [[00 INÍCIO|🏠 00 INÍCIO]] [[Agenda|🗓️ Agenda]] [[Flashcards|🃏 Flashcards]] [[Fila de revisão por tópico|🔍 Fila completa]] [[Agenda de releitura|📖 Releitura]]
