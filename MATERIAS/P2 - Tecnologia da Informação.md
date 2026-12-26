---
disciplina: Tecnologia da Informação
bloco: Fluência de Dados
revisado:
prova: I
peso: 1
pontos: 10
pontos_2023: 10
origem: BA 2019
prioridade: importante
pontos_rs: 30
peso_rs: 3
prioridade_rs: importante
prova_rs: II
foco: RFB 2023 (FGV) · desde 2026-12-05
cssclasses:
  - estudo
---

# Tecnologia da Informação

> **Edital RFB 2026 (FGV): Fluência em Dados tem 10 questões · peso 1 · 10 pontos (Módulo I)**
> A disciplina está dividida em [[P2 - Fluência de Dados BD]], [[P2 - Fluência de Dados CD]] e [[P2 - Tecnologia da Informação]].

## Percentual de cobrança (VINTEUM Fiscal 4.0)

*Fonte: Guia de Estudo Regular Fiscal 4.0 (VINTEUM) — bancas FCC, FGV e CEBRASPE. Disciplina "Tecnologia da Informação" no guia atual.*

> [!warning]- O checklist abaixo não é essa disciplina
> Os tópicos marcados com `- [ ]` mais abaixo (Hardware, Pacote de escritório, Internet, NF-e/SPED...) são o conteúdo antigo de "Noções de Informática" (âncora BA 2019). A tabela abaixo é o currículo atual de "Tecnologia da Informação" na VINTEUM 4.0 (governança de TI, metodologias, ITIL, PMBOK, COBIT, segurança) — praticamente não se sobrepõe ao checklist antigo. Os dois convivem nesta nota só porque você pediu para renomear a disciplina; avaliar se vale separar o checklist de tópicos fica pra depois.

| Tópico | % |
| --- | --- |
| Metodologias de Desenvolvimento Ágeis | 13,9% |
| Gestão de Projetos (PMBOK) | 13,7% |
| ITIL | 10,2% |
| Gerenciamento de Processos de Negócio (BPM/BPMN) | 9,4% |
| COBIT | 9,0% |
| Criptografia (Segurança da Informação) | 8,8% |
| Gestão da Segurança da Informação | 7,8% |
| Gestão por Processos (PETI, SWOT, PDCA e BSC) | 7,6% |
| Planejamento Estratégico de TI | 3,9% |
| Conceitos de Governança de TI | 3,5% |

## Checklist por importância (VINTEUM)

- [ ] Metodologias de Desenvolvimento Ágeis [dom:: 0] [peso:: 13.9]
- [ ] Gestão de Projetos (PMBOK) [dom:: 0] [peso:: 13.7]
- [ ] ITIL [dom:: 2] [peso:: 10.2]
- [ ] Gerenciamento de Processos de Negócio (BPM/BPMN) [dom:: 3] [peso:: 9.4]
- [ ] COBIT [dom:: 3] [peso:: 9.0]
- [ ] Criptografia (Segurança da Informação) [dom:: 0] [peso:: 8.8]
- [ ] Gestão da Segurança da Informação [dom:: 4] [peso:: 7.8]
- [ ] Gestão por Processos (PETI, SWOT, PDCA e BSC) [dom:: 0] [peso:: 7.6]
- [ ] Planejamento Estratégico de TI [dom:: 4] [peso:: 3.9]
- [ ] Conceitos de Governança de TI [dom:: 4] [peso:: 3.5]

---

> [!info]- Como preencher
> Cada `- [ ]` é um tópico. Ajuste `[dom:: N]` de 0 a 5 ao estudar; acrescente `[rev:: AAAA-MM-DD]` para
> o painel te cobrar. Escreva o conteúdo logo abaixo do cabeçalho do tópico, no formato que quiser.

### Segurança da informação; malwares; backup
- [x] status [dom:: 1] [peso:: 3] [prova:: 1] ✅ 2026-09-18

#### 1. Resumo Teórico 
- [x] status [dom:: 2] [peso:: 3] [prova:: 1] ✅ 2026-09-18

A Segurança da Informação (SI) é um conjunto de práticas, políticas, procedimentos e controles que visam proteger os ativos de informação de uma organização contra diversas ameaças. O objetivo é garantir a continuidade dos negócios, minimizar os riscos e maximizar o retorno sobre os investimentos e as oportunidades.

A literatura fala na "trindade" **CID** (<mark class="prova" style="background:rgba(0,170,170,0.28)">confidencialidade, integridade, disponibilidade</mark>). Se um dos princípios é desrespeitado, houve incidente de segurança. <mark>Não existe hierarquia entre os princípios</mark>, embora a figura usual seja uma pirâmide. *(Estratégia, Segurança da Informação, p. 5)*

> [!quote]- Texto literal (revogado): Decreto 9.637/2018, antiga Política Nacional de Segurança da Informação, revogado pelo Decreto 12.572/2025, como citado no PDF (Estratégia, Segurança da Informação, p. 5)
> "Assegurar a disponibilidade, integridade, a confidencialidade e a autenticidade da informação a nível nacional. Para os fins do disposto neste Decreto, a segurança da informação abrange: I – <mark>a segurança cibernética; II – a defesa cibernética</mark>; III – a segurança física e a proteção de dados organizacionais; e IV – as ações destinadas a assegurar a disponibilidade, a integridade, a confidencialidade e a autenticidade da informação".

> [!example]- Prova anterior: FCC 2026 · ISS Manaus (Específicos) · Q18 (gab. D · preliminar)
> **Trecho usado:** "A literatura fala na "trindade" CID (confidencialidade, integridade, disponibilidade). Se um dos princípios é desrespeitado, houve incidente de segurança. Não existe hierarquia entre os princípios,…"
> **Como cobrou:** conceito — três incidentes; a certa é "(D) confidencialidade; disponibilidade; integridade"
> **Lastro:** PDF p. 7 · [[FCC 2026 - ISS Manaus - AFTM (Específicos)#Q18]]

> [!warning]- Pendência do texto literal
> O PDF junta numa só citação o objetivo da PNSI e o rol do que a segurança da informação abrange, <mark>sem indicar os artigos</mark>. Antes de citar número de artigo, usar o Decreto 12.572/2025, arts. 1º e 2º: o Decreto 9.637/2018 foi revogado.

##### Conceitos Fundamentais
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-18

- Ativo de Informação: Qualquer informação ou recurso <mark style="background:#fff88f">que tenha valor para a organização</mark> (dados, hardware, software, pessoas, imagem da empresa, etc.).
- Ameaça: Qualquer evento ou ação <mark style="background:#fff88f">potencial que possa causar dano</mark> aos ativos de informação (ex: malware, desastres naturais, erro humano, ataque intencional).
- Vulnerabilidade: Uma fraqueza em um ativo ou controle que pode ser explorada por uma ou mais ameaças.
- Risco: A probabilidade de uma ameaça explorar uma vulnerabilidade e o impacto resultante para a organização.
- Impacto: O prejuízo ou consequência resultante da materialização de um risco.

**Terminologia completa** *(Estratégia, Segurança da Informação, p. 8-10)*

| Termo | Definição |
| --- | --- |
| **Ativo** | qualquer coisa de valor para a instituição: informações, pessoas, serviços, software, hardware, documentos físicos |
| **Agente** | fonte produtora de um evento que pode ter efeito adverso sobre um ativo (funcionário, meio ambiente, hacker) |
| **Vulnerabilidade** | fragilidade presente ou associada a ativos que, explorada por ameaças, leva a incidentes |
| **Ameaça** | agente externo que, aproveitando vulnerabilidades, pode quebrar a confidencialidade, a integridade ou a disponibilidade |
| **Ataque** | evento decorrente da exploração de uma vulnerabilidade por uma ameaça, para obter, alterar, destruir ou revelar informações sem autorização |
| **Evento** | ocorrência identificada que indica possível violação da política de segurança, falha de controles ou situação desconhecida relevante |
| **Incidente** | fato decorrente de um ataque bem-sucedido, com consequências negativas |
| **Impacto** | abrangência dos danos causados por um incidente sobre processos de negócio |
| **Risco** | probabilidade potencial de concretização de um evento que possa causar danos a ativos |

⚠️ Ameaça é **dano potencial** (ocorrendo o incidente, pode haver dano ou não); risco trata da **concretização** de ameaças. *(p. 9-10)*

⚠️ Na SEFAZ-RS (FUNDATEC 2014, Técnico Tributário), "a possibilidade de uma ameaça explorar vulnerabilidades de um ativo, prejudicando a organização" era **risco**, contra os distratores impacto, incidente, evento e criticidade. *(p. 110)*

> [!tip]- Lupa: ameaça × vulnerabilidade × risco × incidente
> **A ideia:** imagine uma porta. O exemplo do carro é do PDF (p. 10).
>
> | Conceito | Na porta | No carro novo (o ativo) |
> | --- | --- | --- |
> | Vulnerabilidade | a porta mal trancada | estacionar longe sem alarme |
> | Agente | – | os assaltantes da região |
> | Ameaça | quem pode entrar por ela | o furto |
> | Risco | a chance de isso acontecer e causar dano | a chance de furto |
> | Ataque | a tentativa | o assalto anunciado |
> | Incidente | <mark style="background:#fff88f">o ataque que deu certo</mark> | – |
> | Impacto | o tamanho do estrago | ficar sem o carro |
>
> **Erro clássico:** chamar de "impacto" ou de "incidente" a **possibilidade** de a ameaça explorar a vulnerabilidade. <mark style="background:rgba(255,0,0,0.25)">Possibilidade é risco</mark> (FUNDATEC, SEFAZ-RS 2014).

##### Princípios Básicos (Pilares da Segurança da Informação)
- [x] status [dom:: 2] [peso:: 3] [prova:: 1] ✅ 2026-09-18

Os pilares fundamentais da Segurança da Informação são frequentemente lembrados pelo mnemônico CID (ou CIDA, incluindo Autenticidade):

- **Confidencialidade:** Garante que a informação seja <mark class="prova" style="background:rgba(0,170,170,0.28)">acessível somente por pessoas, entidades ou processos autorizados</mark>. É a proteção contra o acesso não autorizado. Pense em "segredo".
    - _Exemplo:_ Criptografar um e-mail para que apenas o destinatário possa lê-lo.
- **Integridade:** Garante a exatidão, completeza e a <mark style="background:#fff88f">não modificação não autorizada</mark> da informação e dos métodos de processamento. A informação deve ser mantida em seu estado original e confiável. Pense em "originalidade" ou "exatidão".
    - _Exemplo:_ Usar uma função hash para verificar se um arquivo foi alterado durante o download.
- **Disponibilidade:** Garante que os <mark class="prova" style="background:rgba(0,170,170,0.28)">usuários autorizados tenham acesso à informação e aos ativos associados sempre que necessário</mark>. A informação deve estar acessível quando solicitada. Pense em "acesso garantido".
    - _Exemplo:_ Ter servidores redundantes para que um sistema continue funcionando mesmo se um servidor falhar.

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q26 (gab. B · preliminar)
> **Trecho usado:** "acessível somente por pessoas, entidades ou processos autorizados … usuários autorizados tenham acesso à informação e aos ativos associados sempre que necessário"
> **Como cobrou:** troca de termo — sequência de quatro itens V/F (gab. B: V, V, F, F). O item 1 (V) é a confidencialidade: "restringir o acesso à informação às pessoas devidamente autorizadas a conhecê-la". O item 3 (F) põe na integridade a definição da disponibilidade: "A integridade tem por objetivo garantir que a informação esteja disponível aos usuários no exato momento em que for requisitada". O item 2 (rastreabilidade) cai em Outros Atributos Essenciais; o item 4 (controle de acesso × criptografia) a nota não trata.
> **Lastro:** PDF p. 11 · Q26

> [!example]- Prova anterior: FCC 2026 · SEFAZ-MT (FTE, Específicos) · Q40 e Q44 (gab. C e C · preliminar)
> **Trecho usado:** "Integridade: Garante a exatidão, completeza e a não modificação não autorizada da informação e dos métodos de processamento"
> **Q40 (SEFAZ-MT, Específicos) — como cobrou:** conceito — a certa é «(C) o uso de criptografia no tráfego protege a confidencialidade, a validação por hash assegura a integridade dos dados…»
> **Q44 (SEFAZ-MT, Específicos) — como cobrou:** conceito — a certa é «(C) emprega criptografia em repouso e em trânsito…, hash e controle de versões…, certificados digitais… e assinaturas digitais vinculadas a logs imutáveis»
> **Lastro:** Q40: PDF p. 10 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q40]] · Q44: PDF p. 11 · [[FCC 2026 - SEFAZ-MT - Fiscal de Tributos Estaduais (Específicos)#Q44]]

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q53 (gab. A · oficial, definitivo)
> **Trecho usado:** "Disponibilidade: Garante que os usuários autorizados tenham acesso à informação e aos ativos associados sempre que necessário. A informação deve estar acessível quando solicitada. Pense…"
> **Como cobrou:** Pilares da Segurança da Informação (CID + Autenticidade) — Trocar Integridade por Autenticidade ou Confidencialidade; a certa é "(A) 3 – 4 – 1 – 2."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q53]]

##### Outros Atributos Essenciais
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-18

- Autenticidade: Garante que a identidade de um usuário, processo, sistema ou informação <mark style="background:#fff88f">seja aquela que se alega ser</mark>. É a prova da origem ou da identidade.
    - _Exemplo:_ Um login e senha para acessar um sistema.
- Não Repúdio (Irretratabilidade): Garante que uma entidade <mark style="background:#fff88f">não possa negar a autoria</mark> de uma ação ou transação que realizou. Oferece prova da origem e da entrega.
    - _Exemplo:_ Uma assinatura digital em um contrato eletrônico impede que o signatário negue ter assinado.
- Conformidade (Legalidade): Garante que as ações e os controles de segurança estejam <mark style="background:#fff88f">de acordo com as leis, regulamentos, normas</mark> e obrigações contratuais.
- Responsabilização (Accountability): <mark class="prova" style="background:rgba(0,170,170,0.28)">Garante que as ações de uma entidade possam ser rastreadas unicamente até essa entidade. Permite auditoria e identificação de responsáveis.</mark>

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q26 (gab. B · preliminar)
> **Trecho usado:** "Responsabilização (Accountability): Garante que as ações de uma entidade possam ser rastreadas unicamente até essa entidade. Permite auditoria e identificação de responsáveis."
> **Como cobrou:** troca de termo — o item 2 (V) chama de rastreabilidade o que a nota chama de Responsabilização: "A rastreabilidade permite reconstituir a sequência de eventos e identificar os responsáveis pelas ações realizadas sobre a informação". Gab. B: V, V, F, F. A nota traz o nome Responsabilização, mas não o termo "rastreabilidade".
> **Lastro:** PDF p. 11 · Q26

**Complementos** *(Estratégia, Segurança da Informação, p. 11, 15-17)*

- **Confidencialidade ≠ confiabilidade**: confiabilidade é a <mark style="background:rgba(255,0,0,0.25)">resistência do sistema a falhas</mark> e a capacidade de funcionar corretamente ao longo do tempo. A confidencialidade vale em toda a jornada da informação, inclusive no descarte seguro. *(p. 11)*
- **Confidencialidade e integridade são independentes**: o carteiro que lê a carta contra a luz <mark style="background:rgba(255,0,0,0.25)">quebra a confidencialidade, mas não a integridade</mark>. *(p. 12)*
- **Hexagrama Parkeriano** (Donn B. Parker): além de C, I, D e autenticidade, inclui <mark style="background:#fff88f">**posse ou controle**</mark> (quem detém a informação; ex.: celular roubado com dados intactos) e <mark style="background:#fff88f">**utilidade**</mark> (a informação precisa ser útil, em formato legível). *(p. 15)*
- **Dois tipos de autenticação**: de **origem dos dados** (<mark style="background:#fff88f">pode ocorrer sem conexão</mark>) e de **entidade par** (com conexão, garante a identidade das entidades conectadas). *(p. 17)*

⚠️ Na FCC TRF-4 2014, a garantia de que os remetentes ou autores identificados numa comunicação são exatamente os mencionados era **autenticidade**. Na FCC TCE-RS 2014, criptografar para proteger contra acesso não autorizado garante **confidencialidade**, não confiabilidade nem irretratabilidade. *(p. 11-12, 17)*

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 1: princípios)
> - **FGV, SEFAZ-RJ 2011 → permitir que alguns usuários acessem a informação e impedir que outros, não autorizados, a vejam = confidencialidade (gab. C) (p. 139).**
> - FGV, Câmara dos Deputados 2023 → estratégia para preservar a confidencialidade dos dados que trafegam na internet = criptografia; backup e redundância são disponibilidade (gab. E) (p. 98).
> - FGV, TCE-TO 2022 → conferir se o arquivo recebido confere com o transmitido pelo emissor = integridade (gab. A) (p. 100).
> - FGV, TJDFT 2022 → a corretora prova, por registros de auditoria e garantia de identidade, que foi o cliente quem operou = irretratabilidade (não repúdio) (gab. E) (p. 105).
> - FGV, SUS-AM 2014 → certificado digital que impede o autor de recusar a autoria = não repúdio (gab. B) (p. 130).
> - FGV, Senado 2011 → fatores garantidos pela certificação digital: só o titular pode ter feito (não repúdio) e a mensagem não foi alterada (integridade) (gab. B) (p. 139).
> - FGV, Niterói 2015 → na lista de atributos, o que não é atributo básico da segurança = presteza (gab. A) (p. 118).
> - FGV, DPE-RO 2015 → só a III certa: segurança envolve aspectos tecnológicos, físicos e humanos; erradas: confidencialidade é "a dimensão mais importante" e contratação e demissão não afetam a segurança (gab. C) (p. 126).
> - FGV, CGE-MA 2013 → só a I certa (autenticidade); erradas as definições trocadas, como a "confidencialidade" que impede alteração (é integridade) (gab. A) (p. 128).
> - FGV, TJ-AM 2013 → V (integridade: informação correta e não corrompida), V (autenticação: o usuário é quem alega ser), F (aderência à legislação é conformidade, não confidencialidade) (gab. D) (p. 136).

#### 2. Principais Temas Cobrados em Concursos
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-18

Com base na análise de questões de diversas bancas, os seguintes tópicos são frequentemente abordados:

- A Tríade CID (Confidencialidade, Integridade, Disponibilidade): Definição, aplicação em cenários e diferenciação entre eles. É o tema mais central.
- **Identificação de Violações:** Questões que apresentam um incidente (ex: vazamento de dados, alteração de informações, sistema indisponível) e pedem para identificar <mark style="background:#fff88f">qual(is) princípio(s) foi(ram) violado(s)</mark>.
- **Autenticidade e Não Repúdio:** Conceitos, diferenças e mecanismos associados (ex: senhas, tokens, biometria para autenticidade; <mark style="background:#fff88f">assinatura digital para não repúdio</mark>).
- **Mecanismos de Segurança e seus Princípios:**
    - Criptografia: Associada principalmente à Confidencialidade.
    - Funções Hash (Resumo): Associadas principalmente à Integridade.
    - Assinatura Digital: Garante Autenticidade, Integridade e Não Repúdio.
    - Certificados Digitais: Usados para Autenticidade.
    - Firewalls e IDS/IPS: Contribuem para Confidencialidade (controle de acesso) e Disponibilidade (proteção contra ataques).
    - Backups e Planos de Continuidade: Essenciais para a Disponibilidade e recuperação da Integridade.
- **Autenticação Multifator (MFA):** Conceito e importância como camada adicional de segurança para a Autenticidade.
- **Outros Atributos:** Embora menos frequentes que a tríade CID, conceitos como Legalidade/Conformidade e Responsabilização podem aparecer.

**Dica de Ouro: Dominando a Tríade!**

A maioria das questões gira em torno da Tríade CID. Entender profundamente cada pilar e como eles se manifestam em situações práticas é crucial. Por exemplo, se um CPF é alterado indevidamente em um cadastro, houve falha na Integridade. Se dados sigilosos de um processo são acessados por alguém não autorizado, a Confidencialidade foi comprometida. Se um sistema fica fora do ar devido a um ataque, a Disponibilidade foi afetada.

#### 3. Pontos de Atenção e Dificuldades Comuns
- [x] status [dom::2] [peso:: 3] ✅ 2026-09-18

Candidatos frequentemente encontram dificuldades em:

- **Diferenciar sutilmente os pilares da Tríade CID em cenários complexos.**
    - _Exemplo:_ Um dado pode estar <mark style="background:rgba(255,0,0,0.25)">disponível, mas corrompido</mark> (falha na Integridade, não necessariamente na Disponibilidade de acesso ao dado corrompido).
- **Confundir Autenticidade com Não Repúdio.**
    - Autenticidade prova quem você é. Não Repúdio prova que você fez algo e não pode negar.
- **Associar corretamente mecanismos de segurança aos princípios que eles garantem.**
    - _Exemplo:_ Criptografia assimétrica (chaves pública/privada) é fundamental para assinaturas digitais, que por sua vez garantem <mark style="background:#fff88f">Autenticidade, Integridade e Não Repúdio</mark>.
- **Interpretar termos sinônimos:** Irretratabilidade é o mesmo que Não Repúdio.

**Dica de Ouro: Mnemônico CIDA + NR!**

Para memorizar os principais atributos, pense em CIDA + NR:

- **C**onfidencialidade: Só acessa quem pode (segredo).
- **I**ntegridade: Informação correta e completa (exatidão).
- **D**isponibilidade: Acesso garantido quando necessário (sempre ligado).
- **A**utenticidade: É quem diz ser (identidade verdadeira).
- **NR**(Não Repúdio): Não pode negar que fez (prova da ação).

**Dica de Ouro: Integridade vs. Confidencialidade na Prática!**

Imagine um arquivo confidencial. Se alguém não autorizado o acessa, a Confidencialidade é quebrada. Se alguém altera o conteúdo desse arquivo (autorizado ou não, mas sem que a alteração seja legítima/esperada), a Integridade é afetada. Se o arquivo é deletado e não há backup, a Disponibilidade é comprometida.

**Dica de Ouro: O que NÃO é um atributo básico?**

Algumas questões tentam confundir com termos que parecem relacionados, mas não são atributos fundamentais da SI. Por exemplo, "Presteza" ou "Flexibilidade" não são usualmente reconhecidos como atributos básicos da SI no mesmo nível de CIDANR.

**VULNERABILIDADE, AMEAÇA E RISCO**
- Vulnerabilidade: é uma falha ou fraqueza que pode ser explorada por uma ameaça.
- Ameaça: é um <font color="#e36c09">evento</font> ou <font color="#e36c09">ação</font> que pode causar danos, explorando uma vulnerabilidade.
- Risco: é a <font color="#0070c0">probabilidade</font> de uma ameaça se concretizar e causas danos.

