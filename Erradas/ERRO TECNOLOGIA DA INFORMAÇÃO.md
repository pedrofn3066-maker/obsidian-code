---
materia: tecnologia da informação
tipo: caderno-de-erros
tags:
---
# 📉 Caderno de Erros: [[P2 - Tecnologia da Informação]]

> [!info] Regra de Ouro
> Copie apenas o estritamente necessário. O objetivo não é reescrever a aula, é registrar a "pegadinha" da banca e a lacuna do seu conhecimento.

---

## 🎯 Mapeamento de Pontos Cegos
- **Criptografia simétrica × assimétrica (14/10/2026, /aula, 3 de 3 errados):** trocou o número de chaves entre os tipos, montou a associação na ordem da lista e atribuiu confidencialidade à assinatura digital. Sempre conferir quantas chaves, e assinatura ≠ sigilo.
- **Controle físico × lógico depende do recurso protegido (13/10/2026, /aula):** tratou a classificação como etiqueta fixa por tecnologia. A mesma biometria é física na porta da sala e lógica para entrar no sistema.

---

## 💭 Dúvidas respondidas

*(Dúvidas tiradas com `/tirar-duvida`, com a questão e o apontamento. Uma por callout, agrupadas por dia: o dia mais novo fica no topo e cada dia é um bloco recolhível.)*

### 06/11

