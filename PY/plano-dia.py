#!/usr/bin/env python3
"""
plano-dia.py — o que ler, o que praticar em questões e o que revisar em cada
slot do dia, por subtópico da matéria que a Grade Semanal marca para o slot.

    python3 PY/plano-dia.py                     # hoje; abre HTML no navegador
    python3 PY/plano-dia.py --data 2026-09-16   # outro dia
    python3 PY/plano-dia.py --texto             # saída no terminal
    python3 PY/plano-dia.py --nota              # grava Painel/Dia/AAAA-MM-DD.md e abre no Obsidian
    python3 PY/plano-dia.py --leitura           # roda PY/leitura-dia.py: Painel/Dia/Leitura AAAA-MM-DD.md no Obsidian
    python3 PY/plano-dia.py --diag Penal        # audita casamentos e métricas de uma matéria
    python3 PY/plano-dia.py --diag-santos       # confere LTM ISS SANTOS/Checklist Santos por bloco.md

Até SANTOS_ATE (18/10/2026), os slots de Santos só sugerem tópicos do edital de Santos (modo Santos),
com o roteiro da reta final (ROTEIRO_RETA_FINAL) dando ×1,5 ao assunto da fase do dia.
A partir de RS_DESDE (19/10/2026), vale o foco SEFAZ-RS (FCC): ciclo, fases e a tabela "SEFAZ-RS" da
Grade Semanal (Painel/Slots (Grade Semanal).md). Modo normal, sem checklist de edital, até o edital sair.
A partir de RFB_DESDE (05/12/2026), vale o foco RFB (FGV): ciclo, fases e a tabela "RFB" da Grade Semanal.
BANCA_ALVO decide de que banca vêm a incidência (provas `Questoes/Provas/<BANCA>*.md` e pontos do banco)
e os cadernos VINTEUM reconhecidos (`<MATÉRIA> - Bloco <romano> - <BANCA>`).

Meta do Guruja: SEFAZ RS/Meta Guruja.md (captura, janela, feitas, agenda) põe cada atividade pendente no topo
do slot (bloco "Meta Guruja", com caderno e link do TEC); o roteiro do cofre usa o tempo que sobra.

Cada item com heading mostra o chip 🃏 dos flashcards desse heading (Anki/ … - cards por heading.md, via
Anki/Cards por heading - índice.md) e cada slot fecha com a seção Flashcards.

Cada item traz também o ASSUNTO no TEC (código, nome, nº de questões e link, lidos de
Detalhes/TEC - Árvore de assuntos.md, gerada por PY/tec-arvore.py) e ONDE achar (link do
TEC do assunto, material de apoio, caderno do
erro), COMO estudar (método que depende da ação e do tipo de erro) e um TEMPO sugerido; o
slot fecha com 5 min de registro. A página HTML tem checklist do dia (salvo no navegador).

Critérios, limitações e como ler: Painel/Plano do dia.md
"""
import argparse
import json
import math
import re
import subprocess
import sys
import tempfile
import unicodedata
import webbrowser
from datetime import date, datetime, timedelta
from functools import lru_cache
from html import escape, unescape
from pathlib import Path
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parent))
from banca_alvo import BANCA_ALVO, BANCAS_BANCO, banca_da_nota, questflow_json, RX_BLOCO, discs_do_caderno, do_sprint  # noqa: E402
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import espacamento as esp  # noqa: E402  (escada única de intervalos)

VAULT = Path(__file__).resolve().parent.parent
MATERIAS = VAULT / "MATERIAS"
LTM_SANTOS = VAULT / "LTM ISS SANTOS"  # notas específicas do ISS Santos, fora de MATERIAS/ (ver seu MOC)
SEFAZ_RS = VAULT / "Detalhes" / "SEFAZ RS"  # notas específicas do SEFAZ-RS (ex.: LTE do RS), fora de MATERIAS/
DIARIO = VAULT / "Questoes" / "Diario"
GRADE = VAULT / "Painel" / "Slots (Grade Semanal).md"
GRADE_RS = VAULT / "Detalhes" / "SEFAZ RS" / "Grade semanal SEFAZ-RS.md"
FECHAMENTO = VAULT / "Painel" / "Fechamento da semana.md"
AGENDA = VAULT / "Agenda.md"   # "Próxima sessão" por matéria, gravada pela /aula (Passo 8)
AGENDA_VELHA = 14              # dias: seção mais antiga que isso aparece com "confira"

# ---------------------------------------------------------------------------
# CONFIGURAÇÃO
# ---------------------------------------------------------------------------

# PIVÔ TEMPORÁRIO PARA O ISS SANTOS (2026-09-27 a 2026-10-18): ciclo e fases recalibrados para a
# prova de Santos (edital nº 74/2026), não mais para o cronograma do SEFAZ-BA (que volta a
# INICIO_CICLO = date(2026, 9, 7) / FASES de 13-18-∞ semanas quando o Pedro voltar a focar nele).
INICIO_CICLO_SANTOS = date(2026, 9, 28)
FASES_SANTOS = [(1, "construção"), (2, "consolidação"), (10**6, "reta final")]

# FOCO SEFAZ-RS (FCC), a partir de RS_DESDE, logo depois da prova do ISS Santos. Edital ainda fora:
# núcleo (semanas 1-3), amplitude (4-6) e contínuo (leitura nova segue liberada até o edital sair).
# Ver SEFAZ RS/Plano de ação SEFAZ RS.md.
# A Bahia fica em espera (notas e cadernos de erros intactos).
RS_DESDE = date(2026, 10, 19)
INICIO_CICLO_RS = RS_DESDE
FASES_RS = [(3, "núcleo"), (6, "amplitude"), (10**6, "contínuo")]


# FOCO RFB (FGV), a partir de RFB_DESDE (migração de 05/12/2026). Edital ainda fora: mesmas fases do RS,
# com o núcleo voltado às matérias em esqueleto (Legislação Tributária Federal, Aduaneira, Comércio
# Internacional, Previdenciário, Inglês). Ver RFB/Plano de ação RFB.md. SEFAZ-RS: tag arquivo-sefaz-rs.
RFB_DESDE = date(2026, 12, 5)
INICIO_CICLO_RFB = RFB_DESDE
# Prova em 21/03/2027 (edital de 18/12/2026). Semanas contadas de 05/12/2026: núcleo até 25/12; amplitude
# até 12/02; consolidação de 13/02 a 12/03 (sem "Ler": só o que o erro apontar); reta final de 13/03 até a prova.
PROVA_RFB = date(2027, 3, 21)
FASES_RFB = [(3, "núcleo"), (10, "amplitude"), (14, "consolidação"), (10**6, "reta final")]
# Banca da incidência e dos cadernos VINTEUM: vem de PY/banca_alvo.py (fonte única dos scripts).


def foco(hoje):
    """'rfb', 'rs' ou 'santos', pela data."""
    if hoje >= RFB_DESDE:
        return "rfb"
    return "rs" if hoje >= RS_DESDE else "santos"


def inicio_ciclo(hoje):
    return {"rfb": INICIO_CICLO_RFB, "rs": INICIO_CICLO_RS}.get(foco(hoje), INICIO_CICLO_SANTOS)


def fases(hoje):
    return {"rfb": FASES_RFB, "rs": FASES_RS}.get(foco(hoje), FASES_SANTOS)


# Compatibilidade com quem importa as constantes antigas (o valor vale para o ciclo de Santos).
INICIO_CICLO = INICIO_CICLO_SANTOS
FASES = FASES_SANTOS

FUNCAO_SLOT = {
    "S2": "leitura nova / matéria pesada",
    "S3": "aprofundamento + questões",
    "S4": "matéria secundária",
    "S5": "rodízio",
    "S6": "específica de peso 2 (questões; quinta: discursiva curta)",
}
# Ordem das seções e quantos itens cada uma mostra, pela função do slot.
ENFASE = {
    "S2": [("ler", 3), ("questoes", 2), ("revisar", 2)],
    "S3": [("questoes", 3), ("revisar", 2), ("ler", 2)],
    "S4": [("revisar", 2), ("questoes", 2), ("ler", 1)],
    "S5": [("questoes", 2), ("revisar", 2), ("ler", 2)],
    "S6": [("questoes", 3), ("revisar", 2)],
}
ROTULO_ACAO = {"ler": "Ler", "questoes": "Fazer questões", "revisar": "Revisar", "flash": "Flashcards"}
N_FLASH = 3  # headings de flashcards por slot (seção "Flashcards", depois das demais)
MIN_CARDS_FLASH = 3  # heading com menos cards só aparece como chip no item, não como bloco de revisão
BIZU_ALTA = "Bizu Guruja — prioridade ALTA"  # tópico do Checklist Santos: revisar sempre

# Roteiro do slot. São ESTIMATIVAS (ajuste ao seu ritmo): minutos por item e a reserva de
# registro no fim. Item que não cabe no orçamento do slot vira "se sobrar tempo".
MIN_ACAO = {"ler": 20, "questoes": 25, "revisar": 12, "flash": 10}
MIN_REGISTRO = 5
QUESTOES_POR_ITEM = "10–15"

# Slots sem matéria (simulado, correção, fechamento, discursiva) também viram checklist:
# (categoria, título, minutos, como fazer, [(chip, rel do vault)]).
ROTULO_CAT = {"simulado": "Simulado", "corrigir": "Corrigir", "fechar": "Fechar o ciclo",
              "escrever": "Discursiva"}
TAREFAS_ESPECIAIS = {
    ("simulado", "S2"): [
        ("simulado", "Fazer a 1ª metade do simulado, cronometrado", 90,
         "Sem consulta e sem pausa. Marque na hora as que chutou — chute certo também é lacuna.", []),
    ],
    ("simulado", "S3"): [
        ("simulado", "Terminar o simulado", 75,
         "Deixe 15 min no fim para revisar só as marcadas. Não corrija nada agora.", []),
        ("simulado", "Anotar tempo por bloco e nº de chutes", 15,
         "Dois números por matéria bastam: quanto demorou e quantas chutou. Alimentam o Diagnóstico.", []),
    ],
    ("fechamento", None): [
        ("fechar", "Fechamento da semana", 25,
         "Rode `python3 PY/fechamento-semana.py` (só depois de registrar o simulado e a correção). Abra a nota, "
         "confira o ranking do ganho potencial (na própria nota do fechamento) e a Fila de reforço; o plano da semana lê dali.",
         [("Fechamento da semana", "Painel/Fechamento da semana"),
          ("Fila de reforço", "Detalhes/Painel/Fila de reforço")]),
        ("fechar", "Diagnóstico de erro", 15,
         "Agrupe os erros da semana por erro_tipo: o que mais se repete manda no plano.",
         [("Diagnóstico", "Detalhes/Painel/Diagnóstico de erro")]),
    ],
    # Discursiva curta do S6 de quinta (desde 18/12/2026): a matéria oposta à do sábado na mesma semana.
    ("discursiva", "S6"): [
        ("escrever", "Discursiva curta no nível da fase (a matéria que não é a do sábado)", 35,
         "No chat: /redacao no nível indicado acima, com tema de RFB-03 (DT) ou RFB-07 (LA). Um quesito por "
         "parágrafo, com o dispositivo legal; sem rascunho.",
         [("DT", "Questoes/Discursivas/RFB-03 Direito Tributário (12 temas)"),
          ("LA", "Questoes/Discursivas/RFB-07 Legislação Aduaneira (12 temas)")]),
        ("escrever", "Corrigir pelo espelho e levar o erro para a nota", 25,
         "Cada quesito respondido? Base legal certa? O que faltou vira ponto fraco e o heading é conferido.",
         [("Pontos fracos", "Questoes/Discursivas/Pontos fracos")]),
    ],
    # RFB (desde 18/12/2026): a discursiva vale 60 pontos, uma questão de Direito Tributário e uma de
    # Legislação Aduaneira (30 cada). Semana ímpar do ciclo: DT (RFB-03); semana par: LA (RFB-07).
    ("discursiva", None): [
        ("escrever", "Estudo de caso cronometrado: DT na semana ímpar (RFB-03), LA na par (RFB-07)", 55,
         "Um tema ainda não feito da rodada. Leia o comando e sublinhe cada pergunta; responda na ordem do "
         "comando, um parágrafo por quesito, com o dispositivo legal citado; sem rascunho, no limite de linhas.",
         [("Técnica", "Questoes/Discursivas/00 Técnica Discursiva RFB-FGV"),
          ("DT", "Questoes/Discursivas/RFB-03 Direito Tributário (12 temas)"),
          ("LA", "Questoes/Discursivas/RFB-07 Legislação Aduaneira (12 temas)")]),
        ("escrever", "Corrigir pelo espelho do tema, quesito por quesito", 25,
         "Cada quesito respondido? Base legal certa? Conclusão objetiva? O que faltou vira ponto fraco "
         "(ou peça a correção no chat com /redacao).",
         [("Pontos fracos", "Questoes/Discursivas/Pontos fracos")]),
        ("escrever", "Levar o erro para a nota", 10,
         "O dispositivo que faltou ou saiu errado: abrir o heading em MATERIAS/ e conferir.", []),
    ],
}

# Pastas de MATERIAL/ (cada uma com <pasta>/<pasta>.md de índice) que sustentam cada nota.
# Mapeamento manual: nota sem entrada aqui simplesmente não mostra "Material".
MATERIAL_POR_NOTA = {
    "P1 - Macro Economia": ["MACRO"],
    "P1 - Direito Financeiro": ["DIREITO FINANCEIRO"],
    "P2 - CASP": ["DIREITO FINANCEIRO"],  # MCASP/MIC/NBC TSP moram nessa pasta
    "P2 - Direito Tributário": ["DIREITO TRIBUTÁRIO", "JURISPRUDENCIAS"],
    "P2 - Reforma Tributária": ["Reforma Tributária", "BAT RESUMOS"],
    "P2 - Legislação Tributária Estadual (RS)": ["LTE"],
    "P1 - Direito Administrativo": ["JURISPRUDENCIAS"],
    "P1 - Direito Constitucional": ["JURISPRUDENCIAS"],
}

ARVORE_TEC = VAULT / "Detalhes" / "TEC - Árvore de assuntos.md"  # gerada por PY/tec-arvore.py
SCORE_NO_TEC = 0.45       # Dice ponderado mínimo entre o tópico e o nome do assunto no TEC

MIN_CONTEUDO = 3          # linhas de conteúdo real sob o heading para contar como "lido"
JANELA_ERRO = 30          # dias em que um erro de caderno ainda puxa revisão
CORTE_ERRO = 0.70         # acerto abaixo disso no tópico conta como erro (Fila de reforço)
CORTE_RELEITURA = 0.60    # abaixo disso o protocolo manda reler antes de refazer
INTERVALO_POR_DOM = {d: esp.dias(esp.nivel_por_dom(d)) for d in range(6)}  # 7/7/7/15/30/60, escada de PY/espacamento.py
# Desde 21/12/2026 o `dom` do VINTEUM (calculado em 06/09) só vale para tópico nunca testado no Diario. Testado, vale o
# acerto dos últimos 3 dias de teste, suavizado com 2 dias fantasma de 75%: no teste retroativo por tópico (559 casos
# desde 15/10) erra menos que o dom antigo (MAE 0,244 × 0,265; MSE 0,091 × 0,098), também desde 15/11 e desde 05/12.
DIAS_ACERTO, K_ACERTO, BASE_ACERTO = 3, 2, 0.75
LACUNA_MIN_DOM = 0.4      # tópico nunca testado no Diario: o dom antigo não derruba a lacuna abaixo disto
FRACAO_NOVA = 0.20        # "conteúdo novo" só com esta fração das linhas escrita depois do último teste
MIN_REVISOES_ERRO = 2     # vagas garantidas no slot para revisar erro recente
# Fechamento de domingo (PY/fechamento-semana.py): a grade continua mandando na matéria de cada slot;
# o fechamento só entra nestes três pontos.
FORCA_GANHO = 0.5   # nota mais necessitada (peso_ordem = 1) ganha até +50% no score dos tópicos
COTA_TOP = 1        # blocos do topo do Ganho potencial ganham +1 item em "questoes" e "revisar"
SCORE_HEADING = 0.40
SCORE_ASSUNTO = 0.45
HEADING_GENERICO = 3      # título repetido tantas vezes no grupo não serve de âncora

CUSTOS = "contabilidade de custos"
FLUENCIA = [(f"P2 - Fluência de Dados {s}", None) for s in ("BD", "CD", "SGE", "SGE-C")]
TI = [("P2 - Tecnologia da Informação", None)]
RLM_ESTAT_MATFIN = [("P2 - Matemática Financeira", None), ("P1 - Estatística", None),
                     ("P2 - Estatística Aplicada", None), ("P1 - Raciocínio Lógico", None)]

# Blocos do edital nº 74/2026 (IBAM, AFTM Santos, prova 18/10/2026) que reaproveitam notas do
# nexus (compartilhadas com o SEFAZ-BA) — só "Legislação Municipal" é exclusivo de Santos
# (nota em LTM_SANTOS). Ver Painel/Slots (Grade Semanal).md, seção "ISS Santos".
LEGISLACAO_MUNICIPAL_SANTOS = [("P2 - Legislação Tributária Municipal de Santos", None)]
CONST_ADMIN_SANTOS = [("P1 - Direito Constitucional", None), ("P1 - Direito Administrativo", None)]
CONTAB_GERAL_AUDITORIA_SANTOS = [("P1 - Contabilidade Geral", None), ("P1 - Auditoria", None)]
CONTAB_FINPUB_SANTOS = [("P2 - CASP", None), ("P1 - Direito Financeiro", None)]

# Rótulo da Grade Semanal (normalizado) -> notas [(arquivo sem .md, segmento)].
GRADE_PARA_NOTAS = {
    "contabilidade avancada": [("P2 - Contabilidade Avançada e de Custos", None)],
    "contabilidade de custos": [("P2 - Contabilidade Avançada e de Custos", CUSTOS)],
    "direito tributario": [("P2 - Direito Tributário", None), ("P2 - Reforma Tributária", None)],
    "lingua portuguesa": [("P1 - Língua Portuguesa", None)],
    "ciencias de dados": FLUENCIA,
    "legislacao tributaria estadual": [("P2 - Legislação Tributária Estadual (RS)", None),
                                       ("P2 - Legislação Tributária Estadual (RS)", "lte nacional")],
    # SEFAZ-RS (FCC), a partir de 19/10/2026. "LTE nacional" usa o segmento "LTE nacional" da nota do RS (Kandir, CONFAZ, LC 160,
    # sigilo servem a qualquer estado); a gaúcha mora em SEFAZ RS/.
    "lte nacional": [("P2 - Legislação Tributária Estadual (RS)", "lte nacional")],
    "lte gaucha (rs)": [("P2 - Legislação Tributária Estadual (RS)", None)],
    "lte (rs): itcd, ipva, pat": [("P2 - Legislação Tributária Estadual (RS)", None)],
    "lte: questoes fcc": [("P2 - Legislação Tributária Estadual (RS)", None),
                          ("P2 - Legislação Tributária Estadual (RS)", "lte nacional")],
    "contabilidade avancada e custos": [("P2 - Contabilidade Avançada e de Custos", None)],
    "constitucional e administrativo": [("P1 - Direito Constitucional", None), ("P1 - Direito Administrativo", None)],
    "reforma tributaria": [("P2 - Reforma Tributária", None)],
    "fluencia de dados": FLUENCIA,
    "fluencia de dados e ti": FLUENCIA + TI,
    "economia e financas publicas": [("P2 - Finanças Públicas", None), ("P1 - Micro e Finanças Públicas", None),
                                     ("P1 - Macro Economia", None)],
    "auditoria fiscal (efd/nf-e)": [("P1 - Auditoria", None)],
    "portugues, ingles e administracao": [("P1 - Língua Portuguesa", None),
                                         ("P1 - Administração e Governança Pública", None),
                                         ("P1 - Administração Geral", None)],
    "direito financeiro e casp": [("P1 - Direito Financeiro", None), ("P2 - CASP", None)],
    "auditoria": [("P1 - Auditoria", None)],
    "financas publicas": [("P2 - Finanças Públicas", None)],
    "mat. financeira/estatistica/rlm": RLM_ESTAT_MATFIN,
    "direito financeiro": [("P1 - Direito Financeiro", None)],
    "adm. publica e governanca": [
        ("P1 - Administração e Governança Pública", None), ("P1 - Administração Geral", None)],
    "seguranca da informacao": TI,
    # RFB (FGV), a partir de 05/12/2026: rótulos da tabela "RFB" da Grade Semanal.
    "legislacao tributaria federal": [("P2 - Legislação Tributária Federal", None)],
    "legislacao aduaneira": [("P2 - Legislação Aduaneira", None)],
    "comercio internacional": [("P2 - Comércio Internacional", None)],
    "direito previdenciario": [("P2 - Direito Previdenciário", None)],
    "ingles": [("P1 - Língua Inglesa", None)],
    "portugues e ingles": [("P1 - Língua Portuguesa", None), ("P1 - Língua Inglesa", None)],
    "contabilidade geral e publica": [("P1 - Contabilidade Geral", None), ("P2 - CASP", None)],
    # RFB, grade de 18/12/2026 (pesos do edital 2026): Geral + Avançada; CASP ficou complementar.
    "contabilidade geral e avancada": [("P1 - Contabilidade Geral", None),
                                       ("P2 - Contabilidade Avançada e de Custos", None)],
    "estatistica e rlm": [("P1 - Raciocínio Lógico", None), ("P1 - Estatística", None),
                          ("P2 - Estatística Aplicada", None)],
    "administracao geral e publica": [("P1 - Administração Geral", None),
                                      ("P1 - Administração e Governança Pública", None)],
    # ISS Santos (slots S6-S8) — "direito tributario" acima já cobre Simples Nacional (dentro de
    # P2 - Direito Tributário) para o bloco "Fiscalização, Simples e Tecnologia" do edital.
    "legislacao municipal santos": LEGISLACAO_MUNICIPAL_SANTOS,
    "constitucional/administrativo santos": CONST_ADMIN_SANTOS,
    "contabilidade geral e auditoria santos": CONTAB_GERAL_AUDITORIA_SANTOS,
    "contabilidade e financas publicas santos": CONTAB_FINPUB_SANTOS,
}


def notas_do_rotulo(rotulo):
    """Notas de um rótulo da Grade ("Português e Inglês" -> ["P1 - Língua Portuguesa", "P1 - Língua Inglesa"]),
    só as que existem em MATERIAS/. Lista vazia se não for rótulo da Grade."""
    pares = GRADE_PARA_NOTAS.get(chave(rotulo), [])
    return list(dict.fromkeys(s for s, _ in pares if (MATERIAS / f"{s}.md").exists()))


# Meta semanal do Guruja (desde 24/10/2026). SEFAZ RS/Meta Guruja.md diz qual captura vale, a janela,
# as atividades feitas e a agenda; a captura (inbox/guruja-meta-*.md) dá caderno, link, questões e tempo.
# Cada pendente vai para o topo do slot da agenda (ou, fora dela, do 1º slot da janela cuja matéria
# bate com a disciplina) e o roteiro do cofre fica com o tempo que sobra.
META_GURUJA = SEFAZ_RS / "Meta Guruja.md"
# Desligada desde o arquivamento do RS (05/12/2026): o plano da RFB não lê a meta do Guruja.
META_GURUJA_LIGADA = False
DISCIPLINA_GURUJA = {
    "portugues": ["P1 - Língua Portuguesa"],
    "contabilidade geral e avancada": ["P1 - Contabilidade Geral", "P2 - Contabilidade Avançada e de Custos"],
    "contabilidade de custos": ["P2 - Contabilidade Avançada e de Custos"],
    "direito tributario": ["P2 - Direito Tributário"],
    "raciocinio logico": ["P1 - Raciocínio Lógico"],
    "auditoria privada": ["P1 - Auditoria"],
    "tecnologia da informacao": [s for s, _ in FLUENCIA + TI],
    "direito constitucional": ["P1 - Direito Constitucional"],
    "direito administrativo": ["P1 - Direito Administrativo"],
    "matematica financeira": ["P2 - Matemática Financeira"],
    "direito civil": ["P1 - Direito Civil"],
    "estatistica": ["P1 - Estatística", "P2 - Estatística Aplicada"],
    "direito penal": ["P1 - Penal"],
    "afo e direito financeiro": ["P1 - Direito Financeiro", "P2 - Finanças Públicas"],
    "reforma tributaria": ["P2 - Reforma Tributária"],
    "legislacao tributaria estadual": ["P2 - Legislação Tributária Estadual (RS)"],
    "direito empresarial (comercial)": ["P1 - Direito Empresarial"],
    "economia e financas publicas": ["P1 - Macro Economia", "P1 - Micro e Finanças Públicas"],
}

# Rótulos que alternam por semana do ciclo: opção = (semana - 1) % len(opções).
# Com duas opções isso dá ímpares -> primeira, pares -> segunda.
RODIZIOS = {
    "rodizio 4 (constitucional, administrativo, civil, penal)": [
        [("P1 - Direito Constitucional", None)], [("P1 - Direito Administrativo", None)],
        [("P1 - Direito Civil", None)], [("P1 - Penal", None)]],
    "cont. geral (impares)/cont. publica (pares)": [
        [("P1 - Contabilidade Geral", None)], [("P2 - CASP", None)]],
    "micro (impares)/macro (pares)": [
        [("P1 - Micro e Finanças Públicas", None)], [("P1 - Macro Economia", None)]],
    # Só 2 disciplinas (Português e RLM/Estatística/Mat. Financeira já têm prática via S1-S5 do
    # SEFAZ-BA; este rodízio dá um toque semanal do ângulo específico do edital de Santos).
    "rodizio santos (rlm/estatistica/mat. financeira, portugues)": [
        RLM_ESTAT_MATFIN, [("P1 - Língua Portuguesa", None)]],
}
# SEFAZ-RS: rodízio Empresarial (quando a nota existir), Civil e Penal.
RODIZIOS["rodizio: empresarial, civil, penal"] = (
    [[("P1 - Direito Empresarial", None)]] if (MATERIAS / "P1 - Direito Empresarial.md").exists() else []) + [
    [("P1 - Direito Civil", None)], [("P1 - Penal", None)]]
