#!/usr/bin/env python3
"""
painel-rfb.py — dados do painel do 00 INÍCIO (desde 18/12/2026): o edital da RFB × o que o Pedro domina.

    python3 PY/painel-rfb.py            # grava Painel/dados/painel-rfb.json e mostra o resumo
    python3 PY/painel-rfb.py --dry      # só o resumo
    python3 PY/painel-rfb.py --data 2027-01-10

O PY/plano-dia.py roda este script quando o JSON é de outro dia (mesmo esquema da Fila de revisão e da Agenda
de releitura), então o botão 📅 Plano do dia mantém o painel em dia. Só lê o cofre; escreve só o JSON.

Por disciplina do edital (RFB/RFB.md, "Pesos do edital de 2026"):
  pontos       questões × peso (soma do `pontos` das notas da disciplina; total 220)
  acerto       acertos/total do Questoes/Diario nos últimos JANELA dias (cadernos do TEC e notas `(aula)`)
  topicos      tópicos da nota por estado, na classificação do plano-dia (via PY/progresso-vault.py):
               em_dia, revisar, sem_teste, nao_visto
  erros        entradas de Erradas/Banco ainda errando ou sem retreino
  provaveis    pontos × acerto (sem questões na janela, conta CHUTE: 1 em 5 alternativas)
  ganho        pontos × (ALVO − acerto), o que falta para o alvo do módulo; é o ranking de "onde estão os pontos"
ALVO e CHUTE são referências de trabalho, não dado do edital.
"""
import argparse
import importlib.util
import json
import re
import sys
import unicodedata
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "Painel" / "dados" / "painel-rfb.json"
JANELA = 30
ALVO = {2: 0.90, 1: 0.80}   # peso 2: gabaritar; peso 1: o cobrado bem feito (estratégia de 18/12/2026)
CHUTE = 0.20
MIN_QUESTOES = 5   # abaixo disso o acerto da janela é ruído: o painel mostra, mas o cálculo usa o histórico todo

# (disciplina, módulo, notas). Pontos vêm do frontmatter das notas; a ordem é a do edital.
DISCIPLINAS = [
    ("Língua Portuguesa", 1, ["P1 - Língua Portuguesa"]),
    ("Língua Inglesa", 1, ["P1 - Língua Inglesa"]),
    ("Raciocínio Lógico e Estatística", 1, ["P1 - Raciocínio Lógico", "P1 - Estatística", "P2 - Estatística Aplicada"]),
    ("Direito Constitucional", 1, ["P1 - Direito Constitucional"]),
    ("Direito Administrativo", 1, ["P1 - Direito Administrativo"]),
    ("Economia e Finanças Públicas", 1, ["P1 - Micro e Finanças Públicas", "P1 - Macro Economia", "P2 - Finanças Públicas"]),
    ("Administração Geral e Pública", 1, ["P1 - Administração Geral", "P1 - Administração e Governança Pública"]),
    ("Fluência em Dados", 1, ["P2 - Tecnologia da Informação", "P2 - Fluência de Dados BD", "P2 - Fluência de Dados CD",
                              "P2 - Fluência de Dados SGE", "P2 - Fluência de Dados SGE-C"]),
    ("Contabilidade Geral e Avançada", 2, ["P1 - Contabilidade Geral", "P2 - Contabilidade Avançada e de Custos"]),
    ("Auditoria", 2, ["P1 - Auditoria"]),
    ("Direito Tributário", 2, ["P2 - Direito Tributário", "P2 - Reforma Tributária"]),
    ("Direito Previdenciário", 2, ["P2 - Direito Previdenciário"]),
    ("Legislação Tributária", 2, ["P2 - Legislação Tributária Federal"]),
    ("Comércio Internacional", 2, ["P2 - Comércio Internacional"]),
    ("Legislação Aduaneira", 2, ["P2 - Legislação Aduaneira"]),
]
CURTO = {"Raciocínio Lógico e Estatística": "RLM e Estatística", "Economia e Finanças Públicas": "Economia e FP",
         "Administração Geral e Pública": "Administração", "Contabilidade Geral e Avançada": "Contabilidade",
         "Legislação Tributária": "Legislação Tributária"}


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def carregar(nome, arquivo):
    spec = importlib.util.spec_from_file_location(nome, RAIZ / "PY" / arquivo)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[nome] = mod
    spec.loader.exec_module(mod)
    return mod


def frontmatter(path):
    txt = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---", txt, re.S)
    out = {}
    for linha in (m.group(1) if m else "").split("\n"):
        k, sep, v = linha.partition(":")
        if sep and not linha.startswith(" "):
            out[k.strip()] = v.strip().strip('"')
    return out


def sem_prefixo(stem):
    return re.sub(r"^P[12] - ", "", stem)


