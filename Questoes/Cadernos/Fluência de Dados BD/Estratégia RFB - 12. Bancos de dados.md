---
tipo: caderno-estrategia
data: 2026-12-13
idCaderno: 989639336
caderno: "Estratégia RFB · 12. Bancos de dados"
materia: Fluência de Dados BD
questoes: 1
banca: "FGV"
bancas: {"FGV": 1}
ano_min: 2024
ano_max: 2024
fiscal_pct: 0
fonte: "inbox/RFB/Fluencia-Dados/md/12. Bancos de dados.md"
pontos: "[[Questoes/Cadernos/Fluência de Dados BD/Estratégia RFB - 12. Bancos de dados]]"
---
# Caderno — Estratégia RFB · 12. Bancos de dados

Questões FGV do PDF do curso (`inbox/RFB/Fluencia-Dados/md/12. Bancos de dados.md`), gravadas por `PY/estrategia-caderno.py`. Não edite à mão: regerar sobrescreve. Gabarito do próprio PDF. O heading de cada questão está na tabela do fim (o /simulado e o /caderno só sorteiam as que estão nela; ⚠️ = depende de figura ou tem fórmula quebrada na extração, fora da tabela).

Questões: 1. No mapa de headings: 0.

## (sem heading) (1)

### Q1 · #4001851411 · FGV Analista de Tecnologia da Informação - Arquitetura, Engenharia e Sustentação Tecnológica (DATAPREV) 2024 · sem resposta

*Empresa de Tecnologia e Informações da Previdência Social* · p. 58

Os sistemas de bancos de dados são fundamentados por um conjunto de conceitos básicos que orientam as decisões de sua
construção.
Nesse contexto, é correto afirmar que

- **A)** a independência de dados é definida como a possibilidade de modificação do esquema de um nível da arquitetura de três esquemas, sem alterar o esquema do nível mais alto adjacente. ✅
- **B)** esquema de um banco de dados representa o conjunto de tuplas existentes em um determinado instante.
- **C)** metadados refere-se à capacidade de generalização de um conjunto de dados que possuem características similares.
- **D)** o modelo de banco de dados de um sistema gerenciador representa o número máximo de usuários suportados pelo sistema.
- **E)** o nível lógico de usuário da arquitetura de três esquemas descreve a estrutura completa do banco de dados para uma comunidade de usuários.

Gabarito: **A**

> [!quote]- Comentário do professor (Estratégia)
> Vamos à avaliação da solução em cada alternativa.
> A letra A está correta.
> Correto.
> A independência de dados refere-se à capacidade de alterar o esquema de um nível (interno ou conceitual) sem
> impactar o nível superior, como permitir alterações físicas sem afetar a lógica do banco ou as visões dos usuários.
> Gabarito: Letra A.
> A letra B está incorreta.
>
> Incorreto.
> O conjunto de tuplas existentes em um instante corresponde ao estado do banco de dados, e não ao seu esquema,
> que representa a estrutura (definições de tabelas, atributos etc.).
> A letra C está incorreta.
> Incorreto.
> Metadados são dados sobre os dados, ou seja, informações que descrevem a estrutura, tipos e restrições dos dados,
> não têm relação com generalização.
> A letra D está incorreta.
> Incorreto.
> O modelo de banco de dados descreve como os dados são organizados, relacionados e manipulados, e não a
> quantidade de usuários suportados.
> A letra E está incorreta.
> Incorreto.
> O nível que descreve a estrutura completa do banco é o nível conceitual, não o "nível lógico de usuário".
> 12.7 Banco de Dados - Projetos de Banco de Dados
> INCIDÊNCIA EM PROVA: ALTA
> Eu já vou começar esse último tópico da nossa aula pedindo desculpas para vocês. Não por
> mim, mas pelos malditos autores de banco de dados e suas manias de fazer classificações
> semelhantes com nomes diferentes! Agora nós vamos estudar uma outra classificação que
> também representa a estrutura ou projeto de um banco de dados em diferentes níveis de
> abstração por meio de modelos que veremos a seguir: Modelo Conceitual, Modelo Lógico e
> Modelo Físico.
> Modelo Conceitual
> O que é o Modelo Conceitual? Imagine que você foi contratado para criar o sistema de uma
> nova livraria. A primeira pergunta que vem à cabeça não é “qual banco de dados vamos usar?”
> — mas sim: “o que precisamos registrar?”. A resposta para isso é justamente o que o Modelo
> Conceitual busca mapear! O Modelo Conceitual (também chamado de Modelo de Alto Nível) é
> a primeira etapa da modelagem de dados e serve para descrever de forma bem abstrata, sem
> entrar em detalhes técnicos, o que é importante para o negócio. É como se fosse o rascunho da
> 
> Para assistir ao vídeo correspondente, acesse o LDI.
> Projetos de Banco de Dados
>
> estrutura do sistema — feito em uma linguagem que o usuário entende, sem precisar ser
> especialista em banco de dados. Ele foca em três coisas:
> Entidades: o que queremos guardar? (Ex.: Cliente, Produto, Pedido);
> […]

## Mapa de headings

Lido pelo simulado-banco, banco-questoes e bloco-banco (coluna Ref. TEC = #id da questão).

| # | Heading | Ref. TEC | Como |
| --- | --- | --- | --- |
