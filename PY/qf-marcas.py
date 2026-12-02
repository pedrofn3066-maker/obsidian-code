#!/usr/bin/env python3
"""
Marcas do QuestFlow (desde 01/12/2026): cruza as exceções coladas no chat (`Q3 ?, Q7 d, Q12 !`)
com o acerto/erro do JSON do favorito 📚 e devolve os contadores do Diario. Só imprime; não grava.

    python3 PY/qf-marcas.py <tec-caderno-*.json> "Q3 ?, Q7 d, Q12 !"
    python3 PY/qf-marcas.py <json> ""            # sem exceções: certas = seguras, erradas = desconhecimento

Regra (Questoes/LEIA-ME.md, decisões de 01/12/2026):
    certa  · sem marca ou !  -> acertos_seguros
    certa  · ?               -> acertos_duvida
    errada · sem marca ou ?  -> erros_desconhecimento   (o ? vira "chute" na saída)
    errada · d               -> erros_desatencao
    errada · !               -> erros_confianca          (achava que sabia: ilusão de saber)
    sem resposta / anulada   -> fora dos contadores (sem resposta vira ponto a estudar)
Invariante: soma dos contadores = certas + erradas. Se o JSON trouxer `anotacao` começando por ? d !,
ela vale quando o chat não marcou a questão (o favorito baixa a anotação desde 01/12/2026).
"""
import argparse
import json
import re
import sys
from pathlib import Path

CONTADORES = ("acertos_seguros", "acertos_duvida", "erros_desconhecimento", "erros_desatencao", "erros_confianca")
RE_MARCA = re.compile(r"Q?\s*(\d+)\s*([?!dD])")


def ler_marcas(txt):
    """'Q3 ?, Q7 d, 12!' -> {3: '?', 7: 'd', 12: '!'}; marca repetida e conflitante é erro."""
    marcas = {}
    for n, m in RE_MARCA.findall(txt or ""):
        n, m = int(n), m.lower()
        if marcas.get(n, m) != m:
            raise ValueError(f"Q{n} com duas marcas ({marcas[n]} e {m})")
        marcas[n] = m
    sobra = RE_MARCA.sub("", txt or "")
    if re.search(r"\w", sobra):
        raise ValueError(f"não entendi: {sobra.strip(' ,;')!r} (use Q3 ?, Q7 d, Q12 !)")
    return marcas


def carregar(caminho):
    dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    if not isinstance(dados, dict) or "questoes" not in dados:
        raise ValueError("JSON não é do favorito 📚 (falta 'questoes')")
    return dados


def contar(questoes, marcas):
    out = {k: 0 for k in CONTADORES}
    chutes, sem_resposta, avisos = [], [], []
    por_num = {int(q["numero"]): q for q in questoes}
    for n in sorted(set(marcas) - set(por_num)):
        avisos.append(f"Q{n} não existe no caderno (1–{max(por_num) if por_num else 0})")
    for n, q in sorted(por_num.items()):
        st = q.get("status")
        anot = str(q.get("anotacao") or "").strip()[:1].lower()
        m = marcas.get(n) or (anot if anot in "?d!" and anot else "")
        if st == "acertou":
            if m == "?":
                out["acertos_duvida"] += 1
            else:
                out["acertos_seguros"] += 1
                if m == "d":
                    avisos.append(f"Q{n}: 'd' em questão certa, contei como acerto seguro")
        elif st == "errou":
            k = {"d": "erros_desatencao", "!": "erros_confianca"}.get(m, "erros_desconhecimento")
            out[k] += 1
            if m == "?":
                chutes.append(n)
        else:
            if st == "sem_resposta":
                sem_resposta.append(n)
            if m:
                avisos.append(f"Q{n}: marca '{m}' em questão {st or 'sem status'}, ignorada")
    validas = sum(1 for q in questoes if q.get("status") in ("acertou", "errou"))
    if sum(out.values()) != validas:  # não deve acontecer; guarda da invariante
        raise AssertionError(f"contadores somam {sum(out.values())}, válidas {validas}")
    return {**out, "total": validas, "acertos": out["acertos_seguros"] + out["acertos_duvida"],
            "chutes_errados": chutes, "sem_resposta": sem_resposta, "avisos": avisos}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("json")
    ap.add_argument("marcas", nargs="?", default="")
    a = ap.parse_args()
    try:
        dados = carregar(a.json)
        r = contar(dados["questoes"], ler_marcas(a.marcas))
    except (ValueError, OSError) as e:
        sys.exit(f"erro: {e}")
    r = {"caderno": dados.get("caderno"), "idCaderno": dados.get("idCaderno"), **r}
    print(json.dumps(r, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