def main():
    ap = argparse.ArgumentParser(description="Dados do painel RFB do 00 INÍCIO")
    ap.add_argument("--data")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.data) if a.data else date.today()

    pv = carregar("progresso_vault", "progresso-vault.py")
    pd = pv.pd

    # tópicos por nota (o grupo "P2 - Fluência de Dados" do progresso junta as 4 notas de Fluência)
    topicos = {}
    for m in pv.coletar(hoje):
        topicos[nfc(m["nota"])] = m["topicos"]

    # Diario: por nota (materia = nome da nota sem o prefixo)
    nota_da_materia = {}
    for _, _, notas in DISCIPLINAS:
        for n in notas:
            nota_da_materia[nfc(sem_prefixo(n)).lower()] = n
    corte = hoje - timedelta(days=JANELA - 1)
    janela, historico = {}, {}
    for c in pd.ler_cadernos():
        n = nota_da_materia.get(nfc(c.materia).lower())
        if not n or not c.total or c.acertos is None or c.data > hoje:
            continue
        for alvo in ([janela, historico] if c.data >= corte else [historico]):
            t = alvo.setdefault(n, [0, 0])
            t[0] += c.total
            t[1] += c.acertos

    # Banco de erros: pendentes por nota
    pendentes = {}
    for f in (RAIZ / "Erradas" / "Banco").glob("*.md"):
        fm = frontmatter(f)
        if fm.get("situacao") in ("ainda errando", "sem retreino"):
            n = nfc(fm.get("nota", ""))
            pendentes[n] = pendentes.get(n, 0) + 1

    discs = []
    for nome, modulo, notas in DISCIPLINAS:
        pontos, tot, ac, htot, hac, erros = 0, 0, 0, 0, 0, 0
        est = dict.fromkeys(("em_dia", "revisar", "sem_teste", "nao_visto"), 0)
        notas_ok, contou_fluencia = [], False
        for n in notas:
            p = RAIZ / "MATERIAS" / f"{n}.md"
            if not p.exists():
                continue
            notas_ok.append(n)
            try:
                pontos += int(float(frontmatter(p).get("pontos") or 0))
            except ValueError:
                pass
            t = janela.get(n, [0, 0]); tot += t[0]; ac += t[1]
            h = historico.get(n, [0, 0]); htot += h[0]; hac += h[1]
            erros += pendentes.get(nfc(n), 0)
            chave = nfc(n)
            if n.startswith("P2 - Fluência de Dados"):
                if contou_fluencia:
                    continue
                chave, contou_fluencia = nfc("P2 - Fluência de Dados"), True
            for tp in topicos.get(chave, []):
                est[tp["estado"]] += 1
        acerto = ac / tot if tot else None
        base = acerto if tot >= MIN_QUESTOES else (hac / htot if htot >= MIN_QUESTOES else None)
        efetivo = base if base is not None else CHUTE
        n_top = sum(est.values()) or 1
        discs.append({
            "nome": nome, "curto": CURTO.get(nome, nome), "modulo": modulo, "peso": 2 if modulo == 2 else 1,
            "pontos": pontos, "notas": notas_ok, "nota_principal": notas_ok[0] if notas_ok else "",
            "questoes_janela": tot, "acerto_janela": round(acerto, 3) if acerto is not None else None,
            "acerto_base": round(base, 3) if base is not None else None,
            "topicos": est, "vistos_pct": round(100 * (n_top - est["nao_visto"]) / n_top),
            "treinados_pct": round(100 * (est["em_dia"] + est["revisar"]) / n_top),
            "erros_pendentes": erros,
            "provaveis": round(pontos * efetivo, 1),
            "alvo": ALVO[modulo], "ganho": round(pontos * max(0.0, ALVO[modulo] - efetivo), 1),
        })

    nivel, nivel_desc = pd.nivel_discursiva(hoje)
    fases, ini = pd.FASES_RFB, pd.INICIO_CICLO_RFB
    marcos, comeco = [], ini   # FASES_RFB guarda a semana (acumulada) em que cada fase termina
    for semana_fim, nome in fases:
        fim = pd.PROVA_RFB if semana_fim > 1000 else min(pd.PROVA_RFB, ini + timedelta(weeks=semana_fim) - timedelta(days=1))
        marcos.append({"fase": nome, "inicio": comeco.isoformat(), "fim": fim.isoformat()})
        comeco = fim + timedelta(days=1)
        if fim >= pd.PROVA_RFB:
            break
    fase = next((m["fase"] for m in marcos if m["inicio"] <= hoje.isoformat() <= m["fim"]), marcos[-1]["fase"])

    dados = {
        "gerado": hoje.isoformat(), "prova": pd.PROVA_RFB.isoformat(), "inicio": ini.isoformat(),
        "dias_para_prova": (pd.PROVA_RFB - hoje).days, "fase": fase, "fases": marcos,
        "janela": JANELA, "alvo_pontos": round(sum(d["pontos"] * d["alvo"] for d in discs)), "total_pontos": sum(d["pontos"] for d in discs),
        "provaveis": round(sum(d["provaveis"] for d in discs), 1),
        "discursiva": {"nivel": nivel, "descricao": nivel_desc, "pontos": 60,
                       "dias": "quinta (S6, curta) e sábado (S5), Direito Tributário e Aduaneira alternados"},
        "disciplinas": discs,
    }
    print(f"{hoje} · fase {fase} · {dados['dias_para_prova']} dias · prováveis {dados['provaveis']}/{dados['total_pontos']}")
    for d in sorted(discs, key=lambda d: -d["ganho"])[:6]:
        ac = f"{d['acerto_janela']:.0%}" if d["acerto_janela"] is not None else "—"
        print(f"  +{d['ganho']:>5} {d['nome']:34} {d['pontos']:>3} pts · acerto {ac:>4} ({d['questoes_janela']} q) · "
              f"vistos {d['vistos_pct']}% · erros {d['erros_pendentes']}")
    if not a.dry:
        SAIDA.parent.mkdir(parents=True, exist_ok=True)
        SAIDA.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"gravado: {SAIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