# `materia` do Diario (normalizada) -> notas, quando o nome não casa sozinho.
DIARIO_PARA_NOTAS = {
    "contabilidade publica": [("P2 - CASP", None)],
    "legislacao tributaria municipal de santos": LEGISLACAO_MUNICIPAL_SANTOS,
    "direito constitucional de santos": [("Direito Constitucional de Santos", None)],
    "contabilidade geral": [("P1 - Contabilidade Geral", None), ("P2 - Contabilidade Avançada e de Custos", None)],
    "contabilidade avancada": [("P2 - Contabilidade Avançada e de Custos", None)],
    "contabilidade de custos": [("P2 - Contabilidade Avançada e de Custos", CUSTOS)],
    "ciencias de dados": FLUENCIA,
    "tecnologia da informacao": TI,
    "matematica financeira": [("P2 - Matemática Financeira", None)],
    "estatistica": [("P1 - Estatística", None), ("P2 - Estatística Aplicada", None)],
    "penal": [("P1 - Penal", None)],
    # Cadernos do ISS Santos — mesmos rótulos de `materia` usados no vault dedicado
    # (Questoes/Diario de lá), para o caso de reaproveitar o nome ao importar/registrar aqui.
    "legislacao tributaria municipal de santos, paf e divida ativa": LEGISLACAO_MUNICIPAL_SANTOS,
    "direito tributario, ctn e reforma tributaria": [("P2 - Direito Tributário", None), ("P2 - Reforma Tributária", None)],
    "direito constitucional, administrativo, municipal e processo administrativo": CONST_ADMIN_SANTOS,
    "contabilidade geral, societaria e auditoria": CONTAB_GERAL_AUDITORIA_SANTOS,
    "contabilidade publica, financas publicas, orcamento publico e lrf": CONTAB_FINPUB_SANTOS,
    "raciocinio logico, estatistica e matematica financeira": RLM_ESTAT_MATFIN,
    "fiscalizacao tributaria, simples nacional e tecnologia": [
        ("P2 - Direito Tributário", None)] + LEGISLACAO_MUNICIPAL_SANTOS,
}
GRADE_PARA_NOTAS["fiscalizacao, simples e tecnologia santos"] = [
    ("P2 - Direito Tributário", None)] + LEGISLACAO_MUNICIPAL_SANTOS

# MODO SANTOS (até SANTOS_ATE): nos rótulos abaixo, os itens do slot vêm SÓ dos tópicos do edital de
# Santos listados em LTM ISS SANTOS/Checklist Santos por bloco.md — cada heading de Santos aponta para os
# tópicos/headings do nexus que o cobrem. Tópico do SEFAZ-BA fora do edital de Santos não entra.
# Depois de SANTOS_ATE o script volta sozinho ao comportamento normal (GRADE_PARA_NOTAS/RODIZIOS).
CHECKLIST_SANTOS = LTM_SANTOS / "Checklist Santos por bloco.md"
SANTOS_ATE = date(2026, 10, 18)
B_DT = "Direito Tributário, CTN e Reforma Tributária"
B_LTM = "Legislação Tributária Municipal de Santos, PAF e Dívida Ativa"
B_FISC = "Fiscalização Tributária, Simples Nacional e Tecnologia"
B_CONST = "Direito Constitucional, Administrativo, Municipal e Processo Administrativo"
B_CONTAB = "Contabilidade Geral, Societária, Análise das Demonstrações e Auditoria"
B_PUB = "Contabilidade Pública, Finanças Públicas, Orçamento Público e LRF"
B_PORT = "Língua Portuguesa"
B_RLM = "Raciocínio Lógico, Estatística e Matemática Financeira"
SANTOS_GRADE = {
    "direito tributario": [B_DT],
    "legislacao municipal santos": [B_LTM],
    "fiscalizacao, simples e tecnologia santos": [B_FISC],
    "constitucional/administrativo santos": [B_CONST],
    "contabilidade geral e auditoria santos": [B_CONTAB],
    "contabilidade e financas publicas santos": [B_PUB],
}
SANTOS_RODIZIO = {
    "rodizio santos (rlm/estatistica/mat. financeira, portugues)": [[B_RLM], [B_PORT]],
}
PESO_ITEM_SANTOS = 10     # score-base de cada item = PESO_ITEM_SANTOS × peso do bloco no edital × foco

DIAS = ["segunda", "terca", "quarta", "quinta", "sexta", "sabado", "domingo"]
NOME_DIA = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]

STOP = {"de", "da", "do", "das", "dos", "e", "a", "o", "as", "os", "em", "com", "ao",
        "aos", "para", "por", "na", "no", "nas", "nos", "sem", "sobre", "entre", "um",
        "uma", "ou", "que", "se", "bloco", "art", "arts", "questoes", "mescladas",
        "parte", "capitulo", "etc"}

# ---------------------------------------------------------------------------

RE_HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
RE_CHK_ITEM = re.compile(r"^- \[.\]\s+(.+?)\s*\[dom::\s*(\d+)\]\s*\[peso::\s*([\d.]+)\]")
RE_TRACKER = re.compile(r"^- \[.\] status \[dom::")
RE_TECLINK = re.compile(r"\(?https?://www\.tecconcursos\.com\.br/\S*\)?\.?")
RE_URL_TEC = re.compile(r"https?://www\.tecconcursos\.com\.br/\S+")
RE_PROX = re.compile(r"\[prox::\s*(\d{4}-\d{2}-\d{2})\s*\]")
RE_CONTA_BARRA = re.compile(r"—\s*(\d+)\s*/\s*(\d+)")
RE_CONTA_EXTENSO = re.compile(r"—\s*(\d+)\s+acertos?\s+em\s+(\d+)")


def nfc(s):
    return unicodedata.normalize("NFC", s)


@lru_cache(maxsize=None)  # função pura de texto: guarda o resultado
def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


@lru_cache(maxsize=None)  # função pura de texto: guarda o resultado
def chave(s):
    return re.sub(r"\s+", " ", sem_acento(s).lower()).strip()


def radical(w):
    if len(w) > 4:
        for fim, troca in (("oes", "ao"), ("aes", "ao"), ("ais", "al"), ("eis", "el"), ("ns", "m")):
            if w.endswith(fim):
                w = w[: -len(fim)] + troca
                break
        else:
            if w.endswith("s"):
                w = w[:-1]
    if len(w) > 5 and w[-1] in "ao":
        w = w[:-1]
    return w


def _ano(m):
    yy = int(m.group(2))
    return f"{m.group(1)}/{'19' if yy > 30 else '20'}{m.group(2)}"


_tokens = {}


def tokens(s, parenteses=False):
    k = (s, parenteses)
    if k not in _tokens:
        t = chave(s)
        t = re.sub(r"(\d)\.(\d)", r"\1\2", t)
        t = re.sub(r"\b(\d{1,5})/(\d{2})\b", _ano, t)
        if not parenteses:
            t = re.sub(r"\(.*?\)", " ", t)
        t = re.sub(r"[^a-z0-9 ]", " ", t)
        out = set()
        for w in t.split():
            if w in STOP:
                continue
            if w.isdigit():
                if len(w) >= 2:
                    out.add(w)
            elif len(w) > 2:
                out.add(radical(w))
        _tokens[k] = out
    return _tokens[k]


def iniciais(s):
    t = re.sub(r"\(.*?\)", " ", chave(s))
    return "".join(w[0] for w in re.findall(r"[a-z]+", t) if w not in STOP)


def distintos(textos):
    """Para cada texto, os tokens que não aparecem em nenhum outro texto do conjunto."""
    unicos = set(textos)
    out = {t: {} for t in unicos}
    for par in (False, True):
        cont = {}
        for t in unicos:
            for w in tokens(t, par):
                cont[w] = cont.get(w, 0) + 1
        for t in unicos:
            out[t][par] = {w for w in tokens(t, par) if cont[w] == 1}
    return out


def semelhanca(alvo, candidato, dist=None, estrito=True):
    """estrito=True para heading (âncora de navegação); False para assunto de caderno,
    que no TEC vem longo e específico e raramente repete dois tokens distintivos."""
    rotulo = chave(limpar_titulo(candidato))
    if re.fullmatch(r"[a-z]{2,6}", rotulo) and rotulo == iniciais(alvo):
        return 0.9
    siglas = {chave(w) for w in re.findall(r"\b[A-ZÀ-Ý]{2,6}\b", alvo)}
    partes = [p for p in re.split(r"\s+/\s+|\.\s+(?=[A-ZÀ-Ý])", alvo) if p.strip()]
    alternativas = [alvo] + (partes if len(partes) > 1 else [])
    melhor = 0.0
    for par in (False, True):
        c, cheio = tokens(candidato, par), tokens(alvo, par)
        if not c or not cheio:
            continue
        d = dist[par] if dist is not None else None
        for alt in alternativas:
            a = tokens(alt, par)
            inter = a & c
            if not inter:
                continue
            curto = c <= cheio
            sigla = len(inter) == 1 and next(iter(inter)) in siglas
            if len(inter) == 1 and len(a) > 1 and not (curto or sigla):
                continue
            if d:
                comuns_d = inter & d
                if not comuns_d:
                    continue
                if estrito and len(d) >= 2 and len(comuns_d) < 2 and not (curto or sigla):
                    continue
            s = max(len(inter) / len(a | c), 0.8 * len(inter) / len(a),
                    0.5 + 0.3 * len(inter) / len(cheio) if curto else 0.0,
                    0.55 if sigla else 0.0)
            if d is not None and not d and s < 0.8:
                continue
            melhor = max(melhor, s)
    return melhor


@lru_cache(maxsize=None)  # função pura de texto: guarda o resultado
def limpar_titulo(txt):
    t = re.sub(r"^[-\s]+", "", txt)
    t = re.sub(r"^\d+(\.\d+)*\.?\s+", "", t)
    t = re.sub(r"[;.:]+$", "", t).strip()
    t = re.sub(r"\s+e$", "", t)
    return t.replace("_", "").replace("*", "").strip() or txt


def substantiva(linha):
    s = linha.strip()
    if not s or RE_HEADING.match(s) or RE_TRACKER.match(s):
        return False
    s = RE_TECLINK.sub("", s)
    s = re.sub(r"(?i)\b(resumo tec|tec resumo)\s*:?", "", s)
    s = re.sub(r"\[(cad|prox|dom|peso|rev)::[^\]]*\]", "", s)
    s = re.sub(r"(?<![\w\[])#[\w/À-ÿ-]+", "", s)
    s = re.sub(r"%%.*?%%", "", s)
    s = re.sub(r"^[-*>\s.:|`_]+", "", s).strip()
    return len(s) >= 3


def data_txt(d):
    return d.strftime("%d/%m") if d else "—"


def pct_txt(p):
    return "?" if p is None else f"{round(100 * p)}%"


# ---------------------------------------------------------------------------
# Notas de MATERIAS
# ---------------------------------------------------------------------------

def pasta_nota(stem):
    """MATERIAS/ por padrão; cai para LTM_SANTOS/ ou SEFAZ_RS/ (notas exclusivas de cada concurso) se só existir lá."""
    if (MATERIAS / f"{stem}.md").exists():
        return MATERIAS
    for pasta in (LTM_SANTOS, SEFAZ_RS):
        if (pasta / f"{stem}.md").exists():
            return pasta
    return MATERIAS


def existe_nota(stem):
    return any((p / f"{stem}.md").exists() for p in (MATERIAS, LTM_SANTOS, SEFAZ_RS))


class Nota:
    def __init__(self, stem):
        self.stem = stem
        pasta = pasta_nota(stem)
        self.path = pasta / f"{stem}.md"
        self.rel = f"{pasta.name}/{stem}"
        self.linhas = self.path.read_text(encoding="utf-8").split("\n")
        self.peso, self.prioridade = 2.0, ""
        self.headings, self.fence = [], set()
        self.meta, self.checklists, self.segmentos = [], [], []
        self._blame = None
        self._frontmatter()
        self._estrutura()

    def _frontmatter(self):
        if not self.linhas or self.linhas[0].strip() != "---":
            return
        for l in self.linhas[1:]:
            if l.strip() == "---":
                break
            m = re.match(r"^(peso|prioridade):\s*(.+)$", l)
            if m and m.group(1) == "peso":
                try:
                    self.peso = float(m.group(2))
                except ValueError:
                    pass
            elif m:
                self.prioridade = m.group(2).strip()

    def _estrutura(self):
        dentro = False
        for i, l in enumerate(self.linhas):
            if l.lstrip().startswith("```"):
                dentro = not dentro
                self.fence.add(i)
                continue
            if dentro:
                self.fence.add(i)
                continue
            m = RE_HEADING.match(l)
            if m:
                self.headings.append((i, len(m.group(1)), m.group(2).rstrip()))

        for k, (i, _, txt) in enumerate(self.headings):
            ck = chave(txt)
            if ck.startswith("percentual de cobranca") or ck.startswith("checklist por importancia"):
                fim = self.headings[k + 1][0] if k + 1 < len(self.headings) else len(self.linhas)
                self.meta.append((i, fim))
                if ck.startswith("checklist"):
                    itens = []
                    for l in self.linhas[i + 1:fim]:
                        m = RE_CHK_ITEM.match(l.strip())
                        if m:
                            itens.append((m.group(1).strip(), int(m.group(2)), float(m.group(3))))
                    self.checklists.append((i, fim, itens))

        h1s = [(i, txt) for i, n, txt in self.headings if n == 1]
        for ic, _, _ in self.checklists[1:]:
            antes = [h for h in h1s if h[0] < ic]
            if not antes:
                continue
            ini, rotulo = antes[-1]
            depois = [h[0] for h in h1s if h[0] > ic]
            self.segmentos.append((chave(rotulo), ini, depois[0] if depois else len(self.linhas)))
        self.fim_cabecalho = self.checklists[0][1] if self.checklists else 0
        self.inicios_segmento = {ini for _, ini, _ in self.segmentos}

    def segmento_de(self, i):
        for rot, ini, fim in self.segmentos:
            if ini <= i < fim:
                return rot
        return None

    def checklist_de(self, seg):
        for ic, _, itens in self.checklists:
            if self.segmento_de(ic) == seg:
                return itens
        return []

    def candidatos(self, seg):
        out = []
        for i, nivel, txt in self.headings:
            if i < self.fim_cabecalho or i in self.inicios_segmento:
                continue
            if any(a <= i < b for a, b in self.meta):
                continue
            if self.segmento_de(i) != seg:
                continue
            out.append((i, nivel, txt))
        return out

    def tem_tracker(self, i):
        return i + 1 < len(self.linhas) and bool(RE_TRACKER.match(self.linhas[i + 1].strip()))

    def tem_conteudo(self, i, nivel):
        return sum(1 for j in self.escopo(i, nivel) if substantiva(self.linhas[j])) >= MIN_CONTEUDO

    def escopo(self, i, nivel):
        # A nota não muda depois de lida: o alcance de cada (heading, nível) é calculado uma vez só.
        cache = self.__dict__.setdefault("_escopo", {})
        r = cache.get((i, nivel))
        if r is None:
            r = cache[(i, nivel)] = self._escopo_calc(i, nivel)
        return r

    def _escopo_calc(self, i, nivel):
        j = i + 1
        while j < len(self.linhas):
            if j not in self.fence:
                m = RE_HEADING.match(self.linhas[j])
                if m and len(m.group(1)) <= nivel:
                    break
            j += 1
        return range(i + 1, j)

    # -M1 --minimal: linha só mudada de lugar mantém a data em que foi escrita (reorganizar a nota não é conteúdo novo)
    def blame(self):
        if self._blame is None:
            self._blame = {}
            out = _blame_pronto.pop(self.path, None)
            if out is None:
                try:
                    out = subprocess.run(
                        comando_blame(self.path),
                        cwd=VAULT, capture_output=True, check=True,
                    ).stdout.decode("utf-8", errors="replace")
                except (subprocess.CalledProcessError, FileNotFoundError):
                    return self._blame
            elif out is False:  # o git blame adiantado falhou: mesmo retorno de antes
                return self._blame
            linha, t = None, None
            for l in out.split("\n"):
                m = RE_BLAME_LINHA.match(l)
                if m:
                    linha = int(m.group(1)) - 1
                elif l.startswith("author-time "):
                    t = int(l.split()[1])
                elif l.startswith("\t") and linha is not None and t is not None:
                    self._blame[linha] = datetime.fromtimestamp(t).date()
        return self._blame


def comando_blame(path):
    """git blame da nota, sem contar os commits só de cor listados em .git-blame-ignore-revs."""
    cmd = ["git", "blame", "-M1", "--minimal", "--line-porcelain"]
    ignorar = VAULT / ".git-blame-ignore-revs"
    if ignorar.exists():
        cmd += ["--ignore-revs-file", str(ignorar)]
    return cmd + ["--", path.relative_to(VAULT).as_posix()]


RE_BLAME_LINHA = re.compile(r"^[0-9a-f]{40} \d+ (\d+)")
_blame_pronto = {}  # path -> saída do git blame adiantada (False se falhou)


def adiantar_blame(stems, paralelos=8):
    """Roda o git blame das notas em paralelo antes de usar (o Nota.blame pega daqui).
    Só adianta o mesmo comando: o resultado é igual ao de chamar um por um."""
    from concurrent.futures import ThreadPoolExecutor

    def um(path):
        try:
            return path, subprocess.run(
                comando_blame(path),
                cwd=VAULT, capture_output=True, check=True,
            ).stdout.decode("utf-8", errors="replace")
        except (subprocess.CalledProcessError, FileNotFoundError):
            return path, False

    paths = []
    for st in stems:
        try:
            if not existe_nota(st):
                continue
            n = carregar(st)
        except Exception:  # nota quebrada: o analisar() avisa depois, como antes
            continue
        if n._blame is None and n.path not in _blame_pronto:
            paths.append(n.path)
    with ThreadPoolExecutor(max_workers=paralelos) as ex:
        for path, out in ex.map(um, paths):
            _blame_pronto[path] = out


_notas = {}


def carregar(stem):
    stem = nfc(stem)
    if stem not in _notas:
        _notas[stem] = Nota(stem)
    return _notas[stem]


def stems_materias():
    # nota vazia não é matéria: a da Bahia ficou com 0 bytes em MATERIAS/ depois do arquivamento (27/10/2026)
    # e, sem este filtro, atraía os cadernos de LTE do RS pelo nome
    return sorted(nfc(f.stem) for f in MATERIAS.glob("*.md")
                  if not f.stem.startswith("MOC") and f.stat().st_size > 0)


# ---------------------------------------------------------------------------
# Cadernos do Diario
# ---------------------------------------------------------------------------

class Caderno:
    def __init__(self, nome, campos, erros):
        self.nome = nome
        self.data = date.fromisoformat(str(campos["data"])[:10])
        self.materia = nfc(str(campos.get("materia") or ""))
        # campo do Pedro: desconhecimento | desatencao | excecao | vazio
        self.erro_tipo = sem_acento(str(campos.get("erro_tipo") or "")).lower().strip()
        self.total = _int(campos.get("total"))
        self.acertos = _int(campos.get("acertos"))
        self.pares = pares_do_caderno(self.materia, self.data)
        self.origem = chave(str(campos.get("origem") or ""))  # "aula" nas notas geradas pelo PY/aula-diario.py
        # QuestFlow (desde 01/12/2026): campo vazio no frontmatter chega como [] e vale 0 / "".
        txt = lambda k: campos.get(k) if isinstance(campos.get(k), str) else ""
        self.qf = {k: _int(campos.get(k)) or 0 for k in CONTADORES_QF}
        self.bloco_qf = re.sub(r"(?i)^\s*bloco\s+", "", txt("bloco_qf")).strip().upper()
        self.prioridade_qf = sem_acento(txt("prioridade_qf")).lower().strip()
        self.disciplina_qf = txt("disciplina_qf").strip()
        if not banca_da_nota(txt("banca")):  # bloco do QuestFlow de outra banca (desde 07/12/2026): fora das lacunas
            self.qf = dict.fromkeys(CONTADORES_QF, 0)
            self.bloco_qf = self.prioridade_qf = self.disciplina_qf = ""
        assuntos = campos.get("assuntos") if isinstance(campos.get("assuntos"), list) else []
        erros_nao_listados = (not erros and self.total and self.acertos is not None
                              and self.acertos < self.total)
        self.itens, usados = [], set()
        for a in assuntos:
            melhor, ms = None, 0.0
            for k, (nome_erro, _) in enumerate(erros):
                s = 1.0 if chave(a) == chave(nome_erro) else semelhanca(a, nome_erro)
                if s > ms:
                    melhor, ms = k, s
            if melhor is not None and ms >= 0.7:
                usados.add(melhor)
                self.itens.append((a, True, erros[melhor][1]))
            elif erros_nao_listados:
                self.itens.append((a, None, self.acertos / self.total))
            else:
                self.itens.append((a, False, 1.0))
        for k, (nome_erro, pct) in enumerate(erros):
            if k not in usados:
                self.itens.append((nome_erro, True, pct))


def _int(v):
    try:
        return int(str(v).strip())
    except (TypeError, ValueError):
        return None


def ler_caderno(path):
    t = path.read_text(encoding="utf-8")
    if not t.startswith("---"):
        return None
    fim = t.find("\n---", 3)
    if fim < 0:
        return None
    fm, corpo = t[3:fim], t[fim + 4:]
    campos, lista = {}, None
    for l in fm.split("\n"):
        m = re.match(r"^(\w+):\s*(.*)$", l)
        if m:
            k, v = m.group(1), m.group(2).strip()
            campos[k] = [] if v == "" else v.strip("\"'")
            lista = k if v == "" else None
        elif lista and re.match(r"^\s*-\s+", l):
            campos[lista].append(re.sub(r"^\s*-\s+", "", l).strip().strip("\"'"))
    if not campos.get("materia") or not campos.get("data") or isinstance(campos.get("data"), list):
        return None

    erros = []
    m = re.search(r"^## Erros a revisar\s*$(.*?)(?=^## |\Z)", corpo, re.S | re.M)
    if m:
        for l in m.group(1).split("\n"):
            s = re.sub(r"^\s*[-*]\s*", "", l).strip() if re.match(r"^\s*[-*]", l) else ""
            if not s or chave(s).rstrip(".") in {"nenhum", "nenhuma"}:
                continue
            nome = s.split(" — ")[0].strip().rstrip(";.")
            c = RE_CONTA_BARRA.search(s) or RE_CONTA_EXTENSO.search(s)
            pct = int(c.group(1)) / int(c.group(2)) if c and int(c.group(2)) else None
            erros.append((nome, pct))
    try:
        return Caderno(path.stem, campos, erros)
    except ValueError:
        return None


def ler_cadernos():
    out = []
    for f in sorted(DIARIO.glob("*.md")):
        c = ler_caderno(f)
        if c:
            out.append(c)
    return out


LTE_RS = [("P2 - Legislação Tributária Estadual (RS)", None),
          ("P2 - Legislação Tributária Estadual (RS)", "lte nacional")]


def pares_do_caderno(materia, data=None):
    k = chave(materia)
    if k.startswith("legislacao tributaria estadual"):
        # Caderno de LTE sem "(RS)" anterior a RS_DESDE era da Bahia (arquivada): não conta para o RS.
        if "(rs)" not in k and data is not None and data < RS_DESDE:
            return []
        return LTE_RS
    if k in DIARIO_PARA_NOTAS:
        return DIARIO_PARA_NOTAS[k]
    if k.startswith("fluencia de dados"):
        return FLUENCIA
    if k.startswith("ti - "):
        return TI
    stems = stems_materias()
    for stem in stems:
        if chave(re.sub(r"^P\d - ", "", stem)) == k:
            return [(stem, None)]
    tm = tokens(materia)
    for stem in stems:
        if tm and tm <= tokens(re.sub(r"^P\d - ", "", stem)):
            return [(stem, None)]
    return []


# ---------------------------------------------------------------------------
# Roteiro da reta final (ISS Santos) e flashcards por heading
# ---------------------------------------------------------------------------

# Fases da nota "Claude/Claude - Diagnóstico e Plano Reta Final ISS Santos" (dias 1 a 14 a partir de 04/10).
# Itens cujo tópico/heading casa com alguma palavra da fase do dia ganham ×BOOST_FASE no score. A grade
# continua mandando na matéria de cada slot; o roteiro só reordena dentro dela.
BOOST_FASE = 1.5
ROTEIRO_RETA_FINAL = [
    (date(2026, 10, 4), date(2026, 10, 5), "ISS/ITBI (LC 116) e Constituição da Cia (Lei 6.404)",
     ("issqn", "imposto sobre servicos", "itbi", "impostos municipais", "sociedades por acoes", "6.404")),
    (date(2026, 10, 6), date(2026, 10, 9), "Taxas de Santos, PAF e Dívida Ativa (CTM)",
     ("taxas", "processo administrativo fiscal", "divida ativa", "nfs-e", "3.750")),
    (date(2026, 10, 10), date(2026, 10, 13), "Reforma Tributária (LC 214 e 227) e LOM de Santos",
     ("reforma", "lc 214", "lc 227", "cgibs", "ibs", "cbs", "lei organica", "loms", "ce-sp")),
    (date(2026, 10, 14), date(2026, 10, 17), "LRF, Auditoria governamental e Estatística",
     ("responsabilidade fiscal", "lrf", "auditoria", "estatistica", "probabilidade", "dispersao")),
]
PROVA_SANTOS = date(2026, 10, 18)


def fase_reta_final(hoje):
    """(n do dia 1-14, descrição, palavras) da fase do roteiro, ou None fora de 04/10-17/10 e do modo Santos."""
    if not santos_ativo(hoje):
        return None
    for ini, fim, desc, palavras in ROTEIRO_RETA_FINAL:
        if ini <= hoje <= fim:
            return (hoje - ROTEIRO_RETA_FINAL[0][0]).days + 1, desc, palavras
    return None


def boost_fase(u, fase):
    if not fase:
        return 1.0
    alvo = chave(" ".join(filter(None, [u.santos or "", u.topico, u.heading_txt() or ""])))
    return BOOST_FASE if any(chave(p) in alvo for p in fase[2]) else 1.0


# Anki/ foi para Detalhes/Anki em 26/10/2026 (flashcards desativados): sem a pasta aqui o plano não mostra chips 🃏.
# Para reativar os chips, aponte para VAULT / "Detalhes" / "Anki".
CARDS_DIR = VAULT / "Anki"
INDICE_CARDS = CARDS_DIR / "Cards por heading - índice.md"
_cards = None


def cartoes():
    """{stem da nota: {chave(heading): {'n', 'arquivo', 'secao'}}} lido de Anki/Cards por heading - índice.md
    e dos arquivos '… - cards por heading*.md' (tabela Resumo + seções `##`, na mesma ordem). {} se não houver."""
    global _cards
    if _cards is not None:
        return _cards
    _cards = {}
    if not INDICE_CARDS.exists():
        return _cards
    for l in nfc(INDICE_CARDS.read_text(encoding="utf-8")).split("\n"):
        c = celulas(l)
        if not c or len(c) < 3 or not c[0].startswith("[["):
            continue
        stem = re.match(r"\[\[([^\]#|]+)", c[0]).group(1).strip()
        for nome in re.findall(r"\[\[([^\]#|]+)\]\]", c[2]):
            arq = CARDS_DIR / f"{nome}.md"
            if not arq.exists():
                continue
            linhas = nfc(arq.read_text(encoding="utf-8")).split("\n")
            resumo, secoes, em_resumo = [], [], False
            for ln in linhas:
                if ln.startswith("## "):
                    em_resumo = ln.strip() == "## Resumo"
                    if not em_resumo:
                        secoes.append(ln[3:].strip())
                elif em_resumo:
                    m = re.match(r"^\|\s*\[\[[^\]#|]+#([^\]|]+)\]\]\s*\|\s*(\d+)\s*\|", ln)
                    if m:
                        resumo.append((m.group(1).strip(), int(m.group(2))))
            por_chave = {chave(x): x for x in secoes}
            for k, (head, n) in enumerate(resumo):
                secao = secoes[k] if len(secoes) == len(resumo) else (
                    por_chave.get(chave(head.replace(":", " -"))) or por_chave.get(chave(head)))
                if secao:
                    _cards.setdefault(stem, {})[chave(limpar_titulo(head))] = {
                        "n": n, "arquivo": arq.relative_to(VAULT).as_posix(), "secao": secao}
    return _cards


