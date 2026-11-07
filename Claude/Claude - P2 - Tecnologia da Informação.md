---
materia: P2 - Tecnologia da Informação
tipo: gemini-resumos
tags:
---

# 🤖 Resumos Claude: [[P2 - Tecnologia da Informação]]

## 💭 Dúvidas respondidas

### 06/11

> [!question]- 06/11/2026 · P2 - Tecnologia da Informação · Backup diferencial × incremental: de onde cada um conta
> **Pergunta:** por que errei o item do backup diferencial (P8 da /slot S5)?
>
> **Explicação do Tutor:**
> Pergunte "desde quando?". O ==incremental== conta desde o **último backup, de qualquer tipo**, e marca o que copiou: cada cópia é pequena. O ==diferencial== <span class="g-cond">não marca</span>, então conta sempre desde o **último completo**: cada cópia cresce até o próximo completo. Para restaurar, o diferencial pede o completo + o último diferencial; o incremental, o completo + todos os incrementais (lupa da tutoria).
>
> > [!example]- 📊 Quadro de Confronto
> > | Tipo | Copia o quê | Marca o arquivo? |
> > | --- | --- | --- |
> > | Completo | tudo, sempre | — |
> > | Incremental | o que mudou desde o último backup (completo ou incremental) | sim |
> > | Diferencial | tudo o que mudou desde o último completo | não |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Tecnologia da Informação#BACKUP]] (`MATERIAS/P2 - Tecnologia da Informação.md:343`)
> > **Seus erros:** [[ERRO TECNOLOGIA DA INFORMAÇÃO#06/11]] · errou 06/11 (P8 da /slot S5) e no caderno C01 TINFO SGE, Q19

### 14/10

> [!question]- 14/10/2026 · P2 - Tecnologia da Informação · Criptografia: simétrica (1 chave) × assimétrica (par) × híbrida
> **Pergunta:** por que errei os três itens de criptografia do lote?
>
> **Explicação do Tutor:**
> Conte as chaves: ==simétrica== = uma só, a mesma nas duas pontas, rápida, mas difícil de entregar; ==assimétrica== = par público + privado, que resolve a entrega; ==híbrida== = assimétrica troca a chave de sessão, simétrica protege os dados (HTTPS). E a ==assinatura digital== (hash + privada) dá integridade, autenticidade e não repúdio, <span class="g-cond">nunca confidencialidade</span>.
>
> > [!example]- 📊 Quadro de Confronto
> > | Tipo | Chaves | Exemplos | Observação |
> > | --- | --- | --- | --- |
> > | Simétrica | 1, a mesma | DES, 3DES, AES, IDEA, RC4, Blowfish | rápida; distribuir a chave é o problema |
> > | Assimétrica | par pública + privada | RSA, DSA, ECDSA, ElGamal | troca segura e assinatura |
> > | Híbrida | as duas | TLS/HTTPS | assimétrica troca a chave; simétrica protege os dados |
> > | Assinatura digital | privada assina, pública verifica | hash + assimétrica | integridade, autenticidade, não repúdio; **sem** sigilo |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Tecnologia da Informação#Certificação digital e assinatura eletrônica]] (`MATERIAS/P2 - Tecnologia da Informação.md:278-293`)
> > **Seus erros:** [[ERRO TECNOLOGIA DA INFORMAÇÃO#14/10]] · errou 14/10 (3 itens da `/aula`)

### 13/10

> [!question]- 13/10/2026 · P2 - Tecnologia da Informação · Controle físico × lógico depende do recurso protegido
> **Pergunta:** por que errei o item sobre controles físicos e lógicos?
>
> **Explicação do Tutor:**
> O que separa físico de lógico é o ==recurso protegido e a forma de uso==, não a tecnologia. Catraca e vigilante são físicos; firewall e antivírus, lógicos. A <span class="g-cond">biometria</span> pode ser os dois: física na porta da sala, lógica para entrar no sistema.
>
> > [!example]- 📊 Quadro de Confronto
> > | Controle | Tipo | Observação |
> > | --- | --- | --- |
> > | Catraca, vigilante, tranca | Físico | protege o ambiente |
> > | Firewall, antivírus, criptografia | Lógico | protege sistemas e dados |
> > | Biometria | **Depende** | sala = físico; sistema = lógico |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Tecnologia da Informação#Segurança da informação; malwares; backup]] (`MATERIAS/P2 - Tecnologia da Informação.md:168-190`)
> > **Seus erros:** [[ERRO TECNOLOGIA DA INFORMAÇÃO#13/10]] · errou 13/10 (lote 34 da `/aula`)


