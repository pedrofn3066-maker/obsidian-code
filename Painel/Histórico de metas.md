---
tipo: historico-metas
gerado_em: 2026-12-04
---
# Histórico de metas

Uma linha por semana: a meta que o [[Fechamento da semana]] gravou e o que foi feito. Gerado por `PY/metas-historico.py` (o fechamento roda o script sozinho); não edite à mão.

| Semana | Situação | Meta de questões | Feitas | % da meta | Acerto | Meta de headings novos | Headings de 1º treino | Dias com estudo | Simulado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 30/11 a 06/12 | em andamento | 960 | 479 | 50% | 84% | 31 | 20 | 5 | — |
| 23/11 a 29/11 | fechada | 855 | 1092 | 128% | 80% | 38 | 101 | 7 | 63 |

> [!info]- De onde vêm os números
> - **Meta**: `meta_semana` do fechamento daquela semana (existe desde 14/11/2026).
> - **Feitas** e **Acerto**: soma de `total` e `acertos` do Questoes/Diario na semana, de segunda a domingo (cadernos do TEC e itens da /aula), como o card do 00 INÍCIO.
> - **Headings de 1º treino**: headings que entraram no log da /aula pela primeira vez na semana. É uma aproximação: a meta conta só headings com texto das notas da grade.
> - **Simulado**: questões da `/simulado` (lotes `SM…` do log da /aula) na semana. A grade prevê o simulado FCC de domingo.
> - Semana **em andamento** ainda muda; o número fica fixo depois do domingo.

## Dados

Metas guardadas (lidas na próxima regeração; o fechamento só guarda a semana vigente).

```json
{
 "versao": 1,
 "gerado_em": "2026-12-04",
 "metas": [
  {
   "semana": "2026-11-23",
   "gerado_em": "2026-11-22",
   "questoes": 855,
   "novos": 38,
   "blocos": {
    "Cont. Avançada e de Custos": 160,
    "Direito Tributário": 160,
    "Legislação Tributária": 245,
    "Finanças Públicas": 10,
    "Fluência de Dados": 80,
    "Mat. Fin./Estat./RLM": 25,
    "Const./Adm./Civil/Penal": 55,
    "Língua Portuguesa": 10,
    "Adm. e Governança": 20,
    "Economia": 20,
    "Cont. Geral e Pública": 15,
    "Direito Financeiro": 15,
    "Auditoria": 40
   }
  },
  {
   "semana": "2026-11-30",
   "gerado_em": "2026-11-29",
   "questoes": 960,
   "novos": 31,
   "blocos": {
    "Cont. Avançada e de Custos": 185,
    "Direito Tributário": 185,
    "Legislação Tributária": 275,
    "Finanças Públicas": 10,
    "Fluência de Dados": 90,
    "Mat. Fin./Estat./RLM": 30,
    "Const./Adm./Civil/Penal": 60,
    "Língua Portuguesa": 10,
    "Adm. e Governança": 20,
    "Economia": 20,
    "Cont. Geral e Pública": 15,
    "Direito Financeiro": 15,
    "Auditoria": 45
   }
  }
 ]
}
```