def cards_do(u):
    """Flashcards do heading do item, ou None (sem heading, sem arquivo ou heading sem card)."""
    if not u.heading:
        return None
    c = cartoes().get(u.nota_exibida().stem, {}).get(chave(u.heading_txt() or ""))
    return c if c and c["n"] > 0 else None


def uri_cards(c):
    return (f"obsidian://adv-uri?vault={quote(VAULT.name)}&filepath={quote(c['arquivo'])}"
            f"&heading={quote(c['secao'])}")


# ---------------------------------------------------------------------------
# Unidades de estudo (subtópicos) e classificação
# ---------------------------------------------------------------------------

class Unidade:
    def __init__(self, topico, peso, dom, nota, fonte):
        self.topico, self.peso, self.dom, self.nota, self.fonte = topico, peso, dom, nota, fonte
        self.dist = None
        self.heading, self.score = None, 0.0
        self.ocorrencias = []
        self.de_hoje = []  # (caderno, assunto) de hoje que caíram neste tópico: marcam o item do plano como feito
        self.conteudo, self.escrito_ult, self.prox_vencido = 0, None, None
        self.tec_link = None  # 1º link do TEC sob o heading ("Resumo tec: (…)")
        self.datas = []       # data do commit de cada linha de conteúdo do heading
        self.filhos = []      # capítulo: tópicos do plano que moram dentro deste heading (só notas sem checklist)
        # modo Santos: heading do edital de Santos que este item cobre, peso do bloco, foco e dica da banca
        self.santos, self.bloco_peso, self.foco, self.ibam = None, None, 1.0, ""

    def medir(self, hoje):
        if not self.heading:
            return
        n, i, nivel, _ = self.heading
        blame = n.blame()
        datas, proxs = [], []
        for j in n.escopo(i, nivel):
            l = n.linhas[j]
            if self.tec_link is None:
                m = RE_URL_TEC.search(l)
                if m:
                    self.tec_link = m.group(0).rstrip(").,;")
            for p in RE_PROX.findall(l):
                proxs.append(date.fromisoformat(p))
            if substantiva(l):
                self.conteudo += 1
                if j in blame:
                    datas.append(blame[j])
        self.datas = datas
        self.escrito_ult = max(datas) if datas else None
        vencidas = [p for p in proxs if p <= hoje]
        self.prox_vencido = min(vencidas) if vencidas else None

    def ultimo_teste(self):
        return max((d for d, *_ in self.ocorrencias), default=None)

    def acerto_recente(self):
        """Acerto suavizado dos últimos DIAS_ACERTO dias de teste do tópico; None se nunca foi testado."""
        dias = {}
        for d, erro, pct, _ in self.ocorrencias:
            dias.setdefault(d, []).append(pct if pct is not None else (0.0 if erro else 1.0))
        if not dias:
            return None
        medias = [sum(dias[d]) / len(dias[d]) for d in sorted(dias)[-DIAS_ACERTO:]]
        return (sum(medias) + K_ACERTO * BASE_ACERTO) / (len(medias) + K_ACERTO)

    def lacuna(self):
        """Quanto falta no tópico (0,1 a 1): pelo acerto recente ou, sem teste no Diario, pelo dom do VINTEUM."""
        p = self.acerto_recente()
        if p is not None:
            return max(0.1, min(1.0, 2 * (1 - p)))
        return 1.0 if not self.dom else max(LACUNA_MIN_DOM, (5 - self.dom) / 5)

    def intervalo(self, hoje):
        """Dias até a revisão, na escada única, sem passar de um terço do que falta para a prova."""
        p = self.acerto_recente()
        d = esp.dias(esp.nivel_por_acerto(p)) if p is not None else INTERVALO_POR_DOM.get(self.dom, 7)
        return esp.limitar(d, (PROVA_RFB - hoje).days) if foco(hoje) == "rfb" else d

    def fracao_nova(self, ult):
        """Fração das linhas do heading escrita depois do último teste (grifo ou acerto de uma linha não conta)."""
        return sum(1 for d in self.datas if d > ult) / len(self.datas) if self.datas else 0.0

    def erro_recente(self, hoje):
        ult = self.ultimo_teste()
        if not ult or (hoje - ult).days > JANELA_ERRO:
            return None
        ruins = [pct for d, erro, pct, _ in self.ocorrencias
                 if d == ult and erro and (pct is None or pct < CORTE_ERRO)]
        if not ruins:
            return None
        conhecidos = [p for p in ruins if p is not None]
        return ult, (min(conhecidos) if conhecidos else None)

    def caderno_do_erro(self, data):
        """Caderno em que o tópico errou naquela data (para ler o erro_tipo e linkar)."""
        return next((c for d, erro, _, c in self.ocorrencias if d == data and erro), None)

    def source_santos_criar(self):
        return self.fonte == "santos" and not self.heading

    def nota_exibida(self):
        return self.heading[0] if self.heading else self.nota

    def heading_txt(self):
        return limpar_titulo(self.heading[3]) if self.heading else None


def montar_unidades(pares):
    notas = [(carregar(stem), seg) for stem, seg in pares]
    peso_max = max(n.peso for n, _ in notas)
    # Heading só serve de âncora para tópicos do próprio checklist (ou de um checklist
    # idêntico, caso das 4 notas de Fluência) — senão "Disposições Preliminares" da
    # Reforma cai no heading homônimo do Simples Nacional em Direito Tributário.
    assinatura = {(n.stem, seg): frozenset(chave(t) for t, _, _ in n.checklist_de(seg))
                  for n, seg in notas}
    candidatos = [(n, assinatura[(n.stem, seg)], i, nivel, txt)
                  for n, seg in notas for i, nivel, txt in n.candidatos(seg)]
    repeticoes = {}
    for *_, txt in candidatos:
        k = chave(limpar_titulo(txt))
        repeticoes[k] = repeticoes.get(k, 0) + 1
    candidatos = [c for c in candidatos if repeticoes[chave(limpar_titulo(c[4]))] < HEADING_GENERICO]

    unidades, vistos = [], set()
    for n, seg in notas:
        fator = n.peso / peso_max
        itens = n.checklist_de(seg)
        if itens:
            dist = distintos([t for t, _, _ in itens])
            for topico, dom, p in itens:
                if chave(topico) in vistos:
                    continue
                vistos.add(chave(topico))
                u = Unidade(topico, p * fator, dom, n, "checklist")
                u.dist = dist[topico]
                melhor = None
                for cn, sig, i, nivel, txt in candidatos:
                    if sig != assinatura[(n.stem, seg)]:
                        continue
                    s = semelhanca(topico, txt, u.dist)
                    if s < SCORE_HEADING:
                        continue
                    # scores próximos (mesma casa decimal): vence o heading que tem conteúdo
                    ordem = (round(s, 1), cn.tem_conteudo(i, nivel), round(s, 3), cn.tem_tracker(i), -nivel)
                    if melhor is None or ordem > melhor[0]:
                        melhor = (ordem, (cn, i, nivel, txt))
                if melhor:
                    u.heading, u.score = melhor[1], melhor[0][2]
                unidades.append(u)
        else:
            hs = [(i, nivel, txt) for i, nivel, txt in n.candidatos(seg) if n.tem_tracker(i)]
            dist = distintos([limpar_titulo(txt) for _, _, txt in hs])
            for i, nivel, txt in hs:
                u = Unidade(limpar_titulo(txt), 100 / len(hs) * fator, None, n, "heading")
                u.dist = dist[limpar_titulo(txt)]
                u.heading, u.score = (n, i, nivel, txt), 1.0
                unidades.append(u)
    # capítulo que contém outros tópicos ("IPI" com 28 dentro): a questão é creditada ao subtópico, e o capítulo
    # ficava "nunca testado" para sempre, no topo do plano. Quem entra no plano são os filhos (21/12/2026).
    for u in unidades:
        if u.fonte == "heading":
            n, i, nivel, _ = u.heading
            esc = n.escopo(i, nivel)
            u.filhos = [v for v in unidades if v is not u and v.fonte == "heading"
                        and v.heading[0] is n and v.heading[1] in esc]
    return unidades


@lru_cache(maxsize=None)  # função pura de texto: guarda o resultado
def chave_heading(txt):
    # o PY/aula-diario.py troca " — " por " - " ao gravar o heading (o " — " separa o placar)
    return chave(limpar_titulo(txt).replace(" — ", " - "))


def unidade_do_heading(unidades, pares, texto):
    """A /aula grava o heading exato que treinou. O tópico do plano é a unidade cujo heading É esse
    heading ou o CONTÉM (sub-heading, como "Livros contábeis" dentro de "Escrituração"); entre várias,
    a mais funda. None se o heading não existe nas notas do caderno (aí vale a semelhança de nomes)."""
    k = chave_heading(texto)
    melhor = None
    for stem in {s for s, _ in pares if existe_nota(s)}:
        n = carregar(stem)
        for i, _, txt in n.headings:
            if chave_heading(txt) != k:
                continue
            for u in unidades:
                if not u.heading or u.heading[0] is not n:
                    continue
                _, ui, univel, _ = u.heading
                if (ui == i or i in n.escopo(ui, univel)) and (melhor is None or ui > melhor[0]):
                    melhor = (ui, u)
    return melhor[1] if melhor else None


RE_WIKI = re.compile(r"\[\[([^\]|#]+)(?:#([^\]|]+))?(?:\|([^\]]*))?\]\]")


def _ddmm(m, hoje):
    try:
        d = date(hoje.year, int(m.group(2)), int(m.group(1)))
    except ValueError:
        return None
    return d.replace(year=d.year - 1) if d > hoje else d


def limpar_agenda(txt):
    txt = RE_WIKI.sub(lambda m: m.group(3) or (m.group(2) or m.group(1)).split("#")[-1], txt)
    return re.sub(r"\s+", " ", txt.replace("**", "").replace("`", "")).strip()


def ler_agenda(hoje):
    """Seções '## matéria' da Agenda.md: os [[Nota#Heading]] citados, o callout 'Próxima sessão' e a data
    do 'Desempenho'. O plano só mostra onde o Pedro parou; a ordem dos itens não muda."""
    if not AGENDA.exists():
        return []
    secoes, atual, modo = [], None, None
    for l in AGENDA.read_text(encoding="utf-8").splitlines():
        if l.startswith("## "):
            atual = {"titulo": l[3:].strip(), "links": [], "proxima": [], "data": None}
            secoes.append(atual)
            modo = None
            continue
        if atual is None:
            continue
        if re.match(r">\s*\[!todo\][+-]?\s*Próxima sessão", l):
            modo = "proxima"
            continue
        m = re.match(r">\s*\[!info\][+-]?\s*Desempenho(.*)", l)
        if m:
            modo = None
            d = re.search(r"(\d{1,2})/(\d{1,2})", m.group(1))
            atual["data"] = _ddmm(d, hoje) if d else None
            continue
        if modo == "proxima":
            if l.startswith(">"):
                atual["proxima"].append(l[1:].strip())
            else:
                modo = None
        for stem, h, _ in RE_WIKI.findall(l):
            if existe_nota(stem.strip()):
                atual["links"].append((stem.strip(), h.split("#")[-1].strip()))
    por_nome = {chave(re.sub(r"^P\d - ", "", st)): st for st in stems_materias()}
    for s in secoes:
        s["texto"] = limpar_agenda(" ".join(x for x in s["proxima"] if x))
        s["velha"] = s["data"] is None or (hoje - s["data"]).days > AGENDA_VELHA
        # seção sem [[Nota#Heading]] (só o caderno de erros): casa com a nota pelo título, "Auditoria (SPED)"
        s["nota"] = (None if any(h for _, h in s["links"])
                     else por_nome.get(chave(s["titulo"].split("(")[0])))
    return [s for s in secoes if s["texto"]]


def agenda_casa(s, u):
    """A seção cita o heading do item ou um sub-heading dele."""
    if not u.heading:
        return False
    n, ui, univel, _ = u.heading
    escopo = set(n.escopo(ui, univel)) | {ui}
    idx = {chave_heading(t): i for i, _, t in n.headings}
    return any(stem == n.stem and h and idx.get(chave_heading(h)) in escopo for stem, h in s["links"])


def agenda_do_item(agenda, u):
    return next((s for s in agenda if agenda_casa(s, u)), None)


def agenda_do_slot_todo(agenda, unidades, stems, citadas, n=2):
    """Seções que não casaram com um item escolhido, mas tocam um tópico do slot (ou a nota, se a seção não
    tem heading). As 2 mais recentes."""
    achadas = [a for a in agenda if id(a) not in citadas
               and (a["nota"] in stems or any(agenda_casa(a, u) for u in unidades))]
    return sorted(achadas, key=lambda a: a["data"] or date.min, reverse=True)[:n]


def rotulo_agenda(s, limite=None):
    quando = (f"sem data, confira" if s["data"] is None
              else f"de {data_txt(s['data'])}, confira" if s["velha"] else data_txt(s["data"]))
    texto = s["texto"] if not limite or len(s["texto"]) <= limite else s["texto"][:limite].rsplit(" ", 1)[0] + " …"
    return f"onde parou ({s['titulo']} · {quando}): {texto}"


def comando_agenda(s, a):
    """Continuar pela /aula no 1º heading citado de uma nota do slot (ou na nota da seção)."""
    stems = {n.stem for n in s["notas"]}
    alvo = next(((st, h) for st, h in a["links"] if st in stems and h), None)
    if alvo:
        return f"/aula {alvo[0]} › {alvo[1]}"
    return f"/aula {a['nota']}" if a["nota"] else None


def agenda_do_slot(s, a, limite=None):
    """Linha de uma seção da Agenda que casou só com a nota do slot, com o comando para continuar."""
    cmd = comando_agenda(s, a)
    return rotulo_agenda(a, limite) + (f" → “{cmd}”" if cmd else "")


_travados = None


def travado(u, hoje):
    """O tópico está travado pela regra do PY/destravar.py (3 erros nas últimas 6 respostas)?"""
    global _travados
    if _travados is None:
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location("destravar_pd", Path(__file__).with_name("destravar.py"))
            dv = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(dv)
            _travados = {(chave(t["nota"]), chave_heading(t["heading"])) for t in dv.travas(hoje)
                         if t["sit"] in ("travou", "não resolveu")}
        except Exception as e:  # o plano não pode cair por causa disto
            print(f"aviso: travas indisponíveis ({e})", file=sys.stderr)
            _travados = set()
    if not u.heading:
        return False
    n, ui, univel, txt = u.heading   # a trava pode estar num sub-heading, que não tem item próprio no plano
    escopo = set(n.escopo(ui, univel)) | {ui}
    nomes = {chave_heading(t) for i, _, t in n.headings if i in escopo} | {chave_heading(txt)}
    return any((chave(n.stem), h) in _travados for h in nomes)


def metodo(acao, u, slot, hoje):
    """Qual skill usar no item: questões e revisão pela /slot; heading sem texto pela /absorver-pdf."""
    if acao != "ler" and travado(u, hoje):
        return (f" 🧱 Travado: mais questão agora não resolve. “/slot {slot}” oferece a explicação por outro caminho "
                "antes da bateria.")
    if acao == "ler":
        return " Sem texto no heading: traga a fonte com /absorver-pdf (chip Material); ele propõe antes de escrever."
    if acao == "questoes":
        return f" Ou no chat: “/slot {slot}” (bateria de 15–25 questões com as matérias do slot; entram no Diario)."
    erro = u.erro_recente(hoje)
    c = u.caderno_do_erro(erro[0]) if erro else None
    if c and c.erro_tipo == "desconhecimento" and u.heading_txt():
        return (f" Erro de desconhecimento: “/aula {u.nota_exibida().stem} › {u.heading_txt()}” antes; "
                f"depois “/slot {slot}”.")
    return f" No chat: “/slot {slot}” (entra na bateria do slot, com ângulo novo)."


def associar(unidades, pares, cadernos, hoje):
    alvo = set(pares)
    alvo_stems = {s for s, _ in pares}
    for c in cadernos:
        if c.data > hoje:
            continue
        exato = bool(alvo & set(c.pares))
        # A /aula grava o heading exato: basta a mesma nota, mesmo que o slot leia só um segmento dela
        # (ex.: slot de Custos = segmento da nota de Contabilidade Avançada; a nota (aula) vem sem segmento).
        so_nota = c.origem == "aula" and bool(alvo_stems & {s for s, _ in c.pares})
        if not (exato or so_nota):
            continue
        for texto, erro, pct in c.itens:
            melhor = unidade_do_heading(unidades, c.pares, texto) if c.origem == "aula" else None
            if melhor is None and not exato:
                continue  # heading da /aula fora do segmento do slot: não casa por semelhança de nome
            if melhor is None:
                ms = 0.0
                for u in unidades:
                    s = semelhanca(u.topico, texto, u.dist, estrito=False)
                    if s > ms:
                        melhor, ms = u, s
                if ms < SCORE_ASSUNTO:
                    melhor = None
            if melhor:
                melhor.ocorrencias.append((c.data, erro, pct, c))
                if c.data == hoje:
                    melhor.de_hoje.append((c, texto))


def classificar(u, hoje):
    lacuna = u.lacuna()
    erro = u.erro_recente(hoje)
    if u.filhos and not erro:
        return None  # capítulo: o plano trabalha com os subtópicos

    if u.conteudo < MIN_CONTEUDO:
        ult = u.ultimo_teste()
        testado_ok = ult is not None and (hoje - ult).days <= JANELA_ERRO
        if not erro and ((u.dom is not None and u.dom >= 4) or testado_ok):
            return None
        razoes = ["nenhum heading correspondente na nota" if not u.heading
                  else "heading ainda sem conteúdo escrito"]
        fator = 1.0
        if erro:
            razoes.insert(0, f"errou em {data_txt(erro[0])} ({pct_txt(erro[1])}) e nada foi escrito sobre isso")
            fator = 2.0
        return "ler", u.peso * lacuna * fator, razoes

    if erro:
        d, pct = erro
        p = pct if pct is not None else 0.5
        c = u.caderno_do_erro(d)
        tipo = c.erro_tipo if c else ""
        # grifo ou acerto de uma linha não é correção escrita: exige a mesma fração do "conteúdo novo"
        if u.escrito_ult and u.escrito_ult >= d and u.fracao_nova(d - timedelta(days=1)) >= FRACAO_NOVA:
            instrucao = f"correção já escrita em {data_txt(u.escrito_ult)} — refaça questões do tópico"
        elif tipo == "desatencao":
            instrucao = "erro de desatenção — não releia o conteúdo, refaça as questões"
        elif p < CORTE_RELEITURA or tipo == "desconhecimento":
            instrucao = "releia o heading antes de refazer questões"
        else:
            instrucao = "refaça uma bateria curta (~15 questões)"
        return "revisar", u.peso * (1 - p) * 2 + 0.01, [f"errou em {data_txt(d)} ({pct_txt(pct)})", instrucao]

    if u.prox_vencido:
        return "revisar", u.peso * lacuna, [f"revisão agendada vencida desde {data_txt(u.prox_vencido)}"]

    ult = u.ultimo_teste()
    if ult is None:
        return "questoes", u.peso * lacuna * 1.5, [
            f"lido (escrito até {data_txt(u.escrito_ult)}) e nunca testado em caderno"]
    if u.escrito_ult and ult < u.escrito_ult and u.fracao_nova(ult) >= FRACAO_NOVA:
        return "questoes", u.peso * lacuna * 1.5, [
            f"conteúdo novo ({data_txt(u.escrito_ult)}) depois do último caderno ({data_txt(ult)})"]

    intervalo = u.intervalo(hoje)
    dias = (hoje - ult).days  # conta do último teste: editar a nota não é revisar
    if dias >= intervalo:
        return "revisar", u.peso * lacuna * min(2.0, dias / intervalo), [
            f"último contato {data_txt(ult)} ({dias} dias) · intervalo de {intervalo}d "
            f"para acerto recente de {pct_txt(u.acerto_recente())}"]
    return None


# ---------------------------------------------------------------------------
# Onde achar, como fazer, quanto tempo
# ---------------------------------------------------------------------------

def abrir(rel):
    """obsidian://open para um arquivo do vault (caminho relativo, sem .md)."""
    return f"obsidian://open?vault={quote(VAULT.name)}&file={quote(rel, safe='')}"


def material_de(stem):
    achados = []
    for pasta in MATERIAL_POR_NOTA.get(stem, []):
        if (VAULT / "MATERIAL" / pasta / f"{pasta}.md").exists():
            achados.append((f"Material · {pasta}", abrir(f"MATERIAL/{pasta}/{pasta}")))
    return achados


RE_SEC_TEC = re.compile(r"^## (.+?)\s*$")
RE_NOTAS_TEC = re.compile(r"Notas do cofre:\s*(.+?)\.\s*Página:\s*(\S+)")
RE_NO_TEC = re.compile(r"^(\s*)- (?:(\d+(?:\.\d+)*) )?(?:\[(.+?)\]\((\S+?)\)|(.+?)) \((\d+|\?)\)\s*$")
_arvore = None


def arvore_tec():
    """{stem da nota: [{materia, url, nos, idf}]} lido de Detalhes/TEC - Árvore de assuntos.md
    (gerada por PY/tec-arvore.py). Cada nó: hier, nome, url, n (questões), caminho (pais)."""
    global _arvore
    if _arvore is not None:
        return _arvore
    _arvore, grupo, pilha = {}, None, []
    if ARVORE_TEC.exists():
        for l in ARVORE_TEC.read_text(encoding="utf-8").split("\n"):
            m = RE_SEC_TEC.match(l)
            if m:
                grupo = {"materia": m.group(1), "url": None, "nos": []}
                pilha = []
                continue
            if grupo is None:
                continue
            m = RE_NOTAS_TEC.search(l)
            if m:
                grupo["url"] = m.group(2)
                for stem in re.findall(r"\[\[(.+?)\]\]", m.group(1)):
                    _arvore.setdefault(stem, []).append(grupo)
                continue
            m = RE_NO_TEC.match(l)
            if not m:
                continue
            nivel = len(m.group(1)) // 2
            nome = m.group(3) or m.group(5)
            pilha = pilha[:nivel] + [nome]
            grupo["nos"].append({"hier": m.group(2) or "", "nome": nome, "url": m.group(4),
                                 "n": int(m.group(6)) if m.group(6).isdigit() else None,
                                 "caminho": list(pilha[:-1])})
        for grupos in {id(g): g for gs in _arvore.values() for g in gs}.values():
            cont = {}
            for no in grupos["nos"]:
                for w in tokens(no["nome"], False) | tokens(no["nome"], True):
                    cont[w] = cont.get(w, 0) + 1
            total = max(len(grupos["nos"]), 1)
            grupos["idf"] = {w: math.log(1 + total / c) for w, c in cont.items()}
    return _arvore


def _pontos_no(a, c, peso, ad, cd):
    """Dice ponderado por raridade só nas palavras; números (ad/cd = todos os números do tópico
    e do nome, com parênteses) só ajustam: mesmo número sobe um pouco, número diferente
    (CPC 02 x CPC 18, LC 101 x Lei 14.836) derruba."""
    an, cn = {w for w in a if not w.isdigit()}, {w for w in c if not w.isdigit()}
    inter = an & cn
    if not inter:
        return 0.0
    pt = 2 * peso(inter) / (peso(an) + peso(cn))
    if ad and cd:
        pt *= 1.1 if ad & cd else 0.6
    return min(pt, 1.0)


def no_tec(u):
    """Assunto do TEC que melhor casa com o tópico, ou None se nada passa de SCORE_NO_TEC.
    Casa pelo tópico da grade e pelo heading, com e sem o trecho entre parênteses."""
    alvos = [t for t in (u.topico, u.heading_txt()) if t]
    melhor, achado = 0.0, None
    for g in arvore_tec().get(u.nota.stem, []):
        idf = g["idf"]
        peso = lambda ts: sum(idf.get(t, 1.0) for t in ts)
        for alvo in alvos:
            ad = {w for w in tokens(alvo, True) if w.isdigit()}
            for par_a in (False, True):
                a = tokens(alvo, par_a)
                if not a:
                    continue
                for no in g["nos"]:
                    cd = {w for w in tokens(no["nome"], True) if w.isdigit()}
                    for par_c in (False, True):
                        pt = _pontos_no(a, tokens(no["nome"], par_c), peso, ad, cd)
                        if pt > melhor:
                            melhor, achado = pt, (g, no)
    if melhor < SCORE_NO_TEC:
        return None
    g, no = achado
    return {"materia": g["materia"], "hier": no["hier"], "nome": no["nome"], "url": no["url"],
            "n": no["n"], "caminho": no["caminho"]}


def rotulo_no_tec(no):
    q = f" · {no['n']:,} questões".replace(",", ".") if no["n"] is not None else ""
    return f"{no['materia']} › {(no['hier'] + ' ') if no['hier'] else ''}{no['nome']}{q}"


