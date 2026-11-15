"""Gabarito de uma questão do JSON do TEC (favorito 📚 ou 📥).

Ordem: alternativa marcada como `correta` pelo TEC > gabarito lido no comentário.
O campo `gabarito_comentario` gravado pelo favorito até 15/11/2026 NÃO é usado:
a regra antiga ignorava maiúsculas e lia "Gabarito: alternativa B" como "A".

A letra tem de ser maiúscula e isolada ("LETRA D.", "alternativa B", "(C)");
"Gabarito: A questão trata..." não conta como A.
"""
import re

RE_GAB = re.compile(
    r"(?:[Gg]abarito|GABARITO)"
    r"(?:\s+(?:da banca|DA BANCA|oficial|OFICIAL|definitivo|DEFINITIVO))?"
    r"[\s*:.\xa0]*"
    r"(?:(?:[Ll]etra|LETRA|[Aa]lternativa|ALTERNATIVA)[\s*:.\xa0]*)?"
    r"\(?([A-E]|Certo|Errado|CERTO|ERRADO)\)?"
    r"(?![A-Za-zÀ-ÿ])(?![ \xa0]+[a-zà-ÿ])"
)


def gabarito_do_comentario(texto):
    m = RE_GAB.search(texto or "")
    return m.group(1).upper() if m else None


def gabarito(q):
    alt = next((a["letra"] for a in q.get("alternativas") or [] if a.get("correta")), None)
    return alt or gabarito_do_comentario(q.get("comentario"))
