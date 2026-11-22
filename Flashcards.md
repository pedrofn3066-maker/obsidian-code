---
tags: [flashcards]
cssclasses: [flashcards-largo]
---

```dataviewjs
const PASTA = "Detalhes/Anki";
const ESTADO = PASTA + "/estado-flashcards.json";
const ESCADA = [1, 2, 4, 7, 15, 30, 60]; // mesma de PY/espacamento.py
const NOVOS_POR_DIA = 20;

const ad = app.vault.adapter;
const m = window.moment;
const hoje = m().format("YYYY-MM-DD");
const emDias = n => m().add(n, "days").format("YYYY-MM-DD");
const dias = n => ESCADA[Math.max(0, Math.min(n, ESCADA.length - 1))];
const rotDias = n => n === 1 ? "amanhã" : n + " dias";
const embaralhar = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

// ---------- baralhos e estado ----------
const lista = (await ad.list(PASTA)).files.filter(f => f.endsWith(".json") && f !== ESTADO);
const baralhos = [];
for (const f of lista) {
  try {
    const d = JSON.parse(await ad.read(f));
    if (Array.isArray(d.cards) && d.cards.length) {
      // "baralho": "P2 - Direito Tributário::Erros do slot" -> matéria (título da nota) :: sub-baralho
      const seg = (d.baralho || f.split("/").pop().replace(/\.json$/, "")).split("::");
      const bx = { arquivo: f, materia: seg.length > 1 ? seg[0] : "Sem matéria", nome: seg.slice(1).join(" · ") || seg[0], cards: d.cards };
      for (const c of bx.cards) c._b = bx;
      baralhos.push(bx);
    }
  } catch (e) { /* json que não é baralho */ }
}
let estado = { cards: {}, novos: {}, partes: {}, filtros: {}, ultimo: null };
if (await ad.exists(ESTADO)) {
  try { estado = Object.assign(estado, JSON.parse(await ad.read(ESTADO))); }
  catch (e) { new Notice("estado-flashcards.json ilegível: começando do zero"); }
}
const salvar = () => ad.write(ESTADO, JSON.stringify(estado, null, 1));
const chave = c => c._b.arquivo.split("/").pop() + "|" + c.frente;
const materias = [...new Set(baralhos.map(x => x.materia))].sort((x, y) => x.localeCompare(y, "pt"));
const doMat = mt => baralhos.filter(x => x.materia === mt);
const soma = bs => bs.reduce((t, x) => t + x.cards.length, 0);

// ---------- estilo ----------
const raiz = dv.container;
raiz.innerHTML = "";
const css = document.createElement("style");
css.textContent = `
/* só nesta nota (cssclasses no frontmatter): passa por cima do comprimento de linha legível */
.flashcards-largo{--file-line-width:1000px}
.fc{max-width:960px;margin:0 auto;font-size:15px}
.fc *{box-sizing:border-box}
.fc-topo{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:14px}
.fc-titulo{font-size:1.6em;font-weight:700;letter-spacing:-.01em}
.fc-titulo small{display:block;font-size:.5em;font-weight:500;color:var(--text-muted);letter-spacing:0;margin-top:2px}
.fc-sel{padding:6px 34px 6px 12px;border-radius:8px;max-width:340px}
.fc-sel.mat{font-weight:600}
.fc-modos{display:inline-flex;background:var(--background-modifier-form-field);border-radius:10px;padding:3px;gap:2px}
.fc-modos button{background:transparent;box-shadow:none;border:0;border-radius:8px;padding:5px 12px;color:var(--text-muted);cursor:pointer;font-size:.9em}
.fc-modos button.on{background:var(--background-primary);color:var(--text-normal);box-shadow:0 1px 3px rgba(0,0,0,.12);font-weight:600}
.fc-partes{display:flex;flex-direction:column;gap:8px;margin-bottom:14px}
.fc-partes .linha{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.fc-partes .linha.sub{padding-left:14px;border-left:2px solid var(--background-modifier-border)}
.fc-partes button.rec{font-weight:700}
.fc-partes .rot{font-size:.75em;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--text-faint);margin-right:4px}
.fc-partes button{height:auto;padding:4px 11px;border-radius:999px;font-size:.82em;cursor:pointer;background:var(--background-secondary);color:var(--text-muted);border:1px solid var(--background-modifier-border);box-shadow:none}
.fc-partes button i{font-style:normal;opacity:.6;margin-left:4px}
.fc-partes button i.v{color:var(--color-orange);opacity:1;font-weight:700}
.fc-partes button.on{background:rgba(var(--color-accent-rgb),.15);color:var(--text-normal);border-color:var(--color-accent);font-weight:600}
.fc-chips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}
.fc-chip{display:flex;align-items:baseline;gap:6px;padding:6px 12px;border-radius:999px;font-size:.85em;background:var(--background-secondary);border:1px solid var(--background-modifier-border)}
.fc-chip b{font-size:1.15em}
.fc-chip.venc b{color:var(--color-orange)} .fc-chip.novo b{color:var(--color-blue)}
.fc-chip.ok b{color:var(--color-green)} .fc-chip.err b{color:var(--color-red)}
.fc-barra{height:6px;border-radius:999px;background:var(--background-modifier-border);overflow:hidden;margin-bottom:18px}
.fc-barra div{height:100%;background:linear-gradient(90deg,var(--color-accent),var(--color-green));transition:width .3s}
.fc-card{background:var(--background-primary);border:1px solid var(--background-modifier-border);border-radius:18px;padding:30px 34px;box-shadow:0 6px 24px rgba(0,0,0,.07);outline:none;min-height:230px;display:flex;flex-direction:column}
.fc-card:focus{border-color:var(--color-accent)}
.fc-meta{display:flex;align-items:center;gap:10px;margin-bottom:14px;flex-wrap:wrap}
.fc-tag{font-size:.7em;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:3px 9px;border-radius:6px}
.fc-tag.novo{background:rgba(var(--color-blue-rgb),.14);color:var(--color-blue)}
.fc-tag.rev{background:rgba(var(--color-orange-rgb),.14);color:var(--color-orange)}
.fc-tag.livre{background:rgba(var(--color-purple-rgb),.14);color:var(--color-purple)}
.fc-end{font-size:.85em;color:var(--text-muted)}
.fc-frente{font-size:1.35em;font-weight:600;line-height:1.45;white-space:pre-wrap}
.fc-resp{margin-top:22px;padding:16px 20px;border-radius:12px;background:rgba(var(--color-green-rgb),.08);border-left:4px solid var(--color-green);animation:fcin .25s ease}
.fc-resp .txt{font-size:1.15em;line-height:1.5;white-space:pre-wrap}
.fc-resp .ref{margin-top:8px;font-size:.8em;color:var(--text-muted)}
.fc-acoes{margin-top:auto;padding-top:24px}
.fc-mostrar{width:100%;padding:12px;border-radius:12px;font-size:1em;font-weight:600;cursor:pointer;background:var(--interactive-accent);color:var(--text-on-accent);border:0}
.fc-mostrar:hover{filter:brightness(1.08)}
.fc-notas{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.fc-notas button{display:flex;flex-direction:column;align-items:center;gap:2px;height:auto;padding:10px 6px;border-radius:12px;cursor:pointer;font-weight:600;font-size:.95em;border:1px solid transparent}
.fc-notas button span{font-size:.75em;font-weight:500;opacity:.8}
.fc-notas .e{background:rgba(var(--color-red-rgb),.12);color:var(--color-red)}
.fc-notas .h{background:rgba(var(--color-yellow-rgb),.16);color:var(--color-orange)}
.fc-notas .a{background:rgba(var(--color-green-rgb),.13);color:var(--color-green)}
.fc-notas button:hover{border-color:currentColor}
.fc-teclas{margin-top:14px;text-align:center;font-size:.78em;color:var(--text-faint)}
.fc-teclas kbd{font-size:.95em}
.fc-fim{text-align:center;padding:20px 0;margin:auto 0}
.fc-fim .grande{font-size:1.5em;font-weight:700;margin-bottom:6px}
.fc-fim p{color:var(--text-muted);margin:4px 0}
/* paleta Fresh (20/11/2026, inspirada no Fresh Cards): moldura creme, card branco, oliva e amarelo do 00 INÍCIO (painel.css); selecionado em preto, o resto no amarelo do alerta */
.theme-light .fc{--fc-moldura:#f4f0e6;--fc-creme:#ece4d3;--fc-creme-bd:#e0d6c1;--fc-off:#fff7e0;--fc-off-bd:#f0d58a;--fc-off-tx:#7a5b00;--fc-azul:#788c5d;--fc-ouro:#b8860b;--fc-oliva-bg:#f1f4ea;--fc-oliva-bd:#cfdcbc;--fc-trilho:#e3ddcf;--fc-card:#ffffff;--fc-card-bd:#e6dfcf;--fc-chip:#fffdf8;--fc-resp:#f1f4ea;--fc-preto:#141413;--fc-sobre-preto:#faf9f5;
  --fc-e-bg:#fbe9e7;--fc-e-bd:#f0c6bf;--fc-e-tx:#b4483a;--fc-h-bg:#fcf1df;--fc-h-bd:#efd5a6;--fc-h-tx:#a8740f;--fc-a-bg:#e9f2e4;--fc-a-bd:#c8dcbb;--fc-a-tx:#4f7a37}
.theme-dark .fc{--fc-moldura:#24231f;--fc-creme:#33302a;--fc-creme-bd:#45413a;--fc-off:#3a3220;--fc-off-bd:#8a7334;--fc-off-tx:#f0d985;--fc-azul:#90a173;--fc-ouro:#e0b45a;--fc-oliva-bg:#2a3123;--fc-oliva-bd:#3f4a33;--fc-trilho:#3a3832;--fc-card:#2b2a26;--fc-card-bd:#3f3c35;--fc-chip:#2b2a26;--fc-resp:#2a3123;--fc-preto:#faf9f5;--fc-sobre-preto:#141413;
  --fc-e-bg:#3a2522;--fc-e-bd:#5a3530;--fc-e-tx:#e8998c;--fc-h-bg:#352d1c;--fc-h-bd:#55462a;--fc-h-tx:#e0b45a;--fc-a-bg:#26301f;--fc-a-bd:#3d4b32;--fc-a-tx:#9cc283}
.fc{background:var(--fc-moldura);border-radius:20px;padding:24px 26px 26px}
.fc-titulo{font-weight:800;color:var(--fc-preto)}
.fc-sel{background-color:var(--fc-creme)!important;border:1px solid var(--fc-creme-bd)!important;box-shadow:none!important;color:var(--fc-preto)}
.fc-modos{background:var(--fc-off)!important;border:1px solid var(--fc-off-bd)}
.fc-modos button{color:var(--fc-off-tx)}
.fc-modos button.on{background:var(--fc-preto)!important;color:var(--fc-sobre-preto)!important;box-shadow:none}
.fc-partes button{background:var(--fc-off)!important;border-color:var(--fc-off-bd);color:var(--fc-off-tx)}
.fc-partes button.on{background:var(--fc-preto)!important;color:var(--fc-sobre-preto)!important;border-color:var(--fc-preto)}
.fc-partes button i{color:var(--fc-ouro);opacity:1}
.fc-partes button.on i{color:var(--fc-sobre-preto);opacity:.75}
.fc-chip{background:var(--fc-chip);border-color:var(--fc-card-bd)}
.fc-chip.novo b{color:var(--fc-ouro)}
.fc-barra{background:var(--fc-trilho)}
.fc-barra div{background:var(--fc-azul)}
.fc-card{background:var(--fc-card);border-color:var(--fc-card-bd);box-shadow:0 4px 18px rgba(60,50,30,.06)}
.fc-card:focus{border-color:var(--fc-card-bd)}
.fc-tag.novo{background:var(--fc-off);color:var(--fc-off-tx)}
.fc-resp{background:var(--fc-resp);border:1px solid var(--fc-oliva-bd);border-left:4px solid var(--fc-azul);border-radius:0 12px 12px 0}
.fc-mostrar{background:var(--fc-preto)!important;color:var(--fc-sobre-preto)!important;box-shadow:none}
.fc-notas .e{background:var(--fc-e-bg)!important;border-color:var(--fc-e-bd);color:var(--fc-e-tx)}
.fc-notas .h{background:var(--fc-h-bg)!important;border-color:var(--fc-h-bd);color:var(--fc-h-tx)}
.fc-notas .a{background:var(--fc-a-bg)!important;border-color:var(--fc-a-bd);color:var(--fc-a-tx)}
.fc-fim .grande{color:var(--fc-preto)}
@keyframes fcin{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}
`;
raiz.appendChild(css);
const el = (tag, pai, txt, cls) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; pai.appendChild(e); return e; };

const app_ = el("div", raiz, null, "fc");
if (!baralhos.length) { el("p", app_, "Nenhum baralho .json com cards em " + PASTA + "."); return; }

// ---------- topo ----------
const topo = el("div", app_, null, "fc-topo");
const tit = el("div", topo, "Flashcards", "fc-titulo");
el("small", tit, "escada do cofre: 1 · 2 · 4 · 7 · 15 · 30 · 60 dias");
const dir = el("div", topo, null);
dir.style.cssText = "display:flex;gap:10px;align-items:center;flex-wrap:wrap";
const selMat = el("select", dir, null, "dropdown fc-sel mat");
for (const mt of materias) { const o = el("option", selMat, mt + "  ·  " + soma(doMat(mt))); o.value = mt; }
const sel = el("select", dir, null, "dropdown fc-sel");
function encherBaralhos() {
  sel.innerHTML = "";
  const bs = doMat(selMat.value);
  if (bs.length > 1) { const o = el("option", sel, "Todos os baralhos  ·  " + soma(bs)); o.value = "*"; }
  for (const x of bs) { const o = el("option", sel, x.nome + "  ·  " + x.cards.length); o.value = x.arquivo; }
}
const ult = estado.ultimo;
const ultMat = ult && typeof ult === "object" ? ult.materia : (baralhos.find(x => x.arquivo === ult) || {}).materia;
if (materias.includes(ultMat)) selMat.value = ultMat;
encherBaralhos();
const ultBar = ult && typeof ult === "object" ? ult.baralho : ult;
if ([...sel.options].some(o => o.value === ultBar)) sel.value = ultBar;
const modos = el("div", dir, null, "fc-modos");
const btAgenda = el("button", modos, "Agenda de hoje");
const btLivre = el("button", modos, "Treino livre");

const partesBox = el("div", app_, null, "fc-partes");
const chips = el("div", app_, null, "fc-chips");
const barra = el("div", app_, null, "fc-barra");
const barraIn = el("div", barra);
const card = el("div", app_, null, "fc-card");
card.tabIndex = 0;
const teclas = el("div", app_, null, "fc-teclas");
teclas.innerHTML = "<kbd>espaço</kbd> vira · <kbd>1</kbd> errei · <kbd>2</kbd> hesitei · <kbd>3</kbd> acertei";

let b, sel_, fila, livre, atual, virado, feitos, erros, total, repetidos;

// ---------- filtros do baralho: tópico (## da nota) → subtópico (###) e só recorrentes ----------
// b = baralho escolhido (null quando "Todos os baralhos"); sel_ = baralhos em estudo
// card sem "topico" (baralho antigo) usa o "grupo" como tópico
const topo_ = c => c.topico || c.grupo || "Sem tópico";
const sub_ = c => c.subtopico || "Geral";
const chaveSub = c => topo_(c) + "›" + sub_(c);
const ehRec = c => (c.tags || []).some(t => t === "recorrente" || t === "reincidente" || t === "ilusao");
const unicos = a => [...new Set(a)];
function filtro() {
  if (!b) return { t: [], s: [], rec: false };
  estado.filtros = estado.filtros || {};
  const f = Object.assign({ t: [], s: [], rec: false }, estado.filtros[b.arquivo]);
  const ts = new Set(b.cards.map(topo_));
  f.t = f.t.filter(x => ts.has(x));
  const ss = new Set(b.cards.filter(c => f.t.includes(topo_(c))).map(chaveSub));
  f.s = f.s.filter(x => ss.has(x));
  return f;
}
const gravarFiltro = f => { estado.filtros[b.arquivo] = f; salvar(); montar(livre); };
const passaTopico = (f, c) => {
  if (!f.t.length) return true;
  const t = topo_(c);
  if (!f.t.includes(t)) return false;
  const subs = f.s.filter(x => x.startsWith(t + "›"));
  return !subs.length || subs.includes(chaveSub(c));
};
const cardsAtivos = () => {
  if (!b) return sel_.flatMap(x => x.cards);
  const f = filtro();
  return b.cards.filter(c => (!f.rec || ehRec(c)) && passaTopico(f, c));
};
const descFiltro = () => {
  const f = filtro(), p = [];
  if (f.rec) p.push("só recorrentes");
  if (f.t.length) p.push(f.t.join(", "));
  if (f.s.length) p.push(f.s.map(x => x.split("›")[1]).join(", "));
  return p.join(" · ");
};

function desenharPartes() {
  partesBox.innerHTML = "";
  const ts = b ? unicos(b.cards.map(topo_)) : [];
  const temRec = b && b.cards.some(ehRec);
  partesBox.style.display = b && (ts.length > 1 || temRec) ? "" : "none";
  if (!b) return;
  const f = filtro();
  const base = b.cards.filter(c => !f.rec || ehRec(c));
  const botao = (pai, rot, cs, on, clique, cls) => {
    const bt = el("button", pai, rot, cls);
    const venc = cs.filter(c => { const s = estado.cards[chave(c)]; return s && s.p <= hoje; }).length;
    el("i", bt, String(cs.length));
    if (venc) el("i", bt, "· " + venc + " hoje", "v");
    bt.classList.toggle("on", on);
    bt.onclick = clique;
  };
  const l1 = el("div", partesBox, null, "linha");
  el("span", l1, "Tópicos", "rot");
  botao(l1, "Tudo", base, !f.t.length, () => gravarFiltro({ t: [], s: [], rec: f.rec }));
  for (const t of ts) {
    const cs = base.filter(c => topo_(c) === t);
    if (!cs.length) continue;
    botao(l1, t, cs, f.t.includes(t), () => {
      const nt = f.t.includes(t) ? f.t.filter(x => x !== t) : f.t.concat([t]);
      gravarFiltro({ t: nt, s: f.s.filter(x => nt.some(y => x.startsWith(y + "›"))), rec: f.rec });
    });
  }
  if (temRec) botao(l1, "★ Só recorrentes", b.cards.filter(ehRec), f.rec, () => gravarFiltro({ t: f.t, s: f.s, rec: !f.rec }), "rec");
  // subtópicos dos tópicos escolhidos
  const subs = unicos(base.filter(c => f.t.includes(topo_(c))).map(chaveSub));
  if (subs.length > 1 || (subs.length === 1 && !subs[0].endsWith("›Geral"))) {
    const l2 = el("div", partesBox, null, "linha sub");
    el("span", l2, "Subtópicos", "rot");
    for (const k of subs) {
      const [t, s] = k.split("›");
      const rot = f.t.length > 1 ? t + " › " + s : s;
      botao(l2, rot, base.filter(c => chaveSub(c) === k), f.s.includes(k), () => {
        gravarFiltro({ t: f.t, s: f.s.includes(k) ? f.s.filter(x => x !== k) : f.s.concat([k]), rec: f.rec });
      });
    }
  }
}

function contar() {
  let vencidos = 0, novos = 0, prox = null;
  for (const c of cardsAtivos()) {
    const s = estado.cards[chave(c)];
    if (!s) novos++;
    else if (s.p <= hoje) vencidos++;
    else if (!prox || s.p < prox) prox = s.p;
  }
  return { vencidos, novos, prox };
}

function montar(modoLivre) {
  b = sel.value === "*" ? null : baralhos.find(x => x.arquivo === sel.value);
  sel_ = b ? [b] : doMat(selMat.value);
  estado.ultimo = { materia: selMat.value, baralho: sel.value };
  livre = modoLivre; feitos = 0; erros = 0; repetidos = new Set();
  btAgenda.classList.toggle("on", !livre); btLivre.classList.toggle("on", livre);
  desenharPartes();
  const ativos = cardsAtivos();
  if (livre) fila = embaralhar(ativos.slice());
  else {
    // limite de novos por dia vale para cada baralho
    const venc = [], novos = [], cota = new Map();
    for (const x of sel_) { const nh = estado.novos[x.arquivo]; cota.set(x, NOVOS_POR_DIA - (nh && nh.data === hoje ? nh.qtd : 0)); }
    for (const c of ativos) {
      const s = estado.cards[chave(c)];
      if (s) { if (s.p <= hoje) venc.push(c); }
      else if (cota.get(c._b) > 0) { novos.push(c); cota.set(c._b, cota.get(c._b) - 1); }
    }
    fila = embaralhar(venc).concat(novos);
  }
  total = fila.length;
  mostrar();
}

function chip(cls, n, rot) { const c = el("div", chips, null, "fc-chip " + cls); el("b", c, String(n)); el("span", c, rot); }

function painel() {
  chips.innerHTML = "";
  const k = contar();
  if (livre) chip("novo", fila.length, "na fila");
  else { chip("venc", k.vencidos, "vencidos"); chip("novo", k.novos, "novos no baralho"); }
  chip("ok", feitos - erros, "certos");
  chip("err", erros, "errados");
  barraIn.style.width = (feitos + fila.length ? Math.round(100 * feitos / (feitos + fila.length)) : 100) + "%";
}

// "Art. 11, I, a (Lei 6.537/73): qual a multa?\nOperar…" -> endereço pequeno + pergunta grande
function partes(txt) {
  const i = txt.indexOf("\n");
  if (i > 0 && txt.length - i > 15) return { end: txt.slice(0, i), corpo: txt.slice(i + 1) };
  return { end: "", corpo: txt };
}
function versoPartes(txt) {
  const linhas = txt.split("\n");
  const ult = linhas[linhas.length - 1];
  if (linhas.length > 1 && /^\(.*\)$/.test(ult.trim())) return { txt: linhas.slice(0, -1).join("\n"), ref: ult.trim().slice(1, -1) };
  return { txt, ref: "" };
}

function mostrar() {
  card.innerHTML = "";
  painel();
  if (!fila.length) {
    const k = contar();
    const fim = el("div", card, null, "fc-fim");
    el("div", fim, livre ? "Treino livre concluído" : (feitos ? "Agenda de hoje concluída" : "Nada para revisar hoje"), "grande");
    if (feitos) el("p", fim, (feitos - erros) + " de " + feitos + " certos (" + Math.round(100 * (feitos - erros) / feitos) + "%)");
    if (descFiltro()) el("p", fim, "Filtro: " + descFiltro() + " (clique em Tudo e desligue ★ para o baralho inteiro)");
    if (!livre && k.novos) el("p", fim, k.novos + " cards novos entram nos próximos dias (até " + NOVOS_POR_DIA + " por dia)");
    if (k.prox) el("p", fim, "Próxima revisão: " + m(k.prox).format("DD/MM"));
    teclas.style.visibility = "hidden";
    return;
  }
  teclas.style.visibility = "visible";
  atual = fila[0]; virado = false;
  const s = estado.cards[chave(atual)];
  const p = partes(atual.frente);
  const meta = el("div", card, null, "fc-meta");
  if (livre) el("span", meta, "treino livre", "fc-tag livre");
  else if (s) el("span", meta, "revisão · " + rotDias(dias(s.n)), "fc-tag rev");
  else el("span", meta, "novo", "fc-tag novo");
  if (!b) el("span", meta, atual._b.nome, "fc-tag livre");
  if (ehRec(atual)) el("span", meta, "★ recorrente", "fc-tag rev");
  el("span", meta, topo_(atual) + (sub_(atual) !== "Geral" ? " › " + sub_(atual) : ""), "fc-end");
  if (p.end) el("span", meta, p.end, "fc-end");
  el("div", card, p.corpo, "fc-frente");
  const acoes = el("div", card, null, "fc-acoes");
  el("button", acoes, "Mostrar resposta", "fc-mostrar").onclick = virar;
  card.focus({ preventScroll: true });
}

function virar() {
  if (virado || !fila.length) return;
  virado = true;
  const v = versoPartes(atual.verso);
  const acoes = card.querySelector(".fc-acoes");
  const resp = el("div", card, null, "fc-resp");
  el("div", resp, v.txt, "txt");
  if (v.ref) el("div", resp, v.ref, "ref");
  card.insertBefore(resp, acoes);
  acoes.innerHTML = "";
  const s = estado.cards[chave(atual)];
  const agendado = livre || (s && s.u === hoje);
  const prev = agendado ? ["", "", ""] : [rotDias(1), rotDias(dias(s ? s.n : 0)), rotDias(dias(s ? s.n + 1 : 1))];
  const grade = el("div", acoes, null, "fc-notas");
  [["Errei", "e", 1], ["Hesitei", "h", 2], ["Acertei", "a", 3]].forEach(([t, cls, r], i) => {
    const bt = el("button", grade, t, cls);
    if (prev[i]) el("span", bt, prev[i]);
    bt.onclick = () => responder(r);
  });
  card.focus({ preventScroll: true });
}

async function responder(r) {
  if (!virado) return;
  const c = fila.shift();
  feitos++;
  if (r === 1) { erros++; if (!repetidos.has(c)) { repetidos.add(c); fila.push(c); } }
  if (!livre) {
    const k = chave(c);
    const s = estado.cards[k];
    if (!s) {
      const nh = estado.novos[c._b.arquivo];
      estado.novos[c._b.arquivo] = { data: hoje, qtd: (nh && nh.data === hoje ? nh.qtd : 0) + 1 };
    }
    // o card errado volta na mesma sessão: só a primeira resposta do dia agenda
    if (!s || s.u !== hoje) {
      const n = r === 1 ? 0 : r === 2 ? (s ? s.n : 0) : (s ? s.n + 1 : 1);
      const nivel = Math.min(n, ESCADA.length - 1);
      estado.cards[k] = { n: nivel, p: emDias(dias(nivel)), u: hoje, h: ((s && s.h) || []).concat([[hoje, r]]).slice(-20) };
    }
    await salvar();
  }
  mostrar();
}

app_.tabIndex = -1;
app_.style.outline = "none";
app_.addEventListener("keydown", e => {
  if (e.target.tagName === "SELECT") return;
  if (e.key === " ") { e.preventDefault(); virar(); }
  else if (["1", "2", "3"].includes(e.key)) { e.preventDefault(); responder(Number(e.key)); }
});
selMat.onchange = () => { encherBaralhos(); montar(false); };
sel.onchange = () => montar(false);
btAgenda.onclick = () => montar(false);
btLivre.onclick = () => montar(true);
montar(false);
```
