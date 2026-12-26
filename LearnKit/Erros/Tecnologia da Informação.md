# Erros · Tecnologia da Informação

Gerado por `python3 PY/learnkit-erros.py` em 26/12/2026: erros ainda errando, sem retreino do `Erradas/Banco`. **Não edite à mão**: regerar sobrescreve (as linhas de id do LearnKit são mantidas). As letras (A)–(E) são as da questão original, para a explicação fazer sentido mesmo com as alternativas embaralhadas.

^learnkit-143768036
T | 06/11 · Firewall bridge = transparente: move quadros (camada 2) sem endereço IP |
MCQ | O firewall do tipo bridge, também conhecido como |
A | (B) firewall transparente, é capaz de inspecionar, filtrar e mover quadros de rede entre interfaces. |
O | (A) NAT firewall, é capaz de inspecionar, filtrar e mover pacotes de rede entre interfaces. |
O | (C) IP firewall, é capaz de inspecionar, filtrar e mover pacotes de rede entre interfaces. |
O | (D) firewall de transporte, é capaz de inspecionar, filtrar e mover pacotes de rede entre interfaces. |
O | (E) firewall de aplicação, é capaz de inspecionar, filtrar e mover dados da aplicação. |
I | Você marcou D; gabarito B. O firewall do tipo bridge é o **firewall transparente**: fica entre interfaces como uma ponte, sem IP próprio, e inspeciona, filtra e move quadros de rede (enlace). **(A)**, **(C)** e **(D)** falam de **pacotes** (camada 3) e dão nomes de outros tipos. **(E)** é o firewall de aplicação. Fonte: comentário do TEC. |

T | 06/11 · UTM protege a rede inteira; WAF só aplicações web; DMZ isola interna e externa |
MCQ | Em uma reunião relativa a segurança da informação, uma Analista do Tribunal Regional do Trabalho foi solicitada a apresentar as diferenças entre os sistemas de proteção UTM WAF, e explicar como esses só relacionam com uma DMZ. A Analista afirmou, corretamente, que o UTM |
A | (D) é voltado para a proteção de toda a rede, incluindo funções de firewall, antivírus e IDS/IPS, enquanto o WAF se concentra exclusivamente em proteger aplicativos web. A DMZ atua como uma camada adicional de isolamento entre a rede interna e a externa. |
O | (A) oferece proteção exclusiva para o tráfego de entrada, enquanto o WAF se concentra no tráfego de saída. A DMZ age como um proxy reverso para inspecionar todo o trafego antes que este alcance a rede interna. |
O | (B) e o WAF agem de forma conjunta e centralizada, oferecendo recursos como antivírus, filtragem de conteúdo, filtragem de e-mail, antispam etc., enquanto a DMZ fornece segregação entre redes internas e externas. |
O | (C) é projetado para proteger apenas a camada de aplicação das ameaças da web, enquanto o WAF abrange todas as ameaças de rede. Havendo esses sistemas de segurança implantados, a DMZ ficaria como uma proteção redundante. |
O | (E) e o WAF oferecem mecanismos de proteção à rede interna contra ameaças internas, enquanto a DMZ lida principalmente com a filtragem de tráfego externo não autorizado, devendo ser utilizados em conjunto. |
I | Você marcou A; gabarito D. O UTM reúne firewall, antivírus e IDS/IPS para a **rede toda**; o **WAF** protege exclusivamente aplicações web (camada 7). A **DMZ** é camada extra de isolamento entre rede interna e externa. **(A)** inventa entrada × saída e põe a DMZ como proxy reverso. **(B)** junta UTM e WAF numa coisa só. **(C)** inverte os papéis. **(E)** "ameaças internas" não é o foco de nenhum dos dois. Fonte: (sem fonte confirmada no cofre; gabarito do TEC, sem comentário publicado). |

