# Ramo raciocínio: o caminho do erro

Os outros ramos mostram **o que** o Pedro errou. Este mostra **por que a resposta errada pareceu certa**. Cada erro vira um **caminho do erro**:

`gatilho` (palavra do enunciado) → `origem` (a regra que ele puxou de outro lugar) → `resposta marcada` → `regra certa`

A ilusão de saber (🎯, errou com certeza) é o caminho mais caro: ele percorre o caminho sem desconfiar. A contaminação é a origem vir de fora do ponto testado (outro heading, outra matéria ou um erro antigo).

Estes passos substituem os Passos 1 e 2 do `SKILL.md`. Os Passos 3 e 4 continuam os de lá.

## Passo 1r — colher os caminhos

1. **Recorte**: uma matéria, todas, ou um período (padrão: 14 dias). Se o Pedro não disse, pergunte numa linha, com opção clicável.
2. **Erros**:
   - as ilusões de saber, em `python3 PY/aula-fila.py --calibracao` ("Certeza errada");
   - os errados dos logs `Questoes/Aula/*.md` do recorte (colunas `Heading`, `Conceito`, `Marcou`, `Gab`, `Resultado`, `Caderno`, `Conf`).

   Entram todas as 🎯, os reincidentes (o mesmo `Conceito` errado 2 vezes ou mais) e os erros sem marca. Erro com chute (`?`) só entra se for reincidente, porque um chute isolado não revela caminho. São até 20 erros; se passar disso, corte primeiro as 🎯 e depois os reincidentes.
3. **Caderno**: abra a entrada que está na coluna `Caderno` e leia três coisas: a alternativa marcada (em vermelho), a certa (em verde) e a ⚠️ Pegadinha.
4. **Origem**: é o coração do ramo.
   - Tire da alternativa marcada o **dado que a fez errada** (número, prazo, sujeito, coluna, instituto).
   - Procure no cofre onde esse dado **é a regra**: primeiro na mesma nota (`grep -n`), depois em `MATERIAS/` e `Detalhes/SEFAZ RS/` (`grep -rn`), e por último nos `Erradas/`, onde estão os erros antigos do mesmo conceito.
   - Classifique a origem:
     - **vizinha**: mesma nota, outro heading ou outra coluna da mesma regra (o 100% da multa isolada é o teto com agravantes);
     - **outra matéria**: o dado é regra noutra nota (despesa "executada é a paga", que vem do raciocínio de caixa, contra a regra do Balanço Orçamentário);
     - **erro antigo**: o dado é o que ele já marcou num erro anterior do mesmo conceito;
     - **sem origem**: o dado não está no cofre como regra de lugar nenhum. É palpite; **não invente contaminação**.
   - Anote `nota:linha` da origem e da regra.
5. **Gatilho**: a palavra do enunciado que puxou a origem, copiada da entrada do caderno, em até 4 palavras ("programa de conformidade", "constituiu reserva").
6. **Pergunta de corte**: a pergunta que, feita antes de marcar, separa a regra da origem ("o caso tem agravante?", "a contrapartida fica dentro do PL?"). Tire da Pegadinha ou da Resposta do caderno. Se não houver, formule a partir das duas linhas lidas, sem trazer fato novo.

**Concluído** quando cada erro do recorte tem os seis dados:
- confiança;
- gatilho;
- origem, com classe e `nota:linha`, ou "sem origem";
- resposta marcada;
- regra, com `nota:linha`;
- pergunta de corte.

## Passo 2r — agrupar por padrão e montar a árvore

**Padrão de raciocínio** é o mesmo caminho em pontos diferentes. Agrupe os erros pelo caminho, **não pela matéria**: multa isolada, ressarcimento e DMPL podem ser um padrão só ("número certo na coluna errada").

- **Nome do padrão**: reaproveite o que já existe. Procure em `🎯 Mapeamento de Pontos Cegos` dos cadernos e nos callouts `Desempenho` da Agenda (`grep -n "Padr" Agenda.md`). Só crie nome novo se nenhum servir, com até 6 palavras.
- **Raiz**: "Como eu erro: <recorte>".
- **Ramo**: um por padrão, ordenados pelo número de 🎯 e depois pelo de reincidências. Texto no formato "<padrão> (n erros, k 🎯)".
- **Primeiro filho de cada ramo**: um nó `pegadinha` com a pergunta de corte comum ao padrão.
- **Um nó `erro` por caminho**:
  - texto: a resposta marcada, curta, com 🎯 se foi com certeza e "(n×)" se é reincidente;
  - `rotulo`: o gatilho;
  - `link`: o heading da regra.
- **Filhos do erro**, nesta ordem:
  - um nó `ponte` "puxei de: <regra da origem>", com `link` para o heading da origem. Se a origem é de outra matéria, o texto começa pelo nome dela ("Contabilidade: …"). Se é palpite: `ponte` "palpite, sem origem no cofre", sem link;
  - um nó `regra` com o certo.
- **Spec**: `"layout": "misto"` e `"estilo": "lapis"`. O misto põe o erro à esquerda e a origem e a regra empilhadas à direita.
- **As demais regras da árvore do `SKILL.md` valem igual**: até 12 palavras por caixa, lastro em tudo, links copiados, até ~25 caixas, fonte sem reduzir.

**Onde fica**:
- desenho em `Excalidraw/Revisão/Mapa de raciocínio - <recorte> (dd-mm).excalidraw.md`;
- embed no `🎯 Mapeamento de Pontos Cegos` do caderno da matéria com mais 🎯 no mapa (se o recorte é de uma matéria só, no caderno dela). Na proposta, diga quais outros cadernos têm erros no mapa.

**Na proposta (Passo 3)**: abaixo da árvore, uma linha por padrão com a prova do agrupamento:
`padrão: erro (nota:linha da regra) ← origem (nota:linha)`.

**Concluído** quando:
- o `--esboco` imprime sem erro;
- cada ramo tem a pergunta de corte;
- cada erro tem origem (ou "palpite") e regra, as duas com link.