##### Controles de Segurança: Físicos × Lógicos
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-27

| Tipo | Exemplos |
| --- | --- |
| **Físicos** | Portas, trancas, paredes, vigilantes, alarmes, catracas, cercas etc. |
| **Lógicos** | Senhas, autenticação, antivírus, firewall, criptografia, biometria, IDS/IPS etc. |

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q31 (gab. B · preliminar) e IBAM 2025 · Mauá · Q17 (gab. C · preliminar)
> **Trecho usado:** "Lógicos | Senhas, autenticação, antivírus, firewall, criptografia, biometria, IDS/IPS etc."
> **Q31 (Guarulhos, 2026) — como cobrou:** conceito — questão de asserção com PORQUE; a II diz que "O firewall atua no controle do tráfego de rede, filtrando os pacotes de dados conforme regras de segurança previamente definidas" (V) e não justifica a I, sobre criptografia simétrica. Gab. B. A nota só lista o firewall entre os controles lógicos; a função de filtrar tráfego por regras não está nela.
> **Q17 (Mauá, 2025) — como cobrou:** conceito — seis itens V/F (gab. C: V, V, V, F, V, V). Dois se ligam ao que a nota tem: "Firewalls atuam no controle do tráfego de dados entre redes…" (V) e "A simples instalação de um antivírus atualizado elimina a necessidade de outras medidas de segurança" (F). Vírus com arquivo hospedeiro, malware como categoria e phishing como engenharia social não têm regra na nota.
> **Lastro:** Q31: PDF p. 12 · Q31 · Q17: PDF p. 3 · Q17

⚠️ **Atenção!** A classificação depende do **recurso protegido** e da **forma de uso** — não é uma etiqueta fixa por tecnologia. Biometria para entrar numa sala atua como controle **físico**; a mesma biometria para acessar um sistema atua como controle **lógico**.

*(Guruja, aba Bizu — Segurança da Informação)*

##### Autenticação: os 3 Fatores e MFA
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-27

**A ideia em uma frase:** autenticar é provar quem você é, e a autenticação forte exige <mark style="background:#fff88f">dois ou mais fatores distintos</mark> entre o que você sabe, tem e é.

| Fator | Exemplos |
| --- | --- |
| **O que você sabe** | Senha, PIN, perguntas de segurança, código. |
| **O que você tem** | Token, smartcard, celular, certificado, aplicativo autenticador. |
| **O que você é** | Biometria: digital, face, íris, voz etc. |

**Autenticação forte (MFA):** usa **dois ou mais fatores distintos** — não basta somar credenciais do mesmo fator.

> [!example]- 🧩 Pegadinha clássica de prova
> SENHA + PIN = **mesmo fator** ❌ (os dois são "o que você sabe")
> SENHA + TOKEN = **fatores distintos** ✅
> CARTÃO + BIOMETRIA = **fatores distintos** ✅

Boas práticas de senha: <mark class="prova" style="background:rgba(0,170,170,0.28)">comprimento e complexidade</mark>, <mark class="prova" style="background:rgba(0,170,170,0.28)">não reutilizar, evitar dados pessoais, usar gerenciador de senhas e MFA</mark>. **TOTP** é baseado em **tempo**; **HOTP**, em **contador**.

*(Guruja, aba Bizu — Segurança da Informação)*

**Identificação × autenticação × autorização** *(Estratégia, Segurança da Informação, p. 63-65, 90)*

| Aspecto | Identificação | Autenticação | Autorização |
| --- | --- | --- | --- |
| Pergunta | "Quem é você?" | "Prove que é você." | "O que você pode fazer?" |
| Exemplo | usuário, matrícula, e-mail | senha, biometria, 2FA | permissão para alterar configurações ou acessar arquivos |
| Momento | primeira etapa | segunda etapa, logo após a identificação | depois da autenticação bem-sucedida |
| Fator de segurança | baixo (só declara a identidade) | médio | alto (limita ações mesmo após autenticar) |

⚠️ Na FCC MP-MA 2013, autorização é "determinar as ações que a entidade pode executar". Os distratores davam à autorização definições de confidencialidade, integridade, irretratabilidade e disponibilidade. *(p. 65)*

**Biometria: taxas de erro** *(p. 93)*: **FPIR** (*false positive identification rate*) mede quantas vezes o sistema identifica um impostor como usuário legítimo; **FNIR** (*false negative identification rate*) mede quantas vezes deixa de identificar corretamente um usuário legítimo.

**Complementos do curso RFB: autenticação** *(Estratégia RFB · Segurança da informação aplicada, p. 103, 108, 112 e 140–141)*

- **Verificação em duas etapas:** depois da senha, um segundo passo. O **código de verificação** gerado por aplicativo autenticador no celular <mark style="background:rgba(255,0,0,0.25)">é diferente do **token gerador de senhas**</mark> (dispositivo físico), do cartão de segurança e do dispositivo confiável (p. 103 e 111).
- O **controle de acesso físico** é a primeira barreira; biometria é procedimento típico dele (p. 108 e 134).
- Biometria por **minúcias** (características de Galton) = reconhecimento da **impressão digital** (p. 112).
- Ordem do acesso a um recurso: **identificação → autenticação → autorização → auditoria**; autenticação = validação do usuário (p. 140–141).

> [!tip]- Lupa: identificação × autenticação × autorização
> **A ideia:** são três portas em sequência.
>
> ```text
> IDENTIFICAÇÃO   dizer quem é
>       │         digitar o CPF no site
>       │         do banco
>       ▼
> AUTENTICAÇÃO    provar que é
>       │         digitar a senha ou o
>       │         código do celular
>       ▼
> AUTORIZAÇÃO     até onde pode ir
>                 consultar o saldo, mas não
>                 aprovar empréstimo
> ```
>
> Exemplo ilustrativo (sem lastro).
>
> **Erro clássico:**
> - Tratar <mark style="background:rgba(255,0,0,0.25)">autorização como sinônimo de autenticação</mark>.
> - Dar à autorização a definição de outro princípio (FCC, MP-MA 2013).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 1: autenticação e controle de acesso)
> - FGV, MP-GO 2022 → aplicativo autenticador instalado no celular = verificação em duas etapas por código de verificação (gab. A) (p. 103).
> - FGV, IBGE 2017 → além da senha, um dispositivo ou método aprovado para liberar o acesso = verificação em duas etapas (gab. C) (p. 111).
> - FGV, ALE-RO 2018 → a primeira barreira de segurança é o controle de acesso físico (gab. B) (p. 108).
> - FGV, DPE-RJ 2014 → procedimento normalmente usado no controle de acesso físico = biometria (gab. C) (p. 134).
> - FGV, SEPOG-RO 2017 → posição das minúcias (características de Galton) = impressão digital (gab. A) (p. 112).
> - FGV, DPE-RJ 2014 → fortalece a senha: letras, números e símbolos do teclado (gab. C) (p. 135).
> - FGV, FIOCRUZ 2010 → ordem dos procedimentos lógicos: identificação, autenticação, autorização e auditoria (gab. B) (p. 140).
> - FGV, FIOCRUZ 2010 → autenticação consiste em validação de usuário (gab. C) (p. 141).

> [!example]- Prova anterior: IBAM 2026 · Guarulhos (Agente de Fiscalização G) · Q17 (gab. D · oficial)
> **Trecho usado:** "Boas práticas de senha: comprimento e complexidade"
> **Como cobrou:** conceito — seis itens V/F (gab. D: F, F, V, V, V, V). O item 3 ("senhas com combinações variadas de caracteres" reduzem riscos de acesso indevido) é o que a nota cobre; login compartilhado, encerramento de sessão e atualização cadastral só se resolvem por inferência.
> **Lastro:** PDF p. 12 · Q17

> [!example]- Prova anterior: IBAM 2026 · Bragança Paulista · Q17 (gab. C · oficial)
> **Trecho usado:** "não reutilizar, evitar dados pessoais, usar gerenciador de senhas e MFA"
> **Como cobrou:** conceito — sequência de nove itens V/F (gab. C: V, V, F, V, F, V, V, V, F). Dois cobrem o que a nota tem: "A utilização de senhas distintas para diferentes serviços reduz o impacto caso uma delas venha a ser comprometida" (V) e "O uso de autenticação em dois fatores pode acrescentar uma camada de proteção… além da senha" (V). Extensão .pdf, nuvem, phishing e sessão em computador compartilhado não estão na nota.
> **Lastro:** Caderno tipo 3, p. 9 · Q17

##### Classificação de Dados
- [ ] status [dom:: 2] [peso:: 3]

A **classificação de dados** identifica, categoriza e rotula informações conforme a sensibilidade, a criticidade e o impacto para a organização, para aplicar controles proporcionais ao risco. Considera critérios de confidencialidade, integridade e disponibilidade e tem dimensão normativa (LGPD, ISO/IEC 27001). *(Estratégia, Segurança da Informação, p. 65-66)*

