#!/usr/bin/env python3
"""
Vigência das questões de um caderno do TEC: a lei citada pode ter mudado depois da prova ou do comentário.

    python3 PY/vigencia.py <tec-caderno-*.json> [--questoes 31-40]   # triagem para a /absorver-caderno
    python3 PY/vigencia.py --fora                                    # questões fora do sorteio, já registradas

A triagem só lê o JSON: agrupa as questões pela norma citada (para conferir uma vez por norma) e aponta sinais
de mudança. Não decide se a regra vale: quem decide é a skill, na nota e na fonte oficial.

O registro fica nas notas de Questoes/Pontos/, na seção "## Vigência", uma linha por questão:
    - ⛔ #179576 (ESAF 2014): regra da prova → regra de hoje. Fonte: …      gabarito superado
    - ❔ #123456 (FGV 2021): o que falta confirmar                          não confirmado
    - 🔁 #234567 (FGV 2022): dispositivo novo, gabarito mantido
⛔ e ❔ saem do sorteio (questao-compacta.tem_lastro) e ganham aviso na nota do caderno (tec-caderno-nota.py).
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
RE_REGISTRO = re.compile(r"^- (⛔|❔) #(\d{5,})\b(.*)$", re.M)
_fora = None


def fora():
    """{ID: "⛔ motivo"} das questões com gabarito superado ou não confirmado. Lido uma vez."""
    global _fora
    if _fora is None:
        _fora = {}
        for p in sorted((VAULT / "Questoes" / "Pontos").glob("*.md")):
            for sinal, qid, resto in RE_REGISTRO.findall(p.read_text(encoding="utf-8")):
                _fora[qid] = f"{sinal}{resto}".strip()
    return _fora


TIPOS = [("LC", r"Lei Complementar|LC"), ("DL", r"Decreto[- ]Lei|DL"), ("EC", r"Emenda Constitucional|EC"),
         ("MP", r"Medida Provis[óo]ria|MPV?"), ("IN", r"Instru[çc][ãa]o Normativa(?: (?:da )?(?:RFB|SRF))?|IN(?: (?:RFB|SRF))?"),
         ("Decreto", r"Decreto|Dec\."), ("Lei", r"Lei"), ("Portaria", r"Portaria"), ("Resolução", r"Resolu[çc][ãa]o"),
         ("SV", r"S[úu]mula Vinculante|SV"), ("Súmula", r"S[úu]mula"), ("Tema", r"Tema")]
RE_NORMA = re.compile(
    r"(?<![\w-])(?:" + "|".join(f"(?P<t{i}>{r})" for i, (_, r) in enumerate(TIPOS)) + r")"
    r"[\s~*]*(?:Federal\s+)?(?:n[\s~]*[ºo°.]*[\s~]*)?(?P<n>\d{1,3}(?:\.\d{3})+|\d{1,5})"
    r"(?:\s*/\s*(?P<a>\d{4}|\d{2})\b|,?\s+de\s+(?:\d{1,2}º?\s+de\s+[a-zç]+\s+de\s+)?(?P<b>\d{4})\b)?", re.I)
RE_SIGLA = re.compile(r"\b(CTN|CF|CRFB|RIR(?:/\d+)?|RIPI(?:/\d+)?|RA/\d+|CLT|CPC|CPP|CP|CC|LGPD|LAI|LRF|LINDB)\b")
RE_ART = re.compile(r"\b[Aa]rts?\.?\s*(\d+(?:\.\d{3})?(?:-[A-Z])?)")
RE_SINAL = re.compile(r"[^\n]{0,70}(?:desatualizad[oa]|nova reda[çc][ãa]o|reda[çc][ãa]o anterior|atualiza[çc][ãa]o pela|deixou de vigorar"
                      r"|(?:legisla[çc][ãa]o|lei|norma) (?:vigente )?(?:da|à) [ée]poca|[àa] [ée]poca da prova"
                      r"|(?:\blei\b|decreto|\bIN\b|\barts?\b|dispositivo|RIR|RIPI|s[úu]mula)[^\n]{0,40}\brevogad[oa]s?\b)[^\n]{0,70}", re.I)
RE_RISCO = re.compile(r"~~[^~\n]*(?:\barts?\.|artigo|\blei n|decreto|\bIN \d)[^~\n]*~~", re.I)


def normas(texto):
    """{norma: ano da norma ou None}"""
    out = {}
    for m in RE_NORMA.finditer(texto):
        tipo = next(t for i, (t, _) in enumerate(TIPOS) if m.group(f"t{i}"))
        ano = m.group("a") or m.group("b")
        if ano and len(ano) == 2:
            ano = ("19" if int(ano) > 30 else "20") + ano
        num = m.group("n").replace(".", "")
        num = f"{int(num):,}".replace(",", ".")
        out[(tipo, num)] = int(ano) if ano else out.get((tipo, num))
    d = {f"{t} {n}": a for (t, n), a in out.items()}
    d.update({s: None for s in RE_SIGLA.findall(texto)})
    return d


def faixa(s):
    if not s:
        return None
    out = set()
    for parte in s.split(","):
        a, _, b = parte.strip().partition("-")
        out |= set(range(int(a), int(b or a) + 1))
    return out


def triagem(caminho, quero):
    dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    questoes = dados.get("questoes", []) if isinstance(dados, dict) else [q for c in dados for q in c.get("questoesErradas", [])]
    anos_norma, linhas = {}, []
    for q in questoes:
        d = normas((q.get("enunciado") or "") + "\n" + (q.get("comentario") or ""))
        for k, a in d.items():
            anos_norma[k] = anos_norma.get(k) or a
        linhas.append((q, d))
    grupos, sem_norma, com_sinal = defaultdict(list), [], []
    for i, (q, d) in enumerate(linhas, 1):
        num = int(q.get("numero") or i)
        ano = str((q.get("concurso") or {}).get("ano") or "?")
        prof = str((q.get("professor") or {}).get("data") or "sem comentário")[:7]
        com = q.get("comentario") or ""
        sinais = []
        if q.get("desatualizada"):
            sinais.append("o TEC marca como desatualizada")
        novas = sorted(k for k in d if ano.isdigit() and anos_norma.get(k) and anos_norma[k] > int(ano))
        if novas:
            sinais.append("cita norma posterior à prova: " + ", ".join(f"{k}/{anos_norma[k]}" for k in novas[:4]))
        sinais += ["professor: “" + re.sub(r"\s+", " ", m.group(0)).strip() + "”" for m in list(RE_SINAL.finditer(com))[:2]]
        if RE_RISCO.search(com):
            sinais.append("dispositivo riscado no comentário")
        rot = f"Q{num} #{q.get('idQuestao')} {ano}"
        dentro = quero is None or num in quero
        if dentro:
            for k in d:
                grupos[k].append(rot)
            if not d:
                sem_norma.append(f"{rot} · {q.get('assunto')}")
        if sinais:
            arts = ", ".join(dict.fromkeys(RE_ART.findall(com)))[:80]
            com_sinal.append(f"- {rot} · comentário {prof}{'' if dentro else ' · FORA DO TURNO'} · arts. {arts or '—'}\n"
                             + "\n".join(f"    · {s}" for s in sinais))
    n = sum(1 for i, (q, _) in enumerate(linhas, 1) if quero is None or int(q.get("numero") or i) in quero)
    print(f"# Triagem de vigência: {n} questão(ões) do turno, {len(questoes)} no caderno")
    print(f"\n## Com sinal de mudança ({len(com_sinal)}), do caderno inteiro")
    print("\n".join(com_sinal) or "(nenhuma)")
    print(f"\n## Normas citadas no turno ({len(grupos)}): confira uma vez por norma")
    for k, qs in sorted(grupos.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        print(f"- {k}{'/' + str(anos_norma[k]) if anos_norma.get(k) else ''} ({len(qs)}): {', '.join(qs)}")
    print(f"\n## Sem norma citada no turno ({len(sem_norma)}): ache o dispositivo pelo assunto")
    print("\n".join("- " + s for s in sem_norma) or "(nenhuma)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json", nargs="?")
    ap.add_argument("--questoes", help="turno: 31-40 ou 16-20,25")
    ap.add_argument("--fora", action="store_true")
    a = ap.parse_args()
    if a.fora:
        for k, v in fora().items():
            print(f"#{k} {v}")
        print(f"{len(fora())} questão(ões) fora do sorteio por vigência")
        return
    if not a.json:
        sys.exit("passe o JSON do caderno, ou --fora")
    triagem(a.json, faixa(a.questoes))


if __name__ == "__main__":
    main()