> [!calendar]- 📅 06/11/2026 (6 dúvidas · clique para expandir)
> > [!question]- 06/11 21:00 · Tecnologia da Informação · Treino de backup (estilo FCC, item ilustrativo, sem lastro de prova) — diferencial copia tudo desde o último completo
> > Item inventado para treino (não é de prova real): no plano de backup, a cópia do tipo **diferencial** grava
> > - (A) <span style="color:#e03131">apenas os dados alterados desde o último backup de qualquer tipo, marcando-os como já copiados.</span>
> > - (B) todos os dados, tenham sido alterados ou não.
> > - (C) <span style="color:#2f9e44">todos os dados alterados desde o último backup completo, ainda que já tenha sido feito outro diferencial depois dele.</span>
> > - (D) apenas os dados alterados desde o último backup diferencial.
> > - (E) somente os dados que o backup incremental anterior deixou de copiar.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> > **Obs.:** marquei com `?` (chute). Dei ao diferencial a descrição do incremental, que copia só desde o último backup de qualquer tipo e marca o que copiou. Mesma troca do caderno C01 TINFO SGE, Q19 (FCC, TRT-17 2022), em que marquei "completo e parcial" no lugar de "completo e diferencial".
> >
> > > [!success] ✅ Resposta — C
> > > O diferencial <span class="g-cond">não marca</span> o que copiou, então não "enxerga" diferenciais anteriores: copia <span class="g-cond">tudo o que mudou desde o último backup completo</span>, a cada vez maior. O incremental marca e copia só o que mudou desde o último backup, completo ou incremental.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Trocar o ponto de partida: "desde o último backup" (incremental) × "desde o último completo" (diferencial).
> >
> > > [!quote]- 📜 Texto literal
> > > "no backup diferencial, não são marcadas as "flags" de registro dos dados. Dessa maneira, ele não consegue reconhecer outros backups diferenciais e por esse motivo pega todos os dados após o último backup completo, mesmo que tenha sido executado um backup diferencial anterior." (resumo da nota, sem texto de norma)
> >
> > > [!info]- 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#BACKUP]]
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:343` · caderno [[Questoes/Cadernos/Tecnologia da Informação/2026-08-17 C01.TINFO -SGE- (Ninja) - Guruja]] Q19 (#2274851). Sem PDF-fonte achado: baseado na nota. O lastro é a nota, não a questão.
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Tecnologia da Informação · CEBRASPE (INPI, 2024, #2796917) — Malware, ransomware e spyware são ameaças, não vulnerabilidades
> > Julgue o próximo item, relativo a conceitos de ameaça, vulnerabilidade e impacto em sistemas de informação. São exemplos de vulnerabilidade em segurança da informação nas empresas públicas brasileiras: falhas humanas; malware; ransomware e spyware.
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">Certo</mark>
> > (B) <mark style="background:#affad1">Errado</mark>
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > <mark style="background:#fff88f">Vulnerabilidade</mark> é a fraqueza do ativo (falha humana, configuração ruim); **ameaça** é o agente ou evento que a explora. Malware, ransomware e spyware são <span class="g-cond">ameaças</span>. O item misturou as duas listas: errado.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Lista com um item certo (falhas humanas) e três de outra categoria.
> >
> > > [!tip] 💡 Macete
> > > Vulnerabilidade = porta mal trancada; ameaça = quem entra por ela.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Conceitos Fundamentais]] (`MATERIAS/P2 - Tecnologia da Informação.md:105-106`)
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:105-120`; comentário do TEC (ISO 27005)
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Tecnologia da Informação · CEBRASPE (TCE-RS, 2025, #3663449) — Fitas LTO servem a backup corporativo: alta capacidade e longa durabilidade
> > Acerca de tecnologias de armazenamento, julgue o item a seguir. As fitas LTO (linear tape-open) podem ser usadas em soluções de backup corporativo, devido à sua alta capacidade de armazenamento e longa durabilidade, sendo capazes de armazenar dados por décadas quando mantidas em condições adequadas.
> >
> > (A) <mark style="background:#affad1">Certo</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Errado</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Fitas <mark style="background:#fff88f">LTO</mark> são mídia clássica de backup corporativo e arquivamento: alta capacidade, baixo custo por GB e durabilidade de décadas em condições adequadas. Item certo.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#BACKUP]] (`MATERIAS/P2 - Tecnologia da Informação.md:340`) (LTO não está no cofre)
> > > **Fonte:** (sem fonte confirmada no cofre; gabarito do TEC, sem comentário publicado)
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Tecnologia da Informação · CEBRASPE (TCE RJ, 2021, #1510115) — Deduplicação no destino: remove redundância depois de os dados chegarem ao servidor de backup
> > Julgue o item seguinte, a respeito de cloud computing, virtualização, servidores de aplicação e tecnologias e arquiteturas de data center. A realização de becape com deduplicação de destino caracteriza-se pela realização do processamento e da remoção dos dados redundantes após o envio dos dados do ambiente de produção para o sistema servidor de becape.
> >
> > (A) <mark style="background:#affad1">Certo</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">Errado</mark>
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > Na deduplicação <mark style="background:#fff88f">no destino</mark>, os dados vão inteiros da produção ao servidor de backup e lá se processam e removem as repetições. Na deduplicação **na origem**, isso acontece antes do envio (poupa rede). Item certo.
> >
> > > [!tip] 💡 Macete
> > > Destino = deduplica onde chega; origem = deduplica antes de sair.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#BACKUP]] (`MATERIAS/P2 - Tecnologia da Informação.md:340`) (deduplicação em lupa; origem × destino não está no cofre)
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:355-357`; comentário do TEC
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Tecnologia da Informação · CEBRASPE (AEB, 2025, #3367067) — Firewall bridge = transparente: move quadros (camada 2) sem endereço IP
> > O firewall do tipo bridge, também conhecido como
> >
> > (A) NAT firewall, é capaz de inspecionar, filtrar e mover pacotes de rede entre interfaces.
> > (B) <mark style="background:#affad1">firewall transparente, é capaz de inspecionar, filtrar e mover quadros de rede entre interfaces.</mark>
> > (C) IP firewall, é capaz de inspecionar, filtrar e mover pacotes de rede entre interfaces.
> > (D) <mark style="background:rgba(163, 67, 31, 0.2)">firewall de transporte, é capaz de inspecionar, filtrar e mover pacotes de rede entre interfaces.</mark>
> > (E) firewall de aplicação, é capaz de inspecionar, filtrar e mover dados da aplicação.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 B
> >
> > > [!success] ✅ Resposta — B
> > > O firewall do tipo <mark style="background:#fff88f">bridge</mark> é o **firewall transparente**: fica entre interfaces como uma ponte, sem IP próprio, e inspeciona, filtra e move <span class="g-cond">quadros</span> de rede (enlace).
> > >
> > > **(A)**, **(C)** e **(D)** falam de **pacotes** (camada 3) e dão nomes de outros tipos. **(E)** é o firewall de aplicação.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Quadro (camada 2) × pacote (camada 3): só a B fala em quadros.
> >
> > > [!info] 🔗 Na matéria
> > > não está no cofre (tipos de firewall)
> > > **Fonte:** comentário do TEC
>
> > [!question]- 06/11 (mesma captura, sem hora registrada) · Tecnologia da Informação · FCC (TRT 12ª, 2023, #2817146) — UTM protege a rede inteira; WAF só aplicações web; DMZ isola interna e externa
> > Em uma reunião relativa a segurança da informação, uma Analista do Tribunal Regional do Trabalho foi solicitada a apresentar as diferenças entre os sistemas de proteção UTM WAF, e explicar como esses só relacionam com uma DMZ. A Analista afirmou, corretamente, que o UTM
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">oferece proteção exclusiva para o tráfego de entrada, enquanto o WAF se concentra no tráfego de saída. A DMZ age como um proxy reverso para inspecionar todo o trafego antes que este alcance a rede interna.</mark>
> > (B) e o WAF agem de forma conjunta e centralizada, oferecendo recursos como antivírus, filtragem de conteúdo, filtragem de e-mail, antispam etc., enquanto a DMZ fornece segregação entre redes internas e externas.
> > (C) é projetado para proteger apenas a camada de aplicação das ameaças da web, enquanto o WAF abrange todas as ameaças de rede. Havendo esses sistemas de segurança implantados, a DMZ ficaria como uma proteção redundante.
> > (D) <mark style="background:#affad1">é voltado para a proteção de toda a rede, incluindo funções de firewall, antivírus e IDS/IPS, enquanto o WAF se concentra exclusivamente em proteger aplicativos web. A DMZ atua como uma camada adicional de isolamento entre a rede interna e a externa.</mark>
> > (E) e o WAF oferecem mecanismos de proteção à rede interna contra ameaças internas, enquanto a DMZ lida principalmente com a filtragem de tráfego externo não autorizado, devendo ser utilizados em conjunto.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 D
> >
> > > [!success] ✅ Resposta — D
> > > O <mark style="background:#fff88f">UTM</mark> reúne firewall, antivírus e IDS/IPS para a **rede toda**; o **WAF** protege <span class="g-cond">exclusivamente</span> aplicações web (camada 7). A **DMZ** é camada extra de isolamento entre rede interna e externa.
> > >
> > > **(A)** inventa entrada × saída e põe a DMZ como proxy reverso. **(B)** junta UTM e WAF numa coisa só. **(C)** inverte os papéis. **(E)** "ameaças internas" não é o foco de nenhum dos dois.
> >
> > > [!tip] 💡 Macete
> > > UTM = Unifica Tudo na Malha; WAF = Web Application Firewall, só web.
> >
> > > [!info] 🔗 Na matéria
> > > não está no cofre (UTM, WAF e DMZ)
> > > **Fonte:** (sem fonte confirmada no cofre; gabarito do TEC, sem comentário publicado)

### 14/10

> [!calendar]- 📅 14/10/2026 (3 dúvidas · clique para expandir)
> > [!question]- 14/10 · Tecnologia da Informação · Treino de criptografia (estilo IBAM, item ilustrativo, sem lastro de prova) — simétrica usa a mesma chave
> > Item inventado para treino (não é de prova real): sobre a criptografia simétrica, assinale a **correta**. (A) Utiliza um par de chaves, pública e privada, e por isso não apresenta problema de distribuição de chave. (B) Utiliza a mesma chave para cifrar e decifrar, é rápida e tem como ponto fraco a distribuição segura da chave entre as partes. (C) Utiliza uma única chave secreta compartilhada, e essa é a característica da criptografia assimétrica. (D) É mais lenta que a assimétrica, e o RSA é um de seus exemplos.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 B
> > **Obs.:** atribuí à simétrica o par de chaves, que é da assimétrica. Troquei os dois tipos.
> >
> > > [!success] ✅ Resposta — B
> > > Simétrica = <span class="g-num">uma chave só</span>, a mesma para cifrar e decifrar. É rápida, mas entregar a chave com segurança é o problema. O par público + privado é da assimétrica, que resolveu esse problema.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Trocar o número de chaves entre simétrica e assimétrica, e dizer que a simétrica é lenta ou que RSA é simétrico.
> >
> > > [!quote]- 📜 Texto literal
> > > Simétrica | Mesma chave para cifrar/decifrar; rápida; problema de distribuição da chave. Exemplos: DES, 3DES, AES, IDEA, RC4 e Blowfish. (resumo da nota, sem texto de lei)
> >
> > > [!info]- 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Certificação digital e assinatura eletrônica]]
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:278-293` · prova IBAM Guarulhos 2026 Q31 (p. 12). Sem PDF-fonte achado: baseado na nota. O lastro é o dispositivo, não a questão.
>
> > [!question]- 14/10 · Tecnologia da Informação · Treino de criptografia (estilo IBAM, item ilustrativo, sem lastro de prova) — simétrica × assimétrica × híbrida
> > Item inventado para treino (não é de prova real): associe os tipos de criptografia às características: ( ) par de chaves, RSA, DSA, ECDSA e ElGamal; ( ) mesma chave nas duas pontas, DES, 3DES, AES e Blowfish; ( ) assimétrica protege a troca da chave de sessão e simétrica protege os dados, como no HTTPS. Tipos: 1 Simétrica, 2 Assimétrica, 3 Híbrida. (A) 1, 2, 3 (B) 3, 1, 2 (C) 2, 1, 3 (D) 2, 3, 1
> >
> > **Marquei:** 🟥 A (1, 2, 3) · **Gabarito:** 🟩 C (2, 1, 3)
> > **Obs.:** montei a sequência na ordem em que os tipos aparecem na lista, sem associar cada característica ao tipo.
> >
> > > [!success] ✅ Resposta — C (2, 1, 3)
> > > A primeira coluna é <span class="g-comp">assimétrica</span> (2), a segunda <span class="g-comp">simétrica</span> (1) e a terceira <span class="g-comp">híbrida</span> (3). A híbrida usa a assimétrica só para trocar a chave de sessão e a simétrica para proteger os dados.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > A ordem da lista de tipos (1, 2, 3) induz a resposta na mesma ordem; a associação é por característica.
> >
> > > [!quote]- 📜 Texto literal
> > > Assimétrica: par chave pública + privada (RSA, DSA, ECDSA, ElGamal). Híbrida: assimétrica protege a troca da chave de sessão; simétrica protege os dados (TLS/HTTPS). (resumo da nota, sem texto de lei)
> >
> > > [!info]- 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Certificação digital e assinatura eletrônica]]
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:278-293` · prova IBAM Guarulhos 2026 Q31 (p. 12). Sem PDF-fonte achado: baseado na nota. O lastro é o dispositivo, não a questão.
>
> > [!question]- 14/10 · Tecnologia da Informação · Treino de criptografia (estilo IBAM, item ilustrativo, sem lastro de prova) — assinatura digital não garante confidencialidade
> > Item inventado para treino (não é de prova real): sobre a assinatura digital e a criptografia assimétrica, assinale a **incorreta**. (A) Utiliza hash e criptografia assimétrica: assina com a chave privada e verifica com a pública. (B) Garante integridade, autenticidade e não repúdio. (C) Garante também a confidencialidade do conteúdo assinado. (D) O algoritmo pode ser público e auditável, pois a segurança depende do sigilo da chave.
> >
> > **Marquei:** 🟥 D · **Gabarito:** 🟩 C
> > **Obs.:** marquei como incorreta a alternativa do princípio de Kerckhoff, que é verdadeira, e deixei passar a que atribui confidencialidade à assinatura.
> >
> > > [!success] ✅ Resposta — C
> > > A assinatura digital garante integridade, autenticidade e não repúdio, <span class="g-cond">nunca confidencialidade</span>: isso é papel da criptografia. O algoritmo pode ser público, e a segurança está no <span class="g-cond">sigilo da chave</span> (Kerckhoff), então D é verdadeira.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Atribuir confidencialidade à assinatura. Em "assinale a incorreta", julgar todas as alternativas antes de marcar.
> >
> > > [!quote]- 📜 Texto literal
> > > Assinatura Digital: garante integridade, autenticidade e irretratabilidade/não repúdio, nunca confidencialidade. Princípio de Kerckhoff: a segurança deve depender do sigilo da chave, não do segredo do algoritmo. (resumo da nota, sem texto de lei)
> >
> > > [!info]- 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Certificação digital e assinatura eletrônica]]
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:278-293` · prova IBAM Guarulhos 2026 Q31 (p. 12). Sem PDF-fonte achado: baseado na nota. O lastro é o dispositivo, não a questão.

