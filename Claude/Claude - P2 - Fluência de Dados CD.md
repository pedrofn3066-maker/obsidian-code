---
materia: P2 - Fluência de Dados CD
tipo: gemini-resumos
tags:
---

# 🤖 Resumos Claude: [[P2 - Fluência de Dados CD]]

## 💭 Dúvidas respondidas

### 01/11

> [!question]- 01/11/2026 · P2 - Fluência de Dados CD · Regras de associação: suporte é simétrico, confiança não; FP-Growth não gera candidatos
> **Pergunta:** erro da `/absorver-caderno` (lote T7, chute): marquei que o FP-Growth gera candidatos como o Apriori.
>
> **Explicação do Tutor:**
> O ==suporte== conta quem tem X **e** Y, então vale igual nos dois sentidos. A ==confiança== divide só por quem tem o antecedente, e muda quando a regra se inverte. Quem ==gera candidatos== a cada nível é o Apriori; o ==FP-Growth não gera== (FP-Tree).
>
> > [!example]- 📊 Quadro de Confronto
> > | Medida | Denominador | Muda ao inverter a regra? |
> > | --- | --- | --- |
> > | Suporte | total de transações | não |
> > | Confiança | transações com o antecedente | sim |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Fluência de Dados CD#Regras de Associação: Apriori e FP-Growth]] (`MATERIAS/P2 - Fluência de Dados CD.md:699`) · grifado em vermelho
> > **Seus erros:** [[ERRO P2 - Fluência de Dados CD#01/11]]

> [!question]- 01/11/2026 · P2 - Fluência de Dados CD · Discretização transforma contínuo em faixas; normalização só muda a escala
> **Pergunta:** erro da `/absorver-caderno` (lote T7, chute): marquei normalização para converter renda numérica em faixas.
>
> **Explicação do Tutor:**
> Se a saída são ==faixas== (categorias), é ==discretização==. A ==normalização== só reescala (Min-Max, Z-Score) e o atributo segue numérico. A palavra "numérico" no enunciado é a isca.
>
> > [!example]- 📊 Quadro de Confronto
> > | Operação | Entrada → saída |
> > | --- | --- |
> > | Discretização | contínuo → faixas |
> > | Normalização | contínuo → contínuo, em escala comum |
> > | Imputação | ausente → valor estimado |
> > | Agregação | muitos registros → um, por grupo |
>
> > [!info]- 🔗 Na matéria
> > **Onde está:** [[P2 - Fluência de Dados CD#Bloco B: Data mining, CSV, XML, JSON, CRISP-DM]] (`MATERIAS/P2 - Fluência de Dados CD.md:356`) · grifado em vermelho
> > **Seus erros:** [[ERRO P2 - Fluência de Dados CD#01/11]]
