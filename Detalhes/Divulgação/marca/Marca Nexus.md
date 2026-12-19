# Marca Nexus

Todo post sai em duas versões, para alternar no Instagram. A mesma função usa a cor da coluna da versão.

| Função | Claro | Escuro |
| --- | --- | --- |
| Fundo | `#F4F3EE` | `#101629` |
| Card | `#FFFFFF` | `#182040` |
| Borda | `#E2DFD6` | `#2E3862` |
| Texto | `#101629` | `#F4F3EE` |
| Texto secundário | `#5C6072` | `#AEB4CC` |
| Ação (botão, comando, destaque) | `#6F3BD0` | `#BFA6FA` |
| Fundo do botão | `#F1ECFB` | `#2C2358` |
| Ouro (progresso, detalhe) | `#C9A44C` | `#D8B65C` |
| Ouro em texto | `#7A5C14` | `#E8CB7A` |

- Roxo é ação; ouro só em detalhe.
- Fontes: New York (serifada) em títulos e perguntas; Helvetica Neue no resto.
- Tom: diário de estudos, em primeira pessoa. Título simples e descritivo, como o Pedro escreveria ("Planejamento do dia com o Nexus"). Sem frase de efeito, duplo sentido, chamada de venda ou pedido de contato.
- Story: 1080×1920, sem texto nos 250 px do topo e nos 250 px de baixo.
- **Visual de folha de diário (desde 19/12/2026):** moldura fina dupla em ouro, cabeçalho de folha (*Diário de estudos · Receita Federal · data*), título em serifa com a 2ª linha em itálico roxo, fios finos no lugar de cards, numeração em romanos itálicos em ouro. Uma ideia por story, dado real do cofre, nada de chamada, "link na bio" ou pergunta ao público. Referência no canvas *Stories Nexus — série editorial* (https://claude.ai/artifact/MGhtkoSAPhKhqVQuzWrBYh).
- Gerar as duas versões: `python3 "Detalhes/Divulgação/gerar-story.py"` (plano de hoje, revisão de ontem como exemplo, contagem e capas).
- Planejamento do dia, pela grade RFB de `Painel/Slots (Grade Semanal).md`: `--plano [AAAA-MM-DD]`.
- Dias até a prova (data e fases da discursiva lidas do `PY/plano-dia.py`): `--contagem [AAAA-MM-DD]`.
- Um ponto, com a resposta escondida: `--ponto "Matéria" "Pergunta" ["visto ontem" "volta em 2 dias"]`.
- Post do feed: 1080×1350, em carrossel. Foto 1 = capa (cristal, título curto, data, nada mais); foto 2 em diante = conteúdo, na mesma cor da capa.
- Só a capa, nas duas cores: `python3 "Detalhes/Divulgação/gerar-story.py" "Título" "18 de dezembro"`.
- "O que estudei hoje", com os números do Diario do dia (rodar ao fechar o dia): `python3 "Detalhes/Divulgação/gerar-story.py" --hoje`.
- "Revisão do dia", carrossel de 5 fotos no visual de folha (desde 19/12/2026) com os lotes R… da `/revisao` (placar por rodada, três acertos, o erro que voltou e como a revisão funciona): `python3 "Detalhes/Divulgação/gerar-story.py" --revisao [AAAA-MM-DD]`.
