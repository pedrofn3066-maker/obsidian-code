#!/usr/bin/env python3
"""Converte o JSON do favorito 🗓️ Guruja Meta (formato de 10/11/2026) na captura em Markdown
que o PY/plano-dia.py lê (inbox/guruja-meta-AAAAMMDD-HHMM.md).

Uso:
    python3 PY/guruja-meta-json.py ~/Downloads/guruja-meta-20261110-1009.json
    python3 PY/guruja-meta-json.py <json> --saida inbox/<nome>.md

O plano-dia só lê os blocos "### [Atividades N]". Os reforços vão em "### [Reforços N]",
listados para consulta, fora da distribuição automática pelos slots.
"""
import argparse
import json
import re
import sys
import unicodedata
from datetime import datetime, timezone, timedelta
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent

# Código do Guruja -> nome da disciplina como o plano-dia conhece (DISCIPLINA_GURUJA).
NOMES = {
    "PORT": "Português",
    "CTBGA": "Contabilidade Geral e Avançada",
    "CUST": "Contabilidade de Custos",
    "DTRIB": "Direito Tributário",
    "RLOG": "Raciocínio Lógico",
    "AUD": "Auditoria Privada",
    "TINFO": "Tecnologia da Informação",
    "DCON": "Direito Constitucional",
    "DADM": "Direito Administrativo",
    "MATFI": "Matemática Financeira",
    "DCIV": "Direito Civil",
    "ESTAT": "Estatística",
    "DPEN": "Direito Penal",
    "AFO": "AFO e Direito Financeiro",
    "RETRI": "Reforma Tributária",
    "LTE": "Legislação Tributária Estadual",
    "DEMP": "Direito Empresarial (Comercial)",
    "ECOFP": "Economia e Finanças Públicas",
}


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def minutos(txt):
    m = re.search(r"(\d+)\s*min", txt or "")
    return int(m.group(1)) if m else None


def bloco(a, rotulo):
    disc = NOMES.get(a["disciplina"], a["disciplina"])
    titulo = nfc(a.get("titulo", "")).strip()
    abas = a.get("abas", {})
    out = [f"### [{rotulo} {a['numero']}] {disc} — {titulo}", ""]
    meta = [f"código: {a.get('codigo') or '—'}", f"status: {a.get('status') or '—'}"]
    if a.get("tipo"):
        meta.insert(0, f"tipo: {a['tipo']}")
    if a.get("relevancia"):
        meta.append(nfc(a["relevancia"]).lower())
    out.append("- " + " · ".join(meta))
    if a.get("link_atividade"):
        out.append(f"- link da atividade: {a['link_atividade']}")
    for c in abas.get("Questões", {}).get("cadernos", []):
        ideal, maximo = minutos(c.get("tempo_ideal")), minutos(c.get("tempo_maximo"))
        linha = (f"- caderno TEC #{c['id']} — {nfc(c.get('titulo', '')).strip()} · banca {c.get('banca') or '—'}"
                 f" · {c.get('questoes')} questões")
        if ideal:
            linha += f" · tempo ideal {ideal}min"
            if maximo:
                linha += f" · máximo {maximo}min"
        out.append(linha)
        if c.get("link_resolver"):
            out.append(f"- [Abrir caderno em nova aba]({c['link_resolver']}) (Questões)")
    if rotulo == "Reforços" and abas.get("Reforço", {}).get("texto"):
        out += ["", "#### Reforço", "", nfc(abas["Reforço"]["texto"]).strip()]
    assuntos = abas.get("Assuntos abordados", {}).get("itens") or []
    if assuntos:
        out += ["", "#### Assuntos abordados", ""] + [nfc(x).strip() for x in assuntos]
    for aba in ("Comandos", "Fixação ativa", "Bizu"):
        txt = nfc(abas.get(aba, {}).get("texto", "")).strip()
        if txt:
            out += ["", f"#### {aba}", "", txt]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--saida")
    args = ap.parse_args()
    d = json.loads(Path(args.json).expanduser().read_text(encoding="utf-8"))
    ativs = [a for a in d["atividades"] if a.get("categoria") == "Atividades"]
    refs = [a for a in d["atividades"] if a.get("categoria") == "Reforços"]
    cap = datetime.fromisoformat(d["capturado_em"].replace("Z", "+00:00")).astimezone(timezone(timedelta(hours=-3)))
    saida = Path(args.saida) if args.saida else VAULT / "inbox" / f"guruja-meta-{cap:%Y%m%d-%H%M}.md"
    if not saida.is_absolute():
        saida = VAULT / saida

    def linha_lista(a, sec):
        return (f"| {a['numero']} | {NOMES.get(a['disciplina'], a['disciplina'])} | {nfc(a.get('titulo', '')).strip()} "
                f"| {nfc(a.get('relevancia', '')).replace('Relevância ', '')} | {sec} |")

    partes = [
        f"# Guruja — {nfc(d.get('meta', '')).strip()}",
        "",
        f"- capturado em: {cap:%d/%m/%Y, %H:%M}",
        f"- resumo da meta: {nfc(d.get('resumo', '')).strip()}",
        f"- atividades lidas: {len(ativs)} de {d.get('por_categoria', {}).get('Atividades', len(ativs))}",
        f"- reforços: {len(refs)}",
        f"- fonte: `{Path(args.json).name}` (convertido por `PY/guruja-meta-json.py`)",
        "",
        "---",
        "",
        "## Lista da meta",
        "",
        "| # | Disciplina | Título | Relevância | Seção |",
        "| --- | --- | --- | --- | --- |",
    ] + [linha_lista(a, "Atividades") for a in ativs] + [linha_lista(a, "Reforços") for a in refs] + [
        "", "---", "", "## Atividades", ""]
    partes += [bloco(a, "Atividades") + "\n" for a in ativs]
    if refs:
        partes += ["---", "", "## Reforços", ""] + [bloco(a, "Reforços") + "\n" for a in refs]
    if saida.exists():
        sys.exit(f"já existe: {saida.relative_to(VAULT)} (não sobrescrevo; apague ou use --saida)")
    saida.write_text("\n".join(partes), encoding="utf-8")
    print(f"gravado: {saida.relative_to(VAULT)} · {len(ativs)} atividades, {len(refs)} reforços")


if __name__ == "__main__":
    main()
