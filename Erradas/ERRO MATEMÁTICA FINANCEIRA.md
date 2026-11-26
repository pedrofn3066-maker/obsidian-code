---
materia: matemática financeira
tipo: caderno-de-erros
tags:
---
# 📉 Caderno de Erros: [[P2 - Matemática Financeira]]

> [!info] Regra de Ouro
> Copie apenas o estritamente necessário. O objetivo não é reescrever a aula, é registrar a "pegadinha" da banca e a lacuna do seu conhecimento.

---

## 🎯 Mapeamento de Pontos Cegos

---

## 💭 Dúvidas respondidas

*(Dúvidas tiradas com `/tirar-duvida`, com a questão e o apontamento. Uma por callout, agrupadas por dia: o dia mais novo fica no topo e cada dia é um bloco recolhível.)*

### 26/11

> [!calendar]- 📅 26/11/2026 (2 dúvidas · clique para expandir)
> > [!question]- 26/11 17:25 · Matemática Financeira · Treino de TIR e TMA pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — TMA < TIR dá VPL positivo
> > Um projeto isolado, de fluxo convencional, tem TIR de 14% a.a. A TMA da empresa é de 12% a.a. Logo,
> >
> > (A) <mark style="background:#affad1">o VPL calculado à TMA é positivo e o projeto é viável.</mark>
> > (B) <mark style="background:rgba(163, 67, 31, 0.2)">o VPL é negativo, porque a TMA é menor que a TIR.</mark>
> > (C) o VPL é nulo, já que as duas taxas são anuais.
> > (D) o projeto é indiferente, porque VPL e TIR podem divergir num projeto isolado.
> > (E) só dá para decidir calculando a TIRM.
> >
> > **Marquei:** 🟥 B · **Gabarito:** 🟩 A
> >
> > > [!success] ✅ Resposta — A
> > > O VPL cai à medida que a taxa de desconto sobe e ==zera na TIR==. Descontando a uma taxa abaixo da TIR (TMA 12% < TIR 14%), você está antes do zero da curva: ==VPL > 0==, projeto viável. A marcada inverteu a relação: VPL negativo só com <span class="g-cond">TMA > TIR</span>.
> >
> > > [!example]- 🧩 Quadro
> > > | Relação | VPL | Decisão |
> > > | --- | --- | --- |
> > > | TMA < TIR | > 0 | viável |
> > > | TMA = TIR | = 0 | indiferente |
> > > | TMA > TIR | < 0 | inviável |
> >
> > > [!tip] 💡 Macete
> > > a TIR é o teto: enquanto a TMA estiver abaixo do teto, sobra valor (VPL positivo).
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Matemática Financeira#Taxa Interna de Retorno (TIR) e Taxa Mínima de Atratividade (TMA)]]
> > > **Fonte:** MATERIAS/P2 - Matemática Financeira.md:955-957
>
> > [!question]- 26/11 17:25 · Matemática Financeira · Treino de TIR e TMA pela /slot S4 (estilo FCC, item ilustrativo, sem lastro de prova) — excludentes: maior VPL, não maior TIR
> > A e B são mutuamente excludentes, e a TMA é de 10% a.a. VPL de A = 193.540,93 e VPL de B = 211.201,59; TIR de A = 15,67% e TIR de B = 14,41%. Para maximizar o lucro a longo prazo, a empresa
> >
> > (A) <mark style="background:rgba(163, 67, 31, 0.2)">escolhe A, que tem a maior TIR.</mark>
> > (B) pode escolher qualquer um, porque os dois têm TIR acima da TMA.
> > (C) <mark style="background:#affad1">escolhe B, que tem o maior VPL, quaisquer que sejam as TIRs.</mark>
> > (D) não chega a solução, porque VPL e TIR apontam em sentidos opostos.
> > (E) pode escolher qualquer um, porque os dois têm VPL positivo.
> >
> > **Marquei:** 🟥 A · **Gabarito:** 🟩 C
> >
> > > [!success] ✅ Resposta — C
> > > Quando só um projeto pode ser escolhido e VPL e TIR divergem (escala ou perfil temporal diferentes), o critério é o ==maior VPL==. A TIR é uma taxa e não mede quanto valor o projeto cria; B cria R$ 17,6 mil a mais que A. A marcada escolheu pela maior TIR, que é exatamente o erro que a FCC explora em <span class="g-cond">projetos mutuamente excludentes</span>.
> >
> > > [!warning] ⚠️ Pegadinha da banca
> > > o projeto menor quase sempre tem a TIR maior; o distrator puxa você para ela.
> >
> > > [!info] 🔗 Na matéria
> > > [[P2 - Matemática Financeira#Taxa Interna de Retorno (TIR) e Taxa Mínima de Atratividade (TMA)]]
> > > **Fonte:** MATERIAS/P2 - Matemática Financeira.md:965