^learnkit-174663361
T | 10/11 13:13 · áreas de foco não são os domínios: nuvem, privacidade e DevOps, em número ilimitado |
MCQ | Sobre as áreas de foco do COBIT 2019, é correto afirmar: |
A | (D) Computação em nuvem, privacidade e DevOps são exemplos, e cada uma pode ser tratada por um conjunto de objetivos de governança e gestão e seus componentes. |
O | (A) São exatamente cinco e coincidem com os domínios EDM, APO, BAI, DSS e MEA. |
O | (B) Restringem-se a temas de segurança cibernética. |
O | (C) Seu número é fixado em 40, um para cada objetivo de governança e gestão. |
O | (E) Substituem os fatores de projeto na personalização do sistema de governança. |
I | Você marcou A (chute); gabarito D. Causa: chute. Área de foco é um tema de governança (PMEs, segurança cibernética, transformação digital, nuvem, privacidade, DevOps) que se trata com um conjunto de objetivos e componentes. Não é domínio: os domínios são 5 e fixos (EDM, APO, BAI, DSS, MEA); as áreas de foco são em número virtualmente ilimitado, e é isso que torna o COBIT aberto. Fonte: cofre `MATERIAS/P2 - Tecnologia da Informação.md:1475` (Estratégia, "TI para SEFAZ-RS", aula 14, COBIT 2019, p. 15-27; sem texto oficial da ISACA no cofre). [[P2 - Tecnologia da Informação#Componentes, áreas de foco e fatores de projeto]] |

^learnkit-388453945
T | 10/11 16:58 · abordagem de desenvolvimento e ciclo de vida trata de abordagem, cadência e fases (não de métricas) |
MCQ | O domínio de desempenho da abordagem de desenvolvimento e do ciclo de vida trata de |
A | (D) abordagem (preditiva, adaptativa ou híbrida), cadência das entregas e fases do projeto. |
O | (A) estimativas, orçamento e reservas de contingência. |
O | (B) métricas, linhas de base e indicadores de desempenho. |
O | (C) cultura e ambiente para uma equipe de alto desempenho. |
O | (E) escopo, requisitos e custo da qualidade. |
I | Você marcou B (chute); gabarito D. Causa: chute. O domínio diz como o projeto vai ser tocado: a abordagem (preditiva, adaptativa ou híbrida), a cadência das entregas (única, múltiplas, periódicas, contínua) e as fases. Métricas e linhas de base (B) são do domínio da medição; estimativas e reservas (A), do planejamento; cultura (C), da equipe; escopo e qualidade (E), da entrega. Fonte: cofre `MATERIAS/P2 - Tecnologia da Informação.md:1159-1175` (Estratégia, "TI para SEFAZ-RS", aula 12, PMBOK 7, p. 90-124; sem texto oficial do PMI no cofre). [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] |

^learnkit-835919313
T | 10/11 16:58 · comparar com a linha de base é do domínio da medição |
MCQ | No PMBOK 7ª edição, comparar o desempenho com as linhas de base de escopo, cronograma e custo, para mensurar e controlar a execução, é trabalho do domínio de |
A | (C) medição. |
O | (A) partes interessadas. |
O | (B) equipe. |
O | (D) abordagem de desenvolvimento e ciclo de vida. |
O | (E) trabalho do projeto. |
I | Você marcou D; gabarito C. Quem avalia o desempenho e age para mantê-lo é a medição: métricas, linha de base, painel de controle e KPIs *leading* e *lagging*. A linha de base é a referência contra a qual se compara o realizado. O ciclo de vida (D) escolhe a abordagem e a cadência; não mede. Fonte: cofre `MATERIAS/P2 - Tecnologia da Informação.md:1159-1175` (Estratégia, "TI para SEFAZ-RS", aula 12, PMBOK 7, p. 90-124; sem texto oficial do PMI no cofre). [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] |

T | 10/11 17:07 · medição e incerteza são domínios; stewardship e liderança são princípios |
MCQ | São dois dos doze princípios do gerenciamento de projetos no PMBOK 7ª edição: |
A | (C) ser um administrador diligente, respeitoso e atencioso (stewardship) e demonstrar comportamentos de liderança. |
O | (A) planejamento e entrega. |
O | (B) equipe e ciclo de vida. |
O | (D) medição e incerteza. |
O | (E) trabalho do projeto e medição. |
I | Você marcou D; gabarito C. Princípio é conduta, uma frase no imperativo ("seja um administrador diligente", "demonstre liderança", "navegue pela complexidade"). Domínio é área de foco, um substantivo (medição, incerteza, planejamento, entrega, equipe). Todas as alternativas erradas listam só domínios. O risco tem os dois lados: "otimize as respostas aos riscos" é princípio; "incerteza" é domínio. Fonte: cofre `MATERIAS/P2 - Tecnologia da Informação.md:1131-1175` (Estratégia, "TI para SEFAZ-RS", aula 12, PMBOK 7, p. 34 e 84-128; sem texto oficial do PMI no cofre). [[P2 - Tecnologia da Informação#Valores e os 12 princípios]] |

^learnkit-699106853
T | 13/11 14:35 · utilidade é o que o serviço faz (propósito); garantia, como funciona (uso) |
MCQ | Sobre utilidade e garantia na ITIL 4, está correto afirmar: |
A | (B) Utilidade resume "o que o serviço faz" e indica se ele é adequado ao propósito. |
O | (A) Utilidade é a adequação ao uso; garantia, a adequação ao propósito. |
O | (C) Garantia resume "o que o serviço faz" e consiste em remover restrições do consumidor. |
O | (D) Disponibilidade, capacidade e segurança são aspectos da utilidade do serviço. |
O | (E) Garantia é a funcionalidade oferecida para atender a uma necessidade em particular. |
I | Você marcou A (chute); gabarito B. Causa: chute. Utilidade é a funcionalidade: o que o serviço faz, e por ela se vê se ele é adequado ao propósito (serve para quê). Garantia é como o serviço funciona (disponibilidade, capacidade, segurança, continuidade), e por ela se vê se ele é adequado ao uso. A alternativa A inverte os dois pares. Fonte: cofre `MATERIAS/P2 - Tecnologia da Informação.md:1254-1258` · `.vault-meta/pdf-md/13. ITIL 4.md:283-295` (Estratégia, "TI para SEFAZ-RS", aula 13, p. 6). [[P2 - Tecnologia da Informação#Conceitos-chave de gerenciamento de serviços]] |

T | 13/11 17:50 · princípio vem no imperativo (conduta); Planejamento, Medição e Entrega são domínios (reincidente de 10/11) |
MCQ | No Guia PMBOK 7ª edição, contém **apenas princípios** de gerenciamento de projetos: |
A | (C) Navegue pela complexidade; Otimize as respostas aos riscos; Demonstre comportamentos de liderança. |
O | (A) Partes interessadas; Equipe; Incerteza. |
O | (B) Planejamento; Medição; Entrega. |
O | (D) Abordagem de desenvolvimento e ciclo de vida; Trabalho do projeto; Medição. |
O | (E) Equidade; Responsabilidade; Respeito; Honestidade. |
I | Você marcou B; gabarito C. Princípio é conduta: frase no imperativo ("navegue", "otimize", "demonstre"). Domínio é área de foco: substantivo ("Planejamento", "Medição", "Entrega"). A, B e D só têm domínios (os oito da PEPA que ENTREGOU uma MEDIDA INCERTA); E são os quatro valores (ERRHO), que não são princípios. Fonte: cofre `MATERIAS/P2 - Tecnologia da Informação.md:1134-1155, 1161` · `.vault-meta/pdf-md/12. PMBOK 7.md:378`. [[P2 - Tecnologia da Informação#Valores e os 12 princípios]] |

^learnkit-116434026
T | 27/11 14:58 · SVS contém a CVS e as práticas, não o inverso |
MCQ | Considere as afirmações sobre o Sistema de Valor de Serviço (SVS) da ITIL 4:
I. O SVS tem entre seus componentes a cadeia de valor de serviço e as práticas de gerenciamento.
II. A cadeia de valor de serviço é composta pelas práticas de gerenciamento e pelo próprio SVS.
III. As entradas do SVS são a oportunidade e a demanda, e a sua saída é o valor.
Está **correto** o que se afirma em |
A | (A) I e III, apenas. |
O | (B) I, apenas. |
O | (C) II e III, apenas. |
O | (D) I e II, apenas. |
O | (E) I, II e III. |
I | Você marcou C; gabarito A. Causa: chute. O SVS é o sistema inteiro. Dentro dele ficam princípios orientadores, governança, cadeia de valor de serviço, práticas e melhoria contínua. A CVS tem 6 atividades (engajar, planejar, projeto e transição, obter/construir, entregar e suportar, melhorar). Ela não é "composta pelas práticas e pelo SVS". A intuição de que a cadeia de valor é a mais abrangente estava invertida. Quem abrange tudo é o SVS, que tem entradas (oportunidade e demanda) e saída (valor). A alternativa C erra ao tornar o item II verdadeiro. Fonte: MATERIAS/P2 - Tecnologia da Informação.md:1338. [[P2 - Tecnologia da Informação#Sistema de Valor de Serviço (SVS)]] |

^learnkit-868811710
T | 27/11 14:58 · dado do usuário sem validação é Injection |
MCQ | Num teste de segurança do portal do contribuinte, verificou-se que o campo de busca por inscrição estadual enviava o texto digitado direto para a consulta ao banco de dados, sem nenhuma validação. Com isso, o testador conseguiu alterar o comando executado no banco. Na classificação de riscos da OWASP, essa falha corresponde a |
A | (D) Injection, caracterizada por usar dados inseridos pelo usuário sem validação, como no SQL Injection. |
O | (A) Broken Access Control, caracterizada por permitir ações que exigem login sem que o login tenha sido feito. |
O | (B) Identification and Authentication Failures, caracterizada por permitir ataques de força bruta. |
O | (C) Cryptographic Failures, caracterizada por transmitir dados sensíveis, como senhas, em claro. |
O | (E) Broken Access Control, caracterizada por usar dados inseridos pelo usuário sem validação. |
I | Você marcou A; gabarito D. Na lista da OWASP do cofre, cada categoria tem uma marca. Injection é usar dados inseridos pelo usuário sem validação (SQL e Command Injection). Broken Access Control é permitir ações que exigem login sem login. O caso traz um texto digitado indo direto ao banco, então é Injection. A alternativa A descreve certo o Broken Access Control, mas ele não é o que o caso mostra. Fonte: MATERIAS/P2 - Tecnologia da Informação.md:1082. [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]] |

^learnkit-289265354
T | 27/11 14:58 · utilidade = o que faz; garantia = como funciona |
MCQ | Uma Secretaria da Fazenda contrata um serviço de emissão de nota fiscal eletrônica com três requisitos: (1) calcular automaticamente o imposto destacado na nota; (2) ficar disponível 99,9% do mês; (3) suportar os picos de acesso dos últimos dias do mês sem lentidão. À luz dos conceitos de utilidade e garantia da ITIL 4, está **correto** afirmar: |
A | (B) O cálculo automático do imposto é utilidade, e o suporte aos picos de acesso é garantia, ligada à adequação ao uso. |
O | (A) O cálculo automático do imposto é garantia, porque expressa a adequação do serviço ao uso pelo consumidor. |
O | (C) A disponibilidade de 99,9% é utilidade, porque descreve o que o serviço faz pelo consumidor. |
O | (D) O suporte aos picos de acesso é utilidade, porque representa a adequação do serviço ao seu propósito. |
O | (E) Disponibilidade e capacidade são utilidade, e a garantia se limita aos requisitos de segurança e continuidade. |
I | Você marcou D; gabarito B. Causa: chute. Utilidade é o que o serviço faz e se adequa ao propósito. Garantia é como o serviço funciona e se adequa ao uso: disponibilidade, capacidade, segurança e continuidade. Calcular o imposto é função do serviço, então é utilidade. 99,9% de disponibilidade e suporte a picos (capacidade) são garantia. A alternativa D põe capacidade na utilidade. Fonte: MATERIAS/P2 - Tecnologia da Informação.md:1259. [[P2 - Tecnologia da Informação#Conceitos-chave de gerenciamento de serviços]] |

^learnkit-603753567
T | 27/11 14:58 · propriedades são confidencialidade, integridade e disponibilidade |
MCQ | Na ISO/IEC 27002:2022, os controles se relacionam, entre outras classificações, com as propriedades de segurança da informação e com os conceitos de segurança cibernética. São propriedades de segurança da informação: |
A | (E) confidencialidade, integridade e disponibilidade. |
O | (A) identificar, proteger, detectar e responder. |
O | (B) organização, pessoal, ambiente físico e tecnologia. |
O | (C) preventividade, detecção e correção. |
O | (D) confidencialidade, integridade e proteção. |
I | Você marcou C; gabarito E. As propriedades de segurança da informação são **confidencialidade, integridade e disponibilidade**. A alternativa C lista os tipos de controle (preventivo, detectivo, corretivo), que é outra classificação. As alternativas A e B também são de outras listas: A é segurança cibernética e B são os temas. Fonte: MATERIAS/P2 - Tecnologia da Informação.md:1066. [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]] |

^learnkit-666839399
T | 27/11 14:58 · controles da 27002 ficam no Anexo da 27001 |
MCQ | Um órgão estadual que implementa um Sistema de Gestão de Segurança da Informação (SGSI) segundo a ISO/IEC 27001 passou a consultar também a ISO/IEC 27002. A relação entre as duas normas está **corretamente** descrita em: |
A | (C) Os controles da ISO/IEC 27002 são referenciados no Anexo da ISO/IEC 27001, para apoio à implementação do SGSI. |
O | (A) A ISO/IEC 27002 substitui a ISO/IEC 27001 como norma que estabelece o SGSI, no apoio à implementação do órgão. |
O | (B) Os controles da ISO/IEC 27001 são referenciados no Anexo da ISO/IEC 27002, para apoio à implementação do SGSI. |
O | (D) Os controles da ISO/IEC 27002 limitam-se aos corretivos, aplicados ao SGSI somente depois da ocorrência do incidente. |
O | (E) A ISO/IEC 27002 trata apenas dos controles tecnológicos, deixando os demais controles do SGSI para a ISO/IEC 27001. |
I | Você marcou B; gabarito C. Causa: chute. A 27001 é a norma que estabelece o SGSI. A 27002 é o guia de controles, e esses controles são referenciados no Anexo da 27001. A alternativa B troca o sentido da relação. A 27002 não substitui a 27001, e ela não trata só de controles tecnológicos: são 4 grupos (organizacionais, pessoas, físicos e tecnológicos). Fonte: MATERIAS/P2 - Tecnologia da Informação.md:1059. [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]] |

^learnkit-411608400
T | 27/11 15:34 · Tipos de controle × propriedades × conceitos cibernéticos |
MCQ | Num treinamento sobre a ISO/IEC 27002:2022, um auditor fiscal anotou três afirmações sobre as listas que a norma associa aos controles:
I. As propriedades de segurança da informação são a confidencialidade, a integridade e a disponibilidade.
II. Preventivo, detectivo e corretivo são as propriedades de segurança da informação às quais cada controle se vincula.
III. Identificar, proteger, detectar e responder são conceitos de segurança cibernética, que formam uma lista à parte das propriedades de segurança da informação.
Está **correto** o que se afirma em |
A | (C) I e III, apenas. |
O | (A) I, apenas. |
O | (B) I e II, apenas. |
O | (D) II e III, apenas. |
O | (E) I, II e III. |
I | Você marcou E; gabarito C. Causa: chute. A norma traz três listas separadas. Tipos de controle: preventivo, detectivo e corretivo. Propriedades de segurança: confidencialidade, integridade e disponibilidade. Conceitos de segurança cibernética: identificar, proteger, detectar e responder. A afirmação II põe a lista de tipos no lugar das propriedades, por isso está errada. Fonte: MATERIAS/P2 - Tecnologia da Informação.md:1061. [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]] |

^learnkit-369091539
T | 27/11 15:34 · Controles da 27002 no Anexo da 27001; 4 grupos, não só tecnológicos |
MCQ | A Receita Estadual decidiu implantar um Sistema de Gestão de Segurança da Informação (SGSI) com base na ISO/IEC 27001 e, para escolher os controles que vai adotar, consultará também a ISO/IEC 27002. Sobre a relação entre essas normas, assinale a alternativa **correta**. |
A | (A) Os controles da ISO/IEC 27002 são referenciados no Anexo da ISO/IEC 27001 para apoiar a implementação do SGSI. |
O | (B) Os controles da ISO/IEC 27001 são referenciados no Anexo da ISO/IEC 27002 para apoiar a implementação do SGSI. |
O | (C) Os controles da ISO/IEC 27002 são referenciados no Anexo da ISO/IEC 27005, que substitui a 27001 como modelo de SGSI. |
O | (D) Os controles da ISO/IEC 27002 substituem a ISO/IEC 27001 na implementação do SGSI e dispensam o Anexo desta. |
O | (E) Os controles da ISO/IEC 27002 são referenciados no Anexo da ISO/IEC 27001, mas abrangem só controles tecnológicos. |
I | Você marcou E; gabarito A. Os controles da ISO 27002 são referenciados no Anexo da ISO 27001 para apoiar o SGSI. A 27002 tem quatro grupos: organizacionais, de pessoal, físicos e tecnológicos. A alternativa E começa certa, mas "só controles tecnológicos" é falso. Fonte: MATERIAS/P2 - Tecnologia da Informação.md:1059. [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]] |

^learnkit-934078119
T | 29/11 19:14 · preditivo/adaptativo/híbrido e cadência de entrega são do domínio Abordagem e ciclo de vida |
MCQ | O domínio que trata de escolher entre o modelo preditivo, o adaptativo ou o híbrido, e de definir se haverá entrega única, múltiplas entregas ou entrega contínua, é o domínio de: |
A | (E) Abordagem de desenvolvimento e ciclo de vida. |
O | (A) Planejamento. |
O | (B) Entrega. |
O | (C) Trabalho do projeto. |
O | (D) Medição. |
I | Você marcou C; gabarito E. Causa: chute. O domínio Abordagem de desenvolvimento e ciclo de vida cuida de abordagem, cadência e fases: escolhe entre preditiva, adaptativa ou híbrida e define a cadência (entrega única, múltiplas, periódicas ou contínua). O Trabalho do projeto, marcado, trata de processos, recursos físicos, aquisições e aprendizado (lean, retrospectivas, lições aprendidas). Fonte: MATERIAS/P2 - Tecnologia da Informação.md:1168. [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] |

^learnkit-626157066
T | 30/11 19:14 · abordagem de desenvolvimento define abordagem, cadência e fases; medição trata de métricas |
MCQ | No PMBOK 7ª edição, assinale a alternativa que define **corretamente** o objeto do domínio de desempenho **Abordagem de desenvolvimento e ciclo de vida**. |
A | (D) Definição da abordagem (preditiva, adaptativa ou híbrida), da cadência de entregas e das fases do projeto. |
O | (A) Organização e coordenação iniciais e contínuas, abrangendo estimativas, cronograma, orçamento com reservas e mudanças. |
O | (B) Avaliação do desempenho do projeto e adoção de ações corretivas com base em métricas, linhas de base e painéis de controle. |
O | (C) Processos, gerenciamento de recursos físicos, aquisições, lições aprendidas e balanceamento das restrições do projeto. |
O | (E) Escopo e qualidade esperados, envolvendo requisitos, estrutura analítica do projeto (EAP) e definição de pronto. |
I | Você marcou B; gabarito D. Causa: chute. O domínio **Abordagem de desenvolvimento e ciclo de vida** trata de abordagem (preditiva, adaptativa ou híbrida), cadência de entregas e fases do projeto. **(B)** descreve o domínio da **Medição** (métricas, linhas de base e painéis de controle). (A) é Planejamento; (C) é Trabalho do projeto; (E) é Entrega. Fonte: `MATERIAS/P2 - Tecnologia da Informação.md:1168-1172`. [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] |

^learnkit-235278456
T | 01/12 05:17 · domínio abordagem de desenvolvimento e ciclo de vida |
MCQ | A respeito do domínio de desempenho **abordagem de desenvolvimento e ciclo de vida** do PMBOK 7, assinale a alternativa **incorreta**. |
A | (D) Define as métricas e as linhas de base usadas para avaliar o desempenho do projeto. |
O | (A) Define a abordagem do projeto, que pode ser preditiva, adaptativa ou híbrida. |
O | (B) Define a cadência de entrega, que pode ser única, múltipla, periódica ou contínua. |
O | (C) Organiza o projeto em fases, que podem ser sequenciais ou superpostas. |
O | (E) Relaciona a escolha da abordagem ao grau de incerteza e de volatilidade dos requisitos. |
I | Você marcou A; gabarito D. O domínio trata da abordagem (preditiva, adaptativa, híbrida), da cadência de entrega e das fases do ciclo de vida. Métricas e linhas de base são do domínio Medição — a **(D)** é a afirmação **incorreta**. Você marcou **(A)**, que é uma afirmação correta: o comando pedia a incorreta. Fonte: `MATERIAS/P2 - Tecnologia da Informação.md:1168` (Medição: `:1172`). [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] |

T | 04/12 21:50 · diferencial copia tudo desde o último completo |
MCQ | Uma Sefaz faz backup completo no domingo e diferencial de segunda a sábado. O diferencial de quarta copia |
A | (C) tudo o que mudou desde o backup completo de domingo. |
O | (A) só o que mudou desde o diferencial de terça. |
O | (B) todos os dados, alterados ou não. |
O | (D) só o que mudou na própria quarta. |
O | (E) apenas os arquivos marcados pelo incremental anterior. |
I | Causa: não sabia. O diferencial não marca as flags dos arquivos copiados, então não reconhece os diferenciais anteriores e copia tudo o que mudou desde o último backup completo (segunda, terça e quarta). **(A)** e **(D)** descrevem o incremental, que parte do backup anterior de qualquer tipo; **(B)** é o completo. Questão deixada em branco. Fonte: `MATERIAS/P2 - Tecnologia da Informação.md:343`. [[P2 - Tecnologia da Informação#BACKUP]] |

^learnkit-610433936
T | 04/12 21:50 · cold site é inativo e tem pequeno intervalo de indisponibilidade |
MCQ | Num **cold site**, em comparação com o hot site, |
A | (A) há um pequeno intervalo de indisponibilidade: o tempo de "ligar" o ambiente inativo. |
O | (B) os dois datacenters operam ativamente e compartilham recursos. |
O | (C) não há indisponibilidade alguma na falha. |
O | (D) a manutenção é obrigatória em toda organização. |
O | (E) os testes são dispensados, porque o ambiente já está pronto. |
I | Você marcou C; gabarito A. Causa: não sabia. O cold site é um ambiente preparado, mas inativo: na falha há um pequeno intervalo de indisponibilidade, o tempo de ligá-lo. Quem não tem indisponibilidade é o **hot site**, em que os dois datacenters operam ativamente. **(C)** descreveu o hot site. Fonte: `MATERIAS/P2 - Tecnologia da Informação.md:534-535` · Estratégia, PCN, p. 4-5. [[P2 - Tecnologia da Informação#Gestão de Continuidade de Negócio (PCN)]] |

T | 24/12 00:34 · projeto influencia a estratégia e é influenciado por ela; não é operação |
MCQ | Uma Secretaria de Fazenda conduz projeto de cruzamento de dados sujeito a mudanças de diretriz política e à atuação do controle externo. À luz do **sistema de entrega de valor** do PMBOK 7, é correto afirmar que o projeto |
A | (B) integra um sistema de criação de valor, influenciando a estratégia e a governança e sendo influenciado por elas. |
O | (A) se alinha à estratégia na autorização inicial, e depois disso segue o plano aprovado. |
O | (C) preserva autonomia técnica diante das mudanças da organização, por ser temporário. |
O | (D) deve ser conduzido como operação, dada a natureza contínua dos sistemas fiscais. |
O | (E) deve priorizar a estabilidade do método, para neutralizar interferências externas. |
I | Você marcou D; gabarito B. Causa: não sabia. O projeto é uma peça do sistema de entrega de valor, ao lado de portfólios, programas, produtos e operações: influencia a estratégia e é influenciado por ela. **(D)** confunde projeto com operação. O sistema fiscal entregue pode ser contínuo, mas o projeto que o cria é temporário, com início e fim. Fonte: `MATERIAS/P2 - Tecnologia da Informação.md:1329` e `:1333` · Questoes/Pontos (2026-11-15 TECNOLOGIA DA INFORMAÇÃO, Q14). [[P2 - Tecnologia da Informação#O que mudou no PMBOK 7]] |

T | 24/12 00:34 · abordagem, cadência e fases são do domínio abordagem de desenvolvimento e ciclo de vida |
MCQ | A equipe de um projeto decide que o escopo dos módulos legais será fixado no início, que os painéis serão construídos em iterações e que haverá entregas múltiplas, distribuídas em quatro fases. Essas decisões pertencem ao **domínio de desempenho** |
A | (A) abordagem de desenvolvimento e ciclo de vida. |
O | (B) planejamento. |
O | (C) entrega. |
O | (D) trabalho do projeto. |
O | (E) medição. |
I | Você marcou B; gabarito A. Causa: não sabia. O domínio abordagem de desenvolvimento e ciclo de vida define abordagem, cadência e fases. No caso: escopo fixo mais iterações é abordagem híbrida, entregas múltiplas é cadência, quatro fases é ciclo de vida. **(B)** Planejamento cuida de estimativas, cronograma, orçamento, comunicação e aquisições. Fonte: `MATERIAS/P2 - Tecnologia da Informação.md:1381-1382` · PDF (TI para SEFAZ-RS, aula 12, p. 90-109). [[P2 - Tecnologia da Informação#Os 8 domínios de desempenho]] |

T | 24/12 00:34 · restaurar pelo diferencial exige o completo e o último diferencial |
MCQ | Um órgão faz backup completo no domingo e outro backup por dia, de segunda a sábado, sempre às 23h. O servidor Alfa usa o diferencial nos dias úteis; o servidor Beta, o incremental. Na quinta-feira, às 10h, os dois perdem todos os dados. Para restaurá-los até o último backup, é **correto** afirmar que serão necessários |
A | (D) em Alfa, o completo e o de quarta; em Beta, o completo e os de segunda, terça e quarta. |
O | (A) em Alfa, o completo e os de segunda, terça e quarta; em Beta, o completo e o de quarta. |
O | (B) em Alfa, apenas o de quarta; em Beta, o completo e os de segunda, terça e quarta. |
O | (C) em Alfa e em Beta, o completo e os de segunda, terça e quarta. |
O | (E) em Alfa e em Beta, o completo e o de quarta. |
I | Você marcou B; gabarito D. Causa: não sabia. O diferencial guarda só o que mudou desde o último completo. O de quarta reúne as mudanças de segunda a quarta, mas não contém a base de domingo. Por isso a restauração pede o completo e o último diferencial. **(B)** esquece o completo em Alfa; a parte de Beta estava certa. Fonte: `MATERIAS/P2 - Tecnologia da Informação.md:479`. [[P2 - Tecnologia da Informação#BACKUP]] |
