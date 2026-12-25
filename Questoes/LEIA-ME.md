---
tipo: referencia
---

# Questões — depositório diário

## Como funciona

Para ver tudo por dia, abra o [[Diário por dia]] (desde 01/12/2026): um callout
recolhível por dia, o mais novo no topo, montado sozinho a partir da pasta. As notas
ficam soltas em `Diario/` porque os scripts leem uma por uma: não crie subpastas.

Cada **caderno resolvido** vira **uma nota própria** dentro de `Questoes/Diario`.
Os dados ficam nas propriedades (frontmatter) da nota — não em texto solto — então
o Obsidian mostra, no topo da nota, uma tabela real com o nome de cada campo e um
espaço para o valor, com o tipo certo (número, data, lista):

| Propriedade | O que colocar                                                            |
| ----------- | ------------------------------------------------------------------------ |
| `tipo`      | sempre `caderno` (não mexa)                                              |
| `data`      | data em que você resolveu o caderno                                      |
| `materia`   | nome exato da matéria (tabela abaixo)                                    |
| `bloco`     | bloco de pontuação da matéria (copia da tabela abaixo)                   |
| `assuntos`  | um ou mais assuntos cobrados (clique em "+" para adicionar mais de um)   |
| `slot`      | S2, S3, S4 ou S5                                                         |
| `total`     | quantas questões tinha o caderno                                         |
| `acertos`   | quantas você acertou                                                     |
| `tempo_min` | minutos gastos no caderno inteiro (o painel calcula o ritmo por questão). Nas notas `(aula)`, desde 04/12/2026 vem sozinho: soma da coluna `Seg` do log da `/aula` (lotes registrados com `inicio`). Nos cadernos do TEC continua à mão |
| `erro_tipo` | `desconhecimento`, `desatencao` ou `excecao` — a causa dominante do erro |
| `banca`     | opcional: FCC, FGV, Cebraspe ou mista                                    |
| `origem`    | `caderno` (padrão), `simulado` ou `revisao`                              |
| `obs`       | observação livre e curta, se sobrar algo que `erro_tipo` não capturou    |
| `disciplina_qf` | disciplina do QuestFlow (nome ou id, ex.: `192`). Só obrigatória quando o `materia` cai em mais de uma disciplina, como `Contabilidade Avançada e de Custos` (136 ou 192); fora isso o painel deduz pelo `materia` |
| `bloco_qf`  | bloco do QuestFlow (ex.: `Bloco I`). Não confundir com `bloco`, que é o bloco de pontuação |
| `prioridade_qf` | prioridade do bloco no QuestFlow: `alta`, `media` ou `baixa` (sem acento) |
| `acertos_seguros` | acertos com certeza |
| `acertos_duvida` | acertos no chute ou com dúvida (contam como lacuna) |
| `erros_desconhecimento` | erros por não saber a regra (falta de teoria) |
| `erros_desatencao` | erros sabendo a regra (leitura, troca de palavra) |
| `erros_confianca` | erros achando que sabia (marca `!`): ilusão de saber, o mais perigoso |

Abaixo do frontmatter fica a seção **Erros a revisar**, para anotar em texto livre
a regra ou pegadinha que causou o erro.

**Contadores do QuestFlow** (desde 01/12/2026, opcionais): `acertos_seguros` +
`acertos_duvida` = `acertos`; `erros_desconhecimento` + `erros_desatencao` +
`erros_confianca` = `total` − `acertos`. Erro por exceção (`erro_tipo: excecao`) conta em
`erros_desconhecimento`. `erro_tipo` continua sendo a causa dominante. Notas antigas
não têm esses campos e ficam como estão: o painel [[Lacunas]] só usa a nota que
tem pelo menos um contador maior que zero (campo ausente = 0). A tabela das 20
disciplinas do QuestFlow, com a equivalência para o `materia`, fica no fim do
painel, em *Dados do QuestFlow*. As linhas
`- Assunto — a/t` da seção continuam alimentando o Plano do dia; a tabela
**Regras dos erros** logo abaixo (Regra cobrada | Dispositivo | Pegadinha da banca |
Questão TEC | Classe) é a que vai para o caderno de erros. Sem artigo
conferido, escreva `dispositivo pendente`.

