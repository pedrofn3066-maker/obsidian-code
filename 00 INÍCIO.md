---
tipo: painel
cssclasses:
  - inicio
atualizado: 2026-12-18
---

```dataviewjs
await dv.view("Painel/views/inicio")
```

> [!abstract]- Ordem do dia: qual ferramenta em cada momento
> | Passo | Faça | Com |
> | --- | --- | --- |
> | 1 | Revisar o que errei ontem (S1 em texto) e o que ficou devendo: o passo a passo está no [[Revisar hoje]] | `/revisao` |
> | 2 | Cada slot do quadro Hoje, na ordem e no tempo do plano | `/slot` · [[Plano do dia]] |
> | 3 | Caderno do TEC no assunto que o plano indicou (chip **TEC**); erro entra na hora | [[Plano do dia]] · `/tec-erros` (no Mac) |
> | 4 | Fechar o dia: cadernos do TEC no Diario | `/importar-tec` (no Mac) |
> | Domingo | Simulado, correção e balanço da semana | [[Fechamento da semana]] |
>
> **Sob demanda, fora da ordem:** `/aula` (um trecho que eu escolho), *me destrava em X* (errei o mesmo tópico várias vezes), `/tutor` (entender ou memorizar), `/tirar-duvida` (uma pergunta), `/absorver-caderno` (pontos de um caderno do TEC).

> [!note]- Consultar (não é para estudar agora)
> Abrir só para **procurar uma coisa específica**, nunca para "dar uma olhada".
>
> - Atalhos: [[Agenda]] · [[Flashcards]] · [[RFB]] · [[Plano de ação RFB]] · [[Capturas]] · [[Duvidas]]
> - Matérias: [[MATERIAS]] · Cadernos de erros: [[Erradas]]
> - Revisão em detalhe (o [[Revisar hoje]] já resume): [[Fila de revisão por tópico]] · [[Agenda de releitura]] · [[S1 - Revisão de ontem]]
> - Aulas já feitas: [[Questoes/Aula/Aula|Aula]] · [[Claude - Controle de Estudos Diários]]
> - Questões feitas, dia a dia (mais novo no topo): [[Diário por dia]]
> - PDFs a absorver: pasta `inbox/` · Biblioteca: `MATERIAL/`, `wiki/concepts`
> - Provas resolvidas e análise da FGV: [[Provas]] · [[Inteligência FGV]] · [[RFB]]
> - Painéis do domingo e de consulta: [[Fila de reforço]] · [[Diagnóstico de erro]] · [[Detalhes/Painel/Hoje|Feito hoje]] · [[Dia]] (em `Detalhes/Painel/`)
> - Análise quantitativa (TRI, Bayes, Brier): [[Análise]] (em `Detalhes/Análise/`)
> - Tudo o que não é do estudo diário: [[Detalhes/Detalhes|Detalhes]] (o que não é da RFB saiu em 18/12/2026 e está na tag `arquivo-pre-rfb` do git)