| Nível | O que é | Exemplos | Controles típicos |
| --- | --- | --- | --- |
| **Público** | destinado à divulgação externa; acesso irrestrito não causa prejuízo | conteúdo institucional, comunicados oficiais | acesso livre, integridade básica, controle de versão, backup simples |
| **Interno** | uso exclusivo da organização; vazamento causa impacto operacional moderado | procedimentos internos, organogramas, manuais | controle de acesso interno, autenticação, política de uso aceitável |
| **Confidencial** | sensível; divulgação causa prejuízo financeiro, legal ou de imagem | dados pessoais, contratos, relatórios financeiros | acesso restrito, criptografia, logs, monitoramento, classificação explícita |
| **Restrito** | altamente sensível; acesso indevido causa dano grave ou irreversível | segredos industriais, chaves criptográficas, dados estratégicos | acesso mínimo necessário, criptografia forte, segregação, auditoria contínua |

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#4 Governança de Dados: papéis, políticas, accountability, stewardship e alinhamento estratégico.|CD: Governança de Dados]]: a classificação é instrumento de governança da informação, com os papéis de dono e de custodiante.
> - [[P2 - Tecnologia da Informação#Conceitos de Governança de TI]]: o "proprietário do ativo" define a classificação e a criticidade dos ativos.

**Complemento do curso RFB: classificação da informação** *(Estratégia RFB · Classificação da informação, p. 3–10)*

- Classificar = categorizar a informação por <mark style="background:#fff88f">**sensibilidade** (dano da divulgação indevida)</mark> e <mark style="background:#fff88f">**criticidade**</mark> (papel nos processos: a indisponibilidade paralisa a operação), para aplicar controles proporcionais e cumprir normas como a LGPD e a ISO/IEC 27001 (p. 3–4).
- A ISO/IEC 27002 não fixa os nomes dos níveis; cada organização define o seu esquema (p. 8).
- ⚠️ **A ordem dos níveis muda conforme a fonte.** No esquema que a FGV cobrou, do mais alto ao mais baixo: <mark>confidencial → restrita → uso interno → pública</mark>; a restrita é o nível **médio**, para grupos restritos de colaboradores (p. 8–10). A tabela acima (e a p. 5 do PDF) põe o restrito ou secreto no topo; o próprio PDF avisa que há abordagens que invertem confidencial e restrita (p. 10, nota 1). Na prova, ancore no que o enunciado descreve.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 4)
> - FGV, TCE-SP 2023 → informações para grupos restritos de colaboradores, com confidencialidade média = restritas (gab. C) (p. 7–8).
> - FGV, Câmara de Salvador 2018 → níveis de classificação: pública, interna, confidencial e restrita; "privada" e "externa" não são níveis (gab. C) (p. 7).


- **Compartilhamento seguro de arquivos, pastas, dashboards e relatórios (`[externa]` — boas práticas SI / ISO 27002; item `16.6` do programa RFB):** antes de compartilhar, verificar a **classificação da informação**; aplicar **<mark style="background:#fff88f">princípio do menor privilégio</mark> (`RBAC`)** e, em ferramentas de BI/dashboards, **segurança em nível de linha (`RLS` — *Row-Level Security*)** para restringir registros por perfil; evitar links públicos irrestritos (preferir autenticação nominal, permissão somente leitura, **prazo de expiração** e proteção contra download/reencaminhamento); usar **criptografia em trânsito e em repouso** e políticas de **DLP (*Data Loss Prevention*)** para bloquear exfiltração de dados sensíveis ou sob sigilo fiscal.
  - Ponte: [[P2 - Fluência de Dados CD#Política de IA da Receita Federal (Portaria RFB 647/2026)]].

#### 4. Estratégias de Resolução de Questões
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-18

- **Identifique Palavras-Chave:**
    - "Acesso não autorizado", "vazamento", "sigilo", "privacidade": Confidencialidade.
    - "Alteração", "modificação", "corrupção", "exatidão", "consistência": Integridade.
    - "Indisponível", "fora do ar", "acesso negado (quando deveria ser permitido)", "continuidade": Disponibilidade.
    - "Identidade", "verificar quem é", "origem": Autenticidade.
    - "Não poder negar", "prova de autoria", "assinatura": Não Repúdio.
- **Analise o Cenário Completo:** Em questões situacionais, leia atentamente a descrição do incidente. Pergunte-se: "Qual foi o principal problema ou falha de segurança ocorrido?"
    - Se a informação foi lida por quem não devia: Confidencialidade.
    - Se a informação foi alterada indevidamente: Integridade.
    - Se a informação/sistema não pôde ser acessado: Disponibilidade.
- **Processo de Eliminação:** Em questões de múltipla escolha, descarte as alternativas que claramente não se aplicam.
- **Cuidado com Generalizações:** Uma medida de segurança pode contribuir para múltiplos princípios, mas as questões geralmente focam no principal objetivo do mecanismo. Por exemplo, um backup (Disponibilidade) também ajuda a restaurar a Integridade após um incidente.
- **Lembre-se das Ferramentas:**
    - Criptografia é a rainha da Confidencialidade.
    - Hash é o guardião da Integridade.
    - <u>Assinatura Digital</u> é o trio <mark style="background:rgba(5, 117, 197, 0.2)">Autenticidade + Integridade + Não Repúdio</mark>.

- #pegadinha 

**Dica de Ouro: Questões de "Certo ou Errado" (CESPE/Cebraspe)**
Nesse tipo de questão, cada detalhe importa. Se uma afirmativa diz que "A disponibilidade garante o acesso por terceiros interessados, independentemente de autorização", está ERRADO, pois disponibilidade é para usuários AUTORIZADOS. A falta da palavra "autorizado" ou a inclusão de "independentemente de autorização" muda tudo.

**Dica de Ouro: Múltiplas Violações**
Um único incidente pode violar múltiplos princípios. Por exemplo, um invasor acessa dados confidenciais (Confidencialidade), altera esses dados (Integridade) e depois apaga os logs para esconder seus rastros (afetando a Responsabilização e dificultando a análise da Autenticidade das ações).



#### Malwares, ataques e engenharia social
- [ ] status [dom:: 0] [peso:: 2]

**A ideia em uma frase:** malware é <mark style="background:#fff88f">programa feito para causar dano</mark>; golpe, como o phishing, engana a pessoa. Para identificar, veja como chega, como se espalha e o que faz.

**Malware** (*malicious software*) = programa feito para executar ações danosas num computador. Infecta por: vulnerabilidade de programa ou autoexecução de mídia removível; página maliciosa em navegador vulnerável; invasor que insere o código; execução de arquivo infectado (anexo, mídia, página, outro computador) (p. 109).

| Malware | Marca que a banca cobra |
| --- | --- |
| **Vírus** | <mark>infecta arquivos ou programas</mark>, inserindo cópias de si; depende da **execução** do hospedeiro. Tipos: de script, de **macro** (arquivos do Office), de **boot** (carrega antes do sistema), de arquivo (executáveis), **polimórfico** (muda de forma a cada infecção), **metamórfico** (se reescreve por inteiro), *stealth* (se esconde do antivírus), *time bomb* (latente até uma data) (p. 110–111) |
| **Worm** | <mark>se replica sozinho pela rede</mark>, explorando vulnerabilidades, **sem** se anexar a arquivos nem precisar ser executado (p. 112) |
| **Bot** e **botnet** | bot = worm com canal de comando do invasor (controle remoto); botnet = rede de "zumbis" usada em DDoS, spam, mineração (p. 112) |
| **Cavalo de Troia** | parece programa útil ("presente de grego") e esconde funções maliciosas; costuma abrir portas para invasão (p. 112) |
| **Ransomware** | torna os dados inacessíveis, em geral por **criptografia**, e cobra **resgate** (p. 112) |
| **Spyware** | espião que coleta dados e os envia a terceiros; subtipos: **keylogger** (teclas digitadas), **screenlogger** (imagens da tela: pega a senha do teclado virtual), **adware** (propaganda) (p. 112–113) |
| **Sniffer** | captura pacotes do tráfego de rede em busca de senhas e dados (p. 113) |
| **Backdoor** | "porta dos fundos": acesso remoto que <mark>contorna a autenticação</mark> e permite o retorno do invasor (p. 113) |
| **Rootkit** | conjunto de técnicas para se **esconder** no sistema e manter acesso privilegiado (p. 113) |
| **Bomba lógica**, **exploit**, **hijacker** | dano programado para um evento (instalado por usuário autorizado); ferramenta que explora vulnerabilidade conhecida; sequestra o navegador (página inicial, *pop-ups*) (p. 113) |

**Ataques e golpes** *(p. 7 e 114–116)*

| Ataque | O que é |
| --- | --- |
| **Engenharia social** | explora ingenuidade, confiança, ganância ou boa-fé para obter informação (base de quase todos os golpes abaixo) |
| **Força bruta** | adivinhar usuário e senha por tentativa e erro |
| **DoS / DDoS** | tirar de operação um serviço sobrecarregando-o; DDoS = vários equipamentos coordenados (botnet) |
| **IP spoofing / e-mail spoofing** | forjar o IP de origem / os campos do cabeçalho do e-mail (falha do SMTP) |
| **Phishing** | mensagem ou página falsa que imita instituição conhecida para obter dados; **smishing** (SMS), **vishing** (voz), **spear phishing** (alvo específico, personalizado), **whaling** (alto escalão) |
| **Pharming** | phishing por **DNS corrompido**: digita-se o endereço certo e cai na página falsa |
| **Baiting** | isca física ou digital (pen drive "folha de pagamento") |
| **Hoax / spam** | boato alarmante atribuído a órgão importante / mensagem não solicitada, em geral comercial |
| **Man in the middle** | intercepta e pode alterar a comunicação entre duas partes |
| **Defacement** | altera o conteúdo de página web |
| **SQL injection** | injeta comandos SQL por campo de formulário; a defesa é <mark>validar os dados de entrada</mark> |
| **Phreaking / warez** | hacking de sistemas telefônicos / software pirata |

> [!tip]- Lupa: qual malware
> **A ideia em uma frase:** pergunte <mark style="background:#fff88f">como ele chega e se espalha</mark> e o que ele faz depois de instalado.
>
> ```text
> [1] Como se espalha?
>     ├─ precisa de hospedeiro e de
>     │  execução → vírus
>     └─ sozinho pela rede → worm
> [2] Controle remoto pelo invasor
>     ├─ se propaga → bot
>     └─ só a porta → backdoor
> [3] Parece útil → cavalo de Troia
> [4] Se esconde com privilégio → rootkit
> [5] Cifra e cobra → ransomware
> [6] Espiona → spyware
>     ├─ teclas = keylogger
>     └─ tela = screenlogger
> ```
>
> **O erro clássico:**
> - Dizer que o vírus se replica "sem execução" (<mark style="background:rgba(255,0,0,0.25)">é o worm</mark>).
> - Chamar de vírus o adware e o backdoor.

> [!tip]- Lupa: phishing × pharming × spear phishing × whaling
> **A ideia em uma frase:** todos enganam para obter dados; <mark style="background:#fff88f">muda o canal e o alvo</mark>.
>
> ```text
> [1] e-mail ou página falsa em massa
>      └─ PHISHING
> [2] a pessoa digitou o endereço certo
>     e foi redirecionada (DNS)
>      └─ PHARMING
> [3] mensagem personalizada para uma
>     pessoa ou grupo
>      └─ SPEAR PHISHING
> [4] alvo é diretor ou CEO
>      └─ WHALING
> [5] outro canal
>      ├─ por SMS → SMISHING
>      └─ por telefone → VISHING
> ```
>
> **O erro clássico:**
> - Confundir pharming com phishing (<mark style="background:rgba(255,0,0,0.25)">no pharming não há link clicado</mark>).
> - Confundir phishing com malware (phishing é golpe, não programa).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 3: malwares)
> - FGV, TCE-TO 2022 → senha digitada em teclado virtual e mesmo assim capturada = screenlogger (gab. E) (p. 121).
> - FGV, TCE-RR 2025 → I (CoolWebSearch é spyware), II (keylogger) e III (ransomware) certas (gab. E) (p. 118).
> - FGV, MP-GO 2022 → mensagem de arquivos cifrados com pedido de resgate: proteger-se de ransomware (gab. C) (p. 122); a mensagem é figura no PDF.
> - FGV, IBGE 2019 → torna os dados inacessíveis por criptografia e exige resgate = ransomware (gab. C) (p. 127).
> - FGV, TJDFT 2022 → keylogger e screenlogger: proteger a rede de spyware (gab. B) (p. 123).
> - FGV, TJDFT 2022 → e-mail que parecia do banco instalou software que deu ao criminoso o controle do computador = rootkit; erradas: phishing (golpe), DoS (ataque), sandbox (gab. D) (p. 125).
> - FGV, COMPESA 2018 → código que se instala para permitir conexões remotas, como controle remoto = backdoor (gab. E) (p. 39).
> - FGV, IBGE 2017 → falso jogo que passou a permitir o controle remoto do computador = backdoor (gab. E) (p. 39).
> - FGV, IBGE 2017 → programa que abriu portas para controlar os sistemas sem que os usuários percebam = backdoor (gab. A) (p. 130).
> - FGV, Niterói 2018 → falhas que permitem acesso não autorizado e instalação de controle remoto = backdoor (gab. C) (p. 127).
> - FGV, ALE-RO 2018 → cavalos de Troia escondem funcionalidades maliciosas e alteram o sistema para ataques posteriores; erradas: adware "vírus pacífico", backdoor que "cobra resgate" (gab. B) (p. 128).
> - FGV, MP-AL 2018 → programa aparentemente útil com código oculto que apagou arquivos = cavalo de Troia (gab. D) (p. 129).
> - FGV, ALE-RJ 2016 → bot tem mecanismos de comunicação com o invasor que permitem controlá-lo remotamente; erradas: backdoor "se propaga pela rede" (é o worm), spyware "permite o retorno do invasor" (é o backdoor) (gab. C) (p. 129).
> - FGV, AGENERSA 2023 → certas I (worms não precisam se alojar em programas) e III (vírus e worms se replicam); errada II (enganar por e-mail e site falso é phishing) (gab. C) (p. 120).
> - FGV, DPE-MT 2014 → só a III certa (cavalo de Troia se disfarça de aplicação útil); erradas: vírus "sem execução" e worm "que se conecta a arquivo" (gab. C) (p. 135).
> - FGV, SUS-AM 2014 → não se anexa a programas, não precisa ser executado e se propaga por vulnerabilidades = worm (gab. C) (p. 136).
> - FGV, CGE-MA 2013 → precisa de interação do usuário (anexo executável) = vírus; entra sem interação, por aplicação de rede frágil = worm (gab. B) (p. 136).
> - FGV, SEPOG-RO 2017 → anexo "fotos.exe" que, aberto, nada mostra: só a II certa (provavelmente um vírus infectou a máquina) (gab. B) (p. 130).

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 3: ataques e golpes)
> - **FGV, SEFAZ-BA 2022 → fraude que usa pretextos falsos, em geral por e-mail e página falsa, para obter informações sensíveis = phishing (gab. D) (p. 126).**
> - **FGV, SEFAZ-BA 2022 → políticas de segurança: certas I (política de senhas: troca, tamanho, composição) e II (política de backup: mídias, frequência) (gab. B) (p. 123).**
> - FGV, TJDFT 2022 → falso funcionário obteve dados de Marina por telefone = engenharia social (gab. C) (p. 124).
> - FGV, MP-BA 2017 → e-mail que se passa por instituição e pede clicar no link para regularizar cadastro = phishing (gab. A) (p. 132).
> - FGV, ALE-RJ 2016 → e-mail para atualizar dados do internet banking e página réplica = phishing (gab. D) (p. 131).
> - FGV, SEPOG-RO 2017 → se passa por entidade de confiança para obter conta ou senha, usadas em roubo de identidade = phishing (gab. A) (p. 133).
> - FGV, FBN 2012 → obter senha de banco e cartão para operar em nome da vítima = phishing (gab. A) (p. 137).
> - FGV, TJDFT 2022 → software automático que descobre senhas fracas = brute force (gab. B) (p. 126).
> - FGV, CODEBA 2015 → descobrir usuário e senha por tentativa e erro (cert.br) = força bruta (gab. C) (p. 67).
> - FGV, Senado 2022 → DoS e DDoS sobrecarregam servidores para impedir o funcionamento normal (gab. D) (p. 121).
> - FGV, IBGE 2017 → forma frequente de DDoS = botnets (gab. B) (p. 132).
> - FGV, DPE-RJ 2014 → IP spoofing gera pacotes com o IP de origem forjado (gab. B) (p. 72).
> - FGV, MP-AL 2018 → e-mails com origem falsa e redirecionamento de sites: falsificação de IP, e-mail e DNS = spoofing (gab. A) (p. 128).
> - FGV, MP-AL 2018 → mitigar SQL injection = validação dos dados de entrada (gab. E) (p. 100).
> - FGV, CODEBA 2015 → mensagem comercial não solicitada = spam (gab. E) (p. 133).
> - FGV, COMPESA 2016 → e-mail indesejado que os gerenciadores filtram = spam (gab. D) (p. 134).
> - FGV, SEAD-AP 2010 → hacking de sistemas telefônicos e software pirata = phreaking e warez (gab. B) (p. 7).

> [!info]- Ponte
> - [[P2 - Tecnologia da Informação#BACKUP]]: o backup é a garantia contra o ransomware.
> - [[P2 - Tecnologia da Informação#Princípios Básicos (Pilares da Segurança da Informação)]]: DoS e DDoS atacam a disponibilidade.

*(Estratégia RFB · Riscos humanos e engenharia social, resumo p. 109–117)*

#### BACKUP
- [ ] status [dom:: 2] [peso:: 3]

A questão cobra o **tema backups.** Existem três tipos de backup, a saber: **completo, diferencial e incremental.** No backup completo, todos os dados são salvos, independente de quaisquer condições. No backup incremental, adiciona-se um pequeno incremento ao backup completo ou <mark style="background:rgba(255,0,0,0.25)">ao backup incremental anterior</mark>. Por fim  , **no backup diferencial, não são marcadas as "flags"**  de registro dos dados. Dessa maneira, ele não consegue reconhecer outros backups diferenciais e por esse motivo <mark style="background:rgba(255,0,0,0.25)">pega todos os dados após o último backup completo</mark>, mesmo que tenha sido executado um backup diferencial anterior.

**Ransomware** é um tipo de software malicioso (malware) que "sequestra" o computador ou os dados da vítima. Ele bloqueia o acesso ao sistema ou criptografa os arquivos importantes e, em seguida, exige o pagamento de um resgate (em inglês, _ransom_) para que o acesso seja restabelecido.
> Como devo me proteger de **_ransomware_**?

   Para se proteger de _ransomware_ você deve tomar os mesmos cuidados que toma para evitar os outros códigos maliciosos, como:
- manter o sistema operacional e os programas instalados com todas as atualizações aplicadas;
- ter um antivírus instalado;
- ser cuidadoso ao clicar em _links_ ou abrir arquivos.
Fazer _backups_ regularmente também é essencial para proteger os seus dados pois, **se seu equipamento for infectado, a única garantia de que você conseguirá acessá-los novamente é possuir _backups_ atualizados**. **O pagamento do resgate não garante que você conseguirá restabelecer o acesso aos dados.**

> **Como funciona a deduplicação?**
> 
> Quando ela é ativada, ao executar um “job”, a ferramenta analisa os arquivos que estão em processo de backup através de identificadores únicos e, se determinado arquivo for encontrado no disco, é criado apenas um ponteiro para este arquivo, eliminando duplicatas e economizando espaço.
![[Pasted image 20260824090933.png]]


### Certificação digital e assinatura eletrônica
- [x] status [dom:: 1] [peso:: 3] ✅ 2026-09-27

**A ideia em uma frase:** a assinatura digital junta hash e criptografia assimétrica: <mark style="background:#fff88f">assina-se com a chave privada e verifica-se com a pública</mark>, e o certificado diz de quem é essa chave pública.

**Criptografia Simétrica, Assimétrica e Híbrida**

| Tipo | Características |
| --- | --- |
| **Simétrica** | Mesma chave para cifrar/decifrar; rápida; problema de distribuição da chave. Exemplos: DES, 3DES, AES, IDEA, RC4 e Blowfish. |
| **Assimétrica** | Par chave pública + privada; facilita troca segura e assinatura. Exemplos: RSA, DSA, ECDSA e ElGamal. |
| **Híbrida** | Assimétrica protege a troca da chave de sessão; simétrica protege os dados (é o modelo usado na prática — TLS/HTTPS, por exemplo). |

> [!info] Princípio de Kerckhoff
> A segurança deve depender do **sigilo da chave**, não do segredo do algoritmo — o algoritmo pode (e deve) ser público e auditável.

**Funções Hash**

Hash transforma entrada de tamanho variável em resumo de tamanho fixo; deve ser **unidirecional** e **resistente a colisões**.

| Algoritmo | Característica |
| --- | --- |
| **MD5** | 128 bits; inseguro para aplicações que exigem segurança. |
| **SHA-1** | 160 bits; obsoleto/inseguro devido a colisões. |
| **SHA-256** | (família SHA-2) 256 bits; seguro no contexto atual. |

⚠️ **Hash não criptografa.** Produz um resumo; não se "descriptografa" o hash para recuperar a entrada original.

**Assinatura Digital**

Garante **integridade**, **autenticidade** e **irretratabilidade/não repúdio** — <mark style="background:#fff88f">nunca confidencialidade</mark> (isso é papel da criptografia, não da assinatura). Utiliza função hash + criptografia assimétrica: o emissor assina com sua **chave privada**; a verificação usa sua **chave pública**.

> [!warning] ⚠️ Pegadinha clássica de prova (IBAM, Pref. Santos 2020)
> **Assinatura eletrônica** é a expressão mais ampla — inclui clique, assinatura manuscrita em tela, geolocalização, biometria etc. **Nem toda assinatura eletrônica é uma assinatura digital**: a assinatura digital é a modalidade específica baseada em criptografia assimétrica **e certificado digital**.

**Certificado Digital e ICP-Brasil**

Documento eletrônico que associa uma **identidade a uma chave pública**, emitido por uma Autoridade Certificadora (AC).

⚠️ A **chave privada não fica dentro do certificado** — permanece protegida com o titular; o certificado contém apenas a **chave pública**.

Hierarquia da ICP-Brasil: <mark class="prova" style="background:rgba(0,170,170,0.28)">**AC-Raiz** (topo da cadeia; define políticas, audita/fiscaliza as subordinadas) → **AC** (emite, distribui, renova, revoga e gerencia certificados) → **AR** (identifica o solicitante, registra e encaminha o pedido à AC)</mark> → **Titular**.

Certificados seguem o padrão **X.509** (versão, número de série, algoritmo, emissor, validade, titular, chave pública, assinatura da AC), validados por uma **cadeia de certificação** até uma raiz confiável (existe também o **Web of Trust**, modelo alternativo descentralizado, sem AC central).

**Tipos de certificado:** **A** (Assinatura digital — autenticidade/integridade de documentos) × **S** (Sigilo — criptografia de documentos/dados). No modelo clássico, cada tipo tem categorias A1/S1 a A4/S4, conforme geração das chaves, armazenamento e validade. ⚠️ A Resolução CG ICP-Brasil 211/2024 extinguiu A1, A2 e S1 a S4, com transição (cadeia V5 até 02/03/2029; A1 na V10 até 31/12/2026, uso restrito), e criou o selo eletrônico (SE-S e SE-H) para pessoa jurídica.

> [!example]- 🧩 Mapa de Fixação (Super Bizu Final da Guruja)
> CID → Confidencialidade + Integridade + Disponibilidade
> Simétrica → mesma chave | Assimétrica → par de chaves
> Hash → resumo, não criptografia
> Assinatura → Integridade + Autenticidade + Não Repúdio
> MFA → fatores distintos
> Certificado → identidade + chave pública
> AC → emite | AR → identifica e encaminha

*(Guruja, aba Bizu — Segurança da Informação, bloco C)*

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q38 (gab. D · preliminar)
> **Trecho usado:** "AC-Raiz (topo da cadeia; define políticas, audita/fiscaliza as subordinadas) → AC (emite … certificados) → AR (identifica o solicitante, registra e encaminha o pedido à AC)"
> **Como cobrou:** troca de termo — o item II diz que "a autoridade de registro ocupa o topo da hierarquia e responde pelo credenciamento das demais autoridades certificadoras do país" (F); na nota o topo é a AC-Raiz e a AR só identifica, registra e encaminha o pedido à AC. Gab. D: I e III verdadeiras (certificado liga a chave pública à identidade do titular; assinatura assimétrica dá autoria e integridade).
> **Lastro:** PDF p. 14 · Q38

> [!tip]- Lupa de prova: AC-Raiz × AR na ICP-Brasil
> **O padrão:** a afirmativa troca o papel de dois elos da cadeia, dando à AR o topo da hierarquia. Padrão de 1 prova, não confirmado (só a Guarulhos Manhã cobrou este heading).
>
> **A armadilha:** o item II diz que "a autoridade de registro ocupa o topo da hierarquia e responde pelo credenciamento das demais autoridades certificadoras do país". Ele vem entre dois itens verdadeiros (I e III). Quem não confere a hierarquia cai em "(B) I, II e III." ou em "(E) I e II, apenas."
>
> **Como resolver**, pela nota:
>
> ```text
> AC-RAIZ   topo da hierarquia
> AC        emite e gerencia certificados
> AR        só identifica o solicitante,
>           registra e encaminha o pedido
>           à AC
> ```
>
> <mark style="background:rgba(255,0,0,0.25)">Item que põe a AR no topo é falso</mark> (Mapa de Fixação: AC → emite | AR → identifica e encaminha).

> [!example]- Prova anterior: IBAM 2026 · Guarulhos · Q31 (gab. B · preliminar)
> **Trecho usado:** "Simétrica | Mesma chave para cifrar/decifrar; rápida; problema de distribuição da chave"
> **Como cobrou:** conceito — questão de asserção com PORQUE. A I diz que "A criptografia simétrica utiliza uma única chave secreta, compartilhada entre as partes, para cifrar e decifrar as mensagens trocadas" (V); a II, sobre o firewall (V), não a justifica. Gab. B: "As asserções I e II são verdadeiras, mas a II não é uma justificativa correta da I." A nota cobre só o lado da I; a função do firewall não está aqui.
> **Lastro:** PDF p. 12 · Q31

#### Criptografia: algoritmos, garantias e sentido das chaves
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**Garantias por tipo de algoritmo** *(Estratégia, Segurança da Informação, p. 29, 32, 92)*

- A criptografia, **por si só**, garante apenas <mark>confidencialidade</mark>.
- Algoritmos **simétricos** podem garantir confidencialidade, integridade e autenticidade, mas <mark>não o não repúdio</mark>: como as duas partes conhecem a chave, uma sempre pode atribuir o envio à outra.
- Algoritmos **assimétricos** podem garantir confidencialidade, integridade, autenticidade **e não repúdio** (nem todos ao mesmo tempo). Quem garante <mark style="background:rgba(255,0,0,0.25)">não repúdio garante autenticidade, mas não o contrário</mark>.

**Sentido das chaves na criptografia assimétrica** *(p. 30-32, 83)*

| Objetivo | Emissor cifra com | Receptor decifra com |
| --- | --- | --- |
| **Confidencialidade** | chave <mark>pública do receptor</mark> | a própria chave privada (só ele consegue) |
| **Autenticidade** | a própria chave <mark>privada</mark> | a chave pública do emissor (qualquer um consegue, logo não há sigilo) |

**Comparação** *(p. 33-34, 83)*

| | Simétrica | Assimétrica | Híbrida |
| --- | --- | --- | --- |
| Chaves | uma só, para cifrar e decifrar | par pública + privada | assimétrica para trocar a **chave de sessão** simétrica; o resto da comunicação é simétrico |
| Vantagem | mais rápida, menor custo computacional, chaves menores | compartilhamento seguro da chave pública | desempenho da simétrica com a segurança da assimétrica |
| Desvantagem | distribuição insegura da chave; difícil com muitos usuários | mais lenta (até cem vezes) e exige chaves maiores | implementação mais complexa |
| Chaves num grupo de n pessoas | **<mark style="background:rgba(255,0,0,0.25)">n(n−1)/2</mark>** | **<mark style="background:rgba(255,0,0,0.25)">2n</mark>** | — |
| Usos | arquivos, backups, VPNs | certificados digitais, assinatura | SSL/TLS, e-mail seguro (PGP), transações online |

⚠️ Na FCC TJ-PA 2009, o SSL usa sistemas **simétricos de chaves de sessão**. Na FCC SEAD-PB 2006 (Auditor Fiscal), a simétrica usa uma só chave para encriptar e decodificar. Na FCC TRT-19 2011, a regra fundamental é <mark style="background:rgba(255,0,0,0.25)">presumir que o criptoanalista conhece os métodos de criptografia</mark> (é o princípio de Kerckhoff, acima). *(p. 29, 34, 36)*

**Algoritmos** *(p. 37-38, 84-85)*

| Algoritmo | Tipo | Chave | Observação |
| --- | --- | --- | --- |
| **DES** | simétrico | 56 bits | década de 1970; fraco pelos padrões atuais |
| **3DES** | simétrico | 112 ou 168 bits | aplica o DES três vezes; legado |
| **AES** | simétrico | 128, 192 ou 256 bits | <mark>substituiu o DES como padrão em 2001</mark>; forte e rápido |
| **IDEA** | simétrico | 128 bits | década de 1990; alternativa ao DES, legado |
| **RC4** | simétrico | 40 a 2048 bits | redes sem fio e SSL/TLS; legado |
| **Blowfish** | simétrico | 32 a 448 bits | rápido; legado |
| **RSA** | assimétrico | 2048 a 4096 bits (tabela) | criptografia e assinatura digital; dos mais usados |
| **Diffie-Hellman** | assimétrico | variável | <mark>troca de chaves</mark> em canal inseguro |

> [!tip]- Lupa: qual chave usar?
> **A ideia:** quem quer **sigilo** tranca com <mark style="background:#fff88f">o cadeado do destinatário</mark>; quem quer **provar autoria** tranca com a própria chave.
>
> ```text
> O que o enunciado quer?
> ├─ "só o destinatário pode ler"
> │    cifra: pública do destinatário
> │    abre:  privada dele
> ├─ "o destinatário tem de ter certeza
> │  de que fui eu"
> │    cifra: a sua privada
> │    abre:  qualquer um, com a sua pública
> │    └─ não há sigilo, há autenticidade
> │       (e não repúdio)
> └─ troca de chave em canal inseguro
>      ├─ Diffie-Hellman
>      └─ ou criptografia híbrida: usa a
>         assimétrica só para a chave
>         de sessão
> ```
>
> **Erro clássico:**
> - Dizer que a criptografia simétrica garante não repúdio.
> - Dizer que ela usa par de chaves.
> - Dizer que a <mark style="background:rgba(255,0,0,0.25)">assinatura (cifrar com a própria privada) dá confidencialidade</mark>.
>
> Os dois últimos caíram nos treinos de 14/10 do caderno de erros.

> [!info]- Ponte
> - [[ERRO TECNOLOGIA DA INFORMAÇÃO#14/10]]: os três itens de 14/10 (simétrica com a mesma chave; simétrica × assimétrica × híbrida; assinatura sem confidencialidade) são resolvidos por este quadro.
> - [[P2 - Tecnologia da Informação#Outros Atributos Essenciais]]: autenticidade e não repúdio, as garantias que separam a simétrica da assimétrica.

**Complementos do curso RFB: criptologia** *(Estratégia RFB · Segurança da informação aplicada, p. 22–24 e 121)*

- **Criptologia** é a ciência que reúne a **criptografia** (tornar a mensagem ininteligível), a <mark style="background:#fff88f">**criptoanálise** (quebrar a cifra sem a chave)</mark> e, para o PDF, a **esteganografia** (p. 22).
- **Esteganografia:** <mark>esconde a existência</mark> da mensagem dentro de outra (imagem, áudio, a tinta de limão), sem necessariamente cifrá-la (p. 24).
- As cifras clássicas fazem dois tipos de transformação: **substituição** (troca letras por outras) e **transposição** (muda a ordem). A cifra de César é de <mark>substituição</mark> (p. 22 e 121).
- Algoritmos cobrados pela FGV: simétricos = DES, 3DES, AES (chave de 128, 192 ou 256 bits), IDEA, RC4, Blowfish; assimétricos = RSA (<mark style="background:#fff88f">força na fatoração de inteiros grandes</mark>), ElGamal. <mark style="background:#fff88f">SSL/HTTPS combina os dois</mark> (questões, p. 99, 108, 114, 122, 124).

> [!tip]- Lupa: esconder × embaralhar × quebrar
> **A ideia em uma frase:** <mark style="background:#fff88f">a esteganografia esconde que há mensagem</mark>; a criptografia deixa ver a mensagem, mas ilegível; a criptoanálise tenta lê-la sem a chave.
>
> ```text
> [4] CRIPTOLOGIA = as três juntas
> ├─ [1] ESTEGANOGRAFIA
> │      "ocultar dentro de outra"
> │      "imagem com mensagem escondida"
> │      "não percebida por terceiros"
> ├─ [2] CRIPTOGRAFIA
> │      "cifrar", "chave"
> │      "texto ininteligível"
> └─ [3] CRIPTOANÁLISE
>        "quebrar", "força bruta"
>        "decifrar sem a chave"
> ```
>
> **O erro clássico:**
> - Chamar a cifra de César de transposição (<mark style="background:rgba(255,0,0,0.25)">é substituição: cada letra vira outra</mark>).
> - Tratar esteganografia como sinônimo de criptografia.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 1: criptografia)
> - **FGV, SEFAZ-MT 2023 → Blowfish é cifra simétrica de blocos; erradas: 3DES "função unidirecional", ElGamal "de chave privada", AES "assimétrico de chave fixa", SHA "de chave pública" (gab. D) (p. 99).**
> - **FGV, SEFAZ-BA 2022 → exemplo de método de chaves assimétricas = RSA (gab. B) (p. 106).**
> - **FGV, SEFAZ-RJ 2008 → site com chave pública e privada (a informação só se extrai com a privada do destinatário) = criptografia assimétrica (gab. C) (p. 141).**
> - FGV, SEAD-AP 2022 → só a I certa (cada participante tem um par de chaves); erradas: decifrar com a própria privada o que não foi cifrado com a própria pública, e P2 conhecer a privada de P1 (gab. A) (p. 99).
> - FGV, TCE-TO 2022 → antes de trocar documentos sigilosos: gerar o par, publicar a chave pública, guardar a privada e cifrar com a pública do destinatário (gab. A) (p. 101).
> - FGV, TRT-16 2022 → só a I certa (cifrar com a pública do destinatário); errada: assinar com a própria chave pública (gab. A) (p. 102).
> - FGV, TJDFT 2022 → enviar a chave secreta K e a assinatura AD(M) a Bráulio com sigilo: cifrar K e AD(M) com a chave pública de Bráulio (gab. D) (p. 104).
> - FGV, COMPESA 2018 → U1 assina a chave K e cifra K e a assinatura com a chave pública de U2 (gab. D) (p. 110).
> - FGV, ALE-RO 2018 → só Maria deve ler: chave pública de Maria para cifrar (gab. A) (p. 110).
> - FGV, TCM-SP 2015 → sigilo para Maria e garantia de que foi Pedro: dois pares de chaves públicas e privadas (gab. C) (p. 123).
> - FGV, Niterói 2018 → AES, RSA e RC4 = simétrica, assimétrica e simétrica (gab. B) (p. 108).
> - FGV, MP-BA 2017 → certas II (dispersão criptográfica verifica integridade) e III (AES e IDEA simétricos); errada I (chave pública "usa a mesma chave") (gab. D) (p. 112).
> - FGV, IBGE 2017 → SSL combina criptografia assimétrica e simétrica (gab. B) (p. 113).
> - FGV, ALE-RJ 2016 → no SSL, assimétrico e simétrico: RSA e IDEA (gab. E) (p. 114).
> - FGV, Niterói 2015 → chave secreta na origem e pública no destino = chave assimétrica (gab. B) (p. 119).
> - FGV, PGE-RO 2015 → algoritmo de chave simétrica = DES (gab. E) (p. 121).
> - ⚠️ FGV, PGE-RO 2015 → só a I certa (assimétrica tem baixo desempenho); erradas: não repúdio por criptografia simétrica e César "de transposição". O professor discorda do gabarito; vale o oficial (gab. A) (p. 121).
> - FGV, DPE-RO 2015 → só a I certa: a força do RSA está na fatoração de inteiros grandes (gab. A) (p. 122).
> - FGV, TJ-PI 2015 → certas II (SSL mistura simétrica e assimétrica) e III (simétrica é mais rápida); errada I (simétrica "ideal para autenticação") (gab. E) (p. 124).
> - FGV, TJ-PI 2015 → HTTPS: chave pública disponível para os usuários do site e privada só do destinatário das requisições (gab. A) (p. 125).
> - FGV, TJ-BA 2014 → característica exclusiva da assimétrica: chaves distintas para cifrar e decifrar (gab. A) (p. 127).
> - FGV, CM Recife 2014 → chave pública e privada = modo assimétrico (gab. E) (p. 129).
> - FGV, TJ-GO 2014 → algoritmos simétricos exigem chave secreta compartilhada (gab. C) (p. 129).
> - FGV, SUS-AM 2014 → certas I (simétrica exige acordo de chave) e II (assimétrica cria chave pública e privada); errada III (acordo prévio na assimétrica) (gab. D) (p. 131).
> - FGV, DPE-RJ 2014 → na simétrica, a chave secreta codifica e decodifica (gab. B) (p. 131).
> - FGV, DPE-RJ 2014 → na assimétrica, a chave pública pode ser divulgada livremente (gab. A) (p. 133).
> - FGV, DPE-RJ 2014 → algoritmo de chave pública e privada = RSA (gab. E) (p. 133).
> - FGV, ALE-MA 2013 → DES é algoritmo de chave única (gab. A) (p. 135).
> - ⚠️ FGV, Senado 2011 → certas II (chave pública pode ser quebrada por força bruta) e III (publicar a chave de decifrar serve para verificar assinaturas); a I foi dada como errada, e o professor não vê erro nela (gab. D) (p. 138).
> - FGV, BADESC 2010 → emissor e receptor com a mesma chave = chave simétrica (gab. C) (p. 140).

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q51 (gab. A · oficial, definitivo)
> **Trecho usado:** "Vantagem | mais rápida, menor custo computacional, chaves menores | compartilhamento seguro da chave pública | desempenho da simétrica com a segurança da assimétrica |"
> **Como cobrou:** Criptografia assimétrica RSA — tamanho típico de n (Stallings) — Questão literal de livro-texto (Stallings): quem responde pela prática atual (2.048 bits) cai na B; a certa é "(A) 1.024."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q51]]

#### Hash, certificado digital e ICP-Brasil: complementos
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

**Hash** *(Estratégia, Segurança da Informação, p. 59-62)*

| Algoritmo | Saída | Situação |
| --- | --- | --- |
| **MD5** (1991) | 128 bits (16 bytes) | colisões descobertas; não recomendado para certificação, autenticação e senhas; ainda usado em checagens sem exigência de segurança |
| **SHA-1** (NSA, 1995) | 160 bits (20 bytes) | o Google produziu a <mark>primeira colisão real em 2017</mark>; obsoleto |
| **SHA-256** (família SHA-2) | 256 bits (32 bytes) | sem colisão prática conhecida; usado em blockchain, SSL/TLS, assinaturas e senhas (com *salting* e *stretching*) |

Propriedades de uma boa função hash: unidirecional, determinística e resistente a colisões. Na **computação forense**, o hash garante a **cadeia de custódia**: calcula-se o hash do dispositivo original, faz-se a imagem forense (cópia bit a bit) e confere-se o hash da imagem; os dois devem ser idênticos (FEPESE, SEFAZ-SC 2010). *(p. 60-62)*

**Certificado digital: complementos** *(p. 67-81, 91-92)*

- Contém nome, registro civil e **chave pública do titular**, validade, versão, número de série, nome e assinatura da AC e algoritmo. <mark>Não contém a chave pública da AC emissora</mark> nem a chave privada de ninguém (FAURGS, TJ-RS 2013). *(p. 68, 72)*
- A **chave privada** fica no computador do usuário (menos seguro), num token USB ou num smartcard; o token guarda o certificado e a chave privada, protegidos por senha. Ninguém decora a chave privada, <mark style="background:#fff88f">só a senha do dispositivo</mark>. *(p. 71-72)*
- No **HTTPS**, o certificado garante a autenticidade do **servidor**, não do cliente. *(p. 68)*
- **LCR** (Lista de Certificados Revogados): <mark style="background:#fff88f">publicada periodicamente pela AC</mark>, com o número de série e a data de revogação dos certificados que deixaram de ser confiáveis. **EV-SSL**: certificado X.509 com exigências extras de validação. *(p. 69-70)*
- **AC-Raiz**: primeira autoridade da cadeia; executa as políticas do Comitê Gestor da ICP-Brasil; <mark style="background:rgba(255,0,0,0.25)">emite, expede, distribui, revoga e gerencia os certificados das ACs</mark> **de nível imediatamente subsequente**; emite a LCR; fiscaliza e audita ACs, ARs e prestadores. <mark>No Brasil, a AC-Raiz é o ITI</mark> (Consulplan, TRF-2 2016). O certificado da AC-Raiz é **autoassinado**. *(p. 74, 76, 79-80)*
- **AC**: emite, distribui, renova, revoga e gerencia certificados; verifica se o titular possui a chave privada correspondente; segue a Declaração de Práticas de Certificação (DPC). **AR**: interface entre usuário e AC; recebe, valida e encaminha pedidos e identifica o usuário presencialmente ou por outro meio de segurança equivalente; <mark>não emite certificado</mark>. *(p. 74-75)*
- **Web of Trust**: <mark style="background:#fff88f">confiança transitiva e descentralizada</mark> (se A confia em B e B confia em C, A confia em C); qualquer entidade pode assinar e atestar certificados de outras. *(p. 77-78)*

| Tipo | Geração do par | Chave | Armazenamento | Validade máxima |
| --- | --- | --- | --- | --- |
| A1/S1 | software | RSA 1024 ou 2048 | disco rígido ou pendrive | <mark>1 ano</mark> |
| A2/S2 | software | RSA 1024 ou 2048 | smartcard ou token USB | 2 anos |
| A3/S3 | hardware | RSA 1024 ou 2048 | smartcard ou token USB | 5 anos |
| A4/S4 | hardware | RSA 2048 ou 4096 | smartcard ou token USB | 6 anos (A4: 11 anos em cadeia toda de curvas elípticas) |

> [!example]- Prova anterior: FGV 2021 · SEFAZ-ES (Específicos) · Q46 (gab. B · oficial)
> **Trecho usado:** "A1/S1 | software | RSA 1024 ou 2048 | disco rígido ou pendrive | 1 ano"
> **Como cobrou:** conceito — Certificado A1 × A3; a certa é "(B) I, III e IV, somente."
> **Lastro:** PDF p. 13 · [[FGV 2021 - SEFAZ-ES - AFRE (Específicos)#Q46]]

Série **A** (assinatura): confirmação de identidade na web, em e-mails, VPNs e documentos, com verificação de integridade. Série **S** (sigilo): codificação de documentos, bases de dados e mensagens sigilosas. Cobrado pela FCC na SEFAZ-PE 2014 (Auditor Fiscal do Tesouro Estadual): as séries I e II eram **A e S**. *(p. 80-81)*

| Aspecto | Assinatura digital | Certificado digital |
| --- | --- | --- |
| O que é | método matemático de autenticação que garante integridade e autenticidade | documento eletrônico assinado digitalmente que vincula uma chave pública a uma entidade |
| Objetivo | validar a autoria e garantir que o documento não mudou | identificar e autenticar um usuário ou entidade |
| Dependência | precisa de certificado digital para ser gerada | emitido por uma AC |

*(p. 71, 92)*

> [!tip]- Lupa: quem emite o quê na ICP-Brasil
> **A ideia:** a cadeia é hierárquica. Cada nível assina o certificado do nível de baixo, e <mark style="background:#fff88f">a raiz assina o próprio</mark>.
>
> ```text
> ITI (AC-RAIZ)
>    │ certifica
>    ▼
> ACs de primeiro nível
>    │ certificam
>    ▼
> pessoas, empresas e equipamentos
> ```
>
> **E a AR?** Só atende o usuário: confere documentos, valida o pedido e o encaminha à AC.
>
> **Erro clássico:**
> - Dizer que a AC-Raiz emite certificado para o usuário final ou que <mark style="background:rgba(255,0,0,0.25)">a AR emite certificado</mark> (Consulplan, TRF-2 2016, p. 79-80).
> - Pôr a AR no topo, a pegadinha já registrada acima.

> [!example]- Cobrado em prova (FGV, questões do PDF Flu. 1: hash, assinatura e certificado)
> - FGV, TCE-TO 2022 → hash forte: difícil achar duas entradas com o mesmo hash; erradas: mesma entrada com saídas diferentes, reverter a entrada, pequena mudança com pequena mudança no hash, tamanhos diferentes de saída (gab. B) (p. 101).
> - FGV, DPE-MT 2015 → hash deve ter o menor número possível de colisões; saída de tamanho fixo (gab. E) (p. 128).
> - FGV, CONDER 2013 → característica dos hashes criptográficos: baixo número de colisões (gab. C) (p. 137).
> - FGV, ALE-RO 2018 → exemplos de hash criptográfico: MD5 e SHA1 (gab. E) (p. 109).
> - FGV, TCE-SE 2015 → assinatura digital e hashing: RSA e MD5 (gab. C) (p. 126).
> - FGV, SEPOG-RO 2017 → para integridade e autenticidade, o cliente calcula o resumo e o cifra com a sua chave privada (gab. B) (p. 115).
> - FGV, TJ-BA 2014 → código que comprova autenticidade e integridade = assinatura digital (gab. B) (p. 119).
> - FGV, PGE-RO 2015 → só a III certa: o *message digest* mostra se a mensagem mudou, mas não o que nem quanto (gab. C) (p. 120).
> - FGV, TJ-PI 2015 → a assinatura digital garante a integridade do conteúdo; erradas: série A "de sigilo", certificação com "a mesma finalidade da criptografia" (gab. B) (p. 114).
> - FGV, MP-BA 2017 → I, II e III certas: a assinatura não garante sigilo, o certificado identifica o autor, a assinatura revela alterações (gab. E) (p. 117).
> - FGV, IBGE 2017 → mecanismo de autenticação baseado em chaves públicas e privadas = certificado digital (gab. B) (p. 117).
> - FGV, SEPOG-RO 2017 → no certificado do servidor, além do número de série e da validade, vai a chave pública do servidor (gab. C) (p. 116).
> - FGV, TJ-RS 2020 → certificados eletrônicos no Brasil são emitidos por autoridades certificadoras (gab. A) (p. 107).
> - FGV, DPE-RO 2015 → a autenticidade do certificado é garantida pela assinatura digital da certificadora que o gerou; errada: a AR assina o certificado (gab. A) (p. 123).
> - FGV, IBGE 2017 → certas I (cadeia desatualizada torna o certificado não confiável) e II (revogados na lista da AC, por ponto de distribuição); errada III (autoassinado não pode estar na cadeia) (gab. A) (p. 113).
> - FGV, DPE-RJ 2014 → revogado, o certificado entra na lista de certificados revogados (LCR/CRL) (gab. E) (p. 132).
> - FGV, DPE-RJ 2014 → certificado A3 é armazenado em hardware criptográfico (gab. B) (p. 134).
> - FGV, CONDER 2013 → incorreta: "o número serial é globalmente único entre as ACs" (é único só na AC emissora) (gab. B) (p. 137).

### Gestão de Continuidade de Negócio (PCN)
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

*Fonte: Estratégia, "TI para SEFAZ-RS", aula 2 (Plano de Continuidade de Negócio e Contingência), atualizada em 22/10/2026.*

O tema gira em torno de dois princípios: **manter a disponibilidade** e **não perder a informação**. O **PCN** é o desenvolvimento **preventivo** de estratégias e planos de ação para que os serviços essenciais sejam identificados e preservados após um desastre, até o retorno à situação normal. *(Estratégia, PCN, p. 3-4)*

- A forma mais básica de evitar perda é <mark style="background:#fff88f">**duplicar** a informação</mark>: em discos diferentes, em servidores diferentes, em datacenters diferentes e distantes entre si, para suportar catástrofes regionais. *(p. 4-5)*
- **Hot site**: os dois datacenters funcionam ativamente e compartilham recursos; se um falha, não há prejuízo de dados nem de disponibilidade.
- **Cold site**: <mark style="background:rgba(255,0,0,0.25)">ambiente preparado, mas inativo</mark>; em caso de falha há um <mark>pequeno intervalo de indisponibilidade</mark>, o tempo de "ligar" o novo datacenter.
- ⚠️ O uso de ambientes temporários alternativos <mark style="background:rgba(255,0,0,0.25)">**não é obrigatório**</mark>: depende da criticidade e do custo. O CESPE (TJDFT 2015) trocou "pode" por "deve", e o item estava errado. *(p. 4, 19)*
- Os planos precisam ser <mark style="background:#fff88f">**testados periodicamente**</mark> (ex.: subir o cold site de vez em quando). Uma auditoria do PCN verifica se ele é exequível e se o pessoal está treinado (CESPE, EBSERH 2018). *(p. 5, 17)*
- ⚠️ Manter os recursos em duplicidade <mark style="background:rgba(255,0,0,0.25)">**não é condição necessária**</mark>: há técnicas por paridade (RAID 5 e 6), e a criticidade decide (CESPE, EBSERH 2018). *(p. 17)*

**Os quatro subplanos do PCN** *(p. 5)*

| Subplano | Função |
| --- | --- |
| **Plano de Contingência (emergência)** | usado em <mark>último caso</mark>, quando todas as prevenções falharam; define as necessidades e ações mais imediatas |
| **Plano de Administração de Crises** | define <mark>funções e responsabilidades</mark> das equipes envolvidas no acionamento da contingência, antes, durante e depois da ocorrência |
| **Plano de Recuperação de Desastres** | planeja a volta da empresa aos <mark>níveis originais de operação</mark>, <mark style="background:rgba(255,0,0,0.25)">depois de controlada a contingência</mark> e passada a crise |
| **Plano de Continuidade Operacional** | restabelece o funcionamento dos <mark>principais ativos</mark> que suportam as operações, <mark style="background:rgba(255,0,0,0.25)">reduzindo o tempo de queda</mark>; exemplo: queda da conexão com a internet |

O plano de ações do PCN deve prever, entre outros: como o PCN é ativado; quem o ativa e por qual procedimento; quem é consultado antes e informado depois; quem vai para onde e quando; quais serviços ficam disponíveis, onde e quando; e como a informação será comunicada. *(p. 5-6)*

> [!tip]- Lupa: os quatro subplanos
> **A ideia:** cada subplano cuida de um <mark style="background:#fff88f">momento diferente da crise</mark>.
>
> | O enunciado diz | Subplano |
> | --- | --- |
> | "Quem faz o quê na crise" | **Administração de Crises** |
> | "Deu tudo errado, ação imediata" | **Contingência** |
> | "Voltar a operar os ativos principais o quanto antes" (o exemplo é a internet que caiu) | **Continuidade Operacional** |
> | "Passada a crise, voltar ao nível original de operação" | **Recuperação de Desastres** |
>
> **Erro clássico:**
> - A FCC (DPE-AM 2017) descreveu os quatro planos e embaralhou os nomes nas alternativas. A única correta associava o "retome seus níveis originais de operação" à <mark style="background:rgba(255,0,0,0.25)">Recuperação de Desastres</mark>.
> - Também é errado tratar o PCN como sinônimo do Plano de Recuperação de Desastres, que é subplano dele (FCC, DPE-RS 2017).
>
> *(p. 24-26)*

**NBR 15999 (norma antiga; o tema está hoje na ABNT NBR ISO 22301 e 22313): Gestão de Continuidade de Negócio (GCN)** *(p. 6-16)*

As bancas cobram a norma de forma tangencial. O ciclo segue o **PDCA** e tem a **gestão do programa de GCN** no centro, quatro etapas ao redor e, na camada externa, a **inclusão da GCN na cultura da organização**:

1. **Entendimento da organização** (requisitos de continuidade): análise de impacto nos negócios (AIN); identificação das **atividades críticas**, cuja perda teria o maior impacto no menor tempo; requisitos de recursos; avaliação de ameaças às atividades críticas; escolhas de mitigação (reduzir a chance e o período de interrupção, limitar o impacto); aprovação pela alta direção. *(p. 8-10)*
2. **Determinação das estratégias de GCN**: dependem do período máximo de interrupção tolerável, dos custos e das consequências de não agir. Cobrem os recursos <mark>pessoas, instalações, tecnologia, informação, suprimentos e partes interessadas</mark>. *(p. 10-11)*
3. **Desenvolvimento e implementação da resposta**: estrutura simples para confirmar a natureza e a extensão do incidente, tomar e manter o controle e comunicar-se com as partes interessadas; é aqui que o PCN é criado. O PCN pode ser executado <mark>integral ou parcialmente</mark>, em qualquer etapa da resposta. *(p. 11-14)*
4. **Exercício, teste, manutenção e análise crítica**: testes realistas, planejados e acordados, que minimizem o risco de interrupção. *(p. 15)*

- **Gestão do programa**: participação da alta direção; designação de responsabilidades (governança); <mark>criação e manutenção da documentação</mark> (política, escopo, AIN, avaliação de riscos, estratégias, programas de conscientização e de treinamento, planos de incidentes, de continuidade e de recuperação, agenda de testes, contratos e acordos de nível de serviço). *(p. 7-8)*
- **Cultura**: <mark style="background:#fff88f">**conscientização**</mark> (consulta à equipe, discussão em informativos e reuniões, intranet, aprendizado com incidentes, testes e visitas a locais alternativos) e **treinamento**. *(p. 15-16)*

⚠️ Como as bancas cobram:
- A documentação de continuidade pertence à **gestão do programa** (CESPE, TRE-BA 2017).
- Discutir a GCN em informativos e comunicados diários é **conscientização** (CESPE, TRE-BA 2017).
- Os recursos da estratégia incluem **instalações e informações** (FCC, Pref. Teresina 2016).
- O PCN pode ser testado na totalidade, parcialmente ou por **simulações**, e os testes são periódicos, não únicos (FCC, TRT-14 2015).
- Regras de confidencialidade, integridade e disponibilidade são da ISO 27001/27002, não do PCN (FCC, TRT-24 2016).
- Quantificar e priorizar riscos é <mark style="background:#fff88f">gestão de riscos (ISO 27005)</mark>, embora a GCN faça a identificação e a avaliação das ameaças às atividades críticas (CESPE, TJDFT 2015).

*(p. 17-29)*

> [!info]- Ponte
> - [[P2 - Tecnologia da Informação#BACKUP]]: backup completo, incremental e diferencial é a primeira linha para não perder a informação.
> - [[P2 - Tecnologia da Informação#Princípios Básicos (Pilares da Segurança da Informação)]]: o PCN serve à disponibilidade.
> - [[P2 - Tecnologia da Informação#- ISO/IEC 27002 — Controles de Segurança da Informação]]: as regras de C, I e D ficam na família 27000, não no PCN.
> - [[P2 - Tecnologia da Informação#ITIL 4]] e [[P2 - Tecnologia da Informação#COBIT 2019]]: a continuidade reaparece como prática de gerenciamento de continuidade de serviço (ITIL) e como objetivo DSS04, continuidade gerenciada (COBIT).

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q59 (gab. D · oficial, definitivo)
> **Trecho usado:** "1. Entendimento da organização (requisitos de continuidade): análise de impacto nos negócios (AIN); identificação das atividades críticas, cuja perda teria o maior impacto no menor…"
> **Como cobrou:** troca de termo — BIA é da continuidade (ISO 22301), não da ISO 31000; a certa é "(D) F – V – F."
> **Pendência:** a nota não traz a ISO 22301 nem a ISO 31000.
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q59]]

### Banco de dados e noções de SQL
- [ ] status [dom:: 2.5] [peso:: 3]

### Gerenciamento de Processos de Negócio (BPM/BPMN)
- [ ] status [dom:: 3] [peso:: 3]


#### - Business Process Management — BPM

##### 1. Gerenciamento de Processos de Negócio (BPM)
- [x] status [dom:: 3] [peso:: 3] ✅ 2026-09-18

**A ideia em uma frase:** BPM é uma disciplina gerencial que <mark style="background:#fff88f">trata o trabalho de ponta a ponta</mark>, em ciclo contínuo, para entregar valor ao cliente; a tecnologia apoia, não lidera.

Segundo o Wikipédia, BPM é um conceito que une **gestão de negócios** e **tecnologia da informação** com foco na **otimização dos resultados** das organizações **por meio da melhoria dos** **processos de negócio**.

> _“Gerenciamento de processo de negócio (BPM- Business Process Management) representa uma nova forma de visualizar as operações de negocio que vai além das estruturas funcionais tradicionais.”_ (PBM CBOK, 2013, p.33)

A banca CESPE/CEBRASPE já definiu o BPM da seguinte maneira:

> O **BPM** trata de como os processos são executados para que melhorias possam ser realizadas e os processos possam ser gerenciados, o que possibilita uma melhor tomada de decisões e uma visão do negócio como um todo

**1.1 Propósito do CBOK:**

O propósito primário do guia é **identificar** e **fornecer** uma visão geral de áreas do conhecimento reconhecidas e aceitas como boas práticas no gerenciamento de processos.

É organizado em **9 áreas de conhecimento**
![[Captura de Tela 2026-08-19 às 12.16.15.png|360]]

**1.2 Processo**

> Processo é uma agregação de atividades e comportamentos executados por humanos ou máquinas para alcançar um ou mais resultados.

**1.3 Processo de Negócio**

O Guia BPM CBOK define **“processo de negócio”** como um trabalho que **entrega valor** para os **clientes** ou **apoia/gerencia** **outros processos**. Sendo assim, podemos classificar os processos de negócios em três tipos: primário, de suporte e de gerenciamento.

**1.3.1 Processo Primário**

É um processo tipicamente **interfuncional** ponta a ponta (e até interorganizacional ponta a ponta) que **agrega valor diretamente para o cliente**.

 **1.3.2 Processo de suporte**

Existe para prover **suporte a processos primários,** mas também pode prover suporte a outros processos de suporte (processos de suporte de segundo nível, terceiro nível e sucessivos) ou processos de gerenciamento. A diferença principal entre os processos primários e os de suporte é que processos de suporte entregam valor para outros processos e não diretamente para os clientes.

**1.3.3 Processo de gerenciamento**

Tem o propósito de para **medir, monitorar, controlar** atividades e administrar o presente e o futuro do negócio. Processos de gerenciamento, assim como os processos de suporte, não agregam valor diretamente para os clientes, mas são necessários para assegurar que a organização opere de acordo com seus objetivos e metas de desempenho.

![[Captura de Tela 2026-08-19 às 12.17.49.png|950]]

**1.4 O que o BPM é e o que não é** *(Estratégia, BPM, p. 24-28, 88)*

Conceitos fundamentais do BPM segundo o CBOK:

- é uma **disciplina gerencial** e uma **capacidade básica interna**; <mark>não é prescrição de estrutura de trabalho, metodologia ou conjunto de ferramentas</mark>;
- visa entregar valor ao cliente e trata o trabalho **ponta a ponta**, orquestrando as atividades ao longo das funções de negócio;
- trata **o quê, onde, quando, por quê, como e por quem** o trabalho é realizado;
- os processos devem ser gerenciados em **ciclo contínuo**, para manter a integridade e permitir a transformação;
- requer investimento em capacidades, desenvolvidas ao longo de uma **curva de maturidade**, e exige **novos papéis e responsabilidades**;
- <mark>a tecnologia tem papel de apoio, não de liderança</mark>;
- a implementação é **decisão estratégica** e requer **patrocínio da liderança executiva**;
- processos intensivos em conhecimento devem ser identificados e tratados de forma adequada.

Os **quatro pilares** do BPM são valores, crenças, liderança e cultura. *(p. 88)*

⚠️ A FUNDATEC (AFRE-RS 2014) deu a definição "conjunto de atividades ou comportamentos executados por humanos ou máquinas para alcançar uma ou mais metas" e pediu o termo do BPM: **processo** (não negócio, projeto ou disciplina). *(p. 113-114)*

##### 2. Modelagem de processos de negócio
- [x] status [dom:: 3] [peso:: 3] ✅ 2026-09-18

Modelagem de processos de negócio é o conjunto de atividades envolvidas na **criação de representações de processos de negócio** existentes ou propostos.

O propósito da modelagem é **criar uma representação do processo** de maneira completa e precisa sobre seu funcionamento.

**2.1 Diagrama, mapa ou modelo de processos**

- **DIAGRAMA:** Retrata os principais elementos de um fluxo de processo;
- **MAPA:** Fornece uma **visão abrangente** dos principais componentes de um processo;
- **MODELO**: Implica a representação de um determinado estado do negócio (atual/futuro) e dos respectivos recursos envolvidos;

![[Captura de Tela 2026-08-19 às 12.18.38.png|780]]

**2.2 Notações de modelagem de processos** 

Das notações de modelagem de processos, a mais cobrada em prova é a BPMN, que será estudada em mais detalhes em outro momento.

O BPM**N** é a **N**otação da modelagem de processo.

**2.3 Notações e abordagens de modelagem** *(Estratégia, BPM, p. 33-49, 89-90)*

| Notação | Característica |
| --- | --- |
| **BPMN** | padrão com conjunto próprio de notações e ícones, útil para apresentar o modelo a públicos-alvo diferentes |
| **Fluxograma** | conjunto simples e limitado de símbolos <mark>não padronizados</mark>; entendimento rápido do fluxo |
| **EPC** (*Event-driven Process Chain*) | eventos como gatilhos ou resultados de uma etapa; útil para conjuntos complexos de processos |
| **UML** | notações técnicas de diagramação orientadas à descrição de requisitos de sistemas de informação |
| **IDEF** | destaca entradas, saídas, mecanismos, controles e a relação entre níveis de detalhe superior e inferior |
| **VSM** (*Value Stream Mapping*) | símbolos intuitivos que mostram a eficiência do processo pelo uso de recursos e pelo tempo |
| **Cadeia de valor** | captura as atividades que agregam valor ao cliente; dá visão geral, não detalhada |
| **SIPOC** | *Supplier, Input, Process, Output, Customer*: enfatiza as fontes das entradas e o alvo das saídas |
| **Dinâmica de sistemas** | visão dinâmica do desempenho dos sistemas de negócio |

| Abordagem | Quando usar |
| --- | --- |
| **Bottom-up** | centrada em fluxo de trabalho e tarefas; melhor para modelar o funcionamento de áreas funcionais |
| **Top-down** | esforços de transformação que começam pelo modelo de estado futuro e depois definem o que fazer para implementá-lo |
| **Middle-out** | une as duas anteriores |

**Referência Biliográfica:**

BPM CBOK: Guia para o Gerenciamento de Processos de Negócio. Corpo Comum do Conhecimento – ABPMP BPM CBOK, Association of Business Process Management Professionals.

##### 3. Análise de Processos
- [x] status [dom:: 3] [peso:: 3] ✅ 2026-09-18

O primeiro passo para **definir um novo processo** ou **atualizar** um que já exista é criar um entendimento comum do estado atual ("**AS-IS**") do processo e como ele cumpre seus objetivos. 

A análise de processos é essencial para avaliar **como** os processos de negócio **estão operando**.

**Quando efetuar a análise?** 

pode ser realizada:

- em resposta a desvios em desempenho de processos ou
- acionada por eventos externos ou temporais (análise programada).

**Análise SWOT**

SWOT = **_S_**_trenghts, Weakness,_ **_O_**_pportunities,_ **_T_**_hreats_

ou FOFA ( **F**orças, **O**portunidades, **F**raquezas e **A**meaças)

![[Captura de Tela 2026-08-19 às 12.19.36.png|767]]


**3.1 Métodos e técnicas da análise** *(Estratégia, BPM, p. 50-60, 91-92)*

- **Levantamento de informações**: pesquisa; entrevista; workshop estruturado; conferência via web; observação direta; <mark style="background:#fff88f">fazer em vez de observar</mark>; análise de vídeo; situação de atividades.
- **Atividades comuns** <mark style="background:#fff88f">a qualquer metodologia</mark> de análise: handoff, regras de negócio, análise de capacidade, gargalo, variação, custo, envolvimento humano, controle de processos e sistemas de informação.

| Técnica | Descrição |
| --- | --- |
| **Benchmarking** | compara o desempenho do processo com processos semelhantes de organizações do mesmo segmento e aprende com as melhores práticas delas |
| **Análise SWOT** | compara a organização com concorrentes diretos: <mark>visão interna</mark> (forças e fraquezas) e <mark>visão externa</mark> (oportunidades e ameaças) |
| **Melhores práticas em outros segmentos** | estuda processos semelhantes fora do próprio segmento (ou modelos de referência), para escapar do "pensamento de grupo" |

⚠️ Na SWOT, forças e fraquezas são a visão **interna**; oportunidades e ameaças, a **externa**. A QUADRIX (SERPRO 2013) montou alternativas que invertem esses lados. *(p. 92, 114)*

Responsabilidades de alguns papéis


##### 4. Desenho de Processos
- [ ] status [dom:: 2] [peso:: 3]

**Desenho de processos** é a definição formal de objetivos e entregáveis e a organização das atividades e regras necessárias para produzir um resultado desejado. Inclui ordenar as atividades num fluxo e associar competências, equipamentos e suporte. Representa o estado futuro, o **TO-BE** ("como será"). *(Estratégia, BPM, p. 61-63, 93)*

- <mark>A mudança começa pelo entendimento do estado atual (AS-IS)</mark>; não se começa do zero, como se a organização não tivesse passado.
- A cultura organizacional influencia os processos e pode gerar consequências não intencionais quando o novo processo é implantado.
- Escopo interfuncional e ponta a ponta leva a <mark style="background:#fff88f">mudança mais estratégica</mark> e a compromisso de longo prazo; um problema específico leva a escopo reduzido, centrado no fluxo de trabalho.

| Nível do modelo | O que mostra |
| --- | --- |
| 1 | visão do processo interfuncional ou ponta a ponta |
| 2 | subprocessos que decompõem o processo por afinidade, objetivo ou resultado desejado |
| 3 | inter-relacionamento com as áreas funcionais onde o trabalho é realizado |
| 4 | subprocessos conectados às atividades executadas |
| 5 | atividades decompostas nas tarefas que geram a saída |

**Simulação de processos** (incidência média) é um teste de hipótese ou prova de conceito sobre a dinâmica do processo. Exige dados para simular o processo matematicamente sob vários cenários e ferramentas que permitam criar cenários dinamicamente, definindo recursos, tempo e custo estimados, distribuição de ocorrências e prioridade de processamento (CESPE, MEC 2011). *(p. 66)*

##### 5. Gerenciamento de Desempenho de Processos
- [ ] status [dom:: 2] [peso:: 3]

O **desempenho de um processo** é o seu rendimento em termos de tempo, custo, capacidade e qualidade. O gerenciamento ocorre no nível do fluxo de processo (interfuncional) e no do fluxo de trabalho (intrafuncional). *(Estratégia, BPM, p. 69-70, 95)*

| Dimensão | O que mede |
| --- | --- |
| Tempo | duração do processo, do início ao término |
| Custo | valor, normalmente monetário, associado ao processo |
| Capacidade | montante ou volume de saídas viáveis do processo |
| Qualidade | percentual do real em relação ao ótimo ou máximo |

| Termo | Definição | Exemplo do PDF |
| --- | --- | --- |
| **Medida** | quantificação de dados num padrão de qualidade aceitável (exatidão, completude, consistência, temporalidade); <mark>representa um dado</mark> | 10 cm |
| **Métrica** | extrapolação de medidas, conclusão com base em dados finitos; <mark>representa uma informação</mark> | número de defeitos ÷ produção total |
| **Indicador** | representação simples ou intuitiva de uma métrica ou medida para facilitar a interpretação <mark>quando comparada a uma referência ou alvo</mark> | — |

⚠️ O CESPE (STJ 2015) deu a definição de indicador e a atribuiu à métrica: errado. *(p. 70-71)*

**Maturidade** (escala de 1 a 5): no nível 1 só se espera "fazer o trabalho e entregar o que o cliente quer"; no 2 há alguns indicadores de tempo, custo, capacidade e qualidade; no 3 eles passam a ser ponta a ponta e ligados ao foco do cliente; no 4 derivam dos objetivos estratégicos; no 5 gerenciamento e medição se fundem num só elemento. Segundo o CBOK, os modelos de maturidade se baseiam no **CMMI** (IBFC, INEP 2012). *(p. 71-72)*

O CBOK lista **doze características** dos indicadores de desempenho de processos (PPI): alinhamento, responsabilidade, tendência, acionável, poucos em número, fácil de entender, equilibrados e vinculados, transformador, padronizado, orientado a contexto, reforçado e relevante. *(p. 73)*

> [!tip]- Lupa: medida × métrica × indicador
> **A ideia:** é uma escada: dado, depois informação, depois <mark style="background:#fff88f">informação comparada a uma meta</mark>.
>
> ```text
> MEDIDA      "10 cm"
>    │
>    ▼
> MÉTRICA     "defeitos ÷ produção total"
>    │        já é uma conta feita sobre
>    │        medidas
>    ▼
> INDICADOR   essa razão num painel,
>             ao lado da meta
> ```
>
> Exemplo ilustrativo (sem lastro): taxa de 2% de defeitos num velocímetro cuja faixa verde vai até 3%.
>
> **Erro clássico:** dar a definição de indicador ("de forma simples e intuitiva", <mark style="background:rgba(255,0,0,0.25)">"comparada a uma referência ou alvo"</mark>) e chamar de métrica (CESPE, STJ 2015, p. 70-71).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#Indicadores de TI: KPI]]: o mesmo vocabulário de indicadores aparece aplicado à TI.
> - [[P2 - Tecnologia da Informação#3. Análise de Processos]]: o AS-IS fornece a linha de base que os indicadores comparam.


##### 6. Transformação de Processos
- [ ] status [dom:: 2] [peso:: 3]

A transformação de processos vai da melhoria contínua ao redesenho, à reengenharia e à mudança de paradigma. Automatizar processos desorganizados pode ter consequências desastrosas, e <mark>o fim de uma transformação radical dá início a um ciclo de melhoria contínua</mark>. *(Estratégia, BPM, p. 73-81, 96)*

| Tipo | Natureza | Ideia-chave |
| --- | --- | --- |
| **Melhoria** (BPI) | incremental | ajustes específicos; usar abordagens de melhoria <mark>não implica</mark> que a organização pratique BPM |
| **Redesenho** | holística, a partir do processo existente | "repensar ponta a ponta o que o processo faz hoje"; <mark>meio-termo entre melhoria e reengenharia</mark> |
| **Reengenharia** | radical | repensar fundamental e desenho radical para melhorias dramáticas; começa do zero ("jogue tudo fora", Hammer e Champy); foco nos resultados, não nas tarefas |
| **Mudança de paradigma** | ruptura | inovar para tornar a organização única: estratégia do **oceano azul** (criar novas demandas) em vez do oceano vermelho (competir em mercados existentes) |

Abordagens de melhoria *(p. 75-77)*:

- **Lean** (Sistema Toyota de Produção): reduz perdas. Os **sete desperdícios** do mapeamento da cadeia de valor são <mark>defeitos, movimentação, excesso de produção, transporte, estoque, processamento e espera</mark> (IBFC, INEP 2012).
- **Six Sigma**: elimina defeitos com base em fatos e dados estatísticos; seis desvios-padrão entre a média e o limite de especificação mais próximo; <mark>no máximo 3,4 defeitos por milhão de oportunidades</mark>.
- **TQM** (*Total Quality Management*): práticas para satisfazer ou exceder os requisitos do cliente, com ênfase em medição e controle de processo; é <mark style="background:#fff88f">precursor do Six Sigma</mark>.

⚠️ A reengenharia **não** é orientada à melhoria contínua (CESPE, TRE-ES 2010); modelagem e redesenho não são técnicas equivalentes (CESPE, SEEDF 2016). *(p. 78-80)*

> [!tip]- Lupa: melhoria × redesenho × reengenharia
> **A ideia:** a régua é <mark style="background:#fff88f">quanto do processo atual sobrevive</mark>.
>
> ```text
> MELHORIA      pequenos ajustes no que
>               existe (Lean, Six Sigma, TQM)
>
> REDESENHO     repensar o processo inteiro,
>               mas partindo do atual
>
> REENGENHARIA  descartar o atual e começar
>               do zero, com mudança radical
> ```
>
> Criar um mercado novo em vez de competir é **mudança de paradigma**.
>
> **Erro clássico:** ligar a reengenharia à <mark style="background:rgba(255,0,0,0.25)">melhoria contínua</mark> ou à inclusão gradual de controles (CESPE, TRE-ES 2010, p. 79-80).

##### 7. Organização e Tecnologias de BPM
- [ ] status [dom:: 2] [peso:: 3]

**Organização do gerenciamento de processos** (incidência baixíssima) *(Estratégia, BPM, p. 81-83, 97)*

- Com a maturidade, a estrutura passa a incorporar uma <mark style="background:#fff88f">dimensão horizontal de processos ponta a ponta</mark>, ao lado do comando e controle de cima para baixo.
- Papéis mais comuns: **dono**, **gerente**, **analista**, **designer** e **arquiteto** de processos; uma pessoa pode acumular papéis.
- **Conselho de BPM** (líderes executivos, gestores funcionais e donos de processos): <mark style="background:#fff88f">alinha processos à estratégia</mark> e pode resolver conflitos entre processos e alocar recursos. Outros organismos: **escritório de processos** e **centros de excelência**.
- **Gerenciamento corporativo de processos (EPM)**: <mark style="background:#fff88f">alinha o portfólio de processos à estratégia</mark>; tem três requisitos (estrutura de medição centrada no cliente, diagrama esquemático de processo em nível corporativo, plano de gerenciamento e transformação).

**Tecnologias de BPM** *(p. 83-85)*

| Tecnologia | Função |
| --- | --- |
| **BPA** (*Business Process Analysis*) | modelagem em múltiplas dimensões: diagrama fluxos com informações sobre operações, problemas e volume |
| **EA** (*Enterprise Architecture*) | modela o negócio por fluxos de trabalho e de dados, ligando hardware e software ao negócio; visão de alto nível, sem simulação nem decomposição detalhada |
| **BRMS** (*Business Rules Management Systems*) | estabelece, formaliza e organiza as regras de negócio |
| **BPMS** (*Business Process Management Suite*) | reúne um pouco de cada ferramenta: modelagem, regras, <mark>simulação</mark>, automação e acompanhamento de desempenho |
| **BAM** (*Business Activity Monitoring*) | <mark style="background:rgba(255,0,0,0.25)">monitora o desempenho em tempo real</mark> e emite alertas de não conformidade |
| **SOA** e **EAI** | princípios de infraestrutura que dão suporte ao BPMS; o EAI cria adaptadores para acessar sistemas legados |
| **Repository** | repositório corporativo com informações sobre o funcionamento da organização (dono do processo, ligações, métricas, regras) |

⚠️ BPA, EA e *repository* são as tecnologias de **modelagem** de processos (CESPE, TRE-PE 2016). *(p. 85-86)*

> [!info]- Ponte
> - [[P2 - Tecnologia da Informação#Conceitos de Governança de TI]]: o conselho de BPM é uma estrutura de governança, e o quadro de papéis dessa seção separa dono de processo e gestor de processo.


#### - Business Process Model and Notation — BPMN

##### 1. Business Process Model and Notation (BPMN)
- [x] status [dom:: 2] [peso:: 3] ✅ 2026-09-18

**A ideia em uma frase:** BPMN é a notação padrão para desenhar processos, e <mark style="background:#fff88f">cada diagrama mostra uma visão</mark>: o processo por dentro (orquestração), a troca de mensagens (coreografia) ou a interação entre organizações (colaboração).

- O BPMN é um conjunto de convenções gráficas para descrever processos de negócios, **especificamente projetada** para coordenar a <mark style="background:#fff88f">**sequência de processos** e a **troca de mensagens**</mark> existente **entre processos**.

> Notação padrão para o desenho de fluxogramas em Processos de Negócios que refere-se um conjunto de regras e convenções, determinando como os fluxogramas devem ser desenhados (WHITE, 2006)

De acordo com Chinosi e Trombetta (2012), o BPMN pode modelar três tipos diferentes de Processos de Negócios usando três sub-modelos:

1. **Processos de negócio privados (internos):**
2. focalizam geralmente o ponto de vista de uma única organização do negócio e definem as atividades internas da organização.
3. O fluxo da sequência do processo está contido dentro de um único pool e não pode cruzar os seus limites.
4. **Processos de negócio abstratos (públicos):** 
5. representam as interações entre um processo empresarial privado e outro processo ou participante externo.
6. Somente as atividades que são usadas para comunicação para fora do processo de negócio privado e os mecanismos de controle de fluxo apropriados são incluídos no processo abstrato.
7. **Processos de negócio colaborativos de B2B (Business-to-Business):**
8. descrevem as interações entre duas ou mais entidades de negócio.
9. Os diagramas de processos são geralmente de um ponto de vista global. As interações são descritas como as sequências de atividades e as trocas de mensagens entre os participantes.

**1.1 Diagrama de Orquestração**

- **Propósito Principal:** Representar um processo de negócio padrão.
![[Captura de Tela 2026-08-19 às 12.24.24.png|815]]

**1.2 Diagrama de Coreografia**

- Focaliza a forma como os participantes trocam mensagens, demonstrando a comunicação entre os eles;
- É a representação dos processos e suas interações;
- Demonstra o comportamento esperado entre os participantes;
- É o contrato de negócio de interação entre os participantes.

![[Captura de Tela 2026-08-19 às 12.25.00.png|766]]

![[Captura de Tela 2026-08-19 às 12.25.22.png|687]]

![[Captura de Tela 2026-08-19 às 12.25.47.png|705]]
![[Captura de Tela 2026-08-19 às 12.26.10.png|715]]

![[Pasted image 20260821153917.png]]

**Na imagem acima, o primeiro gateway da esquerda para direita é o "Garfo" ou "Fork" e o segundo (mais a direita) é o Join, ou seja, a convergência do fluxo, aonde temos as duas entradas que devem ser concluídas para que a única saída aconteça.**

**1.3 Submodelos do BPMN 2.0** *(Estratégia, BPMN, p. 11-17)*

| Submodelo | O que representa |
| --- | --- |
| **Orquestração: processo privado** | Também chamado de *workflow*: processo interno que <mark>não atravessa pools nem limites organizacionais</mark>. Pode ser **executável** (modelado para rodar segundo a semântica do BPMN) ou **não executável** (só documenta o comportamento). |
| **Orquestração: processo público** | Interação entre um processo privado e outro participante. Mostra **só as atividades que se comunicam com o outro participante**, ou seja, os fluxos de mensagem e a ordem deles. |
| **Coreografia** | Interações entre dois ou mais participantes, <mark>sem processo mestre que controle e coordene os demais</mark>. Cada processo sabe que faz parte de uma composição. |
| **Colaboração** | Chamada de **Processo Global** em versões anteriores. Interação entre duas ou mais entidades de negócio (B2B), com o fluxo especificado em todas: dois processos públicos se comunicando. |
| **Conversação** | Uso particular da colaboração: as piscinas em geral não contêm processo; é uma relação lógica de trocas de mensagens. |

⚠️ A coreografia **não tem controlador central**: o CESPE (MPOG 2015) errou ao dizer que ela o tem "assim como os processos privados". Coreografia e conversação são **diagramas de interação** (FCC, Infraero 2011). A conversação representa a relação das trocas de informação, e a coreografia, o fluxo das mensagens (CESPE, FUB 2013). *(p. 14, 17)*

> [!tip]- Lupa: orquestração × coreografia × colaboração
> **A ideia:** a pergunta é "quem dirige o fluxo?".
> - **Orquestração:** um processo dirige as próprias atividades.
> - **Coreografia:** <mark style="background:#fff88f">ninguém dirige</mark>; há só a ordem das mensagens entre participantes.
> - **Colaboração:** aparecem os pools de cada participante e as mensagens entre eles.
>
> ```text
> O que o desenho mostra?
> ├─ um só pool, nada sai dele
> │    └─ processo privado
> ├─ só as atividades que conversam
> │  com o exterior
> │    └─ processo público
> ├─ atividade com faixas, com o nome
> │  de dois participantes
> │    └─ tarefa de coreografia
> └─ dois pools com processo detalhado e
>    fluxos de mensagem entre eles
>      └─ colaboração
> ```
>
> A tarefa de coreografia foi o símbolo do AFRE-RS 2018 (CESPE), cujo gabarito é "tarefa de coreografia que representa uma interação entre dois participantes" (p. 15).
>
> **Erro clássico:**
> - Dar à coreografia <mark style="background:rgba(255,0,0,0.25)">um controlador central</mark> (CESPE, MPOG 2015).
> - Chamar coreografia e conversação de conectores, artefatos ou subprocessos, quando são diagramas de interação (FCC, Infraero 2011).
>
> *(p. 14-15)*

###### Materiais Complementares de Consulta
- [ ] status [dom:: 1] [peso:: 3]

- [**Guia Simplificado de Boas Práticas em Modelagem de Processos com BPMN**](https://www.ufmg.br/dti/wp-content/uploads/2019/01/POP-0001-ANEXO-A-Guia-simplificado-de-boas-praticas-em-modelagem.pdf) do departamento de TI da UFMG
- **blog da iprocess** (Algumas postagens desse blog já foram cobradas em provas da área fiscal):

- [Um guia para iniciar estudos em BPMN (I)](https://blog.iprocess.com.br/2012/11/um-guia-para-iniciar-estudos-em-bpmn-i-atividades-e-sequencia/)
- [Um guia para iniciar estudos em BPMN (II): Gateways](https://blog.iprocess.com.br/2012/11/um-guia-para-iniciar-estudos-em-bpmn-ii-gateways/)
- [Um guia para iniciar estudos em BPMN (III): Eventos de Início e Fim](https://blog.iprocess.com.br/2012/12/um-guia-para-iniciar-estudos-em-bpmn-iii-eventos-de-inicio-e-fim/)
- [Um guia para iniciar estudos em BPMN (IV): Eventos Intermediários](https://blog.iprocess.com.br/2012/12/um-guia-para-iniciar-estudos-em-bpmn-iv-eventos-intermediarios/)
- [Um guia para iniciar estudos em BPMN (V): Subprocessos](https://blog.iprocess.com.br/2012/12/um-guia-para-iniciar-estudos-em-bpmn-v-subprocessos/)
- [Um guia para iniciar estudos em BPMN (VI): Swimlanes e Artefatos](https://blog.iprocess.com.br/2013/01/um-guia-para-iniciar-estudos-em-bpmn-vi-swimlanes-e-artefatos/)

- Para os diversos tipos de Gateways (muuuuuuito cobrados em provas), há um post com animações do meso blog da iprocess, vale a pena conferir:
- [https://blog.iprocess.com.br/2021/05/diferencas-entre-os-gateways-de-bpmn-com-animacoes/](https://blog.iprocess.com.br/2021/05/diferencas-entre-os-gateways-de-bpmn-com-animacoes/)

- Indo mais além, sobre diagramas de conversação e coreografia:
- [https://blog.iprocess.com.br/2013/08/bpmn-2-0-novos-diagramas-e-elementos-introducao-a-coreografia/](https://blog.iprocess.com.br/2013/08/bpmn-2-0-novos-diagramas-e-elementos-introducao-a-coreografia/)
- [https://blog.iprocess.com.br/2014/06/novos-diagramas-e-elementos-introducao-a-conversacao/](https://blog.iprocess.com.br/2014/06/novos-diagramas-e-elementos-introducao-a-conversacao/)
- [Poster-Resumo “BPMN 2.0 - Notação e Modelo de Processo de Negócio”](http://www.bpmb.de/images/BPMN2_0_Poster_PT.pdf)


##### 2. Elementos do BPMN: eventos, atividades e gateways
- [ ] status [dom:: 2] [peso:: 3]

Os elementos do BPMN se dividem em **cinco categorias** *(Estratégia, BPMN, p. 15-16, 37-46)*:

| Categoria | Elementos |
| --- | --- |
| **Objetos de fluxo** | eventos, atividades, gateways |
| **Dados** | objeto de dados, dado de entrada, dado de saída, armazenamento de dados |
| **Objetos de conexão** | fluxo de sequência, fluxo de mensagem, associação, associação de dados |
| **Partições** | piscinas (*pools*) e raias (*lanes*) |
| **Artefatos** | grupo e anotação de texto |

⚠️ Eventos e gateways pertencem à mesma categoria (objetos de fluxo); **grupos** são artefatos (QUADRIX, Dataprev 2012). *(p. 16)*

**Eventos**: representam o que acontece ao longo de um processo ou de uma coreografia. Afetam o fluxo e em geral têm uma causa (*trigger*) ou um impacto (*result*). *(p. 17-19)*

| Evento | Forma | Uso |
| --- | --- | --- |
| **Inicial** (*start event*) | círculo de <mark>linha simples</mark> | ponto onde o processo começa; é recomendável que todo processo tenha um |
| **Intermediário** (*intermediate event*) | círculo de <mark>borda dupla</mark> | ocorrência prevista durante o processo, ligada por fluxo de sequência |
| **Final** (*end event*) | círculo de <mark>linha grossa</mark> | ponto onde o processo termina; pode haver mais de um, para términos diferentes |

O PDF não detalha os gatilhos (mensagem, timer, link, múltiplo etc.) por julgar o custo-benefício ruim. Mesmo assim, a FCC já cobrou que **não existe evento de fim do tipo Timer** (SEFAZ-SP 2009, Agente Fiscal de Rendas). *(p. 19-20)*

**Atividades**: trabalho realizado numa etapa do processo; são de dois tipos, **tarefa** e **subprocesso**. *(p. 20-27)*

A **tarefa** é atômica (o menor nível de granularidade) e é desenhada como retângulo de bordas arredondadas, com a descrição dentro.

| Tarefa | Característica |
| --- | --- |
| Abstrata | a mais usada nos estágios iniciais do desenho do processo |
| De serviço | ocorre automaticamente, <mark>sem intervenção humana</mark>; o ícone são **<mark style="background:rgba(255,0,0,0.25)">duas engrenagens sobrepostas</mark>** (FCC, Infraero 2011) |
| De recebimento | recebe mensagem; parecida com o evento intermediário de recebimento |
| De envio | envia mensagem; parecida com o evento intermediário de envio |
| De usuário | uma pessoa executa **com auxílio de um sistema** |
| De execução de script | o motor de processos executa automaticamente um script definido na modelagem |
| Manual | uma pessoa executa **sem** qualquer intervenção de sistema |
| De regra de negócio | envia informações a um motor de regras (*Business Rules Engine*) e recebe o resultado do cálculo |

O **subprocesso** abstrai um conjunto lógico de atividades com propósito específico. Aparece **contraído** (símbolo [+] na base) ou **expandido** (mostra as atividades internas).

| Subprocesso | Característica |
| --- | --- |
| Incorporado | herda as características do processo em que está; <mark>não pode conter pools nem lanes</mark> |
| Reutilizável | referência ao diagrama de outro processo, reutilizado no fluxo |
| Eventual | pode ou não acontecer; o início depende de um **evento**, não da sequência do fluxo |
| Transacional | atividades que devem ocorrer numa **única transação** (ex.: operação bancária) |

**Gateways (desvios)**: losangos que controlam o fluxo, criando caminhos alternativos ou paralelos e unificando fluxos. Permitem modelar, além do "caminho feliz", as exceções conhecidas do negócio. *(p. 28-36)*

| Gateway | Marca | Comportamento |
| --- | --- | --- |
| **Exclusivo** | losango vazio ou com **X** | avalia condições e ativa <mark>apenas um caminho</mark> (funciona como "ou"); na junção, segue quando um dos caminhos chega |
| **Inclusivo** | **círculo** no centro | ativa <mark>um ou mais caminhos</mark>, em combinações diferentes ("e/ou"); só segue depois de concluir os fluxos que chegam |
| **Paralelo** | sinal de **+** | não avalia condição: <mark>todos os caminhos</mark> que saem dele são executados ao mesmo tempo; também sincroniza os fluxos paralelos que chegam |
| **Complexo** | figura na p. 30 | comportamento específico de ramificação ou convergência definido por expressão (ex.: seguir quando 3 de 5 fluxos chegarem) |
| **Baseado em eventos** | figura na p. 30 | a continuação depende de um evento; segue só o caminho do evento que ocorrer **primeiro**; nas saídas, apenas eventos ou tarefas de recebimento |

> [!tip]- Lupa: qual gateway?
> **A ideia:** o gateway responde a <mark style="background:#fff88f">"quantos caminhos seguem daqui, e quem decide?"</mark>.
>
> ```text
> O que o enunciado diz?
> ├─ "apenas um", "ou isso ou aquilo"
> │    └─ EXCLUSIVO (X ou vazio)
> ├─ "um ou mais", "todas as combinações
> │  possíveis"
> │    └─ INCLUSIVO (círculo)
> ├─ "todos, sem avaliar condição",
> │  "simultaneamente"
> │    └─ PARALELO (+)
> ├─ "aguardar uma mensagem, um prazo ou
> │  outra condição"
> │    └─ BASEADO EM EVENTOS
> └─ regra numérica de sincronização
>      └─ COMPLEXO
> ```
>
> **Nas provas e no PDF:**
> - **Inclusivo:** linhas de investigação que podem seguir em paralelo ou não (FCC, MP-PE 2018, p. 31-32).
> - **Baseado em eventos:** FCC, SEPLAG-Recife 2019, p. 36. No exemplo do PDF, a empresa envia uma cotação e, ou o pedido é confirmado, ou o <span class="g-prazo">prazo de 15 dias</span> vence e o pedido é cancelado (p. 35).
>
> **Erro clássico:** trocar marca e comportamento. No FCC SEPLAG-Recife 2019 as alternativas erradas diziam que <mark style="background:rgba(255,0,0,0.25)">o paralelo executa só uma</mark> das tarefas seguintes e que o exclusivo permite tarefas simultâneas (p. 36).

> [!info]- Ponte
> - [[P2 - Tecnologia da Informação#1. Business Process Model and Notation (BPMN)]]: a imagem de fork e join no fim desse heading é um gateway paralelo dividindo e depois juntando o fluxo.
> - [[P2 - Tecnologia da Informação#2. Modelagem de processos de negócio]]: o BPMN é uma das notações do BPM CBOK; as outras estão no quadro de notações.

##### 3. Conexões, Partições e Artefatos
- [ ] status [dom:: 2] [peso:: 3]

**Objetos de conexão** *(Estratégia, BPMN, p. 37-42)*

| Conector | Traço | Uso |
| --- | --- | --- |
| **Fluxo de sequência** | linha <mark>sólida</mark>, seta <mark>preenchida</mark> | ordem em que as atividades são executadas; cada fluxo tem uma só origem e um só destino; há o fluxo condicional e o fluxo padrão |
| **Fluxo de mensagem** | linha <mark>tracejada</mark>, ponta vazada e pequeno círculo na origem | comunicação entre **dois participantes (pools)**; mostra quem envia e quem recebe, não a sequência |
| **Associação** | linha <mark>pontilhada</mark>, com ou sem seta em "v" | liga informações e artefatos a objetos de fluxo |
| **Associação de dados** | — | move dados entre objetos de dados, propriedades, entradas e saídas de atividades ou processos |

**Dados** (incidência baixa) *(p. 37)*

| Elemento | Característica |
| --- | --- |
| Objeto de dados (*data object*) | conjunto de informações no contexto de um processo, atividade ou troca de mãos (*handoff*); página com a ponta dobrada |
| Dado de entrada (*data input*) | evento externo ao processo que pode ser lido por uma atividade |
| Dado de saída (*data output*) | variável disponível como resultado da execução de um processo completo |
| Armazenamento (*data store*) | local onde o processo lê e escreve dados, como uma base de dados ou um sistema de arquivos |

**Partições** *(p. 42-44)*

- **Piscina (*pool*)**: representação gráfica de um <mark style="background:#fff88f">participante do processo</mark>. Usada quando o diagrama envolve duas entidades de negócio separadas; especifica "quem faz o quê".
- **Raia (*lane*)**: <mark style="background:#fff88f">subpartição de uma piscina</mark>, que define o escopo e o responsável por cada parte do processo. Se a piscina é a organização, cada raia pode ser um departamento.

⚠️ Para mostrar, dentro do pool da organização, quem executa cada atividade departamental (vendas, contabilidade), o símbolo é a **lane** (FCC, TRT-8 2010). *(p. 44)*

**Artefatos** (incidência baixa) *(p. 44-46)*

- **Grupo**: retângulo de bordas arredondadas e linha tracejada que destaca atividades para documentação ou análise. <mark>Não influencia o fluxo</mark> e pode cruzar lanes e pools (FCC, TRT-MG, item adaptado).
- **Anotação de texto**: área de texto marcada por uma borda lateral, conectada ou não a um elemento.

> [!tip]- Lupa: sequência × mensagem × associação
> **A ideia:** olhe o traço.
>
> | Fluxo | Traço | Para quê |
> | --- | --- | --- |
> | **Sequência** | sólido, seta cheia | ordem dentro do processo |
> | **Mensagem** | tracejado, ponta vazada e bolinha na cauda | comunicação entre participantes |
> | **Associação** | pontilhado | só pendura uma informação num elemento (anotação, objeto de dados) |
>
> A mensagem <mark style="background:#fff88f">sempre cruza a fronteira entre pools</mark>.
>
> **Erro clássico:**
> - A FCC (ALE-SP 2010) descreveu "seta inteira com ponta preenchida" e "seta tracejada com ponta vazada e círculo na cauda" para que se respondesse fluxo de sequência e fluxo de mensagem.
> - O CESPE (STJ 2018) mostrou um <mark style="background:rgba(255,0,0,0.25)">fluxo de mensagem</mark> e o chamou de fluxo de sequência.
>
> *(p. 41)*

### Conceitos de Governança de TI
- [ ] status [dom:: 2] [peso:: 3]


Os seguintes atores são comumente mencionados em frameworks de governança de TI e segurança da informação, como o COBIT ou a ISO/IEC 27001:

|**Ator**|**Papel**|
|---|---|
|**Gestor da Informação**|Responsável por <mark style="background:rgba(255,0,0,0.25)">definir e gerenciar as autorizações de acesso lógico</mark>, garantindo que as permissões estejam alinhadas com as políticas de segurança da informação.|
|**Gestor de Processo**|Supervisiona a execução de processos específicos, mas não gerencia diretamente as autorizações de acesso.|
|**Usuário**|Utiliza os sistemas e recursos de informação com base nas permissões concedidas. Não gerencia autorizações.|
|**Gestor do Usuário**|Supervisiona as atividades dos usuários e pode solicitar alterações de permissões, mas <mark style="background:rgba(255,0,0,0.25)">não decide sobre as autorizações de acesso</mark>.|
|**Custodiante do Recurso**|Responsável pela proteção física e integridade dos recursos de informação (ex.: servidores, bancos de dados). Não gerencia acesso lógico.|
|**Administrador de Sistemas**|Configura e mantém os sistemas, incluindo a <mark style="background:rgba(255,0,0,0.25)">implementação das autorizações de acesso definidas pelo gestor da informação</mark>.|
|**Auditor de Segurança**|Verifica se as autorizações de acesso estão em conformidade com as políticas de segurança e regulamentações.|
|**Proprietário do Ativo**|Define a classificação e a criticidade dos ativos de informação, influenciando as políticas de acesso.|
|**Comitê de Segurança**|Define as políticas e diretrizes gerais de segurança da informação, incluindo o gerenciamento de acesso.|
|**Analista de Segurança**|Implementa controles de segurança e monitora o acesso aos sistemas para detectar violações ou irregularidades.|
|**Dono do Processo**|Responsável por garantir que os processos sob sua responsabilidade estejam alinhados com as políticas de segurança, incluindo o acesso lógico.|

#### - ISO/IEC 27002 — Controles de Segurança da Informação
- [ ] status [dom:: 2] [peso:: 3]

-- Na verdade, <mark style="background:rgba(255,0,0,0.25)">são 4 tipos de controles</mark> apontados na Norma ISO 27002/2022. **São eles: 1. Controles Organizacionais, 2. Controles de Pessoal, 3. Controles Físicos e <mark style="background:rgba(255,0,0,0.25)">4. Controles Tecnológicos</mark>. Vejamos abaixo uma descrição sobre isso:**
> Os controles da ISO 27002 são <mark style="background:rgba(255,0,0,0.25)">referenciados no Anexo da ISO 27001</mark>, para apoio à implementação de um Sistema de Gestão de Segurança da Informação (SGSI).

<font color="#548dd4"><mark style="background:rgba(255,0,0,0.25)">Tipos de Controles:</mark>  </font>
**Preventivos:** controles que são projetados para **IMPEDIR** uma ameaça  
**Detectivos:** controle que são projetados para **DETECTAR** uma ameaça  
**Corretivos:** controles que são projetados para **CORRIGIR** uma ameaça  
  
<font color="#76923c">Propriedades de Segurança da Informação  </font>
<mark style="background:rgba(255,0,0,0.25)">Confidencialidade</mark>  
Integridade  
Disponibilidade  

<font color="#31859b">Conceitos de Segurança Cibernética</font>  
Identificar  
Proteger  
Detectar  
Responder

![[Pasted image 20260829185258.png]]

- **Broken Access Control** → **2. Permitir ações que necessitem de login sem que o login tenha sido feito.**  
    Falhas de controle de acesso permitem que usuários executem ações sem a devida autorização.
    
- **Injection** → **4. Utilizar <mark style="background:rgba(255,0,0,0.25)">dados inseridos pelo usuário sem validação</mark>.**  
    Caracteriza ataques como SQL Injection e Command Injection.
    
- **Cryptographic Failures** → **3. Transmitir senhas em claro.**  
    Indica uso inadequado ou ausência de criptografia para proteger dados sensíveis.
    
- **Identification and Authentication Failures** → **1. Permitir ataques por força bruta ou outros ataques automatizados.**  
    Relaciona-se a falhas nos mecanismos de autenticação.

### Gestão de Projetos (PMBOK 7)
- [ ] status [dom:: 2] [peso:: 3]

*Fonte: Estratégia, "TI para SEFAZ-RS", aula 12 (PMBOK 7), atualizada em 22/10/2026. Os nomes de princípios e domínios são do Guia PMBOK 7ª ed. (PMI, 2021).*

#### O que mudou no PMBOK 7
- [ ] status [dom:: 2] [peso:: 3]

| Mudança | Descrição |
| --- | --- |
| **Padrão baseado em princípios** | os padrões baseados em processos são prescritivos; a 7ª edição passa a se basear em <mark>princípios</mark>, com foco nos resultados pretendidos e menos nos entregáveis, e se adapta a abordagens preditivas, adaptativas e híbridas |
| **Visão sistêmica** | projetos existem para agregar valor à organização e às partes interessadas, não só para gerar entregas; as <mark>áreas de conhecimento da edição anterior foram reorganizadas em oito domínios de desempenho</mark> |
| **Tailoring** | ganha capítulo próprio (antes eram considerações dentro de cada área) |
| **Modelos, métodos e artefatos** | agrupamento de alto nível, sem prescrever quando, como ou quais ferramentas usar |
| **PMIstandards+** | plataforma digital que complementa a versão impressa |

*(p. 4-10, 151-153)*

**Conceitos-chave** *(p. 155-156)*

| Termo | Definição |
| --- | --- |
| **Projeto** | esforço <mark>temporário</mark> empreendido para criar um produto, serviço ou resultado <mark>único</mark>; <mark style="background:rgba(255,0,0,0.25)">tem início e fim</mark> |
| **Programa** | grupo de projetos, subprogramas e atividades gerenciados de forma coordenada para obter benefícios que não viriam se fossem gerenciados individualmente |
| **Portfólio** | projetos, programas, subportfólios e operações gerenciados em grupo para alcançar objetivos estratégicos |
| **Resultado** | consequência final de um processo ou projeto; foca nos benefícios e no valor |
| **Sistema de entrega de valor** | atividades estratégicas para construir, sustentar ou promover a organização; <mark style="background:rgba(255,0,0,0.25)">portfólios, programas, projetos, produtos e operações</mark> podem fazer parte dele |
| **Valor** | benefício, importância ou utilidade de algo |

Projetos produzem valor ao criar um novo produto, serviço ou resultado; ao gerar contribuições sociais ou ambientais positivas; ao aprimorar eficiência, produtividade, eficácia ou capacidade de resposta; e ao viabilizar a transição para o estado futuro desejado. *(p. 12, 156)*

**Funções associadas a projetos**: supervisão e coordenação; objetivos e feedback claros (cliente ≠ usuário final); facilitação e apoio; realização do trabalho; aplicação de especialização; orientação e insight comerciais; recursos e orientações (ex.: patrocinador); manutenção da governança. *(p. 19-23, 157-159)*

**Ambiente do projeto**: fatores **internos** (ativos de processo, documentação de governança, ativos de dados e de conhecimento, cultura, infraestrutura, capacidade dos funcionários) e **externos** (mercado, influências sociais e culturais, ambiente regulatório, bancos de dados comerciais, pesquisa acadêmica, padrões do setor, considerações financeiras, ambiente físico). *(p. 24-25, 160)*

#### Valores e os 12 princípios
- [ ] status [dom:: 2] [peso:: 3]

Os **quatro valores** do gerenciamento de projetos são <mark>equidade, responsabilidade, respeito e honestidade</mark> (mnemônico do PDF: ERRHO). *(p. 31, 162)*

| # | Princípio | Palavra-chave |
| --- | --- | --- |
| 1 | <mark style="background:rgba(255,0,0,0.25)">Seja um administrador diligente, respeitoso e atencioso</mark> | administração (integridade, cuidado, confiabilidade, conformidade) |
| 2 | Crie um ambiente colaborativo para a equipe do projeto | equipe |
| 3 | Envolva-se de fato com as partes interessadas | partes interessadas |
| 4 | Concentre-se no valor | valor (necessidade, justificativa e estratégia do negócio) |
| 5 | Reconheça, avalie e reaja às interações do sistema | pensamento sistêmico |
| 6 | <mark style="background:rgba(255,0,0,0.25)">Demonstre comportamentos de liderança</mark> | liderança |
| 7 | Faça a adaptação de acordo com o contexto | tailoring |
| 8 | Crie qualidade nos processos e nas entregas | qualidade |
| 9 | Navegue pela complexidade | complexidade |
| 10 | Otimize as respostas aos riscos | risco |
| 11 | Adote a capacidade de adaptação e resiliência | adaptabilidade e resiliência |
| 12 | Aceite a mudança para alcançar o futuro estado previsto | mudança |

*(p. 34, 163)*

- **Qualidade** (princípio 8) se mede por: desempenho, conformidade, satisfação, uniformidade, eficiência e sustentabilidade. *(p. 171)*
- **Fontes de complexidade** (princípio 9): comportamento humano, comportamento do sistema, <mark style="background:#fff88f">incerteza e ambiguidade</mark>, inovação tecnológica. *(p. 172-173)*

> [!tip]- Lupa: princípio × domínio
> **A ideia:** princípio diz <mark style="background:rgba(255,0,0,0.25)">**como se comportar** (é uma frase de conduta, no imperativo)</mark>; domínio diz **onde se concentra o trabalho** (é uma área de foco, um substantivo).
>
> ```text
> Como o item vem escrito?
> ├─ no imperativo → PRINCÍPIO
> │    "navegue", "otimize", "aceite",
> │    "faça a adaptação"
> └─ como área → DOMÍNIO
>      "Partes Interessadas",
>      "Planejamento", "Incerteza"
> ```
>
> Partes interessadas e equipe aparecem nos dois lados (o "valor" é princípio; o domínio é "Entrega"): confira a forma da frase.
>
> **Erro clássico:** tratar os domínios como as antigas áreas de conhecimento.
> - FCC CGM-SP 2025: os domínios <mark style="background:#fff88f">**substituem** as dez áreas</mark> e são oito, entre eles a incerteza.
> - FCC TRT-7 2024: eles se relacionam de forma diferente em cada projeto, mas estão presentes em todos.
>
> *(p. 186, 196)*

#### Os 8 domínios de desempenho
- [ ] status [dom:: 2] [peso:: 3]

Domínio de desempenho é um <mark>grupo de atividades relacionadas, críticas para a entrega eficaz dos resultados do projeto</mark>. Os oito domínios são interativos, inter-relacionados e interdependentes, executados simultaneamente do início ao encerramento. Mnemônico do PDF: "A **PEPA** trabalhou, mas **ENTREGOU** uma **MEDIDA INCERTA**" (Partes interessadas, Equipe, Planejamento, Abordagem de desenvolvimento e ciclo de vida, Trabalho do projeto, Entrega, Medição, Incerteza). *(p. 82-83, 93, 175)*

| Domínio | Do que trata | Destaques |
| --- | --- | --- |
| **Partes interessadas** | relação de trabalho produtiva e acordo com os objetivos | parte interessada afeta, é afetada ou se sente afetada; <mark>não se trata de amizade</mark>; as partes interessadas mudam durante o projeto *(p. 84-85, 94)* |
| **Equipe** | cultura e ambiente para uma equipe de alto desempenho | propriedade compartilhada; liderança centralizada (gerente) × distribuída (equipes auto-organizadas, com facilitador) *(p. 86-90)* |
| **Abordagem de desenvolvimento e ciclo de vida** | <mark style="background:rgba(255,0,0,0.25)">abordagem, cadência e fases</mark> | preditiva (escopo, prazo e custo definidos no início; cascata), adaptativa (requisitos incertos e voláteis; iterativa e incremental), híbrida; <mark style="background:rgba(255,0,0,0.25)">cadência: entrega única, múltiplas, periódicas, contínua</mark> *(p. 90-100)* |
| **Planejamento** | organização e coordenação iniciais e contínuas | estimativas; cronograma preditivo × adaptativo; orçamento com reservas; comunicação, recursos físicos, aquisições e mudanças *(p. 101-109)* |
| **Trabalho do projeto** | processos, recursos físicos, aquisições e aprendizado | lean, retrospectivas e lições aprendidas; balanceamento de restrições; licitação, reunião com licitantes; conhecimento explícito × tácito *(p. 109-115)* |
| **Entrega** | escopo e qualidade esperados | requisito, EAP, definição de pronto (DoD), custo da qualidade *(p. 115-121)* |
| **Medição** | avaliar o desempenho e agir para mantê-lo | <mark style="background:rgba(255,0,0,0.25)">métrica, linha de base</mark>, painel de controle (dashboard); KPIs *leading* e *lagging*; o valor está nas conversas sobre os dados *(p. 121-124)* |
| **Incerteza** | riscos e incertezas | volatilidade, incerteza, complexidade, ambiguidade; risco pode ser positivo (oportunidade) ou negativo (ameaça); <mark>incerteza não é sempre negativa</mark> *(p. 124-128)* |

**Planejamento: estimativas e cronograma** *(p. 102-108)*

| Conceito | Definição |
| --- | --- |
| **Intervalo** | amplo no início (o PDF mostra -25% a +75%) e menor no fim (-5% a +10%) |
| **Exatidão** | assertividade da estimativa; quanto menor a exatidão, maior o intervalo |
| **Precisão** | grau de detalhe da estimativa: "dois dias" é mais preciso que "em algum momento desta semana" |
| **Confiança** | cresce com a experiência em projetos semelhantes |
| Determinística × probabilística | um único valor × série de valores com probabilidades |
| Absoluta × relativa | números reais (120 horas) × comparação com outras estimativas |
| Baseada em fluxo | tempo de ciclo e produtividade |
| **Compressão** (*crashing*) | reduz a duração ao menor custo incremental **adicionando recursos** |
| **Paralelismo** (*fast tracking*) | atividades normalmente sequenciais passam a correr em paralelo |
| Reserva de contingência × de gerenciamento | resposta a riscos identificados × atividades inesperadas dentro do escopo |

**Entrega: custo da qualidade (CDQ)** *(p. 118-121)*

| Categoria | Natureza | Exemplos |
| --- | --- | --- |
| **Prevenção** | custo da <mark>conformidade</mark>; evita defeitos | requisitos, planejamento e garantia da qualidade, treinamento |
| **Avaliação** | custo da <mark>conformidade</mark>; mede e monitora | <mark style="background:rgba(255,0,0,0.25)">verificação, auditorias da qualidade</mark>, avaliação de fornecedores |
| **Falha interna** | custo da <mark>não conformidade</mark>; antes de o cliente receber | desperdício, sucata, retrabalho, análise de falhas |
| **Falha externa** | custo da <mark>não conformidade</mark>; depois da entrega | devoluções, prejuízo à reputação |

⚠️ Como a FCC cobrou (CGM-SP 2025): trocou falha interna com falha externa e pôs prevenção no custo da não conformidade; o gabarito foi a avaliação (medir e monitorar a conformidade). *(p. 120-121)*

> [!tip]- Lupa: exatidão × precisão; compressão × paralelismo
> **A ideia:** <mark style="background:#fff88f">exatidão é acertar o alvo; precisão é o tamanho do detalhe</mark>. Compressão compra tempo com dinheiro; paralelismo compra tempo com risco.
>
> **Exatidão × precisão:** "o projeto custará entre 80 e 120 mil" é pouco preciso; se o custo final for 100 mil, foi exato.
>
> **Para recuperar atraso:**
>
> ```text
> O que você fez?
> ├─ pôs mais gente ou horas extras
> │  na atividade
> │    └─ COMPRESSÃO (crashing)
> └─ começou a atividade B antes de
>    terminar a A
>      └─ PARALELISMO (fast tracking)
> ```
>
> Exemplo ilustrativo (sem lastro) nos valores.
>
> **Erro clássico:**
> - Inverter as definições de exatidão e precisão.
> - Dizer que <mark style="background:rgba(255,0,0,0.25)">o paralelismo adiciona recursos</mark>.

#### Tailoring, modelos, métodos e artefatos
- [ ] status [dom:: 2] [peso:: 3]

**Tailoring** é a <mark>adaptação deliberada da abordagem, da governança e dos processos do gerenciamento de projetos</mark> para torná-los mais adequados a determinado ambiente e ao trabalho a realizar. É conduzido pelos princípios, pela cultura e pelos valores organizacionais. *(p. 128-133)*

- **O que se adapta**: <mark style="background:#fff88f">ciclo de vida e abordagem de desenvolvimento</mark>; processos (adicionar, modificar, remover); engajamento (pessoas, empoderamento, integração); ferramentas; métodos e artefatos.
- **Benefícios**: mais comprometimento da equipe, foco no cliente e uso mais eficiente dos recursos (entre outros).
- **Quatro etapas**: selecionar a abordagem inicial; tailoring da organização; tailoring do projeto; implementar melhorias contínuas.

⚠️ Como a FCC cobra: em 2024 a FCC (BAHIAGÁS; Pref. Jaboatão, Auditor Fiscal Tributário) pediu a definição de tailoring. O gabarito foi a "adaptação deliberada da abordagem, da governança e dos processos…", e os distratores falavam em execução idêntica em todos os projetos ou em artefato sempre sincronizado com os demais. *(p. 62-63, 191, 193)*

**Modelo** é a estratégia de pensamento para explicar um processo ou experiência; **método** é o meio de alcançar um resultado; **artefato** é um modelo, documento, saída ou entrega. *(p. 134)*

| Grupo | Exemplos do PDF |
| --- | --- |
| **Modelos** | OSCAR (resultado, situação, escolhas, ações, revisão); motivacionais (Drive: autonomia, maestria, propósito); mudança; Cynefin (simples, complicado, complexo, caótico) |
| **Métodos** | coleta e análise de dados (benchmarking, árvore de decisão, valor agregado, VME, fazer ou comprar, matriz probabilidade × impacto, causa-raiz, sensibilidade, Monte Carlo, SWOT); estimativas (análoga, paramétrica, ponto de função, relativa/planning poker, pontos de história, Wideband Delphi); reuniões e eventos (refinamento de backlog, planejamento de iteração, daily, revisão, retrospectiva, encerramento) |
| **Artefatos** | estratégia (business case, canvas, termo de abertura, roadmap); históricos e registros (backlog, premissas, riscos, partes interessadas); planos; gráficos de hierarquia (EAP e estruturas analíticas); dados e informações visuais (burndown/burnup…) |

*(p. 136-141)*

⚠️ A FCC cobrou a **estimativa análoga** (com dados históricos de projetos semelhantes) na Pref. Jaboatão 2024 e o **benchmarking** como comparação com práticas de outras prefeituras. *(p. 192, 194)*

> [!info]- Ponte
> - [[P2 - Tecnologia da Informação#6. Transformação de Processos]]: lean e lições aprendidas reaparecem no domínio Trabalho do projeto.
> - [[P2 - Tecnologia da Informação#3. Análise de Processos]]: benchmarking e SWOT, métodos de coleta e análise de dados do PMBOK, são técnicas de análise no BPM.

### ITIL 4
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

> [!example]- 🗺️ Mapa mental: ITIL 4: estrutura e função de cada peça
> ![[Mapa - ITIL 4.excalidraw]]

*Fonte: Estratégia, "TI para SEFAZ-RS", aula 13 (ITIL 4), atualizada em 22/10/2026, com base em AXELOS, ITIL Foundation, ITIL 4 Edition (2019).*

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q58 (gab. C · oficial, definitivo)
> **Trecho usado:** "Entrega de serviço | provedor | acordos formais (ex.: SLA), às vezes flexíveis |"
> **Como cobrou:** conceito — acordo entre áreas da mesma organização = SLA interno; a certa é "(C) Um acordo entre dois departamentos, equipes ou locais diferentes dentro da mesma organização corresponde a um SLA interno."
> **Pendência:** a nota não traz os tipos de SLA.
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q58]]

#### Conceitos-chave de gerenciamento de serviços
- [ ] status [dom:: 2] [peso:: 3]

A ITIL é um guia de **melhores práticas** para gerenciamento de serviços de TI; <mark>não é uma metodologia</mark>. Baseia-se em quatro elementos: Sistema de Valor de Serviço (SVS), modelo de quatro dimensões, princípios orientadores e 34 práticas de gerenciamento. *(Estratégia, ITIL 4, p. 3, 54)*

- **Serviço**: <mark>meio que permite a cocriação de valor</mark> ao facilitar os resultados que os clientes desejam, **sem que eles precisem gerenciar custos e riscos específicos**.
- **Gerenciamento de serviço**: conjunto de recursos organizacionais especializados para gerar valor aos clientes na forma de serviços.
- **Valor**: benefícios, utilidade ou importância percebidos; é subjetivo e <mark style="background:#fff88f">definido pelo consumidor</mark>. **Produto**: configuração de recursos que pode gerar valor.
- ⚠️ A ITIL 4 **retirou o ciclo de vida do serviço** da v3 (estratégia, desenho, transição, operação e melhoria contínua). *(p. 4)*

| Consumidor | Papel |
| --- | --- |
| **Cliente** | define os requisitos do serviço e assume a responsabilidade pelos resultados do consumo |
| **Usuário** | utiliza o serviço |
| **Patrocinador** | autoriza o orçamento para o consumo do serviço |

| | Utilidade | Garantia |
| --- | --- | --- |
| Em uma frase | <mark><mark style="background:rgba(255,0,0,0.25)">o que o serviço faz</mark></mark> | <mark><mark style="background:rgba(255,0,0,0.25)">como o serviço funciona</mark></mark> |
| Adequação | <mark style="background:rgba(255,0,0,0.25)">ao **propósito**</mark> (finalidade) | <mark style="background:rgba(255,0,0,0.25)">ao **uso**</mark> |
| Conteúdo | dar suporte ao desempenho do consumidor ou remover restrições dele | atender aos requisitos acordados: disponibilidade, capacidade, segurança e continuidade |

*(p. 5-7)*

O consumidor contribui para mitigar riscos ao participar da definição dos requisitos e dos resultados esperados (CESPE, APEX-Brasil 2021). *(p. 7)*

> [!tip]- Lupa: utilidade × garantia
> **A ideia:** um serviço só gera valor se fizer <mark style="background:#fff88f">a coisa certa (utilidade)</mark> e se fizer bem e de forma estável (garantia).
>
> | | Utilidade | Garantia |
> | --- | --- | --- |
> | A frase fala de | **funcionalidade**, para que o serviço serve, remover uma restrição | **disponibilidade, capacidade, segurança, continuidade** ou nível de serviço acordado |
> | Sistema de nota fiscal | emite a nota | fica no ar 99,9% do mês |
>
> A última linha é exemplo ilustrativo (sem lastro).
>
> **Erro clássico:** colar "adequado ao uso" na utilidade e "adequado ao propósito" na garantia; <mark style="background:rgba(255,0,0,0.25)">é o inverso</mark>.

#### Modelo de quatro dimensões
- [ ] status [dom:: 2] [peso:: 3]

O modelo de quatro dimensões existe para sustentar uma abordagem **holística** (relevância alta). *(Estratégia, ITIL 4, p. 8-13)*

| Dimensão | Abrange |
| --- | --- |
| **Organizações e pessoas** | papéis, responsabilidades, estruturas, cultura, equipes e competências; foco na criação de valor e não em "ilhas organizacionais" |
| **Informação e tecnologia** | informação e conhecimento necessários ao gerenciamento de serviços; tecnologias como blockchain, IA, aprendizado de máquina e nuvem |
| **Parceiros e fornecedores** | relacionamentos com outras organizações que ajudam a projetar, entregar e melhorar os serviços; contratos e acordos |
| **Fluxos de valor e processos** | <mark>como as partes da organização trabalham de forma coordenada e integrada</mark> para gerar valor; fluxo de valor = passos para criar e entregar; processo = atividades inter-relacionadas que transformam entradas em saídas |

As dimensões influenciam e são influenciadas por fatores externos: político, econômico, social, tecnológico, legal e ambiental. *(p. 9)*

| Relacionamento | Responsabilidade pelas saídas | Formalidade |
| --- | --- | --- |
| Suprimento de bens | fornecedor | contrato formal de suprimento |
| Entrega de serviço | provedor | acordos formais (ex.: SLA), às vezes flexíveis |
| Parceria de serviço | compartilhada entre provedor e cliente | metas compartilhadas, acordos flexíveis |

*(p. 11)*

⚠️ "Como as várias partes da organização trabalham de forma integrada e coordenada" é a dimensão **fluxos de valor e processos** (FGV, CGU 2021). A estrutura da ITIL 4 é o modelo de quatro dimensões mais o SVS, e governança e práticas ficam dentro do SVS (CESPE, TCE-RJ 2020). *(p. 12-13)*

#### Sistema de Valor de Serviço (SVS)
- [ ] status [dom:: 2] [peso:: 3]

O SVS (relevância altíssima) é o modelo que representa como todos os componentes e atividades da organização funcionam em conjunto para criar valor. *(Estratégia, ITIL 4, p. 13-15)*

- **Entradas**: <mark>oportunidade</mark> (possibilidade de gerar valor ou melhorar a organização) e <mark>demanda</mark> (necessidade ou desejo por produtos e serviços). Nem toda oportunidade é explorada e nem toda demanda é atendida.
- **Componentes**: princípios orientadores, governança, cadeia de valor de serviço, práticas e melhoria contínua.
- **Saída**: valor.

| Componente | Definição |
| --- | --- |
| Princípios orientadores | recomendações que orientam a organização <mark>em todas as circunstâncias</mark>; universais e duradouras |
| Governança | meio pelo qual a organização é dirigida e controlada |
| Cadeia de valor de serviço | modelo operacional com as principais atividades para gerenciar produtos e serviços |
| Práticas | recursos organizacionais destinados a executar um trabalho ou atingir um objetivo |
| Melhoria contínua | alinha práticas e serviços às necessidades de negócio em mudança |

**Os 7 princípios orientadores** *(p. 15-19)*

| Princípio | Ideia |
| --- | --- |
| **Foque no valor** | quem define o valor é o **consumidor** |
| **Comece onde você está** | não comece do zero sem ver o que pode ser aproveitado; entenda o estado atual |
| **Progrida iterativamente com feedback** | trabalho em partes menores, com feedback a cada etapa |
| **Colabore e promova a visibilidade** | parceria, transparência, informação visível |
| **Pense e trabalhe de forma holística** | o serviço como um todo: tecnologia, informação, pessoas, parceiros, acordos |
| **Mantenha a simplicidade e a praticidade** | elimine o que não gera valor; use o menor número de passos |
| **Otimize e automatize** | elimine desperdício e use tecnologia, mas com limites (não automatize tudo) |

**Governança** tem três atividades: **avaliar** ("onde estamos?"), **dirigir** ("para onde queremos ir?") e **monitorar** ("chegamos lá?"). *(p. 19-20)*

**Cadeia de valor de serviço (CVS)**: elemento central do SVS, flexível, com **6 atividades** que se combinam em fluxos de valor diferentes. *(p. 20-21)*

| Atividade | Propósito |
| --- | --- |
| Engajar | entender as necessidades das partes interessadas e manter bom relacionamento |
| Planejar | entendimento compartilhado da visão, do estado atual e da direção |
| Projeto e transição | garantir que produtos e serviços atendam às expectativas de qualidade, custo e prazo |
| Obter/construir | produzir os componentes (software, infraestrutura, rede) |
| Entregar e suportar | entregar os serviços nos níveis acordados |
| Melhorar | melhoria contínua, por meio de medições |

⚠️ <mark style="background:rgba(255,0,0,0.25)">O SVS contém a CVS e as práticas</mark>, e não o inverso: o CESPE (SEFAZ-CE 2021, Auditor Fiscal de TI) disse que a CVS é composta por práticas e pelo SVS, e o item estava errado. A FCC (COPERGAS 2023) comparou ITIL e COBIT; o gabarito destacou as 6 atividades da cadeia de valor, e o distrator dava à ITIL "5 princípios orientadores". *(p. 22, 145)*

> [!tip]- Lupa: SVS, CVS e práticas
> **A ideia:** são caixas uma dentro da outra. O SVS é a caixa grande (o sistema inteiro).
>
> ```text
> oportunidade/demanda
>       ▼
> SVS (o sistema inteiro)
> ├─ CVS: as 6 atividades
> │    engajar, planejar, projeto e
> │    transição, obter/construir,
> │    entregar e suportar, melhorar
> ├─ práticas: os 34 conjuntos de recursos
> │    gerenciamento de incidentes,
> │    mudanças etc.
> ├─ princípios
> ├─ governança
> └─ melhoria contínua
>       ▼
> valor
> ```
>
> **Passo a passo:** pergunte "isto é o sistema todo ou uma peça?". <mark style="background:#fff88f">Entradas e saídas são do SVS</mark>.
>
> **Erro clássico:**
> - <mark style="background:rgba(255,0,0,0.25)">Inverter a relação de continência</mark> (CESPE, SEFAZ-CE 2021).
> - Trocar o número de princípios (7) e de atividades da CVS (6).

#### As 34 práticas de gerenciamento
- [ ] status [dom:: 2] [peso:: 3]

São 34 práticas em três grupos (relevância altíssima): **14 de gerenciamento geral**, **17 de gerenciamento de serviços** e **3 de gerenciamento técnico**. *(Estratégia, ITIL 4, p. 22-25)*

| Geral (14) | Serviços (17) | Técnico (3) |
| --- | --- | --- |
| arquitetura; melhoria contínua; segurança da informação; conhecimento; medição e relatórios; mudança organizacional; portfólio; projetos; relacionamento; riscos; financeiro de serviços; estratégia; fornecedor; talento e força de trabalho | análise de negócios; catálogo de serviços; desenho de serviço; nível de serviço; disponibilidade; capacidade e desempenho; continuidade de serviço; monitoramento e eventos; central de serviço; incidentes; requisições de serviço; problemas; liberação; controle de mudanças; ativos de TI; configuração de serviço; teste e validação de serviço | implantação; infraestrutura e plataforma; desenvolvimento e gerenciamento de software |

> [!warning]- Conferir a tabela de grupos no PDF (p. 24-25)
> A extração do PDF embaralhou as três colunas da tabela original. A divisão acima segue a contagem 14/17/3 e as listas descritas nas p. 26-27 (gerais), 36-37 (serviços) e 51 (técnicas). Antes de decorar, confira a tabela da p. 24-25 no PDF.

**Destaques das práticas gerais** *(p. 26-34)*

- **Fornecedores**: quatro tipos, que são insourcing, outsourcing, *single source* (<mark style="background:#fff88f">um só fornecedor</mark>; confiabilidade e cooperação) e *multi-sourcing* (vários fornecedores; especialização).
- **Mudança organizacional ≠ controle de mudanças**: a primeira <mark style="background:rgba(255,0,0,0.25)">trata dos aspectos humanos das mudanças</mark> na organização (criar senso de urgência, gerenciar partes interessadas, gerenciar patrocinadores, comunicação); o controle de mudanças, prática de serviços, trata das mudanças em produtos e serviços.
- **Projetos**: cascata (requisitos conhecidos, estabilidade importa mais que velocidade) × ágil (requisitos incertos, velocidade importa mais).
- **Financeiro**: orçamentação (estimativas), contabilização (monitoramento) e cobrança (opcional, para quem visa lucro).
- **Medição e relatórios**: **CSF** (fator crítico de sucesso, <mark style="background:#fff88f">precondição para o resultado</mark>) × **KPI** (métrica para avaliar a probabilidade de atingir o resultado).
- **Riscos**: identificar, avaliar e tratar. **Portfólio**: de produtos/serviços, de projetos e de clientes (este mantido pelo relacionamento).
- **Arquitetura**: de negócio, de serviço, de sistemas de informação e dados, de tecnologia e de ambiente.
- **Segurança da informação**: equilíbrio entre prevenção, detecção e correção.

**Destaques das práticas de serviços** *(p. 35-50)*

| Prática | Propósito (palavras-chave) |
| --- | --- |
| **Gerenciamento de incidentes** | minimizar o impacto negativo, <mark>restaurando a operação normal o mais rápido possível</mark>; incidente = interrupção não planejada ou redução na qualidade de um serviço |
| **Gerenciamento de problemas** | reduzir a probabilidade e o impacto de incidentes <mark>identificando causas</mark> e gerenciando soluções de contorno e erros conhecidos; fases: identificação, controle do problema, controle do erro |
| **Requisições de serviço** | atender pedidos predefinidos que são parte normal do serviço (relatório, cartucho, acesso a pasta, equipamento) |
| **Central de serviço** | <mark>ponto único de contato com os usuários</mark>; captura incidentes e requisições; era função na v3 e é prática na v4 |
| **Controle de mudanças** | avaliar riscos, autorizar mudanças e gerenciar o calendário, para maximizar mudanças bem-sucedidas |
| **Ativos de TI** | ciclo de vida completo dos ativos (valor financeiro, contratos, da requisição à aposentadoria) |
| **Configuração de serviço** | informação confiável sobre itens de configuração e seus relacionamentos (BDGC) |
| **Monitoramento e eventos** | registrar mudanças de estado relevantes; eventos de informação, de alerta e de exceção |
| **Liberação** | disponibilizar para uso serviços e funcionalidades novos ou alterados |
| **Nível de serviço** | metas de desempenho baseadas no negócio |
| **Disponibilidade** × **continuidade** | níveis de disponibilidade acordados × disponibilidade e desempenho suficientes em caso de desastre |
| **Catálogo de serviços** | fonte única de informação sobre os serviços; o catálogo é **parte do portfólio** |

- Problema = causa (em potencial) de um ou mais incidentes; **erro conhecido** = <mark style="background:#fff88f">problema analisado e ainda não resolvido</mark>; **solução de contorno** = solução para problema ainda não totalmente resolvido. *(p. 44-45)*
- Na ITIL 4 incidentes e problemas <mark style="background:rgba(255,0,0,0.25)">**continuam** como práticas distintas</mark> (CESPE, ME 2020); não se espera achar a causa-raiz para resolver o incidente (PG-DF 2021, adaptada). *(p. 46-48)*
- Ativos de TI ≠ configuração: na v3 eram um processo só; na v4 são práticas separadas (FGV, SEFAZ-AM 2022). *(p. 40-42)*
- "Gerenciamento de acidente" não existe na ITIL. *(p. 53)*

**Práticas técnicas e tipos de implantação** *(p. 50-52)*

| Implantação | Como ocorre |
| --- | --- |
| **Faseada** (*phased*) | por fases, em parte do ambiente de produção |
| **Big Bang** | em todos os alvos de uma vez |
| **Contínua** (*continuous*) | componentes integrados, testados e implantados sempre que necessário |
| **Pull** | componentes num repositório; o usuário baixa quando quiser |

⚠️ Como a FCC cobra a ITIL: definição literal da prática e do tipo. COPERGAS 2023 pediu a implantação **Big Bang** (todos os destinos ao mesmo tempo); TRT-18 2022 classificou mudanças como **normal** (agendada, avaliada e autorizada), **emergencial** (fora do cronograma, autorização acelerada) e <mark style="background:rgba(255,0,0,0.25)">**padrão** (pré-autorizada, baixo risco, documentada)</mark>. *(p. 143-145)*

> [!tip]- Lupa: incidente × problema × requisição
> **A ideia:** <mark style="background:#fff88f">o incidente apaga o incêndio; o problema descobre por que ele começou</mark>; a requisição é um pedido normal, sem incêndio nenhum.
>
> ```text
> O que chegou à central de serviço?
> ├─ o serviço caiu ou piorou sem aviso
> │    └─ INCIDENTE
> │       meta: restaurar rápido
> ├─ a mesma falha se repete e alguém
> │  investiga a causa
> │    └─ PROBLEMA
> │       erro conhecido, solução de
> │       contorno
> └─ o usuário pede acesso, cartucho ou
>    relatório
>      └─ REQUISIÇÃO DE SERVIÇO
> ```
>
> **No exemplo da FGV (DPE-RJ 2018):** o segmento de rede que falhou sem aviso é incidente; a manutenção avisada e a senha bloqueada após cinco tentativas, não. *(p. 46-47)*
>
> **Erro clássico:**
> - <mark style="background:rgba(255,0,0,0.25)">Exigir a causa-raiz para fechar o incidente</mark>.
> - Dizer que a ITIL 4 fundiu incidente e problema numa só prática (CESPE, ME 2020).

> [!info]- Ponte
> - [[P2 - Fluência de Dados CD#SLA, OLA e contrato de apoio]]: os acordos que sustentam a prática de nível de serviço e a dimensão parceiros e fornecedores.
> - [[P2 - Fluência de Dados CD#Indicadores de TI: KPI]]: o KPI da prática de medição e relatórios.
> - [[P2 - Tecnologia da Informação#Gestão de Projetos (PMBOK 7)]]: a prática de gerenciamento de projetos (cascata × ágil) remete ao PMBOK 7.

### COBIT 2019
- [ ] status [dom:: 2] [peso:: 3] [prova:: 1]

> [!example]- 🗺️ Mapa mental: Pares do COBIT 2019
> ![[Mapa - Pares do COBIT 2019.excalidraw]]

*Fonte: Estratégia, "TI para SEFAZ-RS", aula 14 (COBIT 2019), atualizada em 22/10/2026, com base em ISACA, COBIT 2019 Framework: Introduction and Methodology.*

#### Conceito, públicos e benefícios
- [ ] status [dom:: 2] [peso:: 3]

O COBIT é um framework para a **governança e a gestão** empresarial de **Informação e Tecnologia (I&T)**. O termo I&T indica que o COBIT não se limita ao departamento de TI: abrange a informação e a tecnologia de toda a organização. É um framework "guarda-chuva", que abarca outros (ITIL, CMMI), e é alinhado a grandes padrões. *(Estratégia, COBIT 2019, p. 3)*

> [!example]- Prova anterior: FGV 2025 · CAGE-RS (Manhã) · Q63 (gab. C · oficial, definitivo)
> **Trecho usado:** "O COBIT é um framework para a governança e a gestão empresarial de Informação e Tecnologia (I&T). O termo I&T indica que o COBIT não…"
> **Como cobrou:** conceito — o COBIT alinha TI e negócio para gerar valor às partes interessadas; a certa é "(C) fornece um modelo de controle e governança que alinha TI e negócios para entregar valor às partes interessadas."
> **Lastro:** [[FGV 2025 - CAGE-RS - Auditor do Estado (Manhã)#Q63]]

**O que o COBIT não é** *(p. 4, 56)*: não é descrição completa do ambiente de TI; <mark>não é framework de processos de negócio</mark>; não é framework técnico de tecnologias; <mark>não prescreve decisões tecnológicas</mark>.

**Públicos** *(p. 4-5)*: internos (diretoria, gerência executiva, gerentes de negócio, gerentes de TI, provedores de garantia, gestão de riscos) e externos (reguladores, parceiros de negócio, fornecedores de TI).

**Benefícios da governança de I&T: o tripé** *(p. 6-7)*

| Objetivo | Ideia |
| --- | --- |
| **Realização de benefícios** | criar valor por meio da I&T e eliminar iniciativas e ativos que não geram valor suficiente |
| **Otimização de riscos** | tratar o risco de negócio associado à I&T; a entrega de valor cria valor e a gestão de riscos o <mark>preserva</mark> |
| **Otimização de recursos** | recursos apropriados, suficientes e eficazes (inclusive pessoas, dados e informações) para executar o plano estratégico |

**Melhorias do COBIT 2019** em relação ao COBIT 5 *(p. 7-8)*: flexibilidade e abertura (fatores de projeto e áreas de foco), atualidade e relevância, aplicação prescritiva (instanciação sob medida) e gerenciamento de desempenho alinhado ao CMMI.

#### Princípios: estrutura × sistema de governança
- [ ] status [dom:: 2] [peso:: 3]

Os princípios se dividem em dois grupos (relevância alta, "o tópico mais cobrado"). *(Estratégia, COBIT 2019, p. 8-12, 60-61)*

| Princípios da **estrutura (framework)** de governança, 3 | Princípios do **sistema** de governança, 6 |
| --- | --- |
| baseado em um modelo conceitual | fornecer valor para as partes interessadas |
| aberto e flexível | abordagem holística |
| <mark style="background:rgba(255,0,0,0.25)">alinhado a grandes padrões</mark> | sistema de governança dinâmico |
| | distinção entre governança e gestão |
| | adaptado às necessidades da empresa |
| | sistema de governança de ponta a ponta |

- **Governança**: avalia as necessidades, condições e opções das partes interessadas para definir objetivos equilibrados; <mark>define a direção</mark> por priorização e tomada de decisão; monitora desempenho e conformidade.
- **Gestão**: <mark>planeja, desenvolve, executa e monitora</mark> as atividades conforme a direção definida pela governança.
- **Sistema dinâmico**: quando um ou mais fatores de projeto mudam (estratégia, tecnologia), o impacto no sistema deve ser considerado.
- **Ponta a ponta**: o sistema cobre toda a empresa, não só a função de TI.

⚠️ Como as bancas cobram: a FGV (TJDFT 2022) usou como distratores "unificar governança e gestão", "concentrar-se apenas nas funções de TI" e "ser estático e imutável"; o gabarito foi satisfazer as partes interessadas e gerar valor a partir da I&T. A FCC (TRT-18 2022) inventou o princípio "*Static and Stable Governance System*"; o certo era *Tailored to Enterprise Needs*. *(p. 12-13, 130)*

> [!tip]- Lupa: os 3 princípios da estrutura × os 6 do sistema
> **A ideia:** a **estrutura** (framework) é o "manual" que serve para construir sistemas de governança; por isso seus princípios falam <mark style="background:#fff88f">do próprio modelo</mark>. O **sistema** é a governança funcionando dentro da empresa; por isso seus princípios falam da empresa.
>
> | | Estrutura (3) | Sistema (6) |
> | --- | --- | --- |
> | Princípios | conceitual, aberto, alinhado a padrões | valor, holística, dinâmico, governança ≠ gestão, sob medida, ponta a ponta |
> | O item fala de | "padrões", "modelo conceitual", "aberto e flexível" | partes interessadas, componentes, fatores de projeto, governança × gestão, empresa inteira |
>
> **Erro clássico:**
> - Trocar um princípio do sistema por um antônimo (<mark style="background:rgba(255,0,0,0.25)">"estático", "unificar governança e gestão", "só a TI"</mark>).
> - Contar 5 ou 9 em vez de <span class="g-num">3 + 6</span>. A novidade de 2019 foi justamente dividir os princípios nesses dois grupos (p. 54).

#### Componentes, áreas de foco e fatores de projeto
- [ ] status [dom:: 2] [peso:: 3]

**Componentes do sistema de governança** (7): fatores que, interagindo, formam a visão holística da I&T. *(Estratégia, COBIT 2019, p. 13-15, 62)*

| Componente | Descrição |
| --- | --- |
| Processos | práticas e atividades para atingir um objetivo |
| Estruturas organizacionais | entidades-chave na tomada de decisão |
| Princípios, políticas e frameworks | traduzem o comportamento desejado em orientação prática |
| Informação | a informação necessária ao funcionamento do sistema de governança |
| Cultura, ética e comportamento | fatores frequentemente subestimados |
| Pessoas, habilidades e competências | necessárias para decidir e executar |
| Serviços, infraestrutura e aplicações | tecnologias que processam a informação |

Componentes **genéricos** aplicam-se a qualquer situação e precisam ser personalizados; os **variantes** derivam dos genéricos e são feitos sob medida para uma área de foco. *(p. 15)*

**Áreas de foco**: <mark style="background:rgba(255,0,0,0.25)">temas de governança tratáveis por um conjunto de objetivos e componentes</mark>. Exemplos: pequenas e médias organizações, segurança cibernética, transformação digital, computação em nuvem, privacidade e DevOps. O número é <mark>virtualmente ilimitado</mark>, o que torna o COBIT aberto (CESPE, SEFAZ-AL 2021). *(p. 15-16)*

**Os 11 fatores de projeto** (*design factors*): influenciam o sistema de governança e o posicionam para o sucesso. *(p. 17-27, 63-71)*

| Fator | Opções |
| --- | --- |
| Estratégia organizacional | arquétipos: crescimento/aquisição, inovação/diferenciação, liderança em custo, serviço ao cliente/estabilidade (importância de 1 a 5) |
| Objetivos organizacionais | 13 objetivos corporativos (EG01-EG13) nas 4 dimensões do BSC |
| Perfil de risco | <mark style="background:rgba(255,0,0,0.25)">categorias de cenários de risco</mark> <mark style="background:rgba(255,0,0,0.25)">(probabilidade × impacto)</mark> |
| Problemas relacionados à I&T | pontos de dor (severidade de 1 a 3) |
| Cenário de ameaças | normal × alto |
| Requisitos de conformidade | baixo, normal, alto |
| Papel da TI | suporte, fábrica, inovação (*turnaround*), estratégica |
| Modelo de provimento | terceirização (*outsourcing*), nuvem, interno (*insourced*), híbrido |
| Métodos de implementação | ágil, DevOps, tradicional (cascata), híbrido (TI bimodal) |
| Estratégia de adoção de tecnologia | primeiro a mover, seguidor, adoção lenta |
| Tamanho da organização | grande (mais de 250 empregados em tempo integral) × pequena/média (50 a 250) |

| Papel da TI | Falha da TI afeta o negócio? | TI impulsiona inovação? |
| --- | --- | --- |
| Suporte | não | não |
| Fábrica | <mark>sim, impacto imediato</mark> | não |
| Inovação (*turnaround*) | não há dependência crítica | <mark>sim</mark> |
| Estratégica | sim | sim |

*(p. 26, 70)*

⚠️ A FCC cobra os fatores de projeto pelo nome em inglês. No TRT-18 2022, o gabarito foi *Turnaround*: a TI impulsiona processos inovadores, mas sem dependência crítica. Os distratores usavam nomes de outros fatores (*Risk Profile*, *Threat Landscape*) e *Outsourcing* com a definição de "fábrica". *(p. 127-128)*

**Cascata de objetivos** (relevância altíssima): desdobra as necessidades das partes interessadas em prioridades, em quatro níveis: <mark>necessidades das partes interessadas → objetivos corporativos → objetivos de alinhamento → objetivos de governança e gestão</mark>. O termo "objetivos de alinhamento" busca evitar a leitura de que se trata de metas internas do departamento de TI. *(p. 27-29)*

| Dimensão do BSC | Objetivos corporativos |
| --- | --- |
| Financeira | EG01 portfólio competitivo; EG02 risco de negócio gerenciado; EG03 conformidade com leis e regulamentos; EG04 qualidade da informação financeira |
| Cliente | EG05 cultura de serviço orientada ao cliente; EG06 disponibilidade e continuidade do negócio; EG07 qualidade da informação de gerenciamento |
| Interna | EG08 funcionalidade dos processos internos; EG09 custos dos processos; EG10 habilidades, motivação e produtividade; EG11 conformidade com políticas internas |
| Crescimento | EG12 programas de transformação digital; EG13 inovação de produtos e negócios |

*(p. 20, 66)*

#### Os 5 domínios e os 40 objetivos
- [ ] status [dom:: 2] [peso:: 3]

São 40 objetivos de governança e gestão em 5 domínios (relevância altíssima). Cada objetivo se relaciona a um processo de nome idêntico ou parecido e a componentes de outros tipos. <mark>Só o EDM é de governança</mark>, a cargo da diretoria; os outros quatro são de gestão. O PDF usa as siglas em português (ADM, APO, CAI, ESS, MAA) ao lado das originais. *(Estratégia, COBIT 2019, p. 29-33, 73)*

| Domínio | Foco | Objetivos |
| --- | --- | --- |
| **EDM/ADM**: <mark style="background:rgba(255,0,0,0.25)">Avaliar, Dirigir e Monitorar (governança)</mark> | avaliar opções estratégicas e direcionar | **5**: EDM01 modelo de governança; EDM02 realização de benefícios; EDM03 otimização de riscos; EDM04 otimização de recursos; EDM05 transparência (engajamento) das partes interessadas |
| **APO**: Alinhar, Planejar e Organizar | visão abrangente, portfólio, arquitetura, RH | **14**: 01 estrutura de gestão de TI; 02 estratégia; 03 arquitetura; 04 inovação; 05 portfólio; 06 orçamento e custos; 07 recursos humanos; 08 relacionamentos; 09 contratos de serviço; 10 fornecedores; 11 qualidade; 12 riscos; 13 segurança; 14 dados |
| **BAI/CAI**: Construir, Adquirir e Implementar | definição, aquisição e implementação de soluções | **11**: 01 programas; 02 requisitos; 03 identificação e construção de soluções; 04 disponibilidade e capacidade; 05 mudança organizacional; 06 mudanças de TI; 07 aceitação e transição de mudanças; 08 conhecimento; 09 ativos; 10 configuração; 11 projetos |
| **DSS/ESS**: Entregar, Servir e Suportar | entrega e suporte operacional | **6**: 01 operações; 02 solicitações de serviço e incidentes; 03 problemas; 04 continuidade; 05 serviços de segurança; 06 controles de processos de negócio |
| **MEA/MAA**: Monitorar, Avaliar e Analisar | desempenho, controle interno, conformidade | **4**: 01 desempenho e conformidade; 02 sistema de controle interno; 03 conformidade com requisitos externos; 04 garantia (*assurance*) |

*(p. 31-43, 75-82)*

**Novidades de 2019 nos domínios** (relevância alta): o antigo BAI01 foi desmembrado em **CAI01 (programas)** e **CAI11 (projetos)**; o APO ganhou o **APO14 (dados)**; o MAA ganhou o **MAA04 (garantia)**; EDM e ESS não mudaram. *(p. 54)*

⚠️ A FCC cobra o propósito do objetivo pelo código. No TRT-20 2024, o propósito do APO01 é "implementar uma abordagem de gestão consistente…"; na Pref. Jaboatão 2024, a falta de avaliação de desempenho e conformidade das atividades de TI levou ao APO11 (*Managed Quality*); na BAHIAGÁS 2024, a pergunta foi sobre o tripé do EDM (realização de benefícios). *(p. 124-126)*

> [!tip]- Lupa: governança (EDM) × gestão (APO, BAI, DSS, MEA)
> **A ideia:** governança decide para onde ir e confere se chegou; gestão faz a viagem.
>
> ```text
> GOVERNANÇA
> └─ EDM "Garantir/Assegurar…"
>      benefícios, riscos, recursos,
>      transparência, modelo de governança
>
> GESTÃO
> ├─ APO planejar e organizar
> │    estratégia, arquitetura, portfólio,
> │    orçamento, RH, riscos, segurança,
> │    dados
> ├─ BAI construir ou adquirir
> │    requisitos, soluções, mudanças,
> │    projetos, ativos
> ├─ DSS operar
> │    operações, incidentes, problemas,
> │    continuidade
> └─ MEA monitorar e garantir
>      desempenho, controle interno,
>      conformidade externa, assurance
> ```
>
> **Erro clássico:** chamar o MEA de domínio de governança porque "monitora". O monitorar da governança está no EDM; <mark style="background:rgba(255,0,0,0.25)">o MEA é gestão</mark>.
>
> O gerenciamento de riscos aparece nos dois lados: <mark style="background:#fff88f">EDM03 (garantir a otimização) e APO12 (gerenciar)</mark>.

#### Desempenho (CPM), implementação e novidades
- [ ] status [dom:: 2] [peso:: 3]

**Gerenciamento de desempenho do COBIT (CPM)** *(Estratégia, COBIT 2019, p. 44-51)*

- Inclui os conceitos de **capacidade** e **maturidade**, alinhados ao CMMI (estende o CMMI Development V2.0; FGV, CGE-SC 2023).
- **Nível de capacidade**: medido <mark>por processo</mark>, de **0 a 5** (seis níveis); mede quão bem o processo está implementado e atinge o propósito.
- **Nível de maturidade**: associado às <mark>áreas de foco</mark>; uma área atinge certo nível quando **todos** os seus processos atingem aquele nível de capacidade (FCC, TRT-12 2023).
- Estruturas organizacionais <mark style="background:#fff88f">não têm padrão aceito de avaliação</mark>; o COBIT sugere critérios (princípios operacionais, composição, autoridade, escalonamento).
- **Qualidade da informação**: intrínseca (acurácia, objetividade, credibilidade, reputação); contextual (relevância, completude, atualidade, quantidade, representação concisa, interpretabilidade, compreensibilidade, facilidade de manipulação); segurança, privacidade e acessibilidade (disponibilidade, acesso restrito).
- **Cultura e comportamento** também têm desempenho medido, por um conjunto de comportamentos desejáveis.

⚠️ Como a FCC cobra os níveis de maturidade: pelo nome em inglês e por cenário. Na Pref. Jaboatão 2024 (Auditor Fiscal Tributário), padrões aplicados de forma consistente em toda a empresa = **3 (Defined)**, e melhoria medida em termos numéricos = **4 (Quantitative)**. No TJ-BA 2023, chegar ao nível 4 exigia ser "orientado a dados com melhoria de desempenho quantitativa". *(p. 122, 127)*

**Guia de implementação**, em quatro etapas *(p. 52-54)*: (1) entender o contexto e a estratégia (estratégia, objetivos, perfil de risco, problemas de I&T); (2) determinar o escopo inicial (com a cascata de objetivos); (3) refinar o escopo (cenário de ameaças, conformidade, papel da TI, terceirização, métodos, adoção, tamanho); (4) concluir o desenho (resolver conflitos e fechar o sistema).

> [!info]- Ponte
> - [[P2 - Tecnologia da Informação#Conceitos de Governança de TI]]: o quadro de papéis dessa seção cita o COBIT entre os frameworks de governança.
> - [[P2 - Tecnologia da Informação#ITIL 4]]: governança no SVS também é avaliar, dirigir e monitorar; a ITIL fica no nível da gestão de serviços, e o COBIT, no da governança (CESPE, SEFAZ-AL 2021: disponibilidade pela prática da ITIL e continuidade gerenciada pelo COBIT).
> - [[P2 - Fluência de Dados CD#- 5 Qualidade de Dados: completude, consistência, acurácia, unicidade, atualidade e integridade.|CD: Qualidade de Dados]]: os critérios de qualidade da informação do CPM conversam com as dimensões de qualidade de dados.
> - [[P2 - Tecnologia da Informação#Gestão de Projetos (PMBOK 7)]]: o BAI11 (projetos) e o BAI01 (programas) se ligam aos conceitos do PMBOK.