### 13/10

> [!calendar]- 📅 13/10/2026 (1 dúvida · clique para expandir)
> > [!question]- 13/10 · Tecnologia da Informação · Treino de segurança da informação (estilo IBAM, item ilustrativo, sem lastro de prova) — controle físico × lógico depende do recurso protegido
> > Item inventado para treino (não é de prova real): sobre controles de segurança físicos e lógicos, assinale a **correta**. (A) A biometria é sempre um controle lógico, independentemente de onde é usada. (B) Firewall e criptografia são controles físicos, pois protegem os equipamentos. (C) A classificação é fixa por tecnologia e não depende do recurso protegido. (D) Catraca e vigilante são controles físicos, firewall e antivírus são controles lógicos, e a biometria pode ser física ou lógica conforme o recurso protegido e o uso.
> >
> > **Marquei:** 🟥 C · **Gabarito:** 🟩 D
> > **Obs.:** aceitei que a classificação é fixa por tecnologia, quando a nota avisa que depende do recurso protegido e da forma de uso.
> >
> > > [!success] ✅ Resposta — D
> > > O tipo de controle <span class="g-cond">depende do recurso protegido e da forma de uso</span>, não de uma etiqueta fixa por tecnologia. Catraca e vigilante são físicos; firewall e antivírus, lógicos; a biometria pode ser os dois (porta de sala = físico, acesso a sistema = lógico).
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > Alternativas que fixam a tecnologia numa categoria ("sempre lógico", "é fixa por tecnologia"). A nota avisa com um ⚠️ que a classificação varia.
> >
> > > [!quote]- 📜 Texto literal
> > > "A classificação depende do **recurso protegido** e da **forma de uso** — não é uma etiqueta fixa por tecnologia. Biometria para entrar numa sala atua como controle **físico**; a mesma biometria para acessar um sistema atua como controle **lógico**." (resumo da nota, Guruja aba Bizu; sem texto de lei)
> >
> > > [!info]- 🔗 Na matéria
> > > [[P2 - Tecnologia da Informação#Segurança da informação; malwares; backup]]
> > > **Fonte:** cofre `MATERIAS/P2 - Tecnologia da Informação.md:168-190`. Sem PDF-fonte achado: baseado na nota. O lastro é o dispositivo, não a questão.
