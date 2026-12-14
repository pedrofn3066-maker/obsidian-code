# Erros · Fluência de Dados BD

Gerado por `python3 PY/learnkit-erros.py` em 14/12/2026: erros ainda errando, sem retreino do `Erradas/Banco`. **Não edite à mão**: regerar sobrescreve (as linhas de id do LearnKit são mantidas). As letras (A)–(E) são as da questão original, para a explicação fazer sentido mesmo com as alternativas embaralhadas.

^learnkit-301736010
T | 22/10 · Recuperação: paginação de sombra |
MCQ | No contexto de recuperação de transações em banco de dados, a paginação de sombra é a técnica que mantém as informações originais modificadas por uma transação que foi cancelada.
Assinale a opção que corresponde a um aspecto da paginação de sombra. |
A | (B) Durante a execução da transação, o diretório de sombra nunca é modificado. |
O | (A) Exige o uso de um log em um ambiente monousuário. |
O | (C) Como a recuperação envolve desfazer e refazer itens de dados, pode ser classificada como UNDO/REDO. |
O | (D) Para fins de recuperação, considera a base de dados formada por uma série de páginas de disco de tamanho variável. |
O | (E) O diretório de sombra nunca é mantido na memória principal. |
I | Você marcou E; gabarito B. Ao iniciar a transação, o diretório ativo é copiado para um diretório de sombra, gravado em disco e não modificado durante a transação. As páginas alteradas vão para blocos novos e só o diretório ativo é atualizado. Se falhar, basta descartar o ativo e voltar ao de sombra. **(A)** em ambiente monousuário a técnica **não exige** log (em multiusuário, sim, com checkpoints). **(C)** é **NO-UNDO/NO-REDO**: não desfaz nem refaz. **(D)** páginas de tamanho fixo, não variável. **(E)** o diretório de sombra **pode** ficar na memória principal se não for muito grande. Fonte: TEC #3176031 · comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados BD.md:420`. [[P2 - Fluência de Dados BD#RECUPERAÇÃO DE DADOS]] |

^learnkit-169669169
T | 22/10 · Fases do projeto de banco de dados: lógico × físico |
MCQ | Um projeto de banco de dados é composto de várias etapas (também chamadas de projetos ou subprojetos), como o projeto de esquema de banco de dados, o projeto dos programas que acessam e atualizam os dados e o projeto de segurança para controlar o acesso aos dados. Com relação ao projeto de banco de dados, considere as afirmações abaixo:
I. A fase inicial do projeto é especificar as necessidades de dados dos prováveis usuários do sistema, através de descrições textuais e gráficas.
II. O projeto conceitual traduz as necessidades dos usuários para um esquema conceitual, como por exemplo o modelo entidade-relacionamento. Bem como, nesta fase, é elaborado uma especificação das necessidades funcionais (os usuários descrevem os tipos de operações que serão realizadas sobre os dados).
III. O projeto lógico mapeia o esquema conceitual de alto nível para um modelo físico do sistema de banco de dados, como definição de tabela e seus relacionamentos.
IV. Na fase do projeto físico, o projetista especifica os recursos físicos do esquema resultante do modelo lógico. Esses recursos incluem a forma de organização do arquivo e as estruturas de armazenamento internas.
Está correto o que se afirma em |
A | (D) I, II e IV apenas. |
O | (A) I, apenas. |
O | (B) I e II, apenas. |
O | (C) I e III, apenas. |
O | (E) I, II, III, IV. |
I | Você marcou E; gabarito D. **III** é a única errada: o projeto lógico mapeia o esquema conceitual para um modelo lógico (no relacional: tabelas, chaves, domínios), e só o **projeto físico** lida com recursos físicos (SGBD, armazenamento, índices). **I** (levantamento de requisitos), **II** (conceitual, com MER) e **IV** (físico: organização de arquivo e estruturas internas) estão certas. Fonte: TEC #3195677 · comentário do TEC (Elmasri/Navathe, Heuser, Date) · cofre `MATERIAS/P2 - Fluência de Dados BD.md:428`. [[P2 - Fluência de Dados BD#modelagem de um banco de dados]] |