def dicas(acao, u, razoes, hoje):
    """{'onde': [(rótulo, href|None)], 'como': str} — o que o item não diz sozinho."""
    onde = []
    erro = u.erro_recente(hoje)
    c = u.caderno_do_erro(erro[0]) if erro else None
    tipo = c.erro_tipo if c else ""

    if not u.heading:
        onde.append((f"Criar heading em {u.nota.stem}", uri(u.nota)))
    cartao = cards_do(u)
    if cartao:
        onde.append((f"🃏 {cartao['n']} cards · {cartao['secao']}", uri_cards(cartao)))
    no = no_tec(u)
    if no:
        qtd = f" ({no['n']:,})".replace(",", ".") if no["n"] is not None else ""
        onde.append((f"TEC · {no['hier'] + ' ' if no['hier'] else ''}{no['nome']}{qtd}", no["url"]))
    if u.tec_link:
        onde.append(("TEC · assunto", u.tec_link))
    elif acao != "revisar" and not no:
        onde.append((f"TEC: filtre por “{u.topico}”", None))
    if acao != "revisar" or not c:
        onde += material_de(u.nota_exibida().stem)
    if c:
        onde.append((f"Caderno {c.data:%d/%m}", abrir(f"Questoes/Diario/{c.nome}")))

    if acao == "ler":
        como = "Leia a fonte uma vez, feche e escreva de memória o que fixou; só então complete no heading."
        if erro:
            como = "Comece pela questão que você errou — ela diz o que faltava. " + como
    elif acao == "questoes":
        como = (f"~{QUESTOES_POR_ITEM} questões do assunto. Ao errar, anote na hora se foi leitura, "
                "lacuna ou exceção e corrija no heading no mesmo dia.")
        if u.escrito_ult and u.ultimo_teste() and u.fracao_nova(u.ultimo_teste()) >= FRACAO_NOVA:
            como = "Teste o que você acabou de escrever, sem consultar a nota. " + como
    elif razoes and razoes[0].startswith("errou"):
        como = {
            "desatencao": "Refaça as questões marcando o comando e as negativas antes de olhar as "
                          "alternativas. Não releia o conteúdo: o erro foi de leitura.",
            "desconhecimento": "Releia o heading, escreva a regra de memória e só então refaça as "
                               "questões que errou.",
            "excecao": "Liste as exceções da regra em 3 linhas e treine só os casos-limite.",
        }.get(tipo, "Antes de estudar, classifique o erro (leitura, lacuna ou exceção) e preencha "
                    "o erro_tipo do caderno — o remédio muda.")
    else:
        como = ("Recuperação ativa: escreva de memória o que lembra do heading (3 min) e só então "
                "abra. O que faltar volta para a próxima revisão.")
    if u.source_santos_criar():
        como = (f"Tópico do edital de Santos sem heading no nexus: crie “{u.topico}” em {u.nota.stem} "
                "a partir da lei/material e marque o que a banca cobra. " + como)
    if u.ibam:
        como += f" {u.ibam}" if u.ibam.startswith("Guruja") else f" IBAM: {u.ibam}"
    if cartao and acao in ("revisar", "questoes"):
        como += f" Antes ou depois: {cartao['n']} flashcards deste heading (chip 🃏)."
    return {"onde": onde, "como": como, "tec": no}  # a skill do item entra no plano(), que sabe o slot


def secao_flash(itens_plano, unidades, hoje):
    """Seção 'Flashcards' do slot: primeiro os headings que já estão em Revisar/Fazer questões (o card
    reforça o que o plano manda revisar ou testar), depois os de maior peso com cards. Até N_FLASH."""
    vistos, saida = set(), []
    nos_itens = [(a, u) for a, its in itens_plano for u, _, ex in its if ex.get("cabe", True)]
    resto = sorted(unidades, key=lambda x: -x.peso)
    for origem, u in [(a, u) for a, u in nos_itens if a in ("revisar", "questoes")] + [(None, u) for u in resto]:
        c = cards_do(u)
        k = (u.nota_exibida().stem, u.heading_txt())
        if not c or c["n"] < MIN_CARDS_FLASH or k in vistos or len(saida) >= N_FLASH:
            continue
        vistos.add(k)
        motivo = {"revisar": "heading que o plano manda revisar", "questoes": "heading do plano em Fazer questões"}.get(
            origem, "heading de maior peso do slot com cards")
        extra = {"onde": [(f"🃏 {c['n']} cards · {c['secao']}", uri_cards(c)),
                          (f"Heading · {u.heading_txt()}", uri(u.heading[0], u.heading[3]))],
                 "como": ("Passe os cards do heading no Anki (ou abra o chip 🃏). Errou ou hesitou: volte ao "
                          "heading, releia o trecho e refaça o card. Reveja aqui só o que o heading cobre."),
                 "tec": None}
        saida.append((u, [f"{c['n']} flashcards", motivo], extra))
    return saida


# Completar o slot (desde 14/11/2026): o checklist VINTEUM é grosso (o "ICMS" do RS é um tópico só, com
# 2.300 linhas), então o roteiro por tópico deixava slot com 12 a 36 min de 85. O tempo que sobra é
# preenchido com o que o log da /aula já sabe, por heading da(s) nota(s) do slot: primeiro os conceitos
# vencidos (PY/aula-fila.py, a mesma escada), depois os headings com texto que nunca foram treinados.
MIN_CONCEITO = 2      # minutos por conceito vencido (um lote de 5 leva uns 10 min)
MIN_NUNCA = 15        # minutos de um heading nunca treinado: ler o trecho e um lote iniciante
MAX_COMPLETAR = 8     # linhas mostradas por slot
_fila_aula = None


def fila_aula(hoje):
    """Conceitos do log da /aula avaliados para `hoje` (uma vez por execução); [] se o script falhar."""
    global _fila_aula
    if _fila_aula is None:
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location("aula_fila_pd", Path(__file__).with_name("aula-fila.py"))
            af = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(af)
            _fila_aula = [af.avaliar(c, hoje) for c in af.agrupar(af.rv.indexar_aula())]
        except Exception as e:  # o plano não pode cair por causa da fila
            print(f"aviso: fila da /aula indisponível ({e})", file=sys.stderr)
            _fila_aula = []
    return _fila_aula


def folhas_com_texto(n, cands):
    """Headings de `cands` com texto próprio (até o próximo heading de qualquer nível; pai de seção não
    conta): [(i, nivel, txt, linhas)]."""
    out = []
    for i, nv, txt in cands:
        fim = next((j for j, _, _ in n.headings if j > i), len(n.linhas))
        proprio = sum(1 for j in range(i + 1, fim) if j not in n.fence and substantiva(n.linhas[j]))
        if proprio >= MIN_CONTEUDO * 2:
            out.append((i, nv, txt, proprio))
    return out


def cobertura_aula(stem, hoje):
    """(headings com texto já treinados na /aula, total de headings com texto) de uma nota inteira.
    Usado pelo Fechamento da semana para a meta de headings novos."""
    n = carregar(stem)
    cands = [h for seg in {None} | {s for s, _, _ in n.segmentos} for h in n.candidatos(seg)]
    treinados = {chave_heading(c["head_txt"]) for c in fila_aula(hoje) if nfc(c["nota_txt"]) == n.stem}
    folhas = folhas_com_texto(n, cands)
    return sum(1 for _, _, txt, _ in folhas if chave_heading(txt) in treinados), len(folhas)


_INCID = None
_INCID_BANCA = None


def incidencia_fcc():
    """Nome antigo; hoje devolve a incidência da BANCA_ALVO."""
    return incidencia_banca()


def incidencia_banca(banca=None):
    """{(nota, chave_heading): quantas vezes a banca cobrou}: questões de prova resolvida da banca
    (Questoes/Provas/<BANCA>*.md) que marcam o heading, mais o `vezes` dos pontos da banca em
    Questoes/Pontos/Banco/ e, na FGV, as questões dos cadernos do Estratégia RFB. Ordena os headings nunca
    treinados e, desde 18/12/2026, multiplica a prioridade de todo tópico do plano (fator_incidencia). Padrão: BANCA_ALVO."""
    banca = banca or BANCA_ALVO
    global _INCID, _INCID_BANCA
    if _INCID is not None and _INCID_BANCA == banca:
        return _INCID
    _INCID, _INCID_BANCA = {}, banca
    marc = re.compile(r"(?m)^> > \[\[([^\]#|]+)#([^\]|]+)\]\] — (?:marcado|mapeado|aviso)")
    # Peso da questão de prova (desde 18/12/2026): a prova da RFB (Auditor e Analista) conta 3, as outras
    # provas fiscais da banca contam 2; questão de caderno conta 1.
    for arq in sorted((VAULT / "Questoes" / "Provas").glob(f"{banca}*.md")):
        peso_prova = 3 if " - RFB - " in arq.name else 2
        for nota, head in marc.findall(arq.read_text(encoding="utf-8")):
            k = (nfc(nota.strip()), chave_heading(head))
            _INCID[k] = _INCID.get(k, 0) + peso_prova
    # Questões FGV dos PDFs do Estratégia RFB (concursos variados da FGV), pela tabela de headings no fim
    # de cada nota `Estratégia RFB - *.md` (só as que passaram na curadoria; as com ⚠️ ficam fora da tabela).
    if banca == "FGV":
        linha = re.compile(r"(?m)^\| \d+ \| \[\[([^\]#|]+)#([^\]|]+)\]\] \|")
        for arq in (VAULT / "Questoes" / "Cadernos").glob("*/Estratégia RFB - *.md"):
            for nota, head in linha.findall(arq.read_text(encoding="utf-8")):
                k = (nfc(nota.strip()), chave_heading(head))
                _INCID[k] = _INCID.get(k, 0) + 1
    for arq in (VAULT / "Questoes" / "Pontos" / "Banco").glob("*.md"):
        txt = arq.read_text(encoding="utf-8")[:2000]
        b = re.search(r"(?m)^banca: (.*)$", txt)
        if not b or banca not in b.group(1):
            continue
        nota = re.search(r'(?m)^nota: "?([^"\n]+)"?$', txt)
        sec = re.search(r'(?m)^secao: "?([^"\n]+)"?$', txt)
        # nº de questões do ponto, pelos ids do TEC (o `vezes` dá o mesmo desde a correção de 04/12/2026
        # no pontos-banco.py; os ids não dependem de o banco ter sido regerado)
        ids = re.search(r"(?m)^ids: \[(.*)\]$", txt)
        n = len(re.findall(r'"\d+"', ids.group(1))) if ids else 0
        if nota and sec:
            k = (nfc(nota.group(1).strip()), chave_heading(sec.group(1)))
            _INCID[k] = _INCID.get(k, 0) + max(n, 1)
    return _INCID


# Notas do Módulo II do edital da RFB de 2026 (peso 2): edital inteiro, com mais fundo no que a FGV cobrou.
# As demais (peso 1) ficam no que a FGV já cobrou (decisão do Pedro, 18/12/2026).
NOTAS_PESO_2 = {"P1 - Contabilidade Geral", "P2 - Contabilidade Avançada e de Custos", "P1 - Auditoria",
                "P2 - Direito Tributário", "P2 - Reforma Tributária", "P2 - Direito Previdenciário",
                "P2 - Legislação Tributária Federal", "P2 - Comércio Internacional", "P2 - Legislação Aduaneira"}


def peso_dois(stem):
    return nfc(stem) in {nfc(s) for s in NOTAS_PESO_2}


def fator_incidencia(u, hoje=None):
    """(multiplicador, razão) pela incidência da banca-alvo no heading do tópico (desde 18/12/2026).
    Peso 2: 0 → ×1 (o edital inteiro entra); 1 → ×1,5; 3 → ×2; 7 → ×2,5; 15+ → ×3.
    Peso 1: 0 → ×0,5 (fica atrás, salvo erro recente); 1 → ×1,75; 3 → ×2,5; 7 → ×3,25; 15+ → ×4."""
    if u.heading and u.heading[0].segmento_de(u.heading[1]) == CUSTOS:
        return 0.25, "Custos está fora do edital da RFB 2026"  # desde 22/12/2026
    n = incidencia_banca().get((u.heading[0].stem, chave_heading(u.heading[3])), 0) if u.heading else 0
    if peso_dois(u.nota.stem):
        if not n:
            return 1.0, None
        return min(3.0, 1 + 0.5 * math.log2(1 + n)), f"{BANCA_ALVO} cobrou {n}× (prova da RFB pesa 3)"
    if not n:
        if hoje is not None and u.erro_recente(hoje):
            return 1.0, None
        return 0.5, f"{BANCA_ALVO} não cobrou (peso 1: fica atrás do que foi cobrado)"
    return min(4.0, 1 + 0.75 * math.log2(1 + n)), f"{BANCA_ALVO} cobrou {n}× (prova da RFB pesa 3; peso 1: só o cobrado)"


_EDITAL = None


def edital_sem_teste():
    """{(nota, chave_heading): itens do edital ainda sem questão}, gravado por PY/edital-verticalizado.py."""
    global _EDITAL
    if _EDITAL is None:
        try:
            d = json.loads((VAULT / "Painel" / "dados" / "edital-rfb.json").read_text(encoding="utf-8"))
            _EDITAL = {(nfc(n), k): q for n, k, q in d.get("sem_teste", [])}
        except (FileNotFoundError, ValueError):
            _EDITAL = {}
    return _EDITAL


# Fechamento do peso 2 até 21/02/2027 (aprovado em 23/12/2026; ver RFB/Plano de ação RFB.md): último dia para ter
# questão em todos os itens do edital. {disciplina em edital-rfb.json: (notas, data)}
FECHAR_PESO_2 = {
    "Comércio Internacional": ({"P2 - Comércio Internacional"}, date(2027, 1, 10)),
    "Contabilidade Geral e Avançada": ({"P1 - Contabilidade Geral", "P2 - Contabilidade Avançada e de Custos"},
                                       date(2027, 1, 10)),
    "Auditoria": ({"P1 - Auditoria"}, date(2027, 1, 10)),
    "Legislação Aduaneira": ({"P2 - Legislação Aduaneira"}, date(2027, 1, 31)),
    "Direito Previdenciário": ({"P2 - Direito Previdenciário"}, date(2027, 1, 31)),
    "Direito Tributário": ({"P2 - Direito Tributário", "P2 - Reforma Tributária"}, date(2027, 1, 31)),
    "Legislação Tributária": ({"P2 - Legislação Tributária Federal"}, date(2027, 2, 9)),
}


def prazo_do_slot(stems, hoje):
    """(texto, atrasada) do fechamento da matéria do slot, ou (None, False). Os números vêm do histórico do edital-rfb.json."""
    stems = {nfc(x) for x in stems}
    achou = next(((nome, fim) for nome, (notas, fim) in FECHAR_PESO_2.items() if stems & {nfc(n) for n in notas}), None)
    if not achou:
        return None, False
    nome, fim = achou
    try:
        d = json.loads((VAULT / "Painel" / "dados" / "edital-rfb.json").read_text(encoding="utf-8"))
        hist = [h for h in d.get("historico", []) if h["data"] <= hoje.isoformat() and nome in h.get("sem_teste", {})]
    except (FileNotFoundError, ValueError):
        hist = []
    if not hist:
        return f"Fechar até {fim:%d/%m}", False
    ult = hist[-1]
    falta = ult["sem_teste"][nome]
    if not falta:
        return "Edital fechado: todos os itens já têm questão", False
    n = f"{falta} {'item' if falta == 1 else 'itens'} do edital sem questão"
    if hoje > fim:
        return f"Prazo vencido em {fim:%d/%m}: {'falta' if falta == 1 else 'faltam'} {n}", True
    precisa = falta / max(1.0, ((fim - hoje).days + 1) / 7)
    texto = f"Fechar até {fim:%d/%m}: {'falta' if falta == 1 else 'faltam'} {n} · precisa de {precisa:.1f} por semana"
    dia_ult = date.fromisoformat(ult["data"])
    base = next((h for h in hist if date.fromisoformat(h["data"]) >= dia_ult - timedelta(days=14)), ult)
    dias = (dia_ult - date.fromisoformat(base["data"])).days
    if dias < 7:
        return texto.replace(".", ","), False
    ritmo = max(0.0, (base["sem_teste"][nome] - falta) / dias * 7)
    atrasada = ritmo < precisa
    return (texto + f", ritmo de {ritmo:.1f}").replace(".", ",") + (" (abaixo do necessário)" if atrasada else ""), atrasada


def fator_edital(u):
    """(multiplicador, razão): 1 item do edital sem teste dentro do heading ×1,25; 4 ou mais ×2. É o que separa os
    tópicos das específicas, em que a FGV quase não tem questão ligada a heading (desde 21/12/2026)."""
    if not u.heading:
        return 1.0, None
    n, i, nivel, txt = u.heading
    dentro = {chave_heading(txt)} | {chave_heading(t) for j, _, t in n.headings if j in n.escopo(i, nivel)}
    q = sum(edital_sem_teste().get((n.stem, k), 0) for k in dentro)
    if not q:
        return 1.0, None
    return 1 + 0.25 * min(q, 4), f"{q} {'item' if q == 1 else 'itens'} do edital sem teste"


def reservar_revisao(secoes, orcamento, hoje):
    """Tira as últimas baterias de "Fazer questões" (deixa ao menos uma) até caberem MIN_REVISOES_ERRO revisões de
    erro recente. Sem isso o +1 do Ganho potencial empurrava para fora do slot os erros dos blocos mais fracos."""
    por = dict(secoes)
    com_erro = [x for x in por.get("revisar", []) if x[0].erro_recente(hoje)]
    vagas = min(MIN_REVISOES_ERRO, len(com_erro)) * MIN_ACAO["revisar"]
    if not vagas:
        return
    por["revisar"].sort(key=lambda x: not x[0].erro_recente(hoje))  # estável: os erros primeiro, na ordem do score
    outros = len(por.get("ler", [])) * MIN_ACAO["ler"]
    q = por.get("questoes", [])
    while len(q) > 1 and outros + len(q) * MIN_ACAO["questoes"] + vagas > orcamento:
        q.pop()


def completar(pares, secoes, sobra, hoje, cota_nunca=1):
    """Linhas que enchem o tempo livre do slot. Cada uma: dict(nota, heading, tipo, n, exemplos, min,
    ilusao, feito). Devolve (linhas que cabem, quantas ficaram de fora, minutos usados)."""
    if sobra < MIN_CONCEITO * 3:
        return [], 0, 0
    notas = {}
    for stem, seg in pares:
        if existe_nota(stem):
            n = carregar(stem)
            notas.setdefault(n.stem, (n, []))[1].extend(n.candidatos(seg))
    no_plano = {(u.heading[0].stem, chave_heading(u.heading[3]))
                for _, its in secoes for u, _, _ in its if u.heading}
    venc, treinados, hoje_feitos = {}, set(), set()
    for c in fila_aula(hoje):
        stem = nfc(c["nota_txt"])
        if stem not in notas:
            continue
        k = (stem, chave_heading(c["head_txt"]))
        treinados.add(k)
        if any(r["arq"][:10] == hoje.isoformat() for r in c["hist"]):
            hoje_feitos.add(k)
        devido = c["venc"] <= hoje and (c["dominado"] or c["errou_antes"])
        # treinado hoje e por isso não mais vencido: continua na linha, para o ✓ aparecer
        if devido or (k in venc):
            venc.setdefault(k, []).append(c)
    linhas = []
    for (stem, kh), cs in venc.items():
        n, cands = notas[stem]
        h = next(((i, nv, txt) for i, nv, txt in cands if chave_heading(txt) == kh), None)
        if not h:
            continue  # heading renomeado ou de outro segmento da nota
        ilusao = sum(1 for c in cs if any(r.get("conf") == "!" and r["res"] != "certa" for r in c["hist"])
                     and not c["dominado"])
        cs.sort(key=lambda c: (c["dominado"], c["streak"], c["venc"]))
        linhas.append({"nota": n, "heading": h, "tipo": "fila", "n": len(cs), "ilusao": ilusao,
                       "exemplos": [c["texto"] for c in cs[:2]], "min": min(max(len(cs) * MIN_CONCEITO, 6), 20),
                       "feito": kh in {b for a, b in hoje_feitos if a == stem},
                       "ordem": (0, -ilusao, -len(cs))})
    incid = incidencia_banca()
    for stem, (n, cands) in notas.items():
        for i, nv, txt, proprio in folhas_com_texto(n, cands):
            kh = chave_heading(txt)
            if (stem, kh) in treinados or (stem, kh) in no_plano:
                continue
            # nunca treinado: primeiro o que a BANCA_ALVO mais cobrou (provas + pontos dos cadernos dela),
            # depois a ordem da nota
            fcc = incid.get((stem, kh), 0)
            if not fcc and not peso_dois(stem):
                continue  # peso 1 (desde 18/12/2026): heading nunca treinado só entra se a banca já cobrou
            linhas.append({"nota": n, "heading": (i, nv, txt), "tipo": "nunca", "n": proprio, "ilusao": 0,
                           "fcc": fcc, "exemplos": [], "min": MIN_NUNCA, "feito": False, "ordem": (1, -fcc, i)})
    linhas.sort(key=lambda l: l["ordem"])
    # a fila de vencidos é longa e engoliria o slot todo: `cota_nunca` headings sem treino têm vaga
    # garantida (2 no slot de leitura nova, 1 nos outros), senão a cobertura da nota nunca avança
    novos = [l for l in linhas if l["tipo"] == "nunca"][:cota_nunca]
    while novos and sum(l["min"] for l in novos) > sobra:
        novos.pop()
    reserva = sum(l["min"] for l in novos)
    escolhidas, t = [], 0
    for l in linhas:
        if l["tipo"] == "nunca" or len(escolhidas) + len(novos) >= MAX_COMPLETAR or t + l["min"] > sobra - reserva:
            continue
        t += l["min"]
        escolhidas.append(l)
    escolhidas += novos
    t += reserva
    for l in linhas:  # sobrou tempo e não há mais vencido que caiba: mais headings sem treino
        if l["tipo"] == "nunca" and l not in escolhidas and len(escolhidas) < MAX_COMPLETAR and t + l["min"] <= sobra:
            t += l["min"]
            escolhidas.append(l)
    t = 0
    for l in escolhidas:
        l["ini"], l["fim"], t = t, t + l["min"], t + l["min"]
    return escolhidas, len(linhas) - len(escolhidas), t


def completar_txt(l):
    """(título, motivo) de uma linha de completar, igual nas três saídas."""
    titulo = limpar_titulo(l["heading"][2])
    if l["tipo"] == "fila":
        motivo = f"{l['n']} conceito(s) da /aula vencido(s)"
        if l["ilusao"]:
            motivo += f", {l['ilusao']} com ilusão de saber"
        if l["exemplos"]:
            motivo += ": " + "; ".join(e if len(e) <= 110 else e[:107] + "…" for e in l["exemplos"])
    else:
        motivo = f"tem texto ({l['n']} linhas) e nunca foi treinado na /aula: leia o trecho e faça um lote iniciante"
        if l.get("fcc"):
            motivo += f" (a {BANCA_ALVO} cobrou {l['fcc']}x)"
    return titulo, motivo


def alocar(minutos, secoes):
    """Encaixa os itens no tempo do slot, na ordem das seções. Cada extra ganha ini/fim (min)
    e `cabe`; o que não cabe vira 'se sobrar tempo'. Devolve (usado, orçamento)."""
    orcamento, t = max(minutos - MIN_REGISTRO, 0), 0
    for acao, itens in secoes:
        for _, _, extra in itens:
            d = MIN_ACAO[acao]
            extra["min"] = d
            extra["cabe"] = t + d <= orcamento
            if extra["cabe"]:
                extra["ini"], extra["fim"], t = t, t + d, t + d
    return t, orcamento


# ---------------------------------------------------------------------------
# Plano
# ---------------------------------------------------------------------------

def celulas(l):
    s = l.strip()
    if not s.startswith("|"):
        return None
    return [c.strip() for c in s.strip("|").split("|")]


def ler_grade(hoje=None):
    """Grade do dia. O arquivo guarda uma tabela por concurso, marcada no título da seção: 'RFB' vale a
    partir de RFB_DESDE, 'SEFAZ-RS' de RS_DESDE até lá; antes, a primeira tabela sem marca. Sem `hoje`,
    vale a data de hoje. Se a tabela do foco não existir, vale a primeira do arquivo."""
    linhas = nfc(GRADE.read_text(encoding="utf-8")).split("\n")
    if GRADE_RS.exists():  # grade do RS arquivada em 05/12/2026: só vale para datas anteriores à RFB
        linhas += [""] + nfc(GRADE_RS.read_text(encoding="utf-8")).split("\n")
    quer = foco(hoje or date.today())
    tabelas, titulo = [], ""
    for i, l in enumerate(linhas):
        if l.startswith("#"):
            titulo = l
        cab = celulas(l)
        if not cab or chave(cab[0]) != "dia":
            continue
        colunas = []
        for c in cab:
            s, m = re.search(r"\b(S\d)\b", c), re.search(r"(\d+)\s*min", c)
            colunas.append((s.group(1) if s else None, int(m.group(1)) if m else None))
        grade = {}
        for l2 in linhas[i + 2:]:
            c2 = celulas(l2)
            if not c2:
                break
            grade[chave(c2[0])] = [(colunas[k][0], colunas[k][1], c2[k])
                                   for k in range(1, min(len(c2), len(colunas))) if colunas[k][0]]
        marca = "rfb" if "RFB" in titulo else "rs" if "SEFAZ-RS" in titulo else "santos"
        tabelas.append((marca, grade))
    for marca, grade in tabelas:
        if marca == quer:
            return grade
    return tabelas[0][1] if tabelas else {}


def resolver(rotulo, semana):
    k = chave(rotulo)
    if k in GRADE_PARA_NOTAS:
        return GRADE_PARA_NOTAS[k], None
    if k in RODIZIOS:
        opcoes = RODIZIOS[k]
        escolha = opcoes[(max(semana, 1) - 1) % len(opcoes)]
        return escolha, f"semana {semana} do ciclo → {', '.join(s for s, _ in escolha)}"
    return None, None


# Progressão da discursiva da RFB (desde 18/12/2026), nos níveis da /redacao: começa por casos menores.
NIVEIS_DISCURSIVA = [
    (date(2026, 12, 25), "iniciante", "1 quesito, 5–7 linhas"),
    (date(2027, 1, 15), "intermediário", "2–3 quesitos num mini caso, 10–15 linhas"),
    (date(2027, 2, 12), "avançado", "o caso inteiro, sem cronômetro"),
    (date(2027, 3, 21), "avançado cronometrado", "o caso inteiro em 25–30 linhas, no tempo de prova"),
]


def nivel_discursiva(hoje):
    for ate, nivel, desc in NIVEIS_DISCURSIVA:
        if hoje <= ate:
            return nivel, desc
    return NIVEIS_DISCURSIVA[-1][1], NIVEIS_DISCURSIVA[-1][2]


def especial(rotulo):
    k = chave(rotulo)
    for prefixo, tipo in (("simulado", "simulado"), ("discursiva", "discursiva"),
                          ("correcao", "correcao"), ("fechamento", "fechamento")):
        if k.startswith(prefixo):
            return tipo
    return None


def analisar(pares, cadernos, hoje):
    unidades = montar_unidades(pares)
    associar(unidades, pares, cadernos, hoje)
    for u in unidades:
        u.medir(hoje)
    return unidades


# ---------------------------------------------------------------------------
# Modo Santos
# ---------------------------------------------------------------------------

RE_REF_SANTOS = re.compile(
    r"^- \[\[([^\]#|]+)(?:#([^\]|]+))?(?:\|[^\]]*)?\]\]\s*(?:›\s*(.+?))?\s*(?:\[foco::\s*([\d.]+)\])?\s*$")
RE_CRIAR_SANTOS = re.compile(r"^- criar em \[\[([^\]#|]+)")
RE_BLOCO_PESO = re.compile(r"\[bloco_peso::\s*([\d.]+)\]")


def santos_ativo(hoje):
    return hoje <= SANTOS_ATE and CHECKLIST_SANTOS.exists()


