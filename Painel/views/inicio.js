// Painel do 00 INÍCIO (18/12/2026). Chamado por `await dv.view("Painel/views/inicio")`.
// Ao vivo: Questoes/Diario, a Fila de revisão, a grade RFB de Painel/Slots e a meta do Fechamento da semana.
// Do dia: Painel/dados/painel-rfb.json (PY/painel-rfb.py, regerado pelo botão 📅 Plano do dia): edital × domínio;
// Painel/dados/edital-rfb.json (PY/edital-verticalizado.py): a cota da semana do peso 2.
// Visual em painel.css (seção "Painel RFB"). Não ponha aqui motivo, critério nem data de script: só o que serve para agir.

const V = "nexus";
const abrir = (arq) => `obsidian://open?vault=${V}&file=${encodeURIComponent(arq)}`;
const rodar = (cmd) => `obsidian://shell-commands/?vault=${V}&execute=${cmd}`;
const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const iso = (d) => (d.toFormat ? d.toFormat("yyyy-MM-dd") : String(d).slice(0, 10));
const num = (x, casas = 0) => Number(x).toLocaleString("pt-BR", { minimumFractionDigits: casas, maximumFractionDigits: casas });
const pct = (x) => (x == null ? "—" : `${Math.round(100 * x)}%`);
const tom = (x, alvo = 0.8) => (x == null ? "vazio" : x >= alvo ? "bom" : x >= alvo - 0.12 ? "medio" : "ruim");
const raiz = dv.el("div", "", { cls: "rfb" });
const html = (s) => { const d = document.createElement("div"); d.innerHTML = s; while (d.firstChild) raiz.appendChild(d.firstChild); };

// ---------------------------------------------------------------- dados
const hojeD = dv.date("today");
const hoje = iso(hojeD);
let P = null;
try { P = JSON.parse(await dv.io.load("Painel/dados/painel-rfb.json")); } catch (e) {}
let cotaEd = null;
try { cotaEd = JSON.parse(await dv.io.load("Painel/dados/edital-rfb.json")).cota; } catch (e) {}

const porDia = {};
for (const p of dv.pages('"Questoes/Diario"').where((p) => p.tipo === "caderno" && p.data && !p.file.name.startsWith("_"))) {
  const k = iso(p.data);
  (porDia[k] ??= { t: 0, a: 0, bloco: {} });
  const t = Number(p.total) || 0;
  porDia[k].t += t; porDia[k].a += Number(p.acertos) || 0;
  porDia[k].bloco[p.bloco] = (porDia[k].bloco[p.bloco] || 0) + t;
}
const diasAtras = (n) => [...Array(n)].map((_, i) => iso(hojeD.minus({ days: n - 1 - i })));
let t7 = 0, a7 = 0;
for (const k of diasAtras(7)) if (porDia[k]) { t7 += porDia[k].t; a7 += porDia[k].a; }
const ac7 = t7 ? a7 / t7 : null;
let seq = 0;
for (let i = 0; ; i++) { const k = iso(hojeD.minus({ days: i })); if (porDia[k]?.t) seq++; else if (i === 0) continue; else break; }
const qHoje = porDia[hoje]?.t ?? 0;

