#!/usr/bin/env python3
"""
Gera um HTML de treino (uma página só, abre offline) a partir do JSON baixado
pelo bookmarklet `PY/tec-caderno-bookmarklet.html` (tec-caderno-*.json).

Por padrão leva só as questões SEM RESPOSTA do caderno. O gabarito vem do
"Gabarito: Letra X" do comentário (caderno em andamento não manda o campo
estruturado) e fica escondido até você confirmar a alternativa; o comentário do
TEC também só aparece depois. Cada questão ganha links obsidian:// para o heading
de MATERIAS/P2 - Reforma Tributária.md que cobre o artigo citado no comentário.

    python3 PY/tec-caderno-html.py ~/Downloads/tec-caderno-105282931-1-27-2.json
    python3 PY/tec-caderno-html.py <json> --ordem 18-22,23-25,26-27,12-16,10
    python3 PY/tec-caderno-html.py <json> --todas        # inclui as já respondidas

Grava em Questoes/Treino/<nome do json>.html. O HTML não grava nada no TEC: as
respostas ficam só no navegador (localStorage) e podem ser copiadas no fim.
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

NOTA = "MATERIAS/P2 - Reforma Tributária"
VAULT = "nexus"

# (primeiro art., último art., heading) — LC 214/2025 em P2 - Reforma Tributária.md
HEADINGS = [
    (4, 4, "Hipóteses de incidência: operação onerosa (art. 4º)"),
    (5, 5, "Fornecimento não oneroso e partes relacionadas (art. 5º)"),
    (6, 6, "Não incidência: complementos (art. 6º)"),
    (7, 7, "Fornecimentos diversos na mesma operação e ordem dos institutos (arts. 7º e 7º-A)"),
    (8, 9, "Imunidades (arts. 8º e 9º)"),
    (10, 10, "Momento de ocorrência do fato gerador (art. 10)"),
    (11, 11, "Local da operação (art. 11)"),
    (12, 13, "Base de cálculo: complementos (arts. 12 e 13)"),
    (14, 17, "Alíquotas padrão (arts. 14 a 17)"),
    (18, 20, "Alíquotas de referência (arts. 18 a 20)"),
    (21, 23, "Sujeição passiva: contribuintes e plataformas digitais (arts. 21 a 23)"),
    (24, 25, "Responsabilidade solidária (arts. 24 e 25)"),
    (26, 26, "Não contribuintes (art. 26)"),
    (27, 28, "Modalidades de extinção dos débitos (arts. 27 e 28)"),
    (29, 30, "Pagamento pelo contribuinte (arts. 29 e 30)"),
    (31, 35, "Split payment (arts. 31 a 35)"),
    (36, 37, "Recolhimento pelo adquirente e pelo responsável (arts. 36 e 37)"),
    (38, 38, "Pagamento indevido ou a maior (art. 38)"),
    (39, 40, "Ressarcimento (arts. 39 e 40)"),
    (41, 46, "Regimes de apuração (arts. 41 a 46)"),
    (47, 48, "Não cumulatividade: apropriação de créditos (arts. 47 e 48)"),
    (49, 52, "Não cumulatividade: dispensa da extinção, vedações e efeitos (arts. 48 a 52)"),
    (53, 56, "Não cumulatividade: utilização, prazo e transferência (arts. 53 a 56)"),
    (57, 57, "Bens e serviços de uso ou consumo pessoal (art. 57)"),
]

RE_GAB = re.compile(r"Gabarito:\s*(?:Letra\s*)?([A-E])\b", re.I)
RE_ART = re.compile(
    r"arts?\.\s*(\d+)º?((?:\s*,\s*\d+º?|\s+e\s+\d+º?|\s+a\s+\d+º?)*)", re.I)


def artigos_citados(texto):
    nums = []
    for m in RE_ART.finditer(texto or ""):
        nums.append(int(m.group(1)))
        nums += [int(x) for x in re.findall(r"\d+", m.group(2))]
    return nums


def range_do_assunto(assunto):
    m = re.search(r"arts?\.\s*(\d+)º?(?:\s*(?:a|e)\s*(\d+)º?)?", assunto or "")
    if not m:
        return None
    a = int(m.group(1))
    return a, int(m.group(2) or a)


def headings_da_questao(q):
    faixa = range_do_assunto(q.get("assunto"))
    if not faixa:
        return []
    lo, hi = faixa
    candidatos = [h for h in HEADINGS if h[0] <= hi and h[1] >= lo]
    citados = artigos_citados(q.get("comentario"))
    pontuados = []
    for ini, fim, nome in candidatos:
        n = sum(1 for a in citados if ini <= a <= fim)
        if n:
            pontuados.append((n, nome))
    if pontuados:
        pontuados.sort(key=lambda x: -x[0])
        return [n for _, n in pontuados[:2]]
    return [nome for _, _, nome in candidatos[:3]]


def parse_ordem(txt):
    """'18-22,23-25,10' -> [18..22, 23..25, 10]"""
    saida = []
    for parte in txt.split(","):
        parte = parte.strip()
        if "-" in parte:
            a, b = parte.split("-")
            saida += list(range(int(a), int(b) + 1))
        elif parte:
            saida.append(int(parte))
    return saida


def montar(d, todas, ordem):
    itens = []
    for q in d["questoes"]:
        marcada = next((a["letra"] for a in q["alternativas"] if a["marcada"]), None)
        if marcada and not todas:
            continue
        gab = q.get("gabarito_comentario")
        if not gab:
            m = RE_GAB.search(q.get("comentario") or "")
            gab = m.group(1).upper() if m else None
        itens.append({
            "n": q["numero"],
            "id": q["idQuestao"],
            "banca": q.get("banca"),
            "orgao": (q.get("concurso") or {}).get("orgao"),
            "cargo": (q.get("concurso") or {}).get("cargo"),
            "ano": (q.get("concurso") or {}).get("ano"),
            "assunto": q.get("assunto"),
            "enunciado": q["enunciado"],
            "alts": {a["letra"]: a["texto"] for a in q["alternativas"]},
            "gab": gab,
            "comentario": q.get("comentario") or "",
            "heads": headings_da_questao(q),
            "prelim": bool((q.get("_raw") or {}).get("gabaritoPreliminar")),
        })
    if ordem:
        pos = {n: i for i, n in enumerate(ordem)}
        itens = [i for i in itens if i["n"] in pos]
        itens.sort(key=lambda i: pos[i["n"]])
    return itens


PAGINA = r"""<!DOCTYPE html>
<html lang="pt-br">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITULO__</title>
<style>
  :root { --bg:#f6f7f9; --card:#fff; --tx:#1b2330; --mut:#5f6b7a; --bd:#dfe3e8; --ac:#2457d6;
          --ok:#0f7b4b; --okbg:#e3f5ec; --er:#b3261e; --erbg:#fbe9e7; --warn:#8a5a00; --warnbg:#fff4d6; }
  @media (prefers-color-scheme: dark) {
    :root { --bg:#14181f; --card:#1c222c; --tx:#e6e9ee; --mut:#9aa6b5; --bd:#2f3744; --ac:#7aa2ff;
            --ok:#5fd39b; --okbg:#143026; --er:#ff8c84; --erbg:#3a1d1b; --warn:#f0c15a; --warnbg:#332a10; } }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--bg); color:var(--tx); font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; }
  header { position:sticky; top:0; z-index:5; background:var(--card); border-bottom:1px solid var(--bd); padding:10px 16px; }
  .topo { max-width:820px; margin:0 auto; display:flex; gap:14px; align-items:center; flex-wrap:wrap; }
  .topo h1 { font-size:16px; margin:0; flex:1 1 220px; }
  .stat { font-size:14px; color:var(--mut); } .stat b { color:var(--tx); }
  main { max-width:820px; margin:0 auto; padding:16px; }
  .card { background:var(--card); border:1px solid var(--bd); border-radius:12px; padding:18px; margin-bottom:18px; }
  .meta { display:flex; gap:6px; flex-wrap:wrap; margin-bottom:10px; }
  .chip { font-size:12px; padding:2px 9px; border-radius:99px; border:1px solid var(--bd); color:var(--mut); }
  .chip.n { color:var(--ac); border-color:var(--ac); font-weight:600; }
  .enun { white-space:pre-wrap; margin:0 0 12px; }
  .alt { display:flex; gap:10px; padding:10px 12px; border:1px solid var(--bd); border-radius:8px; margin:6px 0; cursor:pointer; align-items:flex-start; }
  .alt:hover { border-color:var(--ac); }
  .alt input { margin-top:5px; }
  .alt .l { font-weight:700; min-width:1.2em; }
  .alt.sel { border-color:var(--ac); outline:1px solid var(--ac); }
  .travado .alt { cursor:default; } .travado .alt:hover { border-color:var(--bd); }
  .alt.ok { background:var(--okbg); border-color:var(--ok); } .alt.er { background:var(--erbg); border-color:var(--er); }
  .linha { display:flex; gap:8px; flex-wrap:wrap; align-items:center; margin-top:12px; }
  button { font:inherit; font-size:14px; padding:7px 14px; border-radius:8px; border:1px solid var(--ac); background:var(--ac); color:#fff; cursor:pointer; }
  button.sec { background:transparent; color:var(--ac); } button:disabled { opacity:.45; cursor:not-allowed; }
  .cert label { font-size:13px; margin-right:10px; color:var(--mut); cursor:pointer; }
  .res { margin-top:14px; padding:10px 12px; border-radius:8px; font-weight:600; }
  .res.ok { background:var(--okbg); color:var(--ok); } .res.er { background:var(--erbg); color:var(--er); }
  .com { margin-top:12px; } .com summary { cursor:pointer; color:var(--ac); font-weight:600; }
  .com .txt { margin-top:8px; padding:10px 12px; border-left:3px solid var(--bd); white-space:pre-wrap; font-size:15px; }
  .cofre { margin-top:12px; font-size:14px; } .cofre a { color:var(--ac); }
  .aviso { background:var(--warnbg); color:var(--warn); border-radius:8px; padding:8px 12px; font-size:13px; margin-top:10px; }
  #fim { display:none; } #fim h2 { margin-top:0; }
  pre { background:var(--bg); border:1px solid var(--bd); border-radius:8px; padding:10px; overflow:auto; font-size:13px; }
</style>
</head>
<body>
<header><div class="topo">
  <h1>__TITULO__</h1>
  <span class="stat">Feitas <b id="sFeitas">0</b>/<b id="sTotal">0</b></span>
  <span class="stat">Acertos <b id="sAc">0</b></span>
  <span class="stat">Tempo <b id="sT">0:00</b></span>
  <button class="sec" id="btnRec">Recomeçar</button>
</div></header>
<main id="lista"></main>
<main><section class="card" id="fim"></section></main>
<script>
const DADOS = __DADOS__;
const CHAVE = "tecTreino-__CHAVE__";
let est = {};
try { est = JSON.parse(localStorage.getItem(CHAVE) || "{}"); } catch (e) { est = {}; }
function salvar() { try { localStorage.setItem(CHAVE, JSON.stringify(est)); } catch (e) {} }
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;" }[c]));
const rico = s => esc(s).replace(/\*\*(.+?)\*\*/gs, "<strong>$1</strong>").replace(/~~(.+?)~~/gs, "<s>$1</s>");
const link = h => `obsidian://open?vault=__VAULT__&file=${encodeURIComponent("__NOTA__")}%23${encodeURIComponent(h)}`;
const fmt = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
let inicio = {};

function card(q) {
  const e = est[q.n];
  const metas = [`<span class="chip n">Q${q.n}</span>`, q.banca, q.cargo || q.orgao, q.ano, q.assunto]
    .filter(Boolean).map(x => String(x).startsWith("<span") ? x : `<span class="chip">${esc(x)}</span>`).join("");
  const alts = Object.entries(q.alts).map(([l, t]) =>
    `<label class="alt" data-l="${l}"><input type="radio" name="q${q.n}" value="${l}"><span class="l">${l})</span><span>${rico(t)}</span></label>`).join("");
  const heads = q.heads.length
    ? `<div class="cofre">📚 No cofre: ${q.heads.map(h => `<a href="${link(h)}">${esc(h)}</a>`).join(" · ")}</div>` : "";
  const sem = (q.gab ? "" : `<div class="aviso">Gabarito não encontrado no comentário do TEC: confira lá. Sua resposta será registrada sem correção.</div>`)
    + (q.prelim ? `<div class="aviso">Gabarito preliminar no TEC: pode mudar após recursos.</div>` : "");
  return `<section class="card" id="c${q.n}">
    <div class="meta">${metas}</div>
    <p class="enun">${rico(q.enunciado)}</p>
    <div class="alts">${alts}</div>
    <div class="linha cert"><span class="stat">Certeza:</span>
      <label><input type="radio" name="ce${q.n}" value="certeza"> certeza</label>
      <label><input type="radio" name="ce${q.n}" value="duvida"> dúvida</label>
      <label><input type="radio" name="ce${q.n}" value="chute"> chute</label></div>
    <div class="linha"><button class="conf" disabled>Confirmar</button></div>
    ${sem}
    <div class="pos" hidden>
      <div class="res"></div>
      <details class="com" open><summary>Comentário do TEC</summary><div class="txt">${rico(q.comentario || "Sem comentário.")}</div></details>
      ${heads}
    </div></section>`;
}

function travar(q, marcada, seg, certeza) {
  const el = document.getElementById("c" + q.n);
  el.classList.add("travado");
  el.querySelectorAll("input").forEach(i => i.disabled = true);
  el.querySelector(".conf").hidden = true;
  const ok = q.gab ? marcada === q.gab : null;
  el.querySelectorAll(".alt").forEach(a => {
    const l = a.dataset.l;
    if (q.gab && l === q.gab) a.classList.add("ok");
    else if (l === marcada) a.classList.add(ok === false ? "er" : "sel");
    if (l === marcada) a.querySelector("input").checked = true;
  });
  const r = el.querySelector(".res");
  r.className = "res " + (ok === null ? "" : ok ? "ok" : "er");
  r.textContent = ok === null ? `Marquei ${marcada}` : `${ok ? "✅ Acertou" : "❌ Errou"} · Marquei ${marcada} · Gabarito ${q.gab}`
    + ` · ${fmt(seg)}` + (certeza ? ` · ${certeza}` : "");
  el.querySelector(".pos").hidden = false;
}

function resumo() {
  const feitas = DADOS.filter(q => est[q.n]);
  const acertos = feitas.filter(q => est[q.n].m === q.gab).length;
  const seg = feitas.reduce((s, q) => s + (est[q.n].s || 0), 0);
  document.getElementById("sFeitas").textContent = feitas.length;
  document.getElementById("sTotal").textContent = DADOS.length;
  document.getElementById("sAc").textContent = acertos;
  document.getElementById("sT").textContent = fmt(seg);
  const fim = document.getElementById("fim");
  if (feitas.length < DADOS.length) { fim.style.display = "none"; return; }
  const erradas = DADOS.filter(q => q.gab && est[q.n].m !== q.gab);
  const texto = DADOS.map(q => `Q${q.n} (#${q.id}) marquei ${est[q.n].m} · gab ${q.gab || "?"} · ${est[q.n].c || "sem certeza"} · ${fmt(est[q.n].s || 0)}`).join("\n");
  fim.style.display = "block";
  fim.innerHTML = `<h2>Fim: ${acertos}/${DADOS.length} acertos em ${fmt(seg)}</h2>
    ${erradas.length ? "<p>Para revisar no cofre:</p><ul>" + erradas.map(q =>
      `<li>Q${q.n}: ${q.heads.length ? q.heads.map(h => `<a href="${link(h)}">${esc(h)}</a>`).join(" · ") : esc(q.assunto)}</li>`).join("") + "</ul>" : "<p>Sem erros. 🎯</p>"}
    <p>Cole isto no Claude para registrar nos erros:</p><pre id="txt">${esc(texto)}</pre>
    <button id="copiar">Copiar resultado</button>`;
  document.getElementById("copiar").onclick = () => navigator.clipboard.writeText(texto).then(() => {
    document.getElementById("copiar").textContent = "Copiado ✓"; });
}

const lista = document.getElementById("lista");
lista.innerHTML = DADOS.map(card).join("");
DADOS.forEach(q => {
  const el = document.getElementById("c" + q.n);
  const conf = el.querySelector(".conf");
  el.querySelectorAll(`input[name=q${q.n}]`).forEach(i => i.addEventListener("change", () => {
    conf.disabled = false;
    el.querySelectorAll(".alt").forEach(a => a.classList.toggle("sel", a.dataset.l === i.value));
    if (!inicio[q.n]) inicio[q.n] = Date.now();
  }));
  el.addEventListener("pointerenter", () => { if (!inicio[q.n]) inicio[q.n] = Date.now(); }, { once: true });
  conf.addEventListener("click", () => {
    const m = el.querySelector(`input[name=q${q.n}]:checked`).value;
    const ce = el.querySelector(`input[name=ce${q.n}]:checked`);
    const s = Math.round((Date.now() - (inicio[q.n] || Date.now())) / 1000);
    est[q.n] = { m, s, c: ce ? ce.value : "" };
    salvar(); travar(q, m, s, est[q.n].c); resumo();
  });
  if (est[q.n]) travar(q, est[q.n].m, est[q.n].s || 0, est[q.n].c);
});
document.getElementById("btnRec").onclick = () => {
  if (confirm("Apagar suas respostas desta página e recomeçar?")) { est = {}; salvar(); location.reload(); }
};
resumo();
</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--ordem", help="números das questões, ex: 18-22,23-25,10")
    ap.add_argument("--todas", action="store_true", help="inclui as já respondidas")
    ap.add_argument("--saida", help="caminho do HTML (padrão: Questoes/Treino/<json>.html)")
    args = ap.parse_args()

    origem = Path(args.json).expanduser()
    d = json.loads(origem.read_text(encoding="utf-8"))
    itens = montar(d, args.todas, parse_ordem(args.ordem) if args.ordem else None)
    if not itens:
        sys.exit("nenhuma questão selecionada")

    titulo = f"Treino — {d.get('caderno', origem.stem)}"
    dados = json.dumps(itens, ensure_ascii=False).replace("</", "<\\/")
    pagina = (PAGINA.replace("__TITULO__", html.escape(titulo))
              .replace("__DADOS__", dados)
              .replace("__CHAVE__", str(d.get("idCaderno", origem.stem)))
              .replace("__NOTA__", NOTA).replace("__VAULT__", VAULT))
    saida = Path(args.saida) if args.saida else Path("Questoes/Treino") / (origem.stem + ".html")
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_text(pagina, encoding="utf-8")

    sem_gab = [i["n"] for i in itens if not i["gab"]]
    print(f"{len(itens)} questões -> {saida}")
    print("sem gabarito no comentário:", sem_gab or "nenhuma")
    for i in itens:
        print(f"  Q{i['n']:>2} {i['banca'][:6]:<6} gab {i['gab']}  {' | '.join(i['heads']) or '(sem heading)'}")


if __name__ == "__main__":
    main()
