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
*(Liste aqui os subtópicos dessa matéria que você percebeu que são o seu "calcanhar de Aquiles" nas baterias do TEC)*
- **Criptografia simétrica × assimétrica (14/10/2026, /aula, 3 de 3 errados):** trocou o número de chaves entre os tipos, montou a associação na ordem da lista e atribuiu confidencialidade à assinatura digital. Sempre conferir quantas chaves, e assinatura ≠ sigilo.
- **Controle físico × lógico depende do recurso protegido (13/10/2026, /aula):** tratou a classificação como etiqueta fixa por tecnologia. A mesma biometria é física na porta da sala e lógica para entrar no sistema.

---

## ❌ Registro de Erros (TEC Concursos)

*(Copie e cole o modelo abaixo para cada nova questão errada)*

> [!bug] TEC: Q[Número] - [Banca]
> **Onde caí:** *(Descreva rapidamente por que errou)*
> **A Regra:** *(A explicação direta para não errar mais)* `#tec/erro`
> **Revisão Ativa:** [Pegadinha/Conceito da Questão] :: [A Regra Certa] 


---

## 💭 Dúvidas respondidas

*(Dúvidas tiradas com `/tirar-duvida`, com a questão e o apontamento. Uma por callout, agrupadas por dia: o dia mais novo fica no topo e cada dia é um bloco recolhível.)*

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