^learnkit-741866932
T | 22/10 · Transações: o que evita dirty read |
MCQ | Na operação normal de um banco de dados relacional, as transações que alteram dados podem incluir os comandos commit e rollback.
O mecanismo usualmente utilizado nos gerenciadores de bancos de dados para evitar o dirty read, enquanto a transação não for encerrada, é conhecido como: |
A | (C) Exclusive lock; |
O | (A) Trigger; |
O | (B) Shared lock; |
O | (D) Two-phase commit; |
O | (E) Three-phase commit. |
I | Você marcou D; gabarito C. Exclusive lock (bloqueio de escrita): enquanto T1 altera o dado e não dá commit/rollback, nenhuma outra transação lê nem escreve nele. Sem ele, T2 leria dado não confirmado que T1 pode reverter (leitura suja). **(D)** 2PC e **(E)** 3PC são protocolos de **efetivação em sistemas distribuídos** (atomicidade: ou todos confirmam, ou todos cancelam), não de bloqueio. **(B)** shared lock permite que outros leiam, então não impede dirty read; está mais ligado à leitura não repetitiva. **(A)** trigger é gatilho por evento, sem relação com concorrência. Fonte: TEC #2792738 · comentário do TEC · cofre `MATERIAS/P2 - Fluência de Dados BD.md:452`. [[P2 - Fluência de Dados BD#Banco de dados relacional; modelo entidade-relacionamento; normalização]] |

