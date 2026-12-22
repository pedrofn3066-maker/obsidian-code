# Destravar (erro repetido não se resolve com mais questão)

Vale para `/slot`, `/caderno`, `/revisao` e `/aula`; na `/vespera` e no `/simulado`, só o que diz a última seção. Pedido do Pedro de 21/12/2026: errou o mesmo tópico umas 3 vezes, pare de repetir questão e ofereça outro caminho para entender, sem parar o estudo.

**Quem decide é o script**, não a impressão da conversa. `PY/aula-registrar.py` já roda `PY/destravar.py --lote` a cada lote e imprime `🧱 DESTRAVAR` com o tópico, o motivo e por onde começar. Trava = 3 erros nas últimas 6 respostas do tópico em 21 dias, sem contar desatenção, e ainda sem 2 certas firmes seguidas (certa com `?` não é firme).

## 1. Oferecer (na mensagem da correção, em texto, depois do placar)

```text
🧱 Travou em <tópico>: <n> erros nas últimas 6. <motivo em uma frase>.
Como quer destravar?
1. Nota no Obsidian: lógica, bizu, confronto e o trecho da matéria, uns <min> min (recomendado)
2. Só a lógica, aqui no chat
3. Só o bizu, aqui no chat
4. Agora não, segue a bateria
```

- **Uma oferta por lote**, a primeira da lista do script (peso 2 primeiro). Outras travas: uma linha, "também travados: X, Y; ficam para depois".
- No máximo **2 destravadas por slot** (ou por sessão). Passou disso, o tópico vai para a lista *→ /aula*.
- Recomende a opção 1. Com menos de 10 min de slot, recomende a 3.
- **Opção 4 não trava nada:** a bateria segue com os outros tópicos, e este fica sem questão nova até ser destravado. Não insista no mesmo dia.
- Se a causa que ele responder for desatenção, o comando `--causa` recalcula: sumiu a trava, some a oferta.
- Ele também pode pedir a qualquer hora ("não entendi", "me destrava em X"): faça igual, mesmo sem a trava do script.

No **começo** de `/slot`, `/caderno` e `/aula`: `python3 PY/destravar.py --notas "<matérias>"`. Trava aberta em tópico que vai cair hoje: ofereça **antes** das questões dele. As de outros tópicos não se citam.

## 2. Preparar

1. `python3 PY/destravar.py --insumos "<Nota#Heading>"`: os erros, o que ele já sabe, a linha da nota e o que já foi tentado.
2. Leia **agora** o heading na nota e o literal do dispositivo. Todo fato sai daí; a explicação do porquê é lupa e vai dita como leitura didática, nunca como regra da lei.
3. Ache **a causa comum** dos erros antes de escrever: o que ele teria de pensar diferente para acertar todos? A lógica responde a isso. Resumir o heading de novo não destrava.

| Peça | O que é | O que não é |
| --- | --- | --- |
| `logica` | para que a regra existe → o que decorre → onde a exceção cabe na mesma ideia; 4 a 8 linhas; parte do que ele **já sabe** | paráfrase da nota, lista de incisos |
| `exemplo` | um caso curto com personagem, que passa pelo ponto que ele erra | caso igual ao de uma questão já feita |
| `bizu` | até 5 frases que decidem a questão na hora da prova; número sempre ligado ao que regula | sigla forçada, número de artigo |
| `confronto` | só os 2 ou 3 institutos que ele troca, lado a lado, com o critério que separa | tabela com o tópico inteiro |
| `perguntas` | 2 ou 3 abertas, para responder sem olhar | questão A–E, enunciado que vai voltar no lote |

**Já tentado e não resolveu** (`A EXPLICAÇÃO NÃO RESOLVEU`): outro formato na frente, outro exemplo, e volte um degrau, ao conceito que sustenta este. Na terceira vez, proponha `/aula` no tópico ou `/mapa`.

## 3. Gravar e entregar

- Opção 1: `python3 PY/destravar.py --gravar -` com o JSON (`--modelo` mostra). O script monta `Painel/Dia/Destravar AAAA-MM-DD.md`, embute o trecho da matéria e imprime o link. Mande o link e uma frase com a ideia central.
- Opções 2 e 3: escreva no chat **e** grave o mesmo JSON, com a peça que usou em `formato`. Sem isso o script não sabe que a trava foi tratada.
- **Não espere** ele voltar da nota para montar o resto: diga "quando voltar, mande *segue*".

## 4. Provar que destravou

Ler não basta. No lote seguinte entram **2 questões** do tópico: a primeira no iniciante, no ponto errado, com caso novo; a segunda no intermediário, em outro ângulo. Nunca coladas uma na outra nem como as duas primeiras do lote.

- 2 certas firmes: o script imprime `DESTRAVOU`. Diga em uma linha e siga; a escada de revisão cuida do resto.
- Errou as duas: `A EXPLICAÇÃO NÃO RESOLVEU`, volte à seção 2.

**No fechamento**, uma linha: destravados, em teste e adiados. Bizu de tópico que destravou: ofereça mandar para `Questoes/Capturas.md` (o `/triar-inbox` leva à matéria). A nota é temporária e o conteúdo fica em `Painel/dados/destravar.json`; quem apaga é o Pedro.

## Véspera e simulado

`/vespera`: só a opção 3, no chat. `/simulado`: nada durante a prova; as travas saem no relatório final.
