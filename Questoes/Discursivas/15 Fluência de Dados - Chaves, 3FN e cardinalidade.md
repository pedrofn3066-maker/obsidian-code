---
tipo: discursiva
numero: "15"
materia: Fluência de Dados
fonte: "7 Fontes, simulado FCC (27 - Discursiva e Espelho - 15.pdf)"
feita: false
data_feita:
nota_propria:
---

# Disc. 15 · Chaves, 3FN e cardinalidade

> [!info]- Ponte
> - [[P2 - Fluência de Dados BD#- Normalização]]: formas normais
> - [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]]: cardinalidade e mapeamento

## Enunciado

Uma organização pública está revisando o modelo lógico de seu banco de dados. Durante a análise, verificou-se que os colaboradores e seus telefones foram registrados inicialmente em uma única tabela, conforme o exemplo a seguir:

| ColaboradorID | Nome | Telefones |
| --- | --- | --- |
| 1 | Sr. Infante | (62) 95678-8976; (62) 99887-1267 |
| 2 | Magelda Pereira | (85) 9789-2234 |
| 3 | Aparício Silva | (11) 9689-3393; (21) 9523-4962 |

Observou-se que a coluna Telefones armazena múltiplos valores no mesmo campo, separados por ponto e vírgula, embora ColaboradorID tenha sido definido como chave primária. A equipe de tecnologia da informação pretende corrigir o modelo, normalizar a tabela e representar adequadamente o relacionamento entre colaboradores e telefones.

Com base no caso apresentado, redija um texto dissertativo, atendendo ao que se pede a seguir.

1. Apresente o conceito de chave primária e o de chave estrangeira, explicando sua função na identificação dos registros e na integridade referencial entre tabelas.

2. Descreva os requisitos que uma tabela deve atender para estar na 3ª Forma Normal (3FN), incluindo os requisitos associados às formas normais precedentes, especialmente a exigência de valores atômicos na 1ª Forma Normal (1FN).

3. Descreva as variações existentes nas restrições de relacionamentos entre entidades, também conhecidas como cardinalidades, e indique como o relacionamento entre COLABORADOR e TELEFONE poderia ser representado após a normalização.

## Correção

> [!check]- Espelho de correção (abra depois de escrever)
> |  | Item |  | Critério de avaliação |
> | --- | --- | --- | --- |
> | 1. Chave primária e chave estrangeira |  | O candidato deve conceituar chave primária como o atributo, ou conjunto de atributos, que identifica de forma única cada registro de uma tabela, não admitindo duplicidade nem, em regra, valor nulo. Deve conceituar chave estrangeira como o atributo, ou conjunto de atributos, que referencia a chave primária de outra tabela, permitindo estabelecer relacionamentos entre entidades e preservar a integridade referencial. |  |
> | 2. 3ª Forma Normal e formas precedentes |  | O candidato deve explicar que, para uma tabela estar na 3ª Forma Normal (3FN), ela deve estar antes na 1FN e na 2FN. Na 1FN, os atributos devem conter valores atômicos, sem listas, grupos repetidos ou múltiplos valores no mesmo campo, como ocorre indevidamente na coluna Telefones. Na 2FN, não pode haver dependência parcial de atributo não chave em relação a parte de chave primária composta. Na 3FN, não pode haver dependência transitiva entre atributos não chave, isto é, atributo não chave não deve depender de outro atributo não chave. |  |
> | 3. Cardinalidades e representação do relacionamento |  | O candidato deve descrever as cardinalidades básicas dos relacionamentos: um para um (1:1), um para muitos (1:N) e muitos para muitos (N:N). Deve aplicar ao caso o relacionamento entre COLABORADOR e TELEFONE, indicando que um colaborador pode possuir um ou mais telefones. A modelagem adequada pode separar os dados em tabela COLABORADOR e tabela TELEFONE, evitando múltiplos telefones no mesmo campo e preservando a 1FN. A tabela TELEFONE deve conter chave estrangeira para COLABORADOR, caso cada telefone pertença a um único colaborador. |  |

> [!example]- Questão modelo
> A chave primária é o atributo, ou conjunto de atributos, responsável por identificar de forma única cada registro de uma tabela. No caso apresentado, o ColaboradorID pode exercer essa função na tabela de colaboradores, pois distingue Sr. Infante, Magelda Pereira e Aparício Silva. A chave estrangeira, por sua vez, é o atributo que referencia a chave primária de outra tabela, permitindo relacionar registros distintos e assegurar a integridade referencial entre entidades, como ocorreria com um campo ColaboradorID na tabela de telefones.
>
> A 3ª Forma Normal exige o atendimento cumulativo das formas normais anteriores e a eliminação de dependências transitivas. Na 1ª Forma Normal, todos os atributos devem possuir valores atômicos, de modo que a coluna Telefones, ao armazenar mais de um número no mesmo campo, viola essa exigência. Na 2ª Forma Normal, os atributos não chave devem depender integralmente da chave primária, especialmente quando esta for composta. Na 3ª Forma Normal, além disso, os atributos não chave não podem depender de outros atributos não chave, evitando redundâncias, anomalias de atualização e inconsistências no banco de dados.
>
> Por fim, as cardinalidades representam as restrições quantitativas dos relacionamentos entre entidades, podendo ser de um para um, um para muitos ou muitos para muitos. No caso analisado, o relacionamento entre COLABORADOR e TELEFONE pode ser representado como um para muitos, pois um colaborador pode possuir vários telefones, enquanto cada telefone pode estar associado a um colaborador específico. Assim, a modelagem normalizada deve separar os dados em uma tabela COLABORADOR, com ColaboradorID como chave primária, e uma tabela TELEFONE, com seus dados próprios e uma chave estrangeira ColaboradorID, eliminando múltiplos valores em um único campo.
