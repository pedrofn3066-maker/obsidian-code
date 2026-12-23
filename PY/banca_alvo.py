"""Banca-alvo do cofre: uma fonte só para os scripts (a das skills é .agents/skills/_shared/banca-alvo.md).

BANCA_ALVO dá o estilo e a prioridade; BANCAS_APOIO são bancas cujas questões reais continuam no banco
como conteúdo, reescritas no estilo da banca-alvo. Para voltar à régua antiga: BANCA_ALVO = "FCC",
BANCAS_APOIO = ().
"""
BANCA_ALVO = "FGV"          # RFB, desde 05/12/2026 (antes: "FCC", SEFAZ-RS)
BANCAS_APOIO = ("FCC",)     # o banco do cofre é quase todo FCC
BANCAS_BANCO = (BANCA_ALVO,) + tuple(b for b in BANCAS_APOIO if b != BANCA_ALVO)


def questflow_json(texto, banca=BANCA_ALVO):
    """O bloco ```json *Dados do QuestFlow* de Painel/Lacunas.md da `banca` (desde 07/12/2026). O bloco sem
    a chave "banca" é o da FCC (levantamento de 01/12/2026). Sem bloco dessa banca, cai no primeiro.
    Levanta ValueError/IndexError se a nota não tiver JSON válido."""
    import json
    import re
    blocos = [json.loads(b) for b in re.findall(r"```json\n(.*?)\n```", texto, re.S)]
    if not blocos:
        raise IndexError("sem bloco json")
    return next((b for b in blocos if str(b.get("banca", "FCC")).upper() == banca.upper()), blocos[0])


# Nome do caderno no TEC: `<MATÉRIA> - Bloco <romano> - FGV ...`; o Sprint AFRFB tem ainda "Bloco II - Extra",
# "Bloco Extra I" e "Suprassumo IV".
RX_BLOCO = r"^(.+?)\s+-\s+(?:Bloco|Suprassumo)\s+(Extra(?:\s+[IVXLC]+)?|[IVXLC]+(?:\s+-\s+Extra)?)\b"


def do_sprint(d):
    """Disciplina do Sprint AFRFB (qf_tracker=435)? As outras são do REGULAR FISCAL 4.0."""
    return "qf_tracker=435" in d.get("url", "")


def discs_do_caderno(discs, nome):
    """(disciplinas possíveis, curso certo?) pelo nome do caderno. Os dois cursos numeram os blocos cada um a seu
    modo: sem "AFRFB"/"Sprint" nem "Fiscal 4.0" no nome, não dá para saber de qual é."""
    import re
    if re.search(r"\b(AFRFB|Sprint)\b", nome or "", re.I):
        return [d for d in discs if do_sprint(d)], True
    if re.search(r"Fiscal\s*4\.0", nome or "", re.I):
        return [d for d in discs if not do_sprint(d)], True
    return discs, False


def banca_da_nota(banca):
    """A banca gravada numa nota do Diario conta para a banca-alvo? Vazio conta (nota sem o campo)."""
    b = str(banca or "").strip().strip("\"'").upper()
    return not b or b == BANCA_ALVO.upper()
