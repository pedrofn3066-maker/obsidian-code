# Fechar a sessão da /aula (Passo 8)

Só depois de o Pedro avisar que terminou ("terminei", "pode fechar") ou de ele dizer "sim" quando você perguntou se pode fechar. O registro do último lote (Passo 7) já tem de estar feito.

## Relatório geral (toda a sessão)

- Tabela por lote (lote, tópico, placar) e **placar total**.
- Erros agrupados por **padrão** (termo trocado, contaminação, desconfiança de literal, número), com o que repete do caderno, e quais **reincidentes** melhoraram, continuam ou ficaram **dominados** (rode `python3 PY/aula-fila.py "<nota>" "<heading>"` de novo).
- **Calibração:** `python3 PY/aula-fila.py --calibracao`: acerto por nível de confiança (certeza, sem marca, chute) e as ilusões de saber da sessão. Certeza acertando bem menos que 90%: diga que ele está confiante demais nesses temas.
- O que ficou **registrado** (log, caderno) e o **território**: sub-headings com itens feitos e acerto, e os que **ainda não** tiveram item.
- **Uma ação recomendada** para a próxima sessão.

## Agenda (só com o "sim")

`Agenda.md` (raiz) tem **um heading por matéria**. Depois do relatório geral, pergunte em uma linha se pode atualizar; se ele já pediu, não pergunte.

- **Heading da matéria:** o mesmo nome do caderno (`Direito Constitucional`, `Reforma Tributária`). Não existe: crie no fim da nota, com o link `[[Nota#Heading]]` treinado e o do caderno de erros. Existe: atualize só o que mudou.
- **Callout `[!note]- O que já treinei`** (logo abaixo do heading, recolhido, uma linha só começando pela data `DD/MM`): data, skill e os `[[Nota#Heading]]` treinados. O plano do dia lê estes links; a tabela do topo da Agenda lê a data.
- **Callout `[!todo] Próxima sessão`:** comece pela ação, em uma frase curta (é a que aparece na tabela). a ação recomendada do relatório, mais o que **ainda não foi treinado** no heading. Substitui o anterior (a tabela viva do topo da Agenda lê este callout: mantenha o formato).
- **Callout `[!info]- Desempenho`:** placar da sessão (total e por lote), padrões de erro com a contagem e o que funcionou, em poucas linhas. Data no título; a sessão nova substitui a anterior, a menos que ele peça histórico.
- **Frontmatter:** `atualizado:` com a data de hoje.
- Só dados da sessão e dos cadernos: matéria que não passou pela `/aula` leva só a contagem de erros do caderno.
