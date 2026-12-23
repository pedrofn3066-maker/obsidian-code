---
name: logica
description: Lógica que faz uma regra grudar durante a leitura; a do texto, se houver, ou uma inventada e rotulada. Use quando o Pedro pedir /logica, perguntar "qual a lógica disso?" ou "por que é assim?" sobre um trecho, ou disser que não consegue gravar uma regra porque não vê sentido nela.
metadata:
  copilot-enabled-agents: opencode,gemini,claude,codex
---

# Lógica (o porquê que faz a regra grudar)

O Pedro está no meio de uma leitura e travou porque a regra parece arbitrária. Entregue um **gancho**: uma razão da qual a regra sai sozinha. Verdadeira ou inventada, serve, desde que leve à regra **exata**. A regra nunca é inventada; só o porquê pode ser.

Caminhos relativos à raiz do cofre. A resposta é no chat e nada é gravado sem ele pedir.

## 1. Fixar a regra

Use o trecho que ele colou. Se veio só o tema, ache o heading com `python3 PY/achar-heading.py "MATERIAS/<nota>.md" "<tema>"` e leia só aquele trecho. Se o trecho colado diverge da nota, diga antes de seguir.

Isole o que não gruda: o prazo, o sujeito, o verbo, a exceção. Trecho longo: escolha os até 3 pontos mais arbitrários e ofereça os outros no fim.

**Concluído** quando cada ponto cabe numa frase com o número, o sujeito e a exceção do texto.

## 2. Achar o gancho

Pare na primeira opção que servir:

1. **Do texto:** o trecho, a nota ou a lei lida agora dá a razão. Rótulo `lógica do texto`, com onde está.
2. **Inventada:** crie a razão. Rótulo `lógica inventada (sem lastro)`. Prefira uma cena de causa e consequência, com gente querendo alguma coisa (o fiscal desconfiado, o importador com pressa). Pode puxar da Marinha, de esporte ou do dia a dia dele.

Na dúvida entre as duas, é inventada. Nunca atribua a razão inventada à lei, ao legislador, à doutrina ou à banca.

**Concluído** quando o gancho passa nos dois testes:

- **Ida:** quem só ouviu o gancho chega à regra exata, com o número e o sujeito certos.
- **Troca:** o gancho não justifica igualmente bem a versão errada que a FGV usaria (outro prazo, outro sujeito, a exceção virando regra).

Falhou num deles: troque o gancho, não o remende. Três tentativas sem passar: diga isso e entregue a menos ruim, avisando qual parte vai na memória, ou sugira `/ancora` se for lista ou sequência de números.

## 3. Entregar

Um bloco por ponto, para ler em menos de um minuto:

```text
**Regra:** <a frase do passo 1>
**Lógica** (<rótulo>): <2 a 4 frases: o que alguém quer → o que decorre → por que dá nesse número ou nesse sujeito>
**Onde quebra:** <a exceção, ou a conclusão errada a que o gancho levaria se esticado>
**Sem olhar:** <uma pergunta aberta que ele responde refazendo o gancho>
```

Na exceção, tente primeiro fazê-la caber na mesma cena.

Ele disse que não pegou: outro gancho, de outro tipo (de cena para comparação, de comparação para "o que daria errado se fosse o contrário"). Não repita o mesmo com outras palavras.

## 4. Guardar, só se ele pedir

Uma linha em `Questoes/Capturas.md`: `- [Matéria] <regra> → lógica: <gancho> (<rótulo>; <nota#heading>)`. O rótulo vai junto sempre: é ele que impede a lógica inventada de virar fato na matéria ou no material de venda.
