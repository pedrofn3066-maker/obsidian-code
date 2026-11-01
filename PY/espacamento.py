#!/usr/bin/env python3
"""
espacamento.py — regra única de "quando revisar" do cofre (desde 31/10/2026).

Antes havia três escadas diferentes: o plano do dia (7/15/30/60 dias por `dom`), a fila da /aula
(1 ou 2 dias até dominar, depois 7/21/45) e a Agenda de releitura (2/5/10/21/45 pela faixa de acerto do
bloco). Agora todas leem a mesma ESCADA, e cada uma só traduz a sua evidência num nível dela:

    nivel_por_dom(dom)                     -> plano-dia.py (tópico do checklist VINTEUM)
    nivel_conceito(streak, conf, rodada)   -> aula-fila.py e revisao-fila.py (conceito do log da /aula)
    nivel_por_acerto(acerto)               -> agenda-releitura.py (nota inteira, pelo acerto suavizado)

Confiança (marca da /aula): `?` com acerto é acerto frágil e não conta para a sequência (a skill /aula
já mandava assim); `!` com acerto, antes de dominar, sobe um degrau (a certeza acerta ~95% no log).

    python3 PY/espacamento.py        # imprime a escada e as três traduções
"""

ESCADA = (1, 2, 4, 7, 15, 30, 60)   # dias até a próxima revisão, por nível (0 a 6)


def dias(nivel):
    """Dias do nível, preso às pontas da escada."""
    return ESCADA[max(0, min(nivel, len(ESCADA) - 1))]


def limitar(d, faltam):
    """Com prova marcada, nenhum intervalo passa de um terço dos dias que faltam."""
    return max(1, min(d, faltam // 3)) if faltam is not None and faltam > 0 else d


def nivel_por_dom(dom):
    """Domínio VINTEUM 0-5 do tópico -> nível. Sem dom ou dom até 2: 7 dias; 3: 15; 4: 30; 5: 60."""
    if dom is None or dom <= 2:
        return 3
    return min(dom + 1, len(ESCADA) - 1)


def nivel_conceito(streak, conf_ult=None, rodada=None):
    """Conceito da /aula -> nível.
    streak: acertos seguidos no fim do histórico (sem contar os `?`); rodada: None se não dominado,
    senão quantas datas com acerto vieram depois de dominar (0, 1, 2…)."""
    if rodada is not None:
        return 3 + rodada                       # dominado: 7, 15, 30, 60
    if streak == 0:
        return 0                                # errou (ou só acertou no chute): volta amanhã
    return 2 if (conf_ult or "").strip() == "!" else 1   # 1 acerto: 2 dias, ou 4 com certeza


def nivel_por_acerto(acerto):
    """Acerto (0-1, já suavizado) da nota ou do bloco -> nível. Sem dado: 7 dias, para gerar dado."""
    if acerto is None:
        return 3
    for corte, nivel in ((0.50, 1), (0.65, 2), (0.75, 3), (0.85, 4)):
        if acerto < corte:
            return nivel
    return 5


def conta(r):
    """Uma resposta do log entra na sequência de acertos? Certa e sem a marca de chute."""
    return r.get("res") == "certa" and (r.get("conf") or "").strip() != "?"


if __name__ == "__main__":
    print("Escada:", " · ".join(f"n{i}={d}d" for i, d in enumerate(ESCADA)))
    print("Plano (dom):", ", ".join(f"{d}→{dias(nivel_por_dom(d))}d" for d in (None, 0, 1, 2, 3, 4, 5)))
    print("Conceito: erro→%dd · 1 acerto→%dd · 1 acerto com !→%dd · dominado→%s" % (
        dias(nivel_conceito(0)), dias(nivel_conceito(1)), dias(nivel_conceito(1, "!")),
        "/".join(f"{dias(nivel_conceito(2, rodada=k))}d" for k in range(4))))
    print("Releitura (acerto):", ", ".join(f"{a}→{dias(nivel_por_acerto(a))}d"
                                          for a in (None, 0.45, 0.6, 0.7, 0.8, 0.9)))