**Como registrar um bloco do QuestFlow (desde 01/12/2026):** resolva no TEC,
baixe com o favorito 📚 TEC Caderno (traz acerto e erro de cada questão) e mande
no chat só as exceções: `Q3 ?, Q7 d, Q12 !` (`?` dúvida, `d` distração, `!` errou
achando que sabia), com a regra se quiser. Errada sem marca conta como
desconhecimento; certa sem marca, como acerto seguro. Desde 01/12/2026 o favorito
também baixa a anotação do TEC (campo `anotacao`): se ela **começar** por `?`, `d` ou `!`
(ex.: `? quase marquei a E`), vale como marca; a do chat manda quando as duas existem.
Anotação que começa com texto é ignorada na contagem (só aparece na nota do caderno).

Quem grava é o script (nunca à mão):
`python3 PY/qf-diario.py <tec-caderno-*.json> "Q3 ?, Q7 d, Q12 !" --slot S3`
mostra a nota; repita com `--gravar`. O TEC manda o tempo zerado: some `--tempo <minutos>`. Disciplina e bloco saem do nome do caderno
(`<MATÉRIA> - Bloco <romano> - FCC (Fiscal 4.0) VINTEUM`); `--materia` só quando a
disciplina cobre duas matérias (136 e 189, por exemplo). A nota leva `tec: <idCaderno>`:
rodar de novo atualiza os números em vez de duplicar, e a nota do `/importar-tec` do
mesmo dia e matéria recebe os campos do QuestFlow se o total bater (se não bater, o
script para). `PY/qf-marcas.py` só mostra os contadores, sem gravar.
**Turnos (desde 12/12/2026):** bloco resolvido em mais de um dia (o plano diz "turno 1/2")
vira uma nota por turno: `--questoes 16-35` conta só essas questões, grava `questoes: "16-35"`
e não toca a nota do turno anterior. O plano soma as notas do mesmo `bloco_qf`.

**Decisões do QuestFlow (01/12/2026):** errada com `!` vai para `erros_confianca`
(conta como lacuna e como falta de teoria no painel); certa com `!` é acerto seguro;
certa com `?` é acerto com dúvida; errada com `?` é desconhecimento (a nota cita o
chute); `d` em certa é ignorado. Os contadores são preenchidos só pelo script, a
partir das exceções do chat. No Plano do dia, o caderno do QuestFlow do slot
**substitui** o tempo de *Fazer questões* (Tarefa 4, ainda não feita).

## Instalação

Já feita neste cofre:

1. Pasta `Questoes` na raiz, com `Diario/` (uma nota por caderno); os painéis ficam em `Painel/`.
2. Plugin **Dataview** ativo, com **Enable JavaScript Queries** ligado (usado
   pelo painel Ganho potencial).
3. Plugin interno **Modelos** apontando para a pasta `TEMPLATE`, onde está
   `Questões - Caderno.md`. Para criar um caderno novo: crie a nota em
   `Questoes/Diario`, abra a paleta de comandos (Cmd/Ctrl+P) → **Templates:
   Insert template** → escolha **Questões - Caderno**.
4. Tipos de propriedade registrados (`.obsidian/types.json`) para que `total`,
   `acertos`, `tempo_min` e os quatro contadores do QuestFlow apareçam como campo numérico, `data` como data e
   `assuntos` como lista de chips.

## Uso diário

1. Crie uma nota em `Questoes/Diario`. Nomeie como `AAAA-MM-DD Slot Matéria`
   (ex.: `2026-09-07 S2 Contabilidade Avançada`). **O slot no nome não é
   estético — sem ele, dois cadernos da mesma matéria no mesmo dia (o do S2 e
   o de reforço no S4) disputam o mesmo nome de arquivo e o Obsidian recusa a
   criação do segundo.**
2. Insira o modelo **Questões - Caderno** e preencha as propriedades.
3. Repita: **um caderno = uma nota**. Caderno misto (duas ou três matérias)
   vira duas ou três notas — não dá mais para misturar, porque cada nota só
   tem um campo `materia`.

Veja [[_exemplo-caderno]] para um exemplo já preenchido.

## Regras que evitam dado inconsistente

- **Não digite percentual, nem qualquer outra agregação** ("total do mês",
  "média da semana"). Guarde `total` e `acertos` brutos; todo dado derivado
  mora em consulta, nunca em nota. Percentual digitado transforma média
  semanal em média de médias, e um caderno de 8 questões pesa igual a um
  de 60.
- **Use os nomes exatos** de `materia` e `bloco` desta tabela. "Cont. Avançada"
  e "Contabilidade Avançada" viram dois grupos distintos nos painéis.