def ler_checklist_santos():
    """{chave(bloco): {'nome', 'peso', 'topicos': [{'nome', 'refs': [(stem, heading, topico, foco)],
    'criar': stem|None, 'ibam': str}]}} lido de LTM ISS SANTOS/Checklist Santos por bloco.md."""
    blocos, bloco, topico = {}, None, None
    for l in nfc(CHECKLIST_SANTOS.read_text(encoding="utf-8")).split("\n"):
        s = l.strip()
        m = re.match(r"^(#{2,3})\s+(.+?)\s*$", s)
        if m:
            if len(m.group(1)) == 2:
                bloco = {"nome": m.group(2), "peso": 1.0, "topicos": []}
                blocos[chave(m.group(2))] = bloco
                topico = None
            elif bloco is not None:
                topico = {"nome": m.group(2), "refs": [], "criar": None, "ibam": ""}
                bloco["topicos"].append(topico)
            continue
        if bloco is None:
            continue
        m = RE_BLOCO_PESO.search(s)
        if m and topico is None:
            bloco["peso"] = float(m.group(1))
            continue
        if topico is None:
            continue
        m = RE_REF_SANTOS.match(s)
        if m:
            topico["refs"].append((nfc(m.group(1).strip()), (m.group(2) or "").strip() or None,
                                   (m.group(3) or "").strip() or None, float(m.group(4) or 1)))
            continue
        m = RE_CRIAR_SANTOS.match(s)
        if m:
            topico["criar"] = nfc(m.group(1).strip())
            continue
        if s.startswith("- ibam:"):
            topico["ibam"] = s[len("- ibam:"):].strip()
    return blocos


def _achar_unidade(base, stem, heading, topico):
    """Unidade do nexus para uma linha de cobertura: tópico do checklist da nota (exato, depois
    prefixo, depois semelhança) ou heading direto (vira unidade própria ancorada nele)."""
    if heading:
        n = carregar(stem)
        alvo = chave(limpar_titulo(heading))
        achados = [(i, nv, txt) for i, nv, txt in n.headings if chave(limpar_titulo(txt)) == alvo]
        if not achados:
            achados = [(i, nv, txt) for i, nv, txt in n.headings
                       if chave(limpar_titulo(txt)).startswith(alvo) or alvo.startswith(chave(limpar_titulo(txt)))]
        if not achados:
            return None
        i, nv, txt = achados[0]
        u = Unidade(limpar_titulo(txt), 0.0, None, n, "heading")
        u.heading, u.score = (n, i, nv, txt), 1.0
        return u
    unidades = base.setdefault(stem, montar_unidades([(stem, None)]))
    alvo = chave(topico)
    for teste in (lambda k: k == alvo, lambda k: k.startswith(alvo) or alvo.startswith(k)):
        achados = [u for u in unidades if teste(chave(u.topico))]
        if len(achados) == 1:
            return achados[0]
    melhor = max(unidades, key=lambda u: semelhanca(u.topico, topico), default=None)
    return melhor if melhor and semelhanca(melhor.topico, topico) >= 0.6 else None


def montar_santos(nomes_blocos):
    """(unidades, pares, faltas) para os blocos do edital de Santos de um slot."""
    dados = ler_checklist_santos()
    base, unidades, stems, faltas, vistos = {}, [], [], [], set()
    for nb in nomes_blocos:
        b = dados.get(chave(nb))
        if not b:
            faltas.append(f"bloco “{nb}”")
            continue
        for t in b["topicos"]:
            ligados = 0
            for stem, heading, topico, foco in t["refs"]:
                if not existe_nota(stem):
                    faltas.append(f"nota “{stem}”")
                    continue
                u = _achar_unidade(base, stem, heading, topico)
                if u is None:
                    faltas.append(f"“{heading or topico}” em {stem}")
                    continue
                ligados += 1
                k = (stem, u.heading[1] if u.heading else chave(u.topico))
                if k in vistos:
                    continue
                vistos.add(k)
                if stem not in stems:
                    stems.append(stem)
                u.santos, u.bloco_peso, u.foco, u.ibam = t["nome"], b["peso"], foco, t["ibam"]
                u.peso = PESO_ITEM_SANTOS * b["peso"] * foco
                unidades.append(u)
            if not ligados:
                stem = t["criar"] or (stems[0] if stems else None)
                if not stem or not existe_nota(stem):
                    faltas.append(f"tópico “{t['nome']}” sem cobertura nem 'criar em'")
                    continue
                u = Unidade(t["nome"], PESO_ITEM_SANTOS * b["peso"], None, carregar(stem), "santos")
                u.santos, u.bloco_peso, u.ibam = t["nome"], b["peso"], t["ibam"]
                unidades.append(u)
                if stem not in stems:
                    stems.append(stem)
    return unidades, [(s, None) for s in stems], faltas


def analisar_santos(nomes_blocos, cadernos, hoje):
    unidades, pares, faltas = montar_santos(nomes_blocos)
    associar(unidades, pares, cadernos, hoje)
    for u in unidades:
        u.medir(hoje)
    return unidades, pares, faltas


def blocos_santos(rotulo, semana, hoje):
    """(blocos do edital de Santos, texto de rodízio) para o rótulo da grade, ou (None, None)."""
    if not santos_ativo(hoje):
        return None, None
    k = chave(rotulo)
    if k in SANTOS_GRADE:
        return SANTOS_GRADE[k], None
    if k in SANTOS_RODIZIO:
        opcoes = SANTOS_RODIZIO[k]
        escolha = opcoes[(max(semana, 1) - 1) % len(opcoes)]
        return escolha, f"semana {semana} do ciclo → {', '.join(escolha)}"
    return None, None


def carregar_fechamento(hoje):
    """Fechamento de domingo válido para a semana de `hoje`. Devolve (dados, mensagem):
    dados é None quando a nota não existe, está ilegível ou é de outra semana."""
    aviso = "Sem fechamento da semana — rode `python3 PY/fechamento-semana.py` no domingo. Plano só pela grade e pelo edital."
    if not FECHAMENTO.exists():
        return None, aviso
    m = re.search(r"```json\n(.*?)\n```", FECHAMENTO.read_text(encoding="utf-8"), re.S)
    try:
        dados = json.loads(m.group(1)) if m else None
    except json.JSONDecodeError:
        dados = None
    if not dados:
        return None, "Nota Fechamento da semana ilegível (bloco json) — rode `python3 PY/fechamento-semana.py` de novo."
    segunda = hoje - timedelta(days=hoje.weekday())
    if dados.get("semana_inicio") == segunda.isoformat():
        return dados, f"Fechamento de {date.fromisoformat(dados['gerado_em']).strftime('%d/%m')} aplicado (rodízio de S5, ordem dos tópicos, +1 item nos 3 blocos do topo)."
    if dados.get("semana_inicio") == (segunda + timedelta(days=7)).isoformat():
        return None, "Fechamento da próxima semana já gerado — vale a partir de segunda."
    ini = date.fromisoformat(dados["semana_inicio"]).strftime("%d/%m")
    return None, f"Fechamento desatualizado (é da semana de {ini}) — rode `python3 PY/fechamento-semana.py`. Plano só pela grade e pelo edital."


def fator_nota(fech, nota):
    """Multiplicador do score de um tópico pela necessidade da nota (1,0 a 1 + FORCA_GANHO)."""
    n = (fech or {}).get("notas", {}).get(nota.stem)
    return 1 + FORCA_GANHO * n["peso_ordem"] if n else 1.0


def ganho_do_slot(fech, pares):
    """Texto de contexto do slot e se algum bloco dele está no topo do Ganho potencial."""
    por_bloco = {b["bloco"]: b for b in fech["blocos"]}
    vistos, textos, topo = [], [], False
    for stem, _ in pares:
        n = fech["notas"].get(stem)
        if not n or n["bloco"] in vistos:
            continue
        vistos.append(n["bloco"])
        b = por_bloco[n["bloco"]]
        topo = topo or n["bloco"] in fech["top"]
        ganho = f"{b['ganho']:.2f}".replace(".", ",")
        base = ("sem caderno em 30d — o ranking usa a média geral" if b["amostra"] == "sem dado"
                else f"{b['acerto_bruto'] * 100:.1f}% em {b['questoes']} questões (30d)".replace(".", ","))
        textos.append(f"{b['bloco']}: #{b['posicao']} de {len(por_bloco)} no ganho potencial ({ganho} pts) · {base}"
                      + (" · amostra baixa" if b["amostra"] == "baixa" else ""))
    return " / ".join(textos), topo


# ---------------------------------------------------------------------------
# Meta Guruja
# ---------------------------------------------------------------------------

def ler_estado_guruja():
    """Frontmatter e agenda de SEFAZ RS/Meta Guruja.md, ou None se a nota não existe."""
    if not META_GURUJA_LIGADA or not META_GURUJA.exists():
        return None
    texto = nfc(META_GURUJA.read_text(encoding="utf-8"))
    m = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    if not m:
        return None
    fm = dict(re.findall(r"^(\w+):[ \t]*(.*)$", m.group(1), re.M))
    if chave(fm.get("ativa", "sim")) in ("nao", "false", "no", "0"):
        return None  # `ativa: não` no frontmatter desliga a meta sem apagar a nota (desde 14/11/2026)
    try:
        inicio, fim = date.fromisoformat(fm["inicio"].strip()), date.fromisoformat(fm["fim"].strip())
    except (KeyError, ValueError):
        return None
    agenda = []
    for l in texto[m.end():].split("\n"):
        c = celulas(l)
        if not c or len(c) < 3 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c[0]):
            continue
        nums = [int(x) for x in re.findall(r"\d+", c[2])]
        agenda.append((date.fromisoformat(c[0]), c[1].upper(), nums, c[3] if len(c) > 3 else ""))
    return {"meta": fm.get("meta", "").strip() or "Meta", "captura": fm.get("captura", "").strip(),
            "inicio": inicio, "fim": fim, "agenda": agenda,
            "feitas": {int(x) for x in re.findall(r"\d+", fm.get("feitas", ""))}}


def ler_captura_guruja(rel):
    """Atividades da captura do favorito 🗓️ Guruja Meta: {nº: dict}."""
    path = VAULT / rel
    if not rel or not path.exists():
        return {}
    partes = re.split(r"^### \[Atividades (\d+)\] ", nfc(path.read_text(encoding="utf-8")), flags=re.M)
    ativs = {}
    for i in range(1, len(partes), 2):
        n, b = int(partes[i]), partes[i + 1]
        disc, _, titulo = b.split("\n", 1)[0].partition(" — ")
        a = {"n": n, "disciplina": disc.strip(), "titulo": titulo.strip(), "caderno": None, "nome_caderno": "",
             "banca": "", "q": None, "ideal": 40, "max": None, "link": None, "atividade": None, "assuntos": []}
        c = re.search(r"caderno TEC #(\d+) — (.*?) · banca (\S+) · (\d+) questões · tempo ideal (\d+)min"
                      r"(?: · máximo (\d+)min)?", b)
        if c:
            a.update(caderno=c.group(1), nome_caderno=c.group(2), banca=c.group(3), q=int(c.group(4)),
                     ideal=int(c.group(5)), max=int(c.group(6)) if c.group(6) else None)
        lk = re.search(r"\[Abrir caderno em nova aba\]\((\S+?)\)", b)
        at = re.search(r"link da atividade: (\S+)", b)
        a["link"], a["atividade"] = lk and lk.group(1), at and at.group(1)
        sec = re.search(r"#### Assuntos abordados\n(.*?)(?=\n#### |\Z)", b, re.S)
        if sec:
            a["assuntos"] = [l.strip() for l in sec.group(1).split("\n") if l.strip()]
        ativs[n] = a
    return ativs