^learnkit-899807494
T | 03/11 · Normalização: 3FN × FNBC × 4FN |
MCQ | Leia o fragmento a seguir.
"Uma tabela está na (1) se, e somente se, para cada (2), onde X e A são atributos simples ou compostos, uma das duas condições precisam ser mantidas: ou o atributo X é uma (3), ou o atributo A é uma chave candidata. Se o atributo A é membro de uma chave candidata."
Assinale a opção cujos itens completam corretamente as lacunas do fragmento acima. |
A | (D) terceira forma normal – dependência funcional não trivial X → A – superchave. |
O | (A) forma normal boyce-codd – dependência multivalorada – chave primária. |
O | (B) forma normal boyce-codd – dependência funcional não trivial X →→ A – chave primária. |
O | (C) terceira forma normal – dependência funcional trivial X →→ A – chave candidata. |
O | (E) quarta forma normal – dependência funcional trivial X →→ A – chave candidata. |
I | Você marcou B; gabarito D. O fragmento é a definição da 3FN: para cada dependência funcional **não trivial** X → A, ou X é superchave, ou A é membro de uma chave candidata. A cláusula final "A é membro de chave candidata" é a que a FNBC **não tem** (a FNBC só aceita X superchave). **(B)** erra três vezes: →→ é dependência **multivalorada** (4FN), não funcional; e "chave primária" não é "superchave". **(A)** mistura FNBC com multivalorada. **(C)** e **(E)** usam dependência **trivial** e →→. Fonte: enunciado + comentário do TEC (Date; Machado). A distinção por cláusula sai do próprio enunciado; o comentário explica a 3FN por dependência transitiva.. [[P2 - Fluência de Dados BD#- Normalização]] |

^learnkit-309173251
T | 03/11 · Índices clusterizados |
MCQ | A respeito de índices clusterizados em tabelas de bancos de dados relacionais, analise as afirmativas a seguir.
I. Separam completamente as chaves e os registros da tabela indexada.
II. Podem resultar em ganhos significativos de performance na execução de consultas que acessam registros associados a um certo valor, como os itens de uma ordem de compra, por exemplo.
III. São raramente utilizados, porque demandam mais espaço de armazenagem.
Está correto o que se afirma em |
A | (E) II, somente. |
O | (A) I, II e III. |
O | (B) I e II, somente. |
O | (C) I e III, somente. |
O | (D) II e III, somente. |
I | Você marcou B; gabarito E. Só a **II** é verdadeira: o índice clusterizado ordena fisicamente as linhas pela chave, o que acelera consulta por valor ou faixa. **I** é falsa: no clusterizado, índice e dados ficam no mesmo arquivo (quem guarda só ponteiro e mantém dados e índice separados é o **não clusterizado**). **III** é falsa: índice clusterizado é muito usado (o SQL Server cria um por padrão na chave primária); ocupar espaço é custo de índice em geral, não motivo de uso raro. Fonte: comentário do TEC (Navathe; documentação do SQL Server). [[P2 - Fluência de Dados BD#- Visão (View), Triggers, Índices]] |

^learnkit-683339458
T | 27/11 16:29 · SGBD é o software; banco são os dados; sistema = banco + SGBD |
MCQ | Uma Secretaria da Fazenda usa o PostgreSQL para guardar os dados de contribuintes e de notas fiscais eletrônicas. Os sistemas de arrecadação consultam e atualizam esses dados. Na terminologia de banco de dados, é **correto** afirmar: |
A | (B) O PostgreSQL é o SGBD, que cria e mantém o banco; o banco somado ao SGBD forma o sistema de banco de dados. |
O | (A) O PostgreSQL é o banco de dados, e os registros de contribuintes e notas formam o SGBD que os processa. |
O | (C) O sistema de banco de dados é apenas o PostgreSQL, ou seja, o conjunto de programas instalado no servidor. |
O | (D) O SGBD são os registros de contribuintes e notas, e o PostgreSQL é o sistema de banco de dados completo. |
O | (E) O PostgreSQL é o SGBD, e o sistema de banco de dados é formado apenas pelos registros de contribuintes e notas. |
I | Você marcou A; gabarito B. São três coisas diferentes. O SGBD é o conjunto de programas que cria e mantém o banco (PostgreSQL, Oracle, MySQL). O banco de dados são os dados em si (registros de contribuintes e notas). O sistema de banco de dados é os dois juntos. A alternativa A troca os papéis: põe os registros como se fossem o SGBD. Fonte: MATERIAS/P2 - Fluência de Dados BD.md:71; MATERIAS/P2 - Fluência de Dados BD.md:73. [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] |

^learnkit-743039165
T | 04/12 22:20 · quem recebe a FK é o lado N: Tabela1 1:n Tabela2 |
MCQ | Tabela1 (CPF PK, Nome, Idade) e Tabela2 (CNPJ PK, RazaoSocial, UF, CPF). É **correto**: |
A | (B) a Tabela1 se relaciona com a Tabela2 na ordem 1:n. |
O | (A) a Tabela1 não seria entidade no MER, porque o CPF está em duas tabelas. |
O | (C) as tabelas se relacionam em n:m. |
O | (D) as duas podem ser unificadas numa única tabela normalizada. |
O | (E) a Tabela1 se relaciona com a Tabela2 na ordem n:1. |
I | Você marcou E; gabarito B. Causa: desatenção. A chave estrangeira mora no lado N. O CPF aparece como FK na Tabela2: um CPF pode estar em vários CNPJs, e cada CNPJ tem um só CPF. Lida na ordem do enunciado (Tabela1 → Tabela2), a cardinalidade é 1:n. **(E)** n:1 inverte a leitura: seria o certo só lido de Tabela2 para Tabela1. Fonte: `MATERIAS/P2 - Fluência de Dados BD.md:600` · Questoes/Cadernos 108835908:Q35 (FCC SEFAZ-AP 2022). [[P2 - Fluência de Dados BD#- Modelagem e Mapeamento ER-relacional]] |

^learnkit-772012873
T | 07/12 07:35 · no arquivo tradicional a estrutura fica embutida no programa; controle de concorrência é do SGBD |
MCQ | No processamento tradicional de arquivos, em contraste com a abordagem de banco de dados: |
A | (D) a estrutura dos dados fica embutida nos programas, e incluir um campo no arquivo obriga a alterar a aplicação. |
O | (A) os programas não precisam mudar quando a estrutura dos dados muda. |
O | (B) o SGBD garante o controle de concorrência entre os usuários. |
O | (C) a abstração de dados esconde dos programas os detalhes de armazenamento. |
O | (E) as transações funcionam como unidades lógicas de trabalho que preservam a consistência no acesso multiusuário. |
I | Você marcou B; gabarito D. Causa: chute. O enunciado pede o que é próprio do processamento de arquivos: lá a estrutura fica embutida nos programas, e incluir um campo no arquivo obriga a alterar a aplicação. A B descreve o banco de dados: quem garante o controle de concorrência é o SGBD, que nem existe no processamento de arquivos. A, C e E também são características do banco de dados (independência, abstração, transações). Fonte: MATERIAS/P2 - Fluência de Dados BD.md:89-91 e 99. [[P2 - Fluência de Dados BD#- Conceitos Iniciais de Banco de Dados]] |

^learnkit-881041852
T | 13/12 18:31 · cliente instala VM e SO = IaaS, não PaaS |
MCQ | A Secretaria de Fazenda do Estado Alfa migrou seu sistema de processos administrativos do datacenter próprio para um provedor de nuvem. Depois da migração, a equipe de TI deixou de cuidar de servidores físicos, armazenamento, rede, energia e refrigeração. Continuou responsável, porém, por criar as máquinas virtuais, instalar e atualizar os sistemas operacionais, configurar o software e gerenciar as permissões de usuários. O modelo de serviço contratado foi |
A | (D) IaaS (Infrastructure as a Service). |
O | (A) SaaS (Software as a Service). |
O | (B) PaaS (Platform as a Service). |
O | (C) DaaS (Datacenter as a Service). |
O | (E) CaaS (Computer as a Service). |
I | Você marcou B; gabarito D. Quem decide é a linha da responsabilidade: se o cliente ainda cria as máquinas virtuais e instala o sistema operacional, o provedor só entrega infraestrutura → **IaaS**. No **PaaS** o provedor já entrega o SO e o ambiente de execução; o cliente cuida só da aplicação e dos dados. **(B)** subiu um degrau a mais do que o caso permite. Reincidência: você marcou PaaS nesta mesma questão no TEC. Fonte: `MATERIAS/P2 - Fluência de Dados BD.md:1113` · TEC 102392047 Q23 (FGV TCE-PA 2024, adaptada). [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]] |