- **Simulado ou revisão:** troque `origem` para `simulado` ou `revisao`, para
  separar depois o desempenho sob pressão de tempo (simulado) e a repetição
  de erro antigo (revisão) do desempenho em caderno livre.
- **Grafia sem acento em `erro_tipo` e `origem`.** São campos de valor fechado
  lidos por `WHERE`/`GROUP BY`; escrever `excecao` em vez de `exceção` evita
  que um acento digitado errado crie um grupo fantasma no Diagnóstico de erro.

## Valores permitidos

`slot`: S2 · S3 · S4 · S5

`erro_tipo`: `desconhecimento` · `desatencao` · `excecao`

`origem`: `caderno` · `simulado` · `revisao`

`banca` (opcional): FCC · FGV · Cebraspe · mista

### matéria → bloco de pontuação

Os nomes abaixo são os mesmos das colunas B e C da aba Tópicos da planilha
`Cronograma_SEFAZ_BA_2027.xlsx`, para que os dois sistemas cruzem sem tradução.

| matéria                                               | bloco                      | pontos |
| ----------------------------------------------------- | -------------------------- | ------ |
| Contabilidade Avançada                                | Cont. Avançada e de Custos | 40     |
| Contabilidade Custos                                  | Cont. Avançada e de Custos | 40     |
| Direito Tributário                                    | Direito Tributário         | 40     |
| Legislação Tributária Estadual                        | Legislação Tributária      | 40     |
| Finanças Públicas                                     | Finanças Públicas          | 20     |
| Ciências De Dados                                     | Fluência de Dados          | 20     |
| Segurança Da Informação E Proteção De Dados           | Fluência de Dados          | 20     |
| Matemática Financeira/Estatística E Raciocínio Lógico | Mat. Fin./Estat./RLM       | 12     |
| Direito Constitucional                                | Const./Adm./Civil/Penal    | 12     |
| Direito Administrativo                                | Const./Adm./Civil/Penal    | 12     |
| Direito Civil                                         | Const./Adm./Civil/Penal    | 12     |
| Direito Penal                                         | Const./Adm./Civil/Penal    | 12     |
| Língua Portuguesa                                     | Língua Portuguesa          | 10     |
| Administração Pública E Governança Pública            | Adm. e Governança          | 10     |
| Microeconomia                                         | Economia                   | 10     |
| Macroeconomia                                         | Economia                   | 10     |
| Contabilidade Geral                                   | Cont. Geral e Pública      | 10     |
| Contabilidade Pública                                 | Cont. Geral e Pública      | 10     |
| Direito Financeiro                                    | Direito Financeiro         | 8      |
| Auditoria                                             | Auditoria                  | 8      |

## Painéis

Em `Painel/`:

**Visão de desempenho** — Hoje, Dia consolidado, Semana por matéria,
Mês por bloco, Evolução, Por slot.

**Visão de decisão** — Ganho potencial, Fila de reforço, Diagnóstico de erro
(este último só rende dado depois que `erro_tipo` começa a ser preenchido).

**Visão de execução** — Plano do dia: dentro de cada slot, quais subtópicos
ler, praticar em questões e revisar (roda `PY/plano-dia.py`).

Abra qualquer um deles com o Dataview ativo.

## O ritual que fecha a alça

Painel que ninguém abre é enfeite.

| Painel | Frequência |
| --- | --- |
| Plano do dia | Todo dia, antes do S2 |
| Dia | Ao fechar o dia, para conferir se todos os cadernos foram registrados |
| Ganho potencial | Domingo, no fechamento de ciclo |
| Fila de reforço | Domingo, na sequência |
| Semana por matéria | Domingo |
| Diagnóstico de erro | Quinzenalmente |

Ordem do fechamento de domingo: abrir **Ganho potencial** e verificar se o
topo da fila mudou; abrir **Fila de reforço** para saber o que refazer; abrir
**Diagnóstico de erro** para decidir se o problema da semana foi conteúdo ou
leitura de enunciado. Se o topo do ganho potencial mudou, trocar o conteúdo
do slot S4 da semana seguinte.

Sugestão de configuração: fixar os três painéis de domingo na barra lateral
(botão de fixar da aba). Opcionalmente, uma nota curta só com o bloco de
Ganho potencial pode ficar arrastada para o painel lateral direito durante o
estudo — vale para uma consulta só; duas ou três viram distração.