def stems_do_slot(rotulo, d):
    if especial(rotulo):
        return set()
    pares, _ = resolver(rotulo, (d - inicio_ciclo(d)).days // 7 + 1)
    return {s for s, _ in pares or []}


def meta_guruja(hoje):
    """Distribui as pendentes da meta pelos slots de hoje até o fim da janela. Devolve
    {"slots": {slot: [ativ]}, "trocas": {slot: texto}, "resumo": str, "sem_slot": [ativ]} ou None."""
    est = ler_estado_guruja()
    if not est or not (est["inicio"] <= hoje <= est["fim"]):
        return None
    ativs = ler_captura_guruja(est["captura"])
    if not ativs:
        return {"slots": {}, "trocas": {}, "sem_slot": [], "resumo":
                f"{est['meta']}: captura não encontrada ({est['captura'] or 'campo captura vazio'}) em SEFAZ RS/Meta Guruja.md"}
    pend = [a for n, a in sorted(ativs.items()) if n not in est["feitas"]]
    lugar, uso, trocas = {}, {}, {}
    for d, slot, nums, troca in est["agenda"]:
        if d < hoje:
            continue  # agenda vencida: a pendente volta para a distribuição automática
        for n in nums:
            if n in ativs and n not in est["feitas"] and n not in lugar:
                lugar[n] = (d, slot)
                uso[(d, slot)] = uso.get((d, slot), 0) + ativs[n]["ideal"]
        if troca:
            trocas[(d, slot)] = troca
    sem_slot = []
    for a in pend:
        if a["n"] in lugar:
            continue
        alvo = set(DISCIPLINA_GURUJA.get(chave(a["disciplina"]), []))
        d, achou = hoje, None
        while d <= est["fim"] and not achou:
            for slot, minutos, rotulo in ler_grade(d).get(DIAS[d.weekday()], []):
                livre = (minutos or 0) - MIN_REGISTRO - uso.get((d, slot), 0)
                if alvo & stems_do_slot(rotulo, d) and a["ideal"] <= livre:
                    achou = (d, slot)
                    break
            d += timedelta(days=1)
        if achou:
            lugar[a["n"]] = achou
            uso[achou] = uso.get(achou, 0) + a["ideal"]
        else:
            sem_slot.append(a)
    slots = {}
    for n, (d, slot) in sorted(lugar.items()):
        if d == hoje:
            slots.setdefault(slot, []).append(ativs[n])
    falta_min = sum(a["ideal"] for a in pend)
    resumo = (f"{est['meta']} do Guruja · {len(ativs) - len(pend)}/{len(ativs)} feitas · faltam {len(pend)} "
              f"({falta_min} min de tempo ideal) até {data_txt(est['fim'])}")
    return {"slots": slots, "trocas": {s: t for (d, s), t in trocas.items() if d == hoje},
            "sem_slot": sem_slot, "resumo": resumo}


GURUJA_COMO = ("Método do Guruja: marque todas as respostas e só então confira o caderno inteiro. "
               "Leia o bizu da atividade antes. Erro vai pelo /tec-erros; o caderno entra no Diario pelo /importar-tec.")


def titulo_guruja(a):
    return f"#{a['n']} {a['disciplina']} — {a['titulo']}"


def detalhe_guruja(a):
    partes = [f"caderno TEC {a['caderno']}" if a["caderno"] else "sem caderno na captura"]
    if a["q"]:
        partes.append(f"{a['q']} q")
    partes.append(f"{a['ideal']} min" + (f" (máx {a['max']})" if a["max"] else ""))
    if a["banca"]:
        partes.append(f"banca {a['banca']}" + (f" (não é {BANCA_ALVO}: conta para a meta, não para o estilo)"
                                               if chave(a["banca"]) != chave(BANCA_ALVO) else ""))
    return " · ".join(partes)


FOTOS = VAULT / ".vault-meta" / "plano"  # foto do plano de cada dia (gitignorada)


def ler_foto(hoje):
    """Itens do plano gravados na 1ª geração do dia, por slot; None se o dia ainda não tem foto."""
    f = FOTOS / f"{hoje.isoformat()}.json"
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def gravar_foto(hoje, foto):
    FOTOS.mkdir(parents=True, exist_ok=True)
    (FOTOS / f"{hoje.isoformat()}.json").write_text(json.dumps(foto, ensure_ascii=False, indent=1), encoding="utf-8")


def secoes_da_foto(congelado, unidades, hoje):
    """Remonta as seções do slot com os mesmos tópicos da foto, na mesma ordem e com os motivos da manhã."""
    por_chave = {(u.nota.stem, u.topico): u for u in unidades}
    secoes = []
    for acao, itens in congelado:
        its = []
        for it in itens:
            u = por_chave.get((it["nota"], it["topico"]))
            if u:  # tópico que saiu do checklist depois da foto some sem aviso
                its.append((u, it["razoes"], dicas(acao, u, it["razoes"], hoje)))
        secoes.append((acao, its))
    return secoes


def feito_hoje(acao, u, hoje):
    """Quem marcou o item hoje: caderno do TEC ou /aula no heading (Fazer questões, Revisar) ou escrita no
    heading (Ler). Questões em outro heading não marcam nada: aparecem em 'Fora do plano'."""
    if acao in ("questoes", "revisar"):
        fontes = sorted({"aula" if c.origem == "aula" else "TEC" for c, _ in u.de_hoje})
        return " + ".join(fontes) or None
    if acao == "ler" and u.escrito_ult == hoje:
        return "escrito hoje"
    return None


# ---------------------------------------------------------------------------
# Lacunas do QuestFlow (desde 01/12/2026): até 3 linhas de Painel/Lacunas.md, só para mostrar.
# Disciplinas, equivalência com o materia do Diario e blocos moram no bloco JSON "Dados do QuestFlow"
# daquela nota (fonte única, o painel lê o mesmo); nada aqui mexe no score nem na escolha dos itens.
# ---------------------------------------------------------------------------

LACUNAS = VAULT / "Painel" / "Lacunas.md"
CONTADORES_QF = ("acertos_seguros", "acertos_duvida", "erros_desconhecimento", "erros_desatencao", "erros_confianca")
ORDEM_PRI_QF = {"alta": 0, "media": 1, "baixa": 2}


def ler_questflow():
    """Disciplinas ativas do bloco ```json da BANCA_ALVO em Painel/Lacunas.md (desde 07/12/2026; antes, o
    primeiro bloco, da FCC); [] se a nota ou o JSON faltar."""
    try:
        q = questflow_json(LACUNAS.read_text(encoding="utf-8"))
    except (OSError, IndexError, ValueError):
        return []
    ativas = q.get("ativas", "todas")
    return [d for d in q.get("disciplinas", []) if ativas == "todas" or d["nome"] in ativas]


def disciplina_qf(c, discs, por_materia):
    """disciplina_qf (nome ou id) manda; sem ele, a única disciplina do materia. "?" = ambígua."""
    if c.disciplina_qf:
        alvo = chave(c.disciplina_qf)
        return next((d for d in discs if chave(d["nome"]) == alvo or str(d["id"]) == c.disciplina_qf), "?")
    cands = por_materia.get(c.materia, [])
    return cands[0] if len(cands) == 1 else ("?" if cands else None)


def lacunas(cadernos, stems_hoje=(), n=3):
    """Até n linhas: os blocos com maior taxa de lacuna ((desconh. + desat. + dúvida) / total) e, se faltar,
    blocos ALTA ainda sem nota, primeiro das disciplinas dos slots de hoje (um por disciplina, em rodízio).
    Mesma regra do painel: nota sem contador > 0 fica de fora."""
    discs = ler_questflow()
    por_materia = {}
    for d in discs:
        if d.get("complemento"):
            continue  # Sprint que completa outra disciplina: só entra pela disciplina_qf da nota
        for m in d["materias"]:
            por_materia.setdefault(nfc(m), []).append(d)
    agg, abertos = {}, {(d["nome"], b.upper()) for d in discs for b in d.get("feitos_questflow", [])}
    for c in cadernos:
        d = disciplina_qf(c, discs, por_materia)
        if not d or d == "?":
            continue
        if c.bloco_qf:
            abertos.add((d["nome"], c.bloco_qf))
        if sum(c.qf.values()) <= 0 or not c.total:
            continue
        a = agg.setdefault((d["nome"], c.bloco_qf or "?"),
                           {"d": d, "total": 0, "pri": "", **dict.fromkeys(CONTADORES_QF, 0)})
        a["total"] += c.total
        for k in CONTADORES_QF:
            a[k] += c.qf[k]
        a["pri"] = a["pri"] or c.prioridade_qf
    rank = []
    for (nome, b), a in agg.items():
        ref = next((x for x in a["d"]["blocos"] if x[0].upper() == b), None)
        pri = a["pri"] or (ref[2] if ref else "")
        taxa = (a["erros_desconhecimento"] + a["erros_desatencao"] + a["erros_confianca"] + a["acertos_duvida"]) / a["total"]
        if taxa > 0:
            rank.append((taxa, pri, nome, b, ref[1] if ref else "", a))
    rank.sort(key=lambda r: (-r[0], ORDEM_PRI_QF.get(r[1], 9)))
    out = []
    for taxa, pri, nome, b, tema, a in rank[:n]:
        d, t, du, cf = a["erros_desconhecimento"], a["erros_desatencao"], a["acertos_duvida"], a["erros_confianca"]
        remedio = "reler a teoria" if d + cf >= t else "refazer marcando comando e negativas"
        out.append(f"{nome} · Bloco {b}" + (f" — {tema}" if tema else "")
                   + f" ({pri or 's/ prioridade'}) · lacuna {pct_txt(taxa)}: {d} desconhecimento, {t} desatenção, "
                   f"{cf} confiança, {du} dúvida → {remedio}")
    hoje_set = set(stems_hoje)
    ordem = sorted(discs, key=lambda d: not (hoje_set & set(d.get("notas", []))))
    filas = [[(d, b) for b in d["blocos"] if b[2] == "alta" and (d["nome"], b[0].upper()) not in abertos] for d in ordem]
    while len(out) < n and any(filas):
        for f in filas:
            if f and len(out) < n:
                d, (b, tema, _, q) = f.pop(0)
                hoje_txt = " · slot de hoje" if hoje_set & set(d.get("notas", [])) else ""
                out.append(f"{d['nome']} · Bloco {b} — {tema} (alta{f', {q} q.' if q else ''}) · ainda não aberto{hoje_txt}")
    return out


# ---------------------------------------------------------------------------
# Caderno do slot (desde 01/12/2026, Proposta A): cada slot comum ganha no máximo um bloco do QuestFlow para
# resolver no TEC, que SUBSTITUI a seção "Fazer questões" (decisão do Pedro em 01/12/2026). A escolha fica
# congelada na foto do dia (chave "caderno"); o ✓ vem de nota do Diario de hoje com aquele bloco_qf.
# ---------------------------------------------------------------------------

CADERNOS_TEC = VAULT / "Questoes" / "Cadernos"
TEC_CADERNO = "https://www.tecconcursos.com.br/questoes/cadernos/{}"
QF_DISCIPLINA = "https://vinteumconcursos.com.br/questflow/?qf_discipline={}"
MIN_POR_QUESTAO = 3        # mesma conta da /slot
CADERNO_Q = (15, 25)       # questões por turno
CADERNO_MIN_SEM_QUESTOES = 45  # slot sem "Fazer questões": 15 questões
_cadernos_qf = None


def _parecido(a, b):
    import difflib
    return difflib.SequenceMatcher(None, chave(a), chave(b)).ratio()


def cadernos_absorvidos(discs):
    """{(disciplina, ROMANO): idCaderno} dos cadernos VINTEUM da BANCA_ALVO já em Questoes/Cadernos (nome
    `<MATÉRIA> - Bloco <romano> - <BANCA> ...`), para o link do TEC, que não expira. Outras bancas ficam de fora."""
    global _cadernos_qf
    if _cadernos_qf is None:
        _cadernos_qf = {}
        for f in CADERNOS_TEC.glob("*/*.md"):
            cab = f.read_text(encoding="utf-8")[:800]
            nome = re.search(r'^caderno:\s*"?(.+?)"?\s*$', cab, re.M)
            idc = re.search(r"^idCaderno:\s*(\d+)", cab, re.M)
            m = nome and re.match(RX_BLOCO + r"\s+-\s+" + BANCA_ALVO + r"\b", nome.group(1), re.I)
            if not (m and idc and discs):
                continue
            poss, certo = discs_do_caderno(discs, nome.group(1))
            grau = lambda d: _parecido(m.group(1), d["nome"].replace(" (Sprint)", ""))
            d = max(poss, key=grau, default=None)
            if d and grau(d) >= 0.8 and (certo or do_sprint(d)):
                _cadernos_qf[(d["nome"], m.group(2).upper())] = idc.group(1)
    return _cadernos_qf


def estado_qf(cadernos, discs, hoje):
    """{(disciplina, ROMANO): feitas antes de hoje, lacuna (erros + dúvida) e se há nota hoje}."""
    por_materia = {}
    for d in discs:
        if d.get("complemento"):
            continue  # Sprint que completa outra disciplina: só entra pela disciplina_qf da nota
        for m in d["materias"]:
            por_materia.setdefault(nfc(m), []).append(d)
    est = {}
    for c in cadernos:
        if not c.bloco_qf or c.data > hoje:
            continue
        d = disciplina_qf(c, discs, por_materia)
        if not d or d == "?":
            continue
        e = est.setdefault((d["nome"], c.bloco_qf), {"feitas": 0, "antes": 0, "lacuna": 0, "hoje": False})
        e["feitas"] += c.total or 0
        e["lacuna"] += c.qf["erros_desconhecimento"] + c.qf["erros_desatencao"] + c.qf["erros_confianca"] + c.qf["acertos_duvida"]
        if c.data == hoje:
            e["hoje"] = True
        else:
            e["antes"] += c.total or 0
    return est


def caderno_do_slot(stems, cadernos, hoje, minutos, usados, fixo=None):
    """O bloco do QuestFlow do slot, ou None. Disciplinas cujas `notas` estão no slot; entre os blocos com
    questões por fazer, o já aberto de maior lacuna e, sem nenhum, o primeiro ainda não aberto por prioridade
    (alta > media > baixa). Blocos de `feitos_questflow` sem nota no Diario contam como completos.
    `fixo` = [disciplina, ROMANO] da foto do dia, que manda. `usados` evita o mesmo bloco em dois slots."""
    todas = ler_questflow()
    discs = [d for d in todas if set(d.get("notas", [])) & set(stems) and d["blocos"]]
    est = estado_qf(cadernos, todas, hoje)
    rev = [d for d in discs if d.get("reveza")]
    if len(rev) > 1 and not fixo:  # Português × Inglês, Adm. Geral × Pública: a vez é da que tem menos questões feitas
        vez = min(rev, key=lambda d: sum(e["feitas"] for (nome, _), e in est.items() if nome == d["nome"]))
        discs = [d for d in discs if not d.get("reveza") or d is vez]
    abertos, novos = [], []
    for i, d in enumerate(discs):
        feitos = {b.upper() for b in d.get("feitos_questflow", [])}
        for j, b in enumerate(d["blocos"]):
            rom, tema, pri, qtd = (list(b) + [None])[:4]
            k = (d["nome"], rom.upper())
            e = est.get(k, {"feitas": 0, "antes": 0, "lacuna": 0, "hoje": False})
            cand = {"d": d, "rom": rom.upper(), "tema": tema, "pri": pri, "qtd": qtd or 0, **e}
            if fixo and list(fixo) == list(k):
                return _montar_caderno(cand, minutos, todas)
            if fixo or k in usados or (rom.upper() in feitos and not e["feitas"]) or (qtd and e["feitas"] >= qtd):
                continue
            if e["feitas"]:
                abertos.append(((-e["lacuna"] / e["feitas"], ORDEM_PRI_QF.get(pri, 9), i, j), cand))
            else:
                novos.append(((ORDEM_PRI_QF.get(pri, 9), i, j), cand))
    for lista in (abertos, novos):
        if lista:
            return _montar_caderno(min(lista, key=lambda x: x[0])[1], minutos, todas)
    return None


def _montar_caderno(c, minutos, todas):
    q_turno = max(CADERNO_Q[0], min(CADERNO_Q[1], minutos // MIN_POR_QUESTAO))
    resta = c["qtd"] - c["antes"] if c["qtd"] else None
    q = min(q_turno, resta) if resta and resta > 0 else q_turno
    turnos = -(-c["qtd"] // q_turno) if c["qtd"] else None
    idc = cadernos_absorvidos(todas).get((c["d"]["nome"], c["rom"]))
    return {"disc": c["d"]["nome"], "id": c["d"]["id"], "rom": c["rom"], "tema": c["tema"], "pri": c["pri"] or "",
            "qtd": c["qtd"], "feitas": c["antes"], "q": q, "min": q * MIN_POR_QUESTAO,
            "turno": min(c["antes"] // q_turno + 1, turnos) if turnos else None, "turnos": turnos,
            "feito": c["hoje"], "absorvido": bool(idc),
            "link": TEC_CADERNO.format(idc) if idc else (c["d"].get("url") or QF_DISCIPLINA.format(c["d"]["id"])),
            "adiados": [], "ini": 0, "fim": q * MIN_POR_QUESTAO}


def caderno_txt(cad, slot):
    """(título, como) do caderno do slot, iguais nas três saídas."""
    qtd = f"{cad['qtd']} q, " if cad["qtd"] else ""
    turno = f" (turno {cad['turno']}/{cad['turnos']})" if cad["turnos"] and cad["turnos"] > 1 else ""
    titulo = (f"Caderno do slot: {cad['disc']} · Bloco {cad['rom']}" + (f" — {cad['tema']}" if cad["tema"] else "")
              + f" ({(cad['pri'] or 's/ prioridade').upper()}, {qtd}feitas {cad['feitas']}) → resolver {cad['q']} q{turno}")
    como = (f"resolva no TEC sem consulta; ao terminar, baixe com o 📚 e mande no chat o JSON e só as exceções "
            f"(Q3 ?, Q7 d, Q12 !) → PY/qf-diario.py --slot {slot}"
            + ("" if cad["absorvido"] else " → /absorver-caderno")
            + ". Erros por desconhecimento → /aula no heading; muitos ? → /treino curto; d → /tec-erros.")
    if cad["adiados"]:
        como += " Substitui Fazer questões (voltam no próximo plano): " + "; ".join(cad["adiados"]) + "."
    return titulo, como


def skill_do_item(acao, u=None, l=None):
    """Skill sugerida ao lado do item (Proposta B): heading sem texto → /absorver-pdf; sem treino → /aula;
    revisão vencida → /revisao; conceitos vencidos ou questões mistas → /slot."""
    if l is not None:
        return "/aula" if l["tipo"] == "nunca" else "/slot"
    if acao == "ler":
        return "/aula" if u.conteudo >= MIN_CONTEUDO else "/absorver-pdf → /aula"
    return {"revisar": "/revisao", "questoes": "/slot"}.get(acao, "")


def plano(hoje, refazer=False):
    foto = None if refazer else ler_foto(hoje)
    nova_foto = {}
    fech, fech_msg = carregar_fechamento(hoje)
    guruja = meta_guruja(hoje)
    semana = (hoje - inicio_ciclo(hoje)).days // 7 + 1
    fase = "pré-ciclo" if semana < 1 else next(nome for lim, nome in fases(hoje) if semana <= lim)
    cadernos = ler_cadernos()
    dia = DIAS[hoje.weekday()]
    grade = ler_grade(hoje)
    agenda = ler_agenda(hoje)

    fase_rf = fase_reta_final(hoje)
    slots = []
    planejados = set()  # (caderno, assunto) de hoje que marcaram algum item do plano
    usados_qf = set()  # blocos do QuestFlow já dados a um slot hoje
    for slot, minutos, rotulo in grade.get(dia, []):
        s = {"slot": slot, "min": minutos, "rotulo": rotulo, "funcao": FUNCAO_SLOT.get(slot, ""),
             "rodizio": None, "edital": None, "ganho": None, "prazo": None, "atrasada": False, "notas": [], "secoes": [], "especial": None, "erros": [], "aviso": None,
             "usado": 0, "orcamento": 0, "tarefas": [], "cor": slot.lower(), "guruja": [], "troca": None,
             "agenda": [], "completar": [], "completar_resto": 0, "base": 0, "caderno": None}
        if guruja:
            s["guruja"] = guruja["slots"].get(slot, [])
            s["troca"] = guruja["trocas"].get(slot)
        meta_min = sum(a["ideal"] for a in s["guruja"])
        tipo = especial(rotulo)
        if tipo == "correcao":
            for c in cadernos:
                if hoje - timedelta(days=6) <= c.data <= hoje:
                    for texto, erro, pct in c.itens:
                        if erro:
                            s["erros"].append((c.data, c.materia, texto, pct))
            s["erros"].sort(key=lambda e: (e[0], e[1]))
            s["especial"] = ("Erros dos cadernos dos últimos 7 dias — refaça cada um sem consultar a nota:"
                             if s["erros"] else "Nenhum erro registrado nos cadernos dos últimos 7 dias.")
        elif tipo == "fechamento":
            s["especial"] = "Ritual de domingo: Fechamento da semana (Ganho potencial + Fila de reforço + edital) → Diagnóstico de erro."
        elif tipo == "discursiva" and foco(hoje) == "rfb":
            nivel, desc = nivel_discursiva(hoje)
            # sábado (S5) sempre DT e quinta (S6) sempre LA: alternam em toda sessão, sem repetir na virada da semana
            materia = "Legislação Aduaneira (RFB-07)" if slot == "S6" else "Direito Tributário (RFB-03)"
            s["especial"] = (f"Discursiva de hoje: {materia} · nível {nivel} ({desc}). "
                             f"No chat: /redacao, nível {nivel.split()[0]}.")
        elif tipo:
            s["especial"] = "Sem recomendação por subtópico para este slot."
        if tipo:
            s["cor"] = {"simulado": "simulado", "correcao": "corrigir", "fechamento": "fechar",
                        "discursiva": "escrever"}[tipo]
            modelo = (TAREFAS_ESPECIAIS.get((tipo, slot)) or TAREFAS_ESPECIAIS.get((tipo, None)) or [])
            s["tarefas"] = [(c, ti, mi, co, [(r, abrir(rel)) for r, rel in on]) for c, ti, mi, co, on in modelo]
            if tipo == "correcao":
                dica = ("refaça cada erro sem abrir a nota; se errar de novo, é lacuna — vira "
                        "Ler no próximo plano. Se acertar, classifique o erro_tipo.")
                por_materia = {}
                for d, m, tx, pc in s["erros"]:
                    por_materia.setdefault(m, []).append(f"{tx} ({pct_txt(pc)})")
                s["tarefas"] = [
                    ("corrigir", f"{m} — {len(its)} erro{'s' if len(its) > 1 else ''}", min(3 * len(its), 25),
                     f"{dica} Tópicos: " + "; ".join(its[:6]) + ("…" if len(its) > 6 else ""), [])
                    for m, its in sorted(por_materia.items(), key=lambda kv: -len(kv[1]))]
                s["erros"] = []
            if s["guruja"] and s["troca"]:
                s["tarefas"], s["especial"] = [], None  # a meta toma o slot nesta semana
        if not tipo:
            blocos, rod_santos = blocos_santos(rotulo, semana, hoje)
            if blocos:
                s["rodizio"] = rod_santos
                pesos = {k: b["peso"] for k, b in ler_checklist_santos().items()}
                s["edital"] = "edital Santos · " + " + ".join(
                    f"{nb} (peso {pesos.get(chave(nb), 1):g})" for nb in blocos)
                try:
                    unidades, pares, faltas = analisar_santos(blocos, cadernos, hoje)
                except FileNotFoundError as e:
                    unidades, pares, faltas = [], [], [f"nota {e.filename}"]
                if faltas:
                    s["aviso"] = ("Checklist Santos — não achei: " + "; ".join(faltas[:4])
                                  + (" …" if len(faltas) > 4 else "") + " (rode --diag-santos)")
            else:
                pares, s["rodizio"] = resolver(rotulo, semana)
                escolha = fech and pares and fech["rodizios"].get(chave(rotulo))
                if escolha:
                    pares, s["rodizio"] = [tuple(x) for x in escolha["escolha"]], escolha["motivo"]
            if not pares:
                s["aviso"] = s["aviso"] or "Rótulo da grade sem mapeamento em PY/plano-dia.py (GRADE_PARA_NOTAS)."
            else:
                if not blocos:
                    try:
                        unidades = analisar(pares, cadernos, hoje)
                    except FileNotFoundError as e:
                        s["aviso"] = f"Nota não encontrada: {e.filename}"
                        unidades = []
                s["notas"] = [carregar(stem) for stem, _ in pares if existe_nota(stem)]
                if foco(hoje) == "rfb":
                    s["prazo"], s["atrasada"] = prazo_do_slot([stem for stem, _ in pares], hoje)
                topo = False
                if fech:
                    s["ganho"], topo = ganho_do_slot(fech, pares)
                por_acao = {"ler": [], "questoes": [], "revisar": []}
                for u in unidades:
                    r = classificar(u, hoje)
                    if not r and (u.santos or "").startswith(BIZU_ALTA) and u.conteudo >= MIN_CONTEUDO:
                        # bizu Guruja: prioridade ALTA se revisa sempre, mesmo acertando e mesmo em dia
                        r = ("revisar", u.peso * 0.5, ["bizu Guruja: prioridade ALTA, revisar sempre (mesmo acertando)"])
                    if not r and fase_rf and boost_fase(u, fase_rf) > 1 and u.conteudo >= MIN_CONTEUDO:
                        r = ("revisar", u.peso * 0.4, [f"roteiro da reta final (dia {fase_rf[0]}): {fase_rf[1]}"])
                    if r:
                        fi, razao_fi = fator_incidencia(u, hoje)
                        fe, razao_fe = fator_edital(u) if r[0] != "revisar" else (1.0, None)
                        razoes = r[2] + [x for x in (razao_fe, razao_fi) if x]
                        por_acao[r[0]].append((r[1] * fator_nota(fech, u.nota) * boost_fase(u, fase_rf) * fi * fe,
                                               u, razoes))
                congelado = (foto or {}).get(slot)
                if congelado and congelado["rotulo"] == rotulo:
                    s["secoes"] = secoes_da_foto(congelado["secoes"], unidades, hoje)
                else:
                    for acao, n in ENFASE.get(slot, [("ler", 2), ("questoes", 2), ("revisar", 2)]):
                        if acao == "ler" and fase in ("consolidação", "reta final"):
                            continue
                        if topo and acao in ("questoes", "revisar"):
                            n += COTA_TOP
                        itens = sorted(por_acao[acao], key=lambda x: -x[0])[:n]
                        s["secoes"].append((acao, [(u, razoes, dicas(acao, u, razoes, hoje))
                                                   for _, u, razoes in itens]))
                    reservar_revisao(s["secoes"], minutos - meta_min - MIN_REGISTRO, hoje)
                nova_foto[slot] = {"rotulo": rotulo, "secoes": [
                    [acao, [{"nota": u.nota.stem, "topico": u.topico, "razoes": razoes} for u, razoes, _ in its]]
                    for acao, its in s["secoes"]]}
                # caderno do QuestFlow: a foto manda (None = o dia decidiu que não tem); foto antiga sem a chave escolhe agora
                # o caderno fica com o tempo que "Fazer questões" teria no slot (só o que cabia)
                alocar(minutos - meta_min, s["secoes"])
                t_q = sum(x["min"] for a, its in s["secoes"] if a == "questoes" for _, _, x in its if x["cabe"])
                livre = minutos - meta_min - MIN_REGISTRO
                if congelado and congelado["rotulo"] == rotulo and "caderno" in congelado:
                    fixo = congelado["caderno"]
                    cad = fixo and caderno_do_slot([n.stem for n in s["notas"]], cadernos, hoje,
                                                   t_q or CADERNO_MIN_SEM_QUESTOES, set(), fixo)
                else:
                    cad = caderno_do_slot([n.stem for n in s["notas"]], cadernos, hoje,
                                          t_q or CADERNO_MIN_SEM_QUESTOES, usados_qf)
                if cad and cad["min"] > livre:
                    cad = None  # slot curto demais para um turno
                nova_foto[slot]["caderno"] = [cad["disc"], cad["rom"]] if cad else None
                cad_min = 0
                if cad:
                    usados_qf.add((cad["disc"], cad["rom"]))
                    cad["adiados"] = [u.topico for a, its in s["secoes"] if a == "questoes" for u, _, _ in its]
                    s["secoes"] = [(a, its) for a, its in s["secoes"] if a != "questoes"]
                    s["caderno"], cad_min = cad, cad["min"]
                citadas = set()
                for acao, its in s["secoes"]:
                    for u, _, extra in its:
                        extra["feito"] = feito_hoje(acao, u, hoje)
                        extra["como"] += metodo(acao, u, slot, hoje)
                        extra["agenda"] = agenda_do_item(agenda, u)
                        if extra["agenda"]:
                            citadas.add(id(extra["agenda"]))
                        if acao in ("questoes", "revisar"):
                            planejados.update((c.nome, t) for c, t in u.de_hoje)
                s["agenda"] = agenda_do_slot_todo(agenda, unidades, {n.stem for n in s["notas"]}, citadas)
                alocar(minutos - meta_min - cad_min, s["secoes"])  # marca o que cabe; o flash só reforça o que cabe no slot
                flash = secao_flash(s["secoes"], unidades, hoje)
                if flash:
                    s["secoes"].append(("flash", flash))
                s["usado"], s["orcamento"] = alocar(minutos - meta_min - cad_min, s["secoes"])
                s["base"] = s["usado"]
                s["completar"], s["completar_resto"], extra_min = completar(
                    pares, s["secoes"], s["orcamento"] - s["usado"], hoje,
                    cota_nunca=2 if slot == "S2" or any(peso_dois(st) for st, _ in pares) else 1)
                for l in s["completar"]:
                    l["ini"], l["fim"] = l["ini"] + s["base"], l["fim"] + s["base"]
                s["usado"] += extra_min
                if cad_min:  # o caderno abre o slot: o resto do roteiro anda cad_min para a frente
                    for _, its in s["secoes"]:
                        for _, _, extra in its:
                            if extra.get("cabe"):
                                extra["ini"], extra["fim"] = extra["ini"] + cad_min, extra["fim"] + cad_min
                    for l in s["completar"]:
                        l["ini"], l["fim"] = l["ini"] + cad_min, l["fim"] + cad_min
                    s["usado"], s["orcamento"] = s["usado"] + cad_min, s["orcamento"] + cad_min
        slots.append(s)

    if hoje == date.today() and nova_foto and nova_foto != foto:
        gravar_foto(hoje, nova_foto)
    fora = [(c.materia, texto, "aula" if c.origem == "aula" else "TEC")
            for c in cadernos if c.data == hoje
            for texto, _, _ in c.itens if (c.nome, texto) not in planejados]

    s1 = ("S1 · ocupado pelo simulado" if dia == "domingo"
          else "S1 · 30 min · revisão ativa — no chat: /revisao (S1 em texto e fila)")
    faltam = (PROVA_RFB - hoje).days if foco(hoje) == "rfb" else None
    return {"data": hoje, "dia": NOME_DIA[hoje.weekday()], "semana": semana, "fase": fase,
            "prova": (f" · faltam {faltam} dias para a prova ({PROVA_RFB.strftime('%d/%m')})"
                      if faltam is not None and faltam >= 0 else ""),
            "congelado": foto is not None, "fora": fora,
            "agenda_sem_link": [a["titulo"] for a in agenda
                                if not a["nota"] and not any(h for _, h in a["links"])],
            "s1": s1, "slots": slots, "tem_grade": bool(grade), "fechamento": fech_msg,
            "reta_final": ({"dia": fase_rf[0], "desc": fase_rf[1],
                            "faltam": (PROVA_SANTOS - hoje).days} if fase_rf else None),
            "fechamento_ok": fech is not None, "guruja": guruja,
            "lacunas": [l for l in lacunas(cadernos, {n.stem for s in slots for n in s["notas"]}, 3 + len(usados_qf))
                        if not any(l.startswith(f"{d} · Bloco {b} ") for d, b in usados_qf)][:3]}


# ---------------------------------------------------------------------------
# Saída
# ---------------------------------------------------------------------------

def meta_item(u):
    if u.santos:
        partes = [f"edital Santos: {u.santos}", f"bloco peso {u.bloco_peso:g}"]
        if u.foco != 1:
            partes.append(f"foco ×{u.foco:g}")
        if u.dom is not None:
            partes.append("sem dado TEC (dom 0)" if u.dom == 0 else f"dom TEC {u.dom}")
        return " · ".join(partes)
    partes = [f"peso {round(u.peso, 1):g}%" if u.fonte == "checklist" else "sem peso VINTEUM (nota sem checklist)"]
    if u.dom == 0:
        partes.append("sem dado TEC (dom 0)")
    elif u.dom is not None:
        partes.append(f"dom TEC {u.dom}")
    return " · ".join(partes)


def varias_notas(s):
    return len({n.stem for n in s["notas"]}) > 1


def uri(nota, heading=None):
    base = f"obsidian://adv-uri?vault={quote(VAULT.name)}&filepath={quote(nota.rel)}"
    return base + (f"&heading={quote(heading)}" if heading else "")


def seta(u):
    alvo = u.heading_txt()
    return alvo if alvo and chave(alvo) != chave(u.topico) else None


REGISTRO = ("Registro · 5 min — anote os erros do slot (foi leitura, lacuna ou exceção? vira o "
            "erro_tipo no /importar-tec) e mande o que sobrou pelo Atalho → /triar-inbox.")


def faixa(extra):
    return f"{extra['ini']}–{extra['fim']} min" if extra["cabe"] else "se sobrar tempo"


def render_texto(p):
    out = [f"PLANO DO DIA — {p['dia']}, {p['data'].strftime('%d/%m/%Y')} · "
           f"semana {p['semana']} do ciclo · fase {p['fase']}{p['prova']}", "", p["s1"], f"Fechamento: {p['fechamento']}"]
    if p.get("reta_final"):
        rf = p["reta_final"]
        out.append(f"RETA FINAL ISS SANTOS — dia {rf['dia']} de 14 · faltam {rf['faltam']} dias para a prova · "
                   f"fase: {rf['desc']} (×{BOOST_FASE:g} no assunto da fase)")
    g = p.get("guruja")
    if g:
        out.append(f"META GURUJA: {g['resumo']}")
        if g["sem_slot"]:
            out.append("  sem slot na janela (decida: adiar no Guruja ou trocar um slot na agenda de SEFAZ RS/Meta Guruja.md): "
                       + "; ".join(f"{titulo_guruja(a)} ({a['ideal']} min)" for a in g["sem_slot"]))
    if p.get("lacunas"):
        out.append("LACUNAS DO QUESTFLOW (Painel/Lacunas):")
        out += [f"  · {l}" for l in p["lacunas"]]
    if not p["tem_grade"]:
        out.append("\n(tabela da Grade Semanal não encontrada)")
    for s in p["slots"]:
        out += ["", f"{s['slot']} · {s['min']} min · {s['rotulo']} — {s['funcao']}"]
        if s["edital"]:
            out.append(f"  {s['edital']}")
        if s["rodizio"]:
            out.append(f"  rodízio: {s['rodizio']}")
        if s["prazo"]:
            out.append(f"  {s['prazo']}")
        if s["ganho"]:
            out.append(f"  {s['ganho']}")
        for aviso in filter(None, [s["aviso"], s["especial"]]):
            out.append(f"  {aviso}")
        if s["troca"]:
            out.append(f"  nesta semana: {s['troca']}")
        for a in s["agenda"]:
            out.append(f"  {agenda_do_slot(s, a, 240)}")
        if s["guruja"]:
            out.append("  Meta Guruja (primeiro)")
            for a in s["guruja"]:
                out.append(f"    [ ] {titulo_guruja(a)}")
                out.append(f"        {detalhe_guruja(a)}")
                if a["link"]:
                    out.append(f"        caderno: {a['link']}")
                if a["assuntos"]:
                    out.append("        assuntos: " + "; ".join(a["assuntos"][:6]) + (" …" if len(a["assuntos"]) > 6 else ""))
                out.append(f"        como: {GURUJA_COMO}")
        for cat, titulo, mi, como, onde in s["tarefas"]:
            out.append(f"    [ ] {ROTULO_CAT[cat]} · {titulo} ({mi} min)")
            out.append(f"        como: {como}")
        for d, materia, texto, pct in s["erros"]:
            out.append(f"    - {data_txt(d)} · {materia} · {texto} ({pct_txt(pct)})")
        if s["secoes"] or s["caderno"]:
            out.append(f"  roteiro: {s['usado']} min de {s['orcamento']} + {MIN_REGISTRO} de registro")
        if s["caderno"]:
            titulo, como = caderno_txt(s["caderno"], s["slot"])
            out.append(f"  {titulo}{'  ✓ feito (Diario)' if s['caderno']['feito'] else ''}")
            out.append(f"       ⏱ {s['caderno']['ini']}–{s['caderno']['fim']} min · → caderno TEC")
            out.append(f"       abrir: {s['caderno']['link']}")
            out.append(f"       como: {como}")
        for acao, itens in s["secoes"]:
            out.append(f"  {ROTULO_ACAO[acao]}")
            if not itens:
                out.append("    —")
            for k, (u, razoes, extra) in enumerate(itens, 1):
                prefixo = f"[{u.nota_exibida().stem}] " if varias_notas(s) else ""
                alvo = seta(u)
                marca = f"  ✓ feito ({extra['feito']})" if extra.get("feito") else ""
                sk = skill_do_item(acao, u)
                out.append(f"    {k}. {prefixo}{u.topico}{'  → ' + alvo if alvo else ''}{'  · ' + sk if sk else ''}{marca}")
                out.append(f"       {meta_item(u)}")
                out.append(f"       {' · '.join(razoes)}")
                out.append(f"       ⏱ {faixa(extra)}")
                if extra.get("tec"):
                    out.append(f"       TEC: {rotulo_no_tec(extra['tec'])}")
                onde_txt = ' · '.join(r for r, _ in extra['onde'] if not r.startswith('TEC · ') or r == 'TEC · assunto')
                if onde_txt:
                    out.append(f"       onde: {onde_txt}")
                if extra.get("agenda"):
                    out.append(f"       {rotulo_agenda(extra['agenda'], 240)}")
                out.append(f"       como: {extra['como']}")
        if s["completar"]:
            out.append(f"  Completar o slot (fila da /aula e headings sem treino) — no chat: /slot {s['slot']}")
            for k, l in enumerate(s["completar"], 1):
                titulo, motivo = completar_txt(l)
                prefixo = f"[{l['nota'].stem}] " if varias_notas(s) else ""
                out.append(f"    {k}. {prefixo}{titulo}  · {skill_do_item(None, l=l)}{'  ✓ feito (aula)' if l['feito'] else ''}")
                out.append(f"       {motivo}")
                out.append(f"       ⏱ {l['ini']}–{l['fim']} min")
            if s["completar_resto"]:
                out.append(f"    (+{s['completar_resto']} heading(s) com conceito vencido ou sem treino ficam para o próximo slot desta matéria)")
        if s["secoes"]:
            out += ["", f"  {REGISTRO}"]
    out += ["", ("Tópicos congelados desde a 1ª geração de hoje (--refazer escolhe de novo)." if p["congelado"]
                 else "Tópicos escolhidos agora e congelados para o resto do dia.")]
    if p["fora"]:
        out.append("Fora do plano hoje (questões que não marcam nenhum item): "
                   + "; ".join(f"{m} › {t} ({o})" for m, t, o in p["fora"]))
    if p["agenda_sem_link"]:
        out.append("Agenda sem [[Nota#Heading]] (não aparece no plano): " + "; ".join(p["agenda_sem_link"]))
    return "\n".join(out)


DIA_DIR = VAULT / "Painel" / "Dia"   # --nota: uma nota por dia, com caixinhas e [[links]] para o heading
ANOTACOES = "## 📝 Anotações do dia"  # tudo dali para baixo é do Pedro e sobrevive a uma nova geração
RE_ID_NOTA = re.compile(r"%%id:(.+?)%%")
RE_FEITO_TASKS = re.compile(r"✅ \d{4}-\d{2}-\d{2}")


def _wikilink(nota_stem, heading=None, rotulo=None):
    """[[Nota#Heading|rótulo]]; tira | [ ] do rótulo e do heading, que quebram o link."""
    limpa = lambda t: re.sub(r"[|\[\]]", " ", t).strip()
    alvo = nota_stem + (f"#{limpa(heading)}" if heading else "")
    return f"[[{alvo}|{limpa(rotulo)}]]" if rotulo else f"[[{alvo}]]"


def _ler_nota_antiga(path):
    """O que o Pedro marcou e escreveu na nota do dia: {id: sufixo ✅ do Tasks} e o bloco de anotações."""
    if not path.exists():
        return {}, None
    marcados, anot, linhas = {}, None, path.read_text(encoding="utf-8").split("\n")
    for k, l in enumerate(linhas):
        if l.strip() == ANOTACOES:
            anot = "\n".join(linhas[k:]).rstrip() + "\n"
            break
        m = RE_ID_NOTA.search(l)
        if m and re.match(r"\s*- \[[xX]\]", l):
            f = RE_FEITO_TASKS.search(l)
            marcados[m.group(1)] = f.group(0) if f else ""
    return marcados, anot


def render_nota(p, antigo):
    """Plano do dia como nota do cofre: caixinha por item (marca-se no Obsidian), link para o heading,
    motivo, tempo e método em sub-itens. Item já feito (TEC ou /aula no heading) sai marcado; o que o
    Pedro marcou à mão continua marcado numa nova geração (pelo %%id%% da linha)."""
    marcados, anot = antigo
    hoje = p["data"]

    def tarefa(ident, texto, auto=None, indent=""):
        feito = bool(auto) or ident in marcados
        suf = marcados.get(ident, "")
        auto_txt = f" · ✓ {auto}" if auto else ""
        return f"{indent}- [{'x' if feito else ' '}] {texto}{auto_txt} %%id:{ident}%%" + (f" {suf}" if suf else "")

    out = ["---", "tipo: plano-dia", f"data: {hoje.isoformat()}",
           f"gerado: {datetime.now().strftime('%Y-%m-%d %H:%M')}", "---",
           f"# Plano do dia — {p['dia']}, {hoje.strftime('%d/%m/%Y')}", "",
           f"semana {p['semana']} do ciclo · fase {p['fase']}{p['prova']} · [[Detalhes/Painel/Hoje|Hoje]] · [[Painel/Plano do dia|critérios]] · "
           f"[[Painel/Slots (Grade Semanal)|grade]] · "
           f"[📖 Leitura do dia](obsidian://shell-commands/?vault={quote(VAULT.name)}&execute=leitura01)", ""]
    if not p["fechamento_ok"]:
        out += [f"> [!warning] Fechamento", f"> {p['fechamento']}", ""]
    if p.get("reta_final"):
        rf = p["reta_final"]
        out += [f"> [!warning] Reta final ISS Santos · dia {rf['dia']} de 14 · faltam {rf['faltam']} dias",
                f"> {rf['desc']}", ""]
    g = p.get("guruja")
    if g:
        out += ["> [!tip] Meta Guruja", f"> {g['resumo']} · [[SEFAZ RS/Meta Guruja|atualizar feitas e agenda]]"]
        if g["sem_slot"]:
            out.append("> Sem slot na janela (adie no Guruja ou troque um slot na agenda): "
                       + "; ".join(f"{titulo_guruja(a)} ({a['ideal']} min)" for a in g["sem_slot"]))
        out.append("")
    if not p["tem_grade"]:
        out += ["> [!warning] Tabela da Grade Semanal não encontrada.", ""]
    if p.get("lacunas"):
        out += ["> [!question] Lacunas do QuestFlow · [[Painel/Lacunas|painel]]"] + [f"> - {l}" for l in p["lacunas"]] + [""]
    out += [f"> [!tip] Dica do dia", f"> {dica_do_dia(p)}", ""]

    out += ["## S1", tarefa("S1", p["s1"]), ""]
    for s in p["slots"]:
        sl = s["slot"]
        out.append(f"## {sl} · {s['min']} min · {s['rotulo']}")
        info = [s["funcao"]] + [x for x in (s["prazo"], s["edital"], s["rodizio"] and f"rodízio: {s['rodizio']}", s["ganho"]) if x]
        if s["notas"]:
            info.append(" · ".join(_wikilink(n.stem) for n in s["notas"]))
        if s["secoes"] or s["caderno"]:
            info.append(f"roteiro: {s['usado']} min de {s['orcamento']} + {MIN_REGISTRO} de registro")
        out.append(" · ".join(x for x in info if x))
        for aviso in filter(None, [s["aviso"], s["especial"]]):
            out += ["", f"> [!warning] {aviso}"]
        if s["troca"]:
            out += ["", f"nesta semana: {s['troca']}"]
        for a in s["agenda"]:
            out += ["", f"> [!todo]- Onde parou", f"> {agenda_do_slot(s, a)}"]
        if s["guruja"]:
            out += ["", "### Meta Guruja (primeiro)"]
            for a in s["guruja"]:
                links = " · ".join(f"[{r}]({hr})" for r, hr in (("caderno no TEC", a["link"]),
                                                                ("atividade e bizu", a["atividade"])) if hr)
                out.append(tarefa(f"{sl}:guruja:{a['n']}", f"**{titulo_guruja(a)}** · {a['ideal']} min"))
                out.append(f"    - {detalhe_guruja(a)}" + (f" · {links}" if links else ""))
                if a["assuntos"]:
                    out.append("    - assuntos: " + "; ".join(a["assuntos"][:6]) + (" …" if len(a["assuntos"]) > 6 else ""))
                out.append(f"    - como: {GURUJA_COMO}")
        if s["tarefas"]:
            out.append("")
            acum, orc = 0, s["min"] - MIN_REGISTRO
            for k, (cat, titulo, mi, como, onde) in enumerate(s["tarefas"]):
                acum += mi
                tempo = f"{mi} min" if acum <= orc or k == 0 else "se sobrar tempo"
                out.append(tarefa(f"{sl}:{cat}:{titulo}", f"**{ROTULO_CAT[cat]}** · {titulo} · ⏱ {tempo}"))
                links = " · ".join(f"[{r}]({hr})" for r, hr in onde)
                out.append(f"    - como: {como}" + (f" · {links}" if links else ""))
        for d, materia, texto, pct in s["erros"]:
            out.append(f"- {data_txt(d)} · {materia} · {texto} ({pct_txt(pct)})")
        if s["caderno"]:
            c = s["caderno"]
            titulo, como = caderno_txt(c, sl)
            out += ["", "### Caderno do slot (QuestFlow)"]
            out.append(tarefa(f"{sl}:caderno:{c['disc']}:{c['rom']}",
                              f"**{titulo.split(': ', 1)[1]}** · ⏱ {c['ini']}–{c['fim']} min · `caderno TEC`",
                              "Diario" if c["feito"] else None))
            out.append(f"    - [abrir]({c['link']}) · como: {como}")
        for acao, itens in s["secoes"]:
            out += ["", f"### {ROTULO_ACAO[acao]}"]
            if not itens:
                out.append("—")
                continue
            for u, razoes, extra in itens:
                if u.heading:
                    link = _wikilink(u.heading[0].stem, u.heading[3], u.topico)
                else:
                    link = _wikilink(u.nota.stem, None, u.topico)
                prefixo = f"[{u.nota_exibida().stem}] " if varias_notas(s) else ""
                sk = skill_do_item(acao, u)
                texto = f"{prefixo}**{link}** · ⏱ {faixa(extra)}" + (f" · `{sk}`" if sk else "")
                out.append(tarefa(f"{sl}:{acao}:{u.topico}", texto, extra.get("feito")))
                out.append(f"    - {meta_item(u)} · {' · '.join(razoes)}")
                onde = [f"[{r}]({hr})" if hr else r for r, hr in extra["onde"]
                        if hr or not r.startswith("TEC · ") or r == "TEC · assunto"]
                if extra.get("tec") and not any(hr and r.startswith("TEC · ") for r, hr in extra["onde"]):
                    onde.insert(0, f"TEC: {rotulo_no_tec(extra['tec'])}")
                if onde:
                    out.append("    - onde: " + " · ".join(onde))
                if extra.get("agenda"):
                    out.append(f"    - {rotulo_agenda(extra['agenda'])}")
                out.append(f"    - como: {extra['como']}")
        if s["completar"]:
            out += ["", f"### Completar o slot · `/slot {sl}`"]
            for l in s["completar"]:
                titulo, motivo = completar_txt(l)
                prefixo = f"[{l['nota'].stem}] " if varias_notas(s) else ""
                link = _wikilink(l["nota"].stem, l["heading"][2], titulo)
                out.append(tarefa(f"{sl}:completar:{l['nota'].stem}:{titulo}",
                                  f"{prefixo}**{link}** · ⏱ {l['ini']}–{l['fim']} min · `{skill_do_item(None, l=l)}`",
                                  "aula" if l["feito"] else None))
                out.append(f"    - {motivo}")
            if s["completar_resto"]:
                out.append(f"- (+{s['completar_resto']} heading(s) com conceito vencido ou sem treino ficam para o próximo slot desta matéria)")
        if s["secoes"]:
            out += ["", tarefa(f"{sl}:registro", REGISTRO)]
        out.append("")
    rod = [("Tópicos congelados desde a 1ª geração de hoje (--refazer escolhe de novo)." if p["congelado"]
            else "Tópicos escolhidos agora e congelados para o resto do dia.")]
    if p["fora"]:
        rod.append("Fora do plano hoje (questões que não marcam nenhum item): "
                   + "; ".join(f"{m} › {t} ({o})" for m, t, o in p["fora"]))
    if p["agenda_sem_link"]:
        rod.append("Agenda sem [[Nota#Heading]] (não aparece no plano): " + "; ".join(p["agenda_sem_link"]))
    out += ["> [!info]- Como esta nota funciona",
            "> Gerada por `PY/plano-dia.py --nota`. ✓ = TEC ou /aula no heading hoje (marca sozinho). "
            "O que você marca à mão continua marcado se a nota for gerada de novo; o que escrever em "
            "\"Anotações do dia\" também. Tempos são estimativas (MIN_ACAO)."]
    out += [f"> {r}" for r in rod]
    out += ["", anot.rstrip() if anot else ANOTACOES, ""]
    return "\n".join(out)


def gravar_nota(p):
    DIA_DIR.mkdir(parents=True, exist_ok=True)
    path = DIA_DIR / f"{p['data'].isoformat()}.md"
    texto = render_nota(p, _ler_nota_antiga(path))
    path.write_text(texto, encoding="utf-8")
    return path


# Página HTML (layout de 17/12/2026). As cores repetem os snippets do cofre (painel.css e foco-energia.css):
# fundo papel, card branco, petróleo como cor de ação. Um tipo de tarefa = uma cor, sempre na borda esquerda.
CSS = """
:root { color-scheme: light; --fundo: #faf9f5; --card: #ffffff; --borda: #e3e3dd; --suave: #f1f0ea;
  --texto: #252423; --mudo: #66645f; --acao: #004e64; --acao-bg: #e6eff2; --vazio: #e6e5df;
  --questoes: #007a94; --revisar: #c98a1b; --ler: #8a84a3; --caderno: #d4521a; --completar: #788c5d;
  --alerta: #8f2f16; --alerta-bg: #f9e3dc; --ok: #3f5222; --ok-bg: #e4ecd6; }
:root[data-theme="dark"] { color-scheme: dark; --fundo: #1b1b19; --card: #262624; --borda: #3a3a37; --suave: #30302d;
  --texto: #e8e6dc; --mudo: #a9a69c; --acao: #7fd8e8; --acao-bg: #1a3b43; --vazio: #3a3a35;
  --questoes: #4fb3c6; --revisar: #e0b45a; --ler: #a9a3c4; --caderno: #e8835a; --completar: #90a173;
  --alerta: #f3b9a7; --alerta-bg: #4d271d; --ok: #c9dcae; --ok-bg: #354425; }
* { box-sizing: border-box; }
html { scroll-padding-top: 5rem; }
body { max-width: 820px; margin: 0 auto; padding: 2rem 1.25rem 5rem; background: var(--fundo); color: var(--texto);
  font: 16px/1.6 -apple-system, "SF Pro Text", "Helvetica Neue", sans-serif; }
h1 { font-size: 1.6rem; line-height: 1.25; margin: 0; }
h2, h3, p, ul { margin: 0; }
ul { padding: 0; list-style: none; }
a { color: var(--acao); }
.sub, .mudo { color: var(--mudo); font-size: .82rem; }
.aviso { color: var(--alerta); font-size: .9rem; margin-top: .5rem; }
:focus-visible { outline: 2px solid var(--acao); outline-offset: 2px; }

/* botões: .cmd copia um comando, .bt abre um link */
button { font: inherit; color: inherit; cursor: pointer; }
.cmd, .bt { display: inline-flex; align-items: center; min-height: 1.75rem; max-width: 100%; padding: .1rem .65rem;
  border-radius: 7px; font-size: .8rem; line-height: 1.35; text-decoration: none; text-align: left; }
.cmd { font-family: ui-monospace, "SF Mono", Menlo, monospace; font-size: .76rem; color: var(--acao);
  background: var(--acao-bg); border: 1px solid transparent; }
.cmd::after { content: "⧉"; margin-left: .4rem; opacity: .6; }
.cmd:hover { border-color: var(--acao); }
.cmd.copiado { color: var(--ok); background: var(--ok-bg); }
.cmd.copiado::after { content: "✓ copiado"; opacity: 1; }
.cmd.falhou::after { content: "não copiou"; opacity: 1; }
.bt { color: var(--texto); background: var(--card); border: 1px solid var(--borda); }
.bt:hover { background: var(--suave); }
.bt.forte { background: var(--acao); border-color: var(--acao); color: var(--card); font-weight: 600; }
.linha { display: flex; flex-wrap: wrap; gap: .4rem; align-items: center; }

.txt .cmd { min-height: 0; padding: 0 .4rem; }
.txt code { font-family: ui-monospace, Menlo, monospace; font-size: .88em; }

/* topo */
.topo { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: .8rem; margin-bottom: 1rem; }
.barra { position: sticky; top: 0; z-index: 5; background: var(--fundo); padding: .6rem 0 .5rem; margin-bottom: 1rem; }
.barra .linha { gap: .5rem; }
.barra .sp { flex: 1; }
#cont { font-size: .9rem; font-variant-numeric: tabular-nums; }
.trilho { height: 4px; border-radius: 4px; background: var(--vazio); margin-top: .5rem; overflow: hidden; }
.trilho i { display: block; height: 100%; width: 0; background: var(--completar); transition: width .25s; }
.ir { font-size: .78rem; text-decoration: none; color: var(--mudo); padding: .15rem .55rem; border-radius: 99px;
  border: 1px solid var(--borda); background: var(--card); font-variant-numeric: tabular-nums; }
.ir b { color: var(--texto); } .ir:hover { background: var(--suave); }
.ir.ok { background: var(--ok-bg); } .ir.ok, .ir.ok b { color: var(--ok); }
.tog { font-size: .78rem; padding: .15rem .6rem; border-radius: 99px; border: 1px solid var(--borda); background: transparent; }
.tog:hover { background: var(--suave); } .tog[aria-pressed="true"] { background: var(--acao-bg); color: var(--acao); }

/* recolhíveis */
summary { cursor: pointer; list-style: none; }
summary::-webkit-details-marker { display: none; }
.rec > summary { font-size: .85rem; color: var(--mudo); padding: .3rem 0; }
.rec > summary::before { content: "›"; display: inline-block; width: 1em; transition: transform .15s; }
.rec[open] > summary::before { transform: rotate(90deg); }
.rec > summary:hover { color: var(--texto); }
.rec .dentro { font-size: .9rem; padding: .3rem 0 .5rem 1rem; max-width: 68ch; }
.dentro > * + * { margin-top: .6rem; }
.dentro ul.txt { list-style: disc; padding-left: 1.1rem; } .dentro ul.txt li + li { margin-top: .35rem; }
.caixa { background: var(--card); border: 1px solid var(--borda); border-radius: 12px; padding: .4rem 1rem; margin-bottom: 1rem; }

/* slot */
.slot { background: var(--card); border: 1px solid var(--borda); border-radius: 14px; margin-bottom: 1rem;
  box-shadow: 0 1px 2px rgba(0,0,0,.04); }
.slot > summary { display: flex; align-items: center; gap: .8rem; padding: 1rem 1.25rem; border-radius: 14px; }
.slot > summary:hover { background: var(--suave); }
.slot[open] > summary { border-radius: 14px 14px 0 0; }
.slot .cod { font-weight: 700; font-size: .85rem; color: var(--acao); background: var(--acao-bg); border-radius: 7px; padding: .15rem .5rem; }
.slot h2 { font-size: 1.25rem; line-height: 1.3; }
.slot .nome { flex: 1; min-width: 0; }
.slot .prog { font-size: .85rem; color: var(--mudo); font-variant-numeric: tabular-nums; white-space: nowrap; }
.slot.completo .prog { color: var(--ok); } .slot.completo h2 { color: var(--mudo); }
.slot > .miolo { padding: 0 1.25rem 1.25rem; }
.parou { background: var(--suave); border-radius: 10px; padding: .2rem .8rem; }
.parou article + article { border-top: 1px solid var(--borda); padding-top: .7rem; }
.parou .quem { font-weight: 600; }
.selo { font-size: .72rem; padding: .05rem .45rem; border-radius: 6px; background: var(--suave); color: var(--mudo); white-space: nowrap; }
.selo.ruim { background: var(--alerta-bg); color: var(--alerta); } .selo.bom { background: var(--ok-bg); color: var(--ok); }

/* tarefas */
.cat { margin-top: 1.4rem; }
.cat > header { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: .5rem; margin-bottom: .5rem; }
.cat h3 { font-size: .78rem; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; color: var(--mudo); }
.item { --cor: var(--borda); display: grid; grid-template-columns: 1.3rem minmax(0, 1fr) auto; gap: .1rem .75rem;
  padding: .7rem .9rem; border: 1px solid var(--borda); border-left: 4px solid var(--cor); border-radius: 10px; }
.item + .item { margin-top: .5rem; }
.item.caderno, .item.simulado, .item.guruja { --cor: var(--caderno); }
.item.questoes, .item.escrever { --cor: var(--questoes); }
.item.revisar, .item.corrigir, .item.flash { --cor: var(--revisar); }
.item.ler { --cor: var(--ler); } .item.completar, .item.fechar { --cor: var(--completar); }
.item input { width: 1.2rem; height: 1.2rem; margin: .2rem 0 0; cursor: pointer; accent-color: var(--acao); }
.item .tit { font-weight: 600; line-height: 1.4; text-wrap: pretty; }
.item a.tit { color: inherit; text-decoration: none; } .item a.tit:hover { text-decoration: underline; text-underline-offset: 3px; }
.item .de { display: block; font-size: .75rem; color: var(--mudo); }
.item .tempo { font-size: .78rem; color: var(--mudo); white-space: nowrap; padding-top: .2rem; font-variant-numeric: tabular-nums; }
.item .corpo > .linha { margin-top: .35rem; }
.item .rec > summary { font-size: .78rem; padding: .15rem 0; } .item .rec[open] { flex-basis: 100%; }
.item.feito { background: var(--suave); } .item.feito .tit { color: var(--mudo); text-decoration: line-through; }
.item.feito .linha > :not(.selo.bom) { display: none; }
.ocultar-feitos .item.feito { display: none; }
.ocultar-feitos .cat:not(:has(.item:not(.feito))) { display: none; }
.sobras { margin-top: 1.2rem; } .sobras ul { margin-top: .4rem; }
.registro { margin-top: 1.4rem; padding: .8rem 1rem; border: 1.5px dashed var(--completar); border-radius: 10px; font-size: .9rem; }
.registro .linha { margin-top: .5rem; }
.fim { margin-top: 2rem; }
@media (max-width: 560px) {
  body { padding: 1.2rem .8rem 4rem; }
  .slot > summary { padding: .8rem; gap: .6rem; } .slot > .miolo { padding: 0 .8rem .9rem; }
  .item { grid-template-columns: 1.3rem minmax(0, 1fr); } .item .tempo { grid-column: 2; grid-row: 2; padding: 0; }
}
@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
@media print { .barra { position: static; } }
"""

# No <head>, antes do corpo: a página já nasce no tema certo, sem piscar.
JS_TEMA = """(function () { var t = null; try { t = localStorage.getItem("plano:tema"); } catch (e) {}
document.documentElement.dataset.theme = t || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"); })();"""

JS = r"""
(function () {
  var DIA = "__DIA__", $ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  function ler(k) { try { return localStorage.getItem("plano:" + DIA + ":" + k) === "1"; } catch (e) { return false; } }
  function gravar(k, v) {
    try { if (v) localStorage.setItem("plano:" + DIA + ":" + k, "1"); else localStorage.removeItem("plano:" + DIA + ":" + k); }
    catch (e) {}
  }
  function contar() {
    var tot = 0, ok = 0;
    $(".slot").forEach(function (sl) {
      var its = $("li.item:not(.sobra)", sl), t = its.length;
      var o = its.filter(function (li) { return li.querySelector("input").checked; }).length;
      var fim = t > 0 && o === t, txt = t ? o + "/" + t : "";
      sl.classList.toggle("completo", fim); sl.dataset.falta = t - o;
      sl.querySelector(".prog").textContent = fim ? "✓ " + txt : txt;
      var ir = document.querySelector('.ir[href="#' + sl.id + '"]');
      if (ir) { ir.classList.toggle("ok", fim); ir.querySelector("span").textContent = txt; }
      tot += t; ok += o;
    });
    document.getElementById("cont").textContent = ok + " de " + tot + " feitos";
    document.querySelector(".trilho i").style.width = (tot ? 100 * ok / tot : 0) + "%";
  }
  $("li.item").forEach(function (li) {
    var cb = li.querySelector("input");
    cb.checked = li.classList.contains("auto") || ler(li.dataset.k); li.classList.toggle("feito", cb.checked);
    cb.addEventListener("change", function () {
      gravar(li.dataset.k, cb.checked); li.classList.toggle("feito", cb.checked); contar();
    });
  });
  contar();

  // um slot por vez: abre só o primeiro com item por fazer
  var slots = $(".slot"), atual = slots.filter(function (s) { return +s.dataset.falta > 0; })[0];
  slots.forEach(function (s) { s.open = s === atual; });
  $(".ir").forEach(function (a) {
    a.addEventListener("click", function () { document.querySelector(a.getAttribute("href")).open = true; });
  });
  var bt = document.getElementById("b-todos");
  function rotulo() { bt.textContent = slots.every(function (s) { return s.open; }) ? "Fechar slots" : "Abrir todos"; }
  bt.addEventListener("click", function () {
    var abre = !slots.every(function (s) { return s.open; }); slots.forEach(function (s) { s.open = abre; });
  });
  slots.forEach(function (s) { s.addEventListener("toggle", rotulo); }); rotulo();

  var bf = document.getElementById("b-feitos");
  bf.addEventListener("click", function () {
    bf.setAttribute("aria-pressed", document.body.classList.toggle("ocultar-feitos"));
  });
  var raiz = document.documentElement, te = document.getElementById("b-tema");
  function pintar() { te.textContent = raiz.dataset.theme === "dark" ? "Claro" : "Escuro"; }
  te.addEventListener("click", function () {
    raiz.dataset.theme = raiz.dataset.theme === "dark" ? "light" : "dark"; pintar();
    try { localStorage.setItem("plano:tema", raiz.dataset.theme); } catch (e) {}
  });
  pintar();

  function antigo(t) {
    var a = document.createElement("textarea"); a.value = t; a.style.position = "fixed"; a.style.opacity = "0";
    document.body.appendChild(a); a.select();
    var ok = false; try { ok = document.execCommand("copy"); } catch (e) {}
    a.remove(); return ok;
  }
  $(".cmd").forEach(function (b) {
    b.addEventListener("click", function () {
      var t = b.dataset.copy;
      function fim(ok) {
        b.classList.add(ok ? "copiado" : "falhou");
        setTimeout(function () { b.classList.remove("copiado", "falhou"); }, 1400);
      }
      if (navigator.clipboard) navigator.clipboard.writeText(t).then(function () { fim(true); }, function () { fim(antigo(t)); });
      else fim(antigo(t));
    });
  });
})();
"""


def dica_do_dia(p):
    if p["dia"] == "domingo":
        return ("Domingo é dia de medir, não de estudar: simule sem consulta, corrija tudo que errou e "
                "feche o ciclo escolhendo o que vale mais ponto na semana. Marque cada tarefa ao terminar.")
    if p["fase"] in ("consolidação", "reta final"):
        return "Fase de consolidação: questões e revisão primeiro; só leia o que o erro apontou."
    return ("Comece pelo item de maior peso do slot, marque ao terminar e use o 'como' para não decidir "
            "na hora. Erro do slot vai no registro final.")


def h_cmd(cmd, rotulo=None):
    """Botão que copia `cmd`."""
    return (f'<button type="button" class="cmd" data-copy="{escape(cmd)}" title="Copiar: {escape(cmd)}">'
            f'{escape(rotulo or cmd)}</button>')


def h_bt(rotulo, href, titulo=None, forte=False):
    return (f'<a class="bt{" forte" if forte else ""}" href="{escape(href)}"'
            + (f' title="{escape(titulo)}"' if titulo else "") + f">{escape(rotulo)}</a>")


def h_rec(titulo, dentro, classe=""):
    return f'<details class="rec {classe}"><summary>{titulo}</summary><div class="dentro">{dentro}</div></details>'


def h_como(txt):
    """Texto do 'como' com os comandos citados (“/slot S2”) virando botão de copiar."""
    return re.sub(r"“(/[^”]+)”", lambda m: h_cmd(unescape(m.group(1))), escape(txt))


def h_selo(txt, classe=""):
    return f'<span class="selo {classe}">{escape(txt)}</span>'


def selos_motivo(razoes):
    """As razões de `classificar` em 1 ou 2 selos curtos; o texto inteiro fica em 'detalhes'."""
    if not razoes:
        return []
    r = razoes[0]
    m = re.match(r"errou em (\S+) \((.+?)\)", r)
    if m:
        instr = " ".join(razoes)
        oque = ("nada escrito ainda" if "nada foi escrito" in instr else "só questões: foi desatenção" if "desatenção" in instr
                else "releia antes" if "releia o heading" in instr else "refaça questões")
        return [(f"errou {m.group(1)} · acerto {m.group(2)}", "ruim"), (oque, "")]
    for padrao, curto in ((r"lido \(escrito até .+?\) e nunca testado", "nunca testado"),
                          (r"conteúdo novo \((.+?)\)", r"conteúdo novo em \1"),
                          (r"último contato \S+ \((\d+) dias\)", r"\1 dias sem ver"),
                          (r"revisão agendada vencida desde (\S+)", r"revisão vencida desde \1"),
                          (r"heading ainda sem conteúdo", "sem texto na nota"),
                          (r"nenhum heading correspondente", "sem heading na nota")):
        m = re.match(padrao, r)
        if m:
            return [(m.expand(curto), "")]
    return [(r if len(r) <= 60 else r[:57] + "…", "")]


def h_agenda_texto(a):
    """'Próxima sessão' da Agenda com a estrutura que ela já tem: uma linha por frase, negrito, links e comandos."""
    guardados = []

    def guardar(html):
        guardados.append(html)
        return f"\x00{len(guardados) - 1}\x00"

    def link(m, curto=False):
        stem, heading, rotulo = m.group(1).strip(), (m.group(2) or "").split("#")[-1].strip(), m.group(3)
        nome = rotulo or heading or stem
        if not existe_nota(stem):
            return guardar("" if curto else escape(nome))
        href = escape(uri(carregar(stem), heading or None))
        return guardar(f' <a href="{href}" title="{escape(nome)}" aria-label="Abrir {escape(nome)}">↗</a>' if curto
                       else f'<a href="{href}">{escape(nome)}</a>')

    partes = []
    for l in filter(None, a["proxima"]):
        m = re.match(r"(?:[-*]|\d+\.)\s+(.+)", l)
        if m or not partes:
            partes.append(m.group(1) if m else l)
        else:
            partes[-1] += " " + l
    frases = []
    for t in partes:
        t = re.sub(r"\s*\(" + RE_WIKI.pattern + r"\)", lambda m: link(m, True), t)
        t = RE_WIKI.sub(link, t)
        t = re.sub(r"`([^`]+)`", lambda m: guardar(h_cmd(m.group(1)) if m.group(1).startswith("/")
                                                   else f"<code>{escape(m.group(1))}</code>"), t)
        frases += re.split(r"(?<=[^\s.]{3}\.)(?<!arts\.)(?<!\sart\.)\s+(?=[A-ZÀ-Ú*\x00])", t)
    saida = []
    for f in frases:
        f = escape(f)
        f = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", f).replace("**", "")
        f = re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"<em>\1</em>", f)
        saida.append(f"<li>{re.sub(chr(0) + r'([0-9]+)' + chr(0), lambda m: guardados[int(m.group(1))], f)}</li>")
    return f'<ul class="txt">{"".join(saida)}</ul>'


def h_onde_parou(s):
    """Um bloco só por slot, recolhido: seções da Agenda dos itens e do slot, sem repetir."""
    achadas = {}
    for _, itens in s["secoes"]:
        for u, _, extra in itens:
            if extra.get("agenda"):
                achadas.setdefault(id(extra["agenda"]), (extra["agenda"], []))[1].append(u.topico)
    for a in s["agenda"]:
        achadas.setdefault(id(a), (a, []))
    if not achadas:
        return ""
    lista = sorted(achadas.values(), key=lambda x: x[0]["data"] or date.min, reverse=True)
    do_slot = {id(a) for a in s["agenda"]}
    blocos = []
    for a, topicos in lista:
        quando = data_txt(a["data"]) if a["data"] else "sem data"
        cmd = comando_agenda(s, a) if id(a) in do_slot else None
        blocos.append(
            f'<article><div class="linha"><span class="quem">{escape(a["titulo"])}</span>{h_selo(quando)}'
            + (h_selo("antiga, confira", "ruim") if a["velha"] else "") + "</div>"
            + (f'<div class="mudo">vale para: {escape("; ".join(topicos))}</div>' if topicos else "")
            + h_agenda_texto(a) + (f'<div class="linha">{h_cmd(cmd)}</div>' if cmd else "") + "</article>")
    a = lista[0][0]
    resumo = (f'<strong>Onde parou</strong> · {escape(a["titulo"])}' + (f' ({data_txt(a["data"])})' if a["data"] else "")
              + (f" e mais {len(lista) - 1}" if len(lista) > 1 else ""))
    return h_rec(resumo, "".join(blocos), "parou")


def h_item(chave_item, cat, titulo, tempo, href=None, nota=None, selos=(), acoes="", detalhes="", sobra=False,
           feito=None, etiqueta=None):
    """Card de tarefa, igual para todos os tipos. `chave_item` é a chave da caixinha no localStorage."""
    tit = (f'<a class="tit" href="{escape(href)}">{escape(titulo)}</a>' if href
           else f'<span class="tit">{escape(titulo)}</span>')
    de = " · ".join(filter(None, [etiqueta, nota]))
    pil = "".join(h_selo(t, c) for t, c in selos) + (h_selo(f"✓ {feito}", "bom") if feito else "")
    return (f'<li class="item {cat}{" sobra" if sobra else ""}{" auto" if feito else ""}" data-k="{escape(chave_item)}">'
            f'<input type="checkbox" aria-label="{escape(titulo)}">'
            f'<div class="corpo">' + (f'<span class="de">{escape(de)}</span>' if de else "") + tit
            + f'<div class="linha">{pil}{acoes}{h_rec("detalhes", detalhes) if detalhes else ""}</div>'
            + f'</div><span class="tempo">{escape(tempo)}</span></li>')


def h_cat(titulo, itens, cmd=None):
    return (f'<section class="cat"><header><h3>{escape(titulo)}</h3>{h_cmd(cmd) if cmd else ""}</header>'
            f'<ul>{"".join(itens)}</ul></section>')


def h_item_plano(s, acao, u, razoes, extra):
    sobra = not extra["cabe"]
    sk = skill_do_item(acao, u)
    alvo = f"{u.nota_exibida().stem} › {u.heading_txt()}" if u.heading_txt() else u.nota_exibida().stem
    cmd = {"/slot": f"/slot {s['slot']}", "/aula": f"/aula {alvo}", "/absorver-pdf → /aula": "/absorver-pdf"}.get(sk, sk)
    acoes, resto = [], []
    if cmd and (sobra or acao == "ler"):  # nas outras seções o comando está no cabeçalho, uma vez só
        acoes.append(h_cmd(cmd, cmd.split(" ")[0] if cmd.startswith("/aula") else None))
    tem_no = bool(extra.get("tec"))
    for r, hr in extra["onde"]:
        if not hr:
            acoes.append(h_cmd(u.topico, "filtro do TEC") if r.startswith("TEC: filtre") else h_selo(r))
        elif tem_no and hr == extra["tec"]["url"]:
            n = extra["tec"]["n"]
            acoes.append(h_bt("TEC" + (f" · {n:,} q".replace(",", ".") if n is not None else ""), hr, r))
        elif r == "TEC · assunto":
            acoes.append(h_bt("TEC" if not tem_no else "TEC · assunto", hr))
        elif r.startswith("Material") and acao != "ler":
            resto.append(h_bt(r, hr))
        else:
            acoes.append(h_bt(r, hr))
    selos = selos_motivo(razoes)
    if u.santos:
        selos.append((f"bloco peso {u.bloco_peso:g}", ""))
    elif u.fonte == "checklist":
        selos.append((f"peso {round(u.peso, 1):g}%".replace(".", ","), ""))
    seta_txt = seta(u)
    det = (f"<p>{h_como(extra['como'])}</p>"
           f'<p class="mudo">{escape(" · ".join(razoes))}<br>{escape(meta_item(u))}'
           + (f"<br>heading: {escape(seta_txt)}" if seta_txt else "") + "</p>"
           + (f'<div class="linha">{"".join(resto)}</div>' if resto else ""))
    return h_item(f"{s['slot']}:{u.topico}", acao, u.topico, f"{MIN_ACAO[acao]} min" if sobra else faixa(extra),
                  uri(u.heading[0], u.heading[3]) if u.heading else uri(u.nota),
                  u.nota_exibida().stem if varias_notas(s) else None, selos, "".join(acoes), det, sobra,
                  extra.get("feito"), ROTULO_ACAO[acao] if sobra else None)


def h_caderno(s):
    c = s["caderno"]
    selos = [(f"prioridade {c['pri']}", "ruim" if c["pri"] == "alta" else "")] if c["pri"] else []
    selos.append((f"resolver {c['q']} questões", ""))
    if c["turnos"] and c["turnos"] > 1:
        selos.append((f"turno {c['turno']} de {c['turnos']}", ""))
    if c["qtd"]:
        selos.append((f"{c['feitas']} de {c['qtd']} feitas", ""))
    acoes = (h_bt("Abrir caderno no TEC" if c["absorvido"] else "Abrir no QuestFlow", c["link"], forte=True)
             + h_cmd(f"PY/qf-diario.py --slot {s['slot']}") + ("" if c["absorvido"] else h_cmd("/absorver-caderno")))
    como = caderno_txt(c, s["slot"])[1]
    return h_cat("Caderno do slot", [h_item(
        f"{s['slot']}:caderno:{c['disc']}:{c['rom']}", "caderno",
        f"{c['disc']} · Bloco {c['rom']}" + (f" — {c['tema']}" if c["tema"] else ""), f"{c['ini']}–{c['fim']} min",
        selos=selos, acoes=acoes, detalhes=f"<p>{h_como(como[0].upper() + como[1:])}</p>",
        feito="Diario" if c["feito"] else None)])


def h_completar(s):
    itens = []
    for l in s["completar"]:
        titulo, motivo = completar_txt(l)
        if l["tipo"] == "fila":
            selos = [(f"{l['n']} conceito{'s' if l['n'] > 1 else ''} vencido{'s' if l['n'] > 1 else ''}", "")]
            if l["ilusao"]:
                selos.append((f"{l['ilusao']} com ilusão de saber", "ruim"))
            det = ("<ul class=\"txt\">" + "".join(f"<li>{escape(e)}</li>" for e in l["exemplos"]) + "</ul>"
                   if l["exemplos"] else "")
        else:
            selos = [("nunca treinado", "")] + ([(f"{BANCA_ALVO} cobrou {l['fcc']}x", "")] if l.get("fcc") else [])
            det = f"<p>{escape(motivo[0].upper() + motivo[1:])}.</p>"
        aula = skill_do_item(None, l=l) == "/aula"
        itens.append(h_item(
            f"{s['slot']}:completar:{l['nota'].stem}:{titulo}", "completar", titulo, f"{l['ini']}–{l['fim']} min",
            uri(l["nota"], l["heading"][2]), l["nota"].stem if varias_notas(s) else None, selos,
            h_cmd(f"/aula {l['nota'].stem} › {titulo}", "/aula") if aula else "", det, feito="aula" if l["feito"] else None))
    tem_slot = any(skill_do_item(None, l=l) == "/slot" for l in s["completar"])
    return h_cat("Completar o slot", itens, f"/slot {s['slot']}" if tem_slot else None)


def h_especiais(s):
    """Meta Guruja e slots sem matéria (simulado, correção, fechamento, discursiva)."""
    out = []
    if s["guruja"]:
        itens = []
        for a in s["guruja"]:
            acoes = "".join(h_bt(r, hr) for r, hr in (("Abrir caderno no TEC", a["link"]),
                                                      ("Atividade e bizu no Guruja", a["atividade"])) if hr)
            assuntos = "; ".join(a["assuntos"][:6]) + (" …" if len(a["assuntos"]) > 6 else "") if a["assuntos"] else ""
            itens.append(h_item(f"{s['slot']}:guruja:{a['n']}", "guruja", titulo_guruja(a), f"{a['ideal']} min", acoes=acoes,
                                detalhes=f'<p>{escape(GURUJA_COMO)}</p><p class="mudo">{escape(detalhe_guruja(a))}'
                                + (f"<br>assuntos: {escape(assuntos)}" if assuntos else "") + "</p>"))
        out.append(h_cat("Meta Guruja (primeiro)", itens))
    acum, orc, por_cat = 0, s["min"] - MIN_REGISTRO, {}
    for k, (cat, titulo, mi, como, onde) in enumerate(s["tarefas"]):
        acum += mi
        sobra = acum > orc and k > 0
        por_cat.setdefault(cat, []).append(h_item(
            f"{s['slot']}:{cat}:{titulo}", cat, titulo, f"{mi} min", acoes="".join(h_bt(r, hr) for r, hr in onde),
            detalhes=f"<p>{h_como(como)}</p>", sobra=sobra, etiqueta="se sobrar tempo" if sobra else None))
    out += [h_cat(ROTULO_CAT[cat], itens) for cat, itens in por_cat.items()]
    if s["erros"]:
        out.append('<ul class="txt">' + "".join(f"<li>{data_txt(d)} · {escape(m)} · {escape(t)} ({pct_txt(pc)})</li>"
                                                for d, m, t, pc in s["erros"]) + "</ul>")
    return "".join(out)


def h_slot(s, aberto):
    h = [f'<details class="slot" id="{escape(s["slot"])}"{" open" if aberto else ""}><summary>'
         f'<span class="cod">{escape(s["slot"])}</span><div class="nome"><h2>{escape(s["rotulo"])}</h2>'
         f'<span class="mudo">{s["min"]} min{" · " + escape(s["funcao"]) if s["funcao"] and not s["tarefas"] else ""}</span></div>'
         '<span class="prog"></span></summary><div class="miolo">']
    if s["prazo"]:
        h.append(f'<p class="{"aviso" if s["atrasada"] else "mudo"}">{escape(s["prazo"])}</p>')
    if s["aviso"]:
        h.append(f'<p class="aviso">{escape(s["aviso"])}</p>')
    if s["especial"] and not (s["tarefas"] and s["especial"].startswith("Sem recomendação")):
        h.append(f'<p class="mudo">{escape(s["especial"])}</p>')
    if s["troca"]:
        h.append(f'<p class="mudo">nesta semana: {escape(s["troca"])}</p>')
    h += [h_onde_parou(s), h_especiais(s)]
    if s["caderno"]:
        h.append(h_caderno(s))
    sobras = []
    for acao, itens in s["secoes"]:
        cabem = [h_item_plano(s, acao, *it) for it in itens if it[2]["cabe"]]
        sobras += [h_item_plano(s, acao, *it) for it in itens if not it[2]["cabe"]]
        if cabem:
            h.append(h_cat(ROTULO_ACAO[acao], cabem, {"questoes": f"/slot {s['slot']}", "revisar": "/revisao"}.get(acao)))
    if s["completar"]:
        h.append(h_completar(s))
    if sobras:
        h.append(f'<details class="rec sobras"><summary>Se sobrar tempo ({len(sobras)})</summary><ul>{"".join(sobras)}</ul></details>')
    if s["secoes"]:
        h.append(f'<div class="registro"><strong>Registro · {MIN_REGISTRO} min</strong> — anote cada erro: foi leitura, lacuna '
                 f'ou exceção? O que sobrou vai para as Capturas.<div class="linha">{h_bt("Capturas", abrir("Questoes/Capturas"))}'
                 f'{h_cmd("/triar-inbox")}</div></div>')
    sobre = [x for x in (s["edital"], f"rodízio: {s['rodizio']}" if s["rodizio"] else None, s["ganho"],
                         f"roteiro: {s['usado']} min de {s['orcamento']} + {MIN_REGISTRO} de registro"
                         if s["secoes"] or s["caderno"] else None,
                         f"fila: +{s['completar_resto']} headings com conceito vencido ou sem treino ficam para os próximos "
                         "slots desta matéria" if s["completar_resto"] else None) if x]
    if sobre or s["notas"]:
        notas = "".join(h_bt(n.stem, uri(n)) for n in s["notas"])
        h.append(h_rec("Notas e números do slot", (f'<div class="linha">{notas}</div>' if notas else "")
                       + '<ul class="txt mudo">' + "".join(f"<li>{escape(x)}</li>" for x in sobre) + "</ul>", "fundo"))
    h.append("</div></details>")
    return "".join(h)


def render_html(p):
    cofre = quote(VAULT.name)
    s1, _, s1_cmd = p["s1"].partition(" — no chat: ")
    h = ['<!doctype html><html lang="pt-BR"><meta charset="utf-8">'
         '<meta name="viewport" content="width=device-width,initial-scale=1">',
         f"<title>Plano do dia — {p['data'].strftime('%d/%m')}</title>",
         f"<style>{CSS}</style><script>{JS_TEMA}</script><body>",
         f'<div class="topo"><div><h1>{escape(p["dia"].capitalize())}, {p["data"].strftime("%d/%m")}</h1>'
         f'<span class="sub">Plano do dia · semana {p["semana"]} do ciclo · fase {escape(p["fase"])}{escape(p["prova"])}</span></div>'
         '<div class="linha">'
         + h_bt("Revisão de ontem", f"obsidian://shell-commands/?vault={cofre}&execute=s1ontem01")
         + h_bt("Leitura do dia", f"obsidian://shell-commands/?vault={cofre}&execute=leitura01")
         + h_bt("Capturas", abrir("Questoes/Capturas")) + "</div></div>",
         '<div class="barra"><div class="linha"><strong id="cont"></strong>'
         + "".join(f'<a class="ir" href="#{escape(s["slot"])}" title="{escape(s["rotulo"])}"><b>{escape(s["slot"])}</b> <span></span></a>'
                   for s in p["slots"])
         + '<span class="sp"></span><button type="button" class="tog" id="b-todos">Abrir todos</button>'
         '<button type="button" class="tog" id="b-feitos" aria-pressed="false">Ocultar feitos</button>'
         '<button type="button" class="tog" id="b-tema" title="Trocar entre claro e escuro">Escuro</button></div>'
         '<div class="trilho"><i></i></div></div>']
    if p.get("reta_final"):
        rf = p["reta_final"]
        h.append(f'<div class="caixa"><strong>Reta final ISS Santos · dia {rf["dia"]} de 14 · faltam '
                 f'{rf["faltam"]} dias para a prova (18/10)</strong><p class="mudo">Fase de hoje: {escape(rf["desc"])}. '
                 f'O assunto da fase sobe ×{BOOST_FASE:g} dentro de cada slot; a grade continua mandando na matéria.</p></div>')
    if not p["tem_grade"]:
        h.append('<p class="aviso">Tabela da Grade Semanal não encontrada.</p>')
    if not p["fechamento_ok"]:
        h.append(f'<p class="aviso">Fechamento: {escape(p["fechamento"])}</p>')
    g = p.get("guruja")
    if g:
        extra = ""
        if g["sem_slot"]:
            extra = ('<p class="aviso">Sem slot na janela (adie no Guruja ou troque um slot na agenda): '
                     + escape("; ".join(f"{titulo_guruja(a)} ({a['ideal']} min)" for a in g["sem_slot"])) + "</p>")
        h.append(f'<div class="caixa"><strong>Meta Guruja</strong> · {escape(g["resumo"])} · '
                 f'<a href="{escape(abrir("Detalhes/SEFAZ RS/Meta Guruja"))}">atualizar feitas e agenda</a>{extra}</div>')
    dentro = f"<p>{escape(dica_do_dia(p))}</p>"
    if p.get("lacunas"):
        linhas = []
        for l in p["lacunas"]:
            nome, sep, numeros = l.partition(" · lacuna ")
            linhas.append(f"<li><strong>{escape(nome)}</strong>"
                          + (f'<br><span class="mudo">lacuna {escape(numeros)}</span>' if sep else "") + "</li>")
        dentro += (f'<p><a href="{escape(abrir("Painel/Lacunas"))}">Lacunas do QuestFlow</a></p>'
                   f'<ul class="txt">{"".join(linhas)}</ul>')
    if p["fechamento_ok"]:
        dentro += f'<p class="mudo">{escape(p["fechamento"])}</p>'
    n = len(p.get("lacunas") or [])
    h.append('<div class="caixa"><div class="linha">' + f"<span>{escape(s1)}</span>"
             + (h_cmd(s1_cmd.split(" ")[0]) if s1_cmd.startswith("/") else "") + "</div>"
             + h_rec("Contexto do dia" + (f" · {n} lacuna{'s' if n > 1 else ''} do QuestFlow" if n else ""), dentro) + "</div>")
    h += [h_slot(s, k == 0) for k, s in enumerate(p["slots"])]
    fim = ""
    if p["fora"]:
        fim += h_rec(f"Feito hoje fora do plano ({len(p['fora'])})",
                     '<p class="mudo">Questões que não marcam nenhum item.</p><ul class="txt">'
                     + "".join(f"<li>{escape(m)} › {escape(t)} ({escape(o)})</li>" for m, t, o in p["fora"]) + "</ul>")
    fim += h_rec("Sobre este plano", '<p class="mudo">Gerado por PY/plano-dia.py com o estado atual do cofre. '
                 + ("Tópicos congelados desde a 1ª geração de hoje (--refazer escolhe de novo)." if p["congelado"]
                    else "Tópicos escolhidos agora e congelados para o resto do dia.")
                 + ' ✓ = TEC ou /aula no heading hoje. Tempos são estimativas (MIN_ACAO). Critérios em '
                 f'<a href="{escape(abrir("Painel/Plano do dia"))}">Painel/Plano do dia</a>.</p>')
    h.append(f'<div class="fim">{fim}</div><script>{JS.replace("__DIA__", p["data"].isoformat())}</script></body></html>')
    return "\n".join(h)


def diagnostico(texto, hoje):
    k = chave(texto)
    pares = next((v for rot, v in GRADE_PARA_NOTAS.items() if k in rot), None)
    if pares is None:
        pares = [(stem, None) for stem in stems_materias() if k in chave(stem)]
    if not pares:
        print(f"Nada casou com {texto!r}.")
        return
    unidades = analisar(pares, ler_cadernos(), hoje)
    print(f"DIAGNÓSTICO — {', '.join(s + (f' [{g}]' if g else '') for s, g in pares)} · {hoje}\n")
    for u in sorted(unidades, key=lambda x: -x.peso):
        r = classificar(u, hoje)
        acao = f"{ROTULO_ACAO[r[0]]} ({r[1]:.1f})" if r else "em dia / fora"
        print(f"{u.peso:5.1f}%  dom {u.dom if u.dom is not None else '—'}  {u.topico}")
        if u.heading:
            n, i, nivel, txt = u.heading
            print(f"        heading: {'#' * nivel} {txt}  (linha {i + 1}, score {u.score:.2f}, {n.stem})")
        else:
            print("        heading: —")
        print(f"        conteúdo {u.conteudo} linhas · escrito até {data_txt(u.escrito_ult)}"
              f" · prox vencido {data_txt(u.prox_vencido)}")
        for d, erro, pct, c in sorted(u.ocorrencias, key=lambda o: o[0]):
            marca = {True: "ERRO", False: "ok", None: "sem detalhe"}[erro]
            print(f"        caderno {data_txt(d)} {marca} {pct_txt(pct)}  ({c.nome})")
        print(f"        → {acao}{' · ' + ' · '.join(r[2]) if r else ''}\n")


def diagnostico_santos():
    """Confere se cada linha do Checklist Santos casa com um tópico/heading do nexus."""
    dados = ler_checklist_santos()
    problemas = 0
    for b in dados.values():
        print(f"\n## {b['nome']} (peso {b['peso']:g})")
        base = {}
        for t in b["topicos"]:
            print(f"  ### {t['nome']}")
            if not t["refs"]:
                print(f"      (sem cobertura → Ler/criar em {t['criar'] or '—'})")
            for stem, heading, topico, foco in t["refs"]:
                if not existe_nota(stem):
                    print(f"      ✗ nota inexistente: {stem}")
                    problemas += 1
                    continue
                u = _achar_unidade(base, stem, heading, topico)
                ref = f"{stem} {'#' + heading if heading else '› ' + topico}"
                if u is None:
                    print(f"      ✗ {ref}")
                    problemas += 1
                else:
                    alvo = f"{'#' * u.heading[2]} {u.heading[3]}" if u.heading else "sem heading"
                    print(f"      ✓ {ref}{f' ×{foco:g}' if foco != 1 else ''}  →  {alvo}")
    print(f"\n{problemas} linha(s) sem correspondência." if problemas else "\nTudo casou.")


def atualizar_paineis(hoje):
    """O botão do Plano do dia também regera os painéis diários que ficaram de outro dia (desde 14/11/2026):
    a Agenda de releitura passou 14 dias parada porque nada a rodava. Falha aqui só avisa."""
    marca = hoje.strftime("%d/%m/%Y")
    for script, nota in (("agenda-releitura.py", VAULT / "Painel" / "Agenda de releitura.md"),
                         ("revisao-fila.py", VAULT / "Painel" / "Fila de revisão por tópico.md")):
        try:
            if nota.exists() and marca in "\n".join(nota.read_text(encoding="utf-8").split("\n")[:12]):
                continue
            r = subprocess.run([sys.executable, str(Path(__file__).with_name(script))], cwd=VAULT,
                               capture_output=True, text=True, timeout=180)
            print(f"{nota.stem}: " + ("atualizada" if r.returncode == 0 else f"falhou ({r.stderr.strip()[-200:]})"))
        except Exception as e:
            print(f"{nota.stem}: não atualizada ({e})", file=sys.stderr)
    # Painel do 00 INÍCIO (desde 18/12/2026): Painel/dados/painel-rfb.json, de PY/painel-rfb.py.
    dados = VAULT / "Painel" / "dados" / "painel-rfb.json"
    try:
        if not (dados.exists() and f'"gerado": "{hoje.isoformat()}"' in dados.read_text(encoding="utf-8")[:200]):
            r = subprocess.run([sys.executable, str(Path(__file__).with_name("painel-rfb.py"))], cwd=VAULT,
                               capture_output=True, text=True, timeout=180)
            print("Painel do INÍCIO: " + ("atualizado" if r.returncode == 0 else f"falhou ({r.stderr.strip()[-200:]})"))
    except Exception as e:
        print(f"Painel do INÍCIO: não atualizado ({e})", file=sys.stderr)
    # Trechos marcados na leitura do dia (desde 21/12/2026): Painel/dados/leituras.json, antes de a nota ser apagada.
    try:
        subprocess.run([sys.executable, str(Path(__file__).with_name("leitura-dia.py")), "--colher"], cwd=VAULT,
                       capture_output=True, text=True, timeout=60)
    except Exception as e:
        print(f"Leituras: não guardadas ({e})", file=sys.stderr)
    # Edital verticalizado (desde 20/12/2026): RFB/Edital verticalizado.md, de PY/edital-verticalizado.py.
    dados = VAULT / "Painel" / "dados" / "edital-rfb.json"
    try:
        if not (dados.exists() and f'"gerado": "{hoje.isoformat()}"' in dados.read_text(encoding="utf-8")[:200]):
            r = subprocess.run([sys.executable, str(Path(__file__).with_name("edital-verticalizado.py"))], cwd=VAULT,
                               capture_output=True, text=True, timeout=180)
            print("Edital verticalizado: " + ("atualizado" if r.returncode == 0 else f"falhou ({r.stderr.strip()[-200:]})"))
    except Exception as e:
        print(f"Edital verticalizado: não atualizado ({e})", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description="Plano do dia por subtópico.")
    ap.add_argument("--data", help="AAAA-MM-DD (padrão: hoje)")
    ap.add_argument("--texto", action="store_true", help="imprime no terminal em vez de abrir HTML")
    ap.add_argument("--nota", action="store_true",
                    help="grava Painel/Dia/AAAA-MM-DD.md (caixinhas e [[links]] no Obsidian) e abre a nota")
    ap.add_argument("--diag", metavar="MATÉRIA", help="audita casamentos e métricas de uma matéria")
    ap.add_argument("--diag-santos", action="store_true",
                    help="confere o Checklist Santos por bloco contra as notas do nexus")
    ap.add_argument("--refazer", action="store_true",
                    help="ignora a foto do dia (.vault-meta/plano/) e escolhe os tópicos de novo")
    ap.add_argument("--leitura", action="store_true",
                    help="roda PY/leitura-dia.py: nota temporária com o texto dos headings de Ler/Revisar/Completar")
    a = ap.parse_args()
    if a.leitura:
        subprocess.run([sys.executable, str(Path(__file__).with_name("leitura-dia.py")), "--abrir"]
                       + (["--data", a.data] if a.data else []))
        return
    hoje = date.fromisoformat(a.data) if a.data else date.today()

    if a.diag_santos:
        diagnostico_santos()
        return
    if a.diag:
        diagnostico(a.diag, hoje)
        return
    if not a.texto and hoje == date.today():
        atualizar_paineis(hoje)  # antes do plano: ele lê os itens do edital sem teste
    p = plano(hoje, refazer=a.refazer)
    if a.texto:
        print(render_texto(p))
        return
    if a.nota:
        path = gravar_nota(p)
        rel = path.relative_to(VAULT).with_suffix("").as_posix()
        print(f"Gravado: {path.relative_to(VAULT)}")
        webbrowser.open(abrir(rel))
        return
    destino = Path(tempfile.gettempdir()) / "plano-dia.html"
    destino.write_text(render_html(p), encoding="utf-8")
    webbrowser.open(destino.as_uri())
    print(f"Aberto: {destino}")


if __name__ == "__main__":
    main()