let revisar = null, travados = 0, filaHoje = false;
try {
  const fila = await dv.io.load("Painel/Fila de revisão por tópico.md");
  filaHoje = ((fila.match(/^gerado:\s*(.+)$/m) || [])[1] || "").startsWith(hojeD.toFormat("dd/MM/yyyy"));
  const l = (fila.match(/^\*\*Hoje \(.+$/m) || [""])[0];
  const n = (re) => Number((l.match(re) || [])[1] ?? 0);
  travados = n(/(\d+) tópico\(s\) travado\(s\)/);
  revisar = travados + n(/(\d+) ilusão\(ões\) de saber/) + n(/(\d+) tópico\(s\) para reler/) + n(/(\d+) para refazer/);
} catch (e) {}

const grade = [];
try {
  const linhas = (await dv.io.load("Painel/Slots (Grade Semanal).md")).split("\n");
  const i0 = linhas.findIndex((l) => /^## Grade semanal.*RFB/.test(l));
  for (let i = i0 + 1; i0 >= 0 && i < linhas.length; i++) {
    if (/^## /.test(linhas[i])) break;
    if (linhas[i].startsWith("|") && !/^\|\s*-/.test(linhas[i])) grade.push(linhas[i].split("|").slice(1, -1).map((c) => c.trim()));
  }
} catch (e) {}

let meta = null, metaInicio = "";
try {
  const dados = JSON.parse(((await dv.io.load("Painel/Fechamento da semana.md")).match(/```json\n([\s\S]*?)\n```/) || [])[1]);
  meta = dados.meta_semana; metaInicio = dados.semana_inicio;
} catch (e) {}

// ---------------------------------------------------------------- olho (oculta contagens de questões)
const OLHO_ABERTO = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3.2"/></svg>`;
const OLHO_FECHADO = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 9.5c2.5 3.2 5.6 4.8 9 4.8s6.5-1.6 9-4.8"/><path d="M6.4 12.6 5 15M9.9 14l-.6 2.7M12 14.3v2.9M14.1 14l.6 2.7M17.6 12.6l1.4 2.4"/></svg>`;
const NX_CHAVE = "nx-ocultar-qhoje";
const oculto = () => localStorage.getItem(NX_CHAVE) !== "0";
const sens = (v) => `<span class="nx-sens"><span class="v">${v}</span><span class="m">•••</span></span>`;
const aplicarOlho = () => {
  document.body.classList.toggle("nx-oculto", oculto());
  raiz.querySelectorAll(".nx-olho").forEach((b) => { b.innerHTML = oculto() ? OLHO_FECHADO : OLHO_ABERTO; b.title = oculto() ? "Mostrar contagens" : "Ocultar contagens"; });
};

// ---------------------------------------------------------------- 1. topo: data, fase e contagem
const prova = dv.date(P?.prova || "2027-03-21");
const faltam = Math.max(0, Math.round(prova.diff(hojeD, "days").days));
const inicio = dv.date(P?.inicio || "2026-12-05");
const semana = Math.floor(hojeD.diff(inicio, "days").days / 7) + 1;
const semanas = Math.ceil(prova.diff(inicio, "days").days / 7);
const fases = P?.fases || [];
const fase = P?.fase || "";
const total = Math.max(1, prova.diff(inicio, "days").days);
const andado = Math.min(100, Math.max(0, (100 * hojeD.diff(inicio, "days").days) / total));
const segs = fases.map((f) => {
  const ini = dv.date(f.inicio), fim = dv.date(f.fim);
  const w = (100 * (fim.diff(ini, "days").days + 1)) / (total + 1);
  const atual = f.fase === fase ? " atual" : "";
  return `<div class="seg${atual}" style="flex:${w.toFixed(2)}"><span>${esc(f.fase)}</span><small>até ${fim.toFormat("dd/MM")}</small></div>`;
}).join("");
const diaTxt = hojeD.setLocale("pt-BR").toFormat("cccc, d 'de' LLLL");
html(`<header class="rfb-topo">
  <div class="rfb-titulo">
    <div class="rfb-eyebrow">${esc(diaTxt.charAt(0).toUpperCase() + diaTxt.slice(1))}</div>
    <div class="rfb-h">Auditor-Fiscal da Receita Federal</div>
    <div class="rfb-sub">Fase <b>${esc(fase)}</b> · semana ${semana} de ${semanas}</div>
  </div>
  <div class="rfb-contagem"><div class="n">${faltam}</div><div class="r">dias para a prova<br>${prova.toFormat("dd/MM/yyyy")}</div></div>
</header>
<div class="rfb-fases"><div class="trilho"><div class="andado" style="width:${andado.toFixed(1)}%"></div></div><div class="segs">${segs}</div></div>`);

// ---------------------------------------------------------------- 2. ações
html(`<nav class="rfb-acoes">
  <a class="rfb-cta" href="${rodar("planodia01")}">Começar o plano do dia <span>→</span></a>
  <div class="rfb-pilulas">
    <a href="${abrir("Revisar hoje")}">Revisar hoje</a>
    <a href="${rodar("leitura01")}">Leitura do dia</a>
    <a href="${rodar("s1ontem01")}">Revisão de ontem</a>
    <a href="${rodar("fechasemana01")}">Fechamento da semana</a>
    <a href="${abrir("RFB/Edital verticalizado")}">Edital</a>
    <a href="https://claude.ai/artifact/6Gf6nFPVSjm5NCjZu71nfA">Progresso</a>
  </div>
</nav>`);

const avisos = [];
if (!filaHoje) avisos.push(`<a href="${rodar("filarevisao01")}">Fila de revisão de outro dia · regerar</a>`);
if (!P || P.gerado !== hoje) avisos.push(`<a href="${rodar("planodia01")}">Mapa do edital de ${P ? dv.date(P.gerado).toFormat("dd/MM") : "?"} · o plano do dia atualiza</a>`);
if (avisos.length) html(`<div class="rfb-avisos">${avisos.join("")}</div>`);

// ---------------------------------------------------------------- 3. números do dia
const anel = (v, max, alvo) => {
  const r = 30, c = 2 * Math.PI * r, f = Math.min(1, v / max), a = Math.min(1, alvo / max);
  const ang = a * 2 * Math.PI - Math.PI / 2;
  return `<svg class="anel" viewBox="0 0 72 72"><circle cx="36" cy="36" r="${r}" class="fundo"/><circle cx="36" cy="36" r="${r}" class="valor" stroke-dasharray="${(f * c).toFixed(1)} ${c.toFixed(1)}" transform="rotate(-90 36 36)"/><circle cx="${(36 + r * Math.cos(ang)).toFixed(1)}" cy="${(36 + r * Math.sin(ang)).toFixed(1)}" r="3" class="marca"/></svg>`;
};
const prov = P ? Math.round(P.provaveis) : null;
html(`<section class="rfb-kpis">
  <a class="kpi" href="${abrir("Revisar hoje")}"><div class="rot">Para revisar hoje</div><div class="v ${revisar ? "destaque" : ""}">${revisar ?? "—"}</div><div class="nota">${travados ? `${travados} travado${travados > 1 ? "s" : ""} · ` : ""}abrir a lista →</div></a>
  <div class="kpi"><button class="nx-olho" aria-label="Mostrar ou ocultar contagens"></button><div class="rot">Questões hoje</div><div class="v">${sens(qHoje)}</div><div class="nota">${seq} dia${seq === 1 ? "" : "s"} seguido${seq === 1 ? "" : "s"}</div></div>
  <div class="kpi"><div class="rot">Acerto em 7 dias</div><div class="v"><span class="selo ${tom(ac7)}">${pct(ac7)}</span></div><div class="nota">${sens(num(t7))} questões</div></div>
  <div class="kpi kpi-anel">${prov != null ? anel(prov, P.total_pontos, P.alvo_pontos) : ""}<div><div class="rot">Nota estimada</div><div class="v">${prov ?? "—"}<small>/${P?.total_pontos ?? 220}</small></div><div class="nota">alvo ${P?.alvo_pontos ?? "—"}</div></div></div>
</section>`);

// ---------------------------------------------------------------- 4. hoje e semana
const nomes = ["Domingo", "Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado"];
const cab = grade[0] || [];
const linhaHoje = grade.find((r) => r[0]?.normalize("NFC") === nomes[new Date().getDay()].normalize("NFC"));
const slots = linhaHoje ? [["S1 · 30", "Revisar o que errei ontem"], ...cab.slice(1).map((h, k) => [h, linhaHoje[k + 1]]).filter(([, m]) => m)] : [];
const hojeHtml = slots.length
  ? slots.map(([s, m]) => {
      const [nome, min] = s.split("·").map((x) => x.trim());
      const dur = (m.match(/\s+—\s+(\d+\s*h)$/) || [])[1];
      const tempo = dur ? dur.replace(/\s+/, " ") : `${(min || "").replace(/min/, "")} min`;
      return `<li><span class="slot">${esc(nome)}</span><span class="mat">${esc(m.replace(/\s+—\s+\d+\s*h$/, ""))}</span><span class="min">${esc(tempo)}</span></li>`;
    }).join("")
  : `<li class="vazio">Sem linha de hoje na grade. <a href="${abrir("Painel/Slots (Grade Semanal)")}">Abrir a grade</a></li>`;

let semanaHtml = `<p class="vazio">Sem meta gravada. Rode o <a href="${rodar("fechasemana01")}">Fechamento da semana</a>.</p>`;
if (meta) {
  const seg = hojeD.minus({ days: hojeD.weekday - 1 });
  let feitas = 0; const porBloco = {};
  for (let i = 0; i < 7; i++) {
    const d = porDia[iso(seg.plus({ days: i }))];
    if (!d) continue;
    feitas += d.t;
    for (const [b, q] of Object.entries(d.bloco)) porBloco[b] = (porBloco[b] || 0) + q;
  }
  const p = meta.total ? Math.min(100, Math.round((100 * feitas) / meta.total)) : 0;
  const esperado = meta.total ? Math.round((100 * Math.min(hojeD.weekday, 6)) / 6) : 0;
  const atras = Object.entries(meta.blocos).filter(([, m]) => m.questoes > 0)
    .map(([b, m]) => [b, porBloco[b] || 0, m.questoes]).sort((x, y) => (x[1] / x[2]) - (y[1] / y[2]));
  semanaHtml = `<div class="meta-num">${sens(num(feitas))}<small> de ${num(meta.total)} questões</small></div>
    <div class="barra"><div style="width:${p}%"></div><i style="left:${esperado}%"></i></div>
    <div class="dias">${diasAtras(14).map((k) => `<span class="${porDia[k]?.t ? "cheio" : ""} ${k === hoje ? "hoje" : ""}" title="${k.slice(8)}/${k.slice(5, 7)}"></span>`).join("")}</div>
    <details class="rfb-det"><summary>Por bloco${metaInicio && metaInicio !== iso(seg) ? " · meta de outra semana" : ""}</summary><ul class="mini">${atras.map(([b, f, m]) => `<li><span>${esc(b)}</span><span>${sens(f)} / ${m}</span></li>`).join("")}</ul></details>`;
}
if (cotaEd?.falta) {
  const curto = (s) => s.replace("Legislação ", "Leg. ").replace("Direito ", "Dir. ").replace("Contabilidade Geral e Avançada", "Contabilidade");
  semanaHtml += `<p class="ed-cota"><a href="${abrir("RFB/Edital verticalizado")}">Edital, peso 2: ${cotaEd.falta} itens sem questão</a><br><small>${cotaEd.ritmo != null ? `ritmo de ${cotaEd.ritmo} por semana, cota ${cotaEd.cota}` : `cota de ${cotaEd.cota} por semana`}${cotaEd.atrasadas?.length ? ` · atrasadas: ${esc(cotaEd.atrasadas.map(curto).join(", "))}` : ""}</small></p>`;
}
html(`<section class="rfb-duas">
  <div class="caixa"><div class="cab"><h3>Hoje</h3><a href="${abrir("Painel/Plano do dia")}">plano →</a></div><ul class="slots">${hojeHtml}</ul></div>
  <div class="caixa"><div class="cab"><h3>Semana</h3><a href="${abrir("Painel/Fechamento da semana")}">fechamento →</a></div>${semanaHtml}</div>
</section>`);

// ---------------------------------------------------------------- 5. edital × domínio
if (P) {
  const ds = P.disciplinas;
  const foco = ds.filter((d) => d.ganho > 0).sort((a, b) => b.ganho - a.ganho).slice(0, 3);
  const cartao = (d) => `<a class="foco" href="${abrir("MATERIAS/" + d.nota_principal)}">
      <div class="foco-cab"><span class="peso p${d.peso}">peso ${d.peso}</span><span class="ganho">+${num(d.ganho, 1)} pts</span></div>
      <div class="foco-nome">${esc(d.nome)}</div>
      <div class="foco-linha"><span class="selo ${tom(d.acerto_base, d.alvo)}">${pct(d.acerto_base)}</span><span class="seta">→</span><span>${pct(d.alvo)}</span></div>
      <div class="foco-pe">${d.erros_pendentes ? `${d.erros_pendentes} erro${d.erros_pendentes > 1 ? "s" : ""} sem fixar · ` : ""}${d.topicos.revisar ? `${d.topicos.revisar} a revisar · ` : ""}${d.topicos.nao_visto ? `${d.topicos.nao_visto} não vistos` : `${d.topicos.sem_teste} sem teste`}</div>
    </a>`;
  const barra = (t) => {
    const n = Math.max(1, t.em_dia + t.revisar + t.sem_teste + t.nao_visto);
    const w = (x) => ((100 * x) / n).toFixed(1);
    return `<div class="cob" title="${t.em_dia} em dia · ${t.revisar} a revisar · ${t.sem_teste} sem teste · ${t.nao_visto} não vistos"><i class="em_dia" style="width:${w(t.em_dia)}%"></i><i class="revisar" style="width:${w(t.revisar)}%"></i><i class="sem_teste" style="width:${w(t.sem_teste)}%"></i></div>`;
  };
  const linha = (d) => `<a class="disc" href="${abrir("MATERIAS/" + d.nota_principal)}">
      <span class="nome">${esc(d.nome)}</span>
      <span class="pts">${d.pontos}</span>
      ${barra(d.topicos)}
      <span class="ac"><span class="selo ${tom(d.acerto_base, d.alvo)}">${pct(d.acerto_base)}</span></span>
      <span class="gn ${d.ganho >= 2 ? "alto" : ""}">${d.ganho > 0.04 ? "+" + num(d.ganho, 1) : "✓"}</span>
    </a>`;
  const modulo = (m, titulo) => {
    const lista = ds.filter((d) => d.modulo === m).sort((a, b) => b.ganho - a.ganho || b.pontos - a.pontos);
    const pts = lista.reduce((s, d) => s + d.pontos, 0), pv = lista.reduce((s, d) => s + d.provaveis, 0);
    return `<div class="modulo"><div class="mod-cab"><span>${titulo}</span><span>${Math.round(pv)} de ${pts} pts</span></div>
      <div class="disc cabeca"><span class="nome">Disciplina</span><span class="pts">pts</span><span class="cob-rot">tópicos</span><span class="ac">acerto</span><span class="gn">falta</span></div>
      ${lista.map(linha).join("")}</div>`;
  };
  html(`<section class="rfb-edital">
    <div class="sec-cab"><h2>Onde estão seus pontos</h2><span>o que falta para o alvo, por disciplina do edital</span></div>
    <div class="focos">${foco.map(cartao).join("") || `<p class="vazio">Todas as disciplinas no alvo.</p>`}</div>
    ${modulo(2, "Módulo II · específicas · peso 2")}
    ${modulo(1, "Módulo I · básicas · peso 1")}
    <div class="legenda"><span><i class="em_dia"></i>em dia</span><span><i class="revisar"></i>a revisar</span><span><i class="sem_teste"></i>lido, sem teste</span><span><i class="nao_visto"></i>não visto</span><span>acerto dos últimos ${P.janela} dias · alvo ${pct(0.9)} no peso 2 e ${pct(0.8)} no peso 1</span></div>
  </section>`);

  // ---------------------------------------------------------------- 6. discursiva
  const dz = P.discursiva;
  let prox = hojeD;
  while (![4, 6].includes(prox.weekday)) prox = prox.plus({ days: 1 });
  const proxTxt = prox.hasSame(hojeD, "day") ? "hoje" : prox.setLocale("pt-BR").toFormat("cccc, dd/MM");
  const proxTipo = prox.weekday === 4 ? "curta, no S6" : "completa, no S5";
  html(`<section class="rfb-disc">
    <div><div class="rot">Discursiva · ${dz.pontos} pontos</div><div class="dz-nivel">Nível ${esc(dz.nivel)}</div><div class="dz-desc">Próxima: <b>${esc(proxTxt)}</b> (${proxTipo}) · ${esc(dz.descricao)} · Direito Tributário e Aduaneira alternados</div></div>
    <div class="dz-links"><a href="${abrir("Questoes/Discursivas/Discursivas")}">Banco de temas</a><a href="${abrir("Questoes/Discursivas/Pontos fracos")}">Pontos fracos</a><a href="${abrir("Questoes/Discursivas/00 Técnica Discursiva RFB-FGV")}">Técnica FGV</a></div>
  </section>`);
}

// ---------------------------------------------------------------- 7. semana inteira (recolhida)
if (grade.length) {
  const hojeNome = nomes[new Date().getDay()].slice(0, 3);
  const th = cab.map((c) => `<th>${esc(c.replace(/(\d)min/, "$1 min"))}</th>`).join("");
  const trs = grade.slice(1).map((r) => `<tr class="${r[0].normalize("NFC").startsWith(hojeNome.normalize("NFC")) ? "hoje" : ""}">${cab.map((_, k) => `<td>${esc(r[k] || "—")}</td>`).join("")}</tr>`).join("");
  html(`<details class="rfb-det rfb-grade"><summary>Semana inteira</summary><div class="tab"><table><thead><tr>${th}</tr></thead><tbody>${trs}</tbody></table></div></details>`);
}

raiz.querySelectorAll(".nx-olho").forEach((b) => b.addEventListener("click", (e) => {
  e.preventDefault(); e.stopPropagation(); localStorage.setItem(NX_CHAVE, oculto() ? "0" : "1"); aplicarOlho();
}));
aplicarOlho();
