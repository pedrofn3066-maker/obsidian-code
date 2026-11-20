---
tags: [flashcards]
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
      const nome = (d.baralho || f.split("/").pop().replace(/\.json$/, "")).split("::").pop();
      baralhos.push({ arquivo: f, nome, cards: d.cards });
    }
  } catch (e) { /* json que não é baralho */ }
}
let estado = { cards: {}, novos: {}, ultimo: null };
if (await ad.exists(ESTADO)) {
  try { estado = Object.assign(estado, JSON.parse(await ad.read(ESTADO))); }
  catch (e) { new Notice("estado-flashcards.json ilegível: começando do zero"); }
}
const salvar = () => ad.write(ESTADO, JSON.stringify(estado, null, 1));
const chave = (b, c) => b.arquivo.split("/").pop() + "|" + c.frente;

// ---------- estilo ----------
const raiz = dv.container;
raiz.innerHTML = "";
const css = document.createElement("style");
css.textContent = `
.fc{max-width:760px;margin:0 auto;font-size:15px}
.fc *{box-sizing:border-box}
.fc-topo{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:14px}
.fc-titulo{font-size:1.6em;font-weight:700;letter-spacing:-.01em}
.fc-titulo small{display:block;font-size:.5em;font-weight:500;color:var(--text-muted);letter-spacing:0;margin-top:2px}
.fc-sel{padding:6px 10px;border-radius:8px;max-width:340px}
.fc-modos{display:inline-flex;background:var(--background-modifier-form-field);border-radius:10px;padding:3px;gap:2px}
.fc-modos button{background:transparent;box-shadow:none;border:0;border-radius:8px;padding:5px 12px;color:var(--text-muted);cursor:pointer;font-size:.9em}
.fc-modos button.on{background:var(--background-primary);color:var(--text-normal);box-shadow:0 1px 3px rgba(0,0,0,.12);font-weight:600}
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
const sel = el("select", dir, null, "dropdown fc-sel");
for (const b of baralhos) { const o = el("option", sel, b.nome + "  ·  " + b.cards.length); o.value = b.arquivo; }
if (estado.ultimo && baralhos.some(b => b.arquivo === estado.ultimo)) sel.value = estado.ultimo;
const modos = el("div", dir, null, "fc-modos");
const btAgenda = el("button", modos, "Agenda de hoje");
const btLivre = el("button", modos, "Treino livre");

const chips = el("div", app_, null, "fc-chips");
const barra = el("div", app_, null, "fc-barra");
const barraIn = el("div", barra);
const card = el("div", app_, null, "fc-card");
card.tabIndex = 0;
const teclas = el("div", app_, null, "fc-teclas");
teclas.innerHTML = "<kbd>espaço</kbd> vira · <kbd>1</kbd> errei · <kbd>2</kbd> hesitei · <kbd>3</kbd> acertei";

let b, fila, livre, atual, virado, feitos, erros, total, repetidos;

function contar() {
  let vencidos = 0, novos = 0, prox = null;
  for (const c of b.cards) {
    const s = estado.cards[chave(b, c)];
    if (!s) novos++;
    else if (s.p <= hoje) vencidos++;
    else if (!prox || s.p < prox) prox = s.p;
  }
  return { vencidos, novos, prox };
}

function montar(modoLivre) {
  b = baralhos.find(x => x.arquivo === sel.value);
  estado.ultimo = b.arquivo;
  livre = modoLivre; feitos = 0; erros = 0; repetidos = new Set();
  btAgenda.classList.toggle("on", !livre); btLivre.classList.toggle("on", livre);
  if (livre) fila = embaralhar(b.cards.slice());
  else {
    const nh = estado.novos[b.arquivo];
    const jaNovos = nh && nh.data === hoje ? nh.qtd : 0;
    const venc = [], novos = [];
    for (const c of b.cards) {
      const s = estado.cards[chave(b, c)];
      if (!s) novos.push(c); else if (s.p <= hoje) venc.push(c);
    }
    fila = embaralhar(venc).concat(novos.slice(0, Math.max(0, NOVOS_POR_DIA - jaNovos)));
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
    if (!livre && k.novos) el("p", fim, k.novos + " cards novos entram nos próximos dias (até " + NOVOS_POR_DIA + " por dia)");
    if (k.prox) el("p", fim, "Próxima revisão: " + m(k.prox).format("DD/MM"));
    teclas.style.visibility = "hidden";
    return;
  }
  teclas.style.visibility = "visible";
  atual = fila[0]; virado = false;
  const s = estado.cards[chave(b, atual)];
  const p = partes(atual.frente);
  const meta = el("div", card, null, "fc-meta");
  if (livre) el("span", meta, "treino livre", "fc-tag livre");
  else if (s) el("span", meta, "revisão · " + rotDias(dias(s.n)), "fc-tag rev");
  else el("span", meta, "novo", "fc-tag novo");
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
  const s = estado.cards[chave(b, atual)];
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
    const k = chave(b, c);
    const s = estado.cards[k];
    if (!s) {
      const nh = estado.novos[b.arquivo];
      estado.novos[b.arquivo] = { data: hoje, qtd: (nh && nh.data === hoje ? nh.qtd : 0) + 1 };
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
sel.onchange = () => montar(false);
btAgenda.onclick = () => montar(false);
btLivre.onclick = () => montar(true);
montar(false);
```

> [!info]- Como funciona
> - Lê todo baralho `.json` de `Detalhes/Anki/` que tenha a lista `cards` (com `frente` e `verso`); escolha no menu do topo.
> - **Errei:** o card volta no fim da sessão e de novo amanhã. **Hesitei:** fica no mesmo degrau. **Acertei:** sobe um degrau da escada de `PY/espacamento.py` (1, 2, 4, 7, 15, 30, 60 dias). Cada botão mostra quando o card volta.
> - Cards novos: até **20 por dia** em cada baralho (`NOVOS_POR_DIA` no código).
> - **Treino livre** passa o baralho inteiro, embaralhado, sem mexer na agenda.
> - O progresso fica em `Detalhes/Anki/estado-flashcards.json`. A chave de cada card é o texto da frente: se a frente mudar, o card volta como novo.
