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
- Gerar as duas versões: `python3 "Detalhes/Divulgação/gerar-story.py"`.
- Post do feed: 1080×1350, em carrossel. Foto 1 = capa (cristal, título curto, data, nada mais); foto 2 em diante = conteúdo, na mesma cor da capa.
- Só a capa, nas duas cores: `python3 "Detalhes/Divulgação/gerar-story.py" "Título" "18 de dezembro"`.
- "O que estudei hoje", com os números do Diario do dia (rodar ao fechar o dia): `python3 "Detalhes/Divulgação/gerar-story.py" --hoje`.
