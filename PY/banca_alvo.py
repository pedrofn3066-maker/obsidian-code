"""Banca-alvo do cofre: uma fonte só para os scripts (a das skills é .agents/skills/_shared/banca-alvo.md).

BANCA_ALVO dá o estilo e a prioridade; BANCAS_APOIO são bancas cujas questões reais continuam no banco
como conteúdo, reescritas no estilo da banca-alvo. Para voltar à régua antiga: BANCA_ALVO = "FCC",
BANCAS_APOIO = ().
"""
BANCA_ALVO = "FGV"          # RFB, desde 05/12/2026 (antes: "FCC", SEFAZ-RS)
BANCAS_APOIO = ("FCC",)     # o banco do cofre é quase todo FCC
BANCAS_BANCO = (BANCA_ALVO,) + tuple(b for b in BANCAS_APOIO if b != BANCA_ALVO)
