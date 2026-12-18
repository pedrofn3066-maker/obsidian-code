# Perfil do erro — lei seca (medido na LTM e no Direito Financeiro)

> Histórico (03/10/2026): as duas matérias saíram do cofre, mas os padrões de troca valem para qualquer lei seca da RFB.

Lido pela skill `treino` quando a matéria é LTM Santos ou Direito Financeiro (Passo 1). Medido em 03/10/2026 sobre os cadernos de erros (LTM: 31 entradas, 18/09 a 02/10; DF: 32 entradas, 16/09 a 01/10) e as provas absorvidas. A contagem de LTM sai do `PY/erros-recentes.py`; a classificação de DF é aproximada, feita a olho. Reconte quando houver mais ~15 erros novos: o perfil muda.

## LTM Santos — erra nos dois sentidos

13 de 26 itens Certo/Errado foram **cópia fiel da lei marcada como Errado** (desconfiança de texto detalhado); os outros 13 tinham **um detalhe trocado e foram marcados Certo** (não comparou). Mais 5 de múltipla escolha. Nenhum dos dois lados é falta de conteúdo: a lei já estava no cofre. O treino certo não é decorar mais: é praticar a **comparação** palavra por palavra.

O que a banca troca (todos já registrados em `LTM ISS SANTOS/ERRO LEGISLAÇÃO MUNICIPAL DE SANTOS.md`):

| Tipo de troca | Exemplos reais | Como virar item |
| --- | --- | --- |
| Número ou percentual | acréscimo de 20%, não 10% (art. 27-C); alíquota do Predial 1%, não 3% (art. 14) | gêmeo trocado com o número que aparece em artigo vizinho |
| Prazo | 15 dias (art. 183, §1º) × 30 dias (art. 182); 60 dias e 300 dias (art. 221) | card de prazo + gêmeo com o prazo do artigo vizinho |
| Verbo ou momento | fato gerador é o **exame**, não a aprovação (art. 138); momento da arrecadação (art. 142) | gêmeo trocando o verbo |
| Quantificador ou "ou" | "efetiva **ou potencial**" × "desde que efetiva" (art. 96); periodicidades do art. 101 | gêmeo trocando o quantificador |
| Exceção ou ressalva | "com exceção de escritórios" (art. 98, §1º); "mesmo alugadas" × "exceto se alugadas" (art. 11) | gêmeo inserindo ou tirando a ressalva |
| Negação ou polaridade | a licença **não** dá direito a estacionamento (art. 110, §2º); a lei **veda**, não permite, a cobrança por terceiros (art. 221) | gêmeo invertendo a polaridade |
| Lista incompleta | falta a hipótese "por dia" (art. 107) | gêmeo tirando um item da lista |
| Instituto ou órgão vizinho | Taxa de Expediente × Taxa de Inspeção (arts. 155 e 159); quem decide a impugnação: chefia da Seção (art. 183) | múltipla escolha "qual é" ou gêmeo trocando o sujeito |

Na prova, a IBAM cobra LTM como lei seca com número do artigo (Guarulhos: 20 questões; Arraial do Cabo: "imunidade que não se aplica a certas entidades"). O TEC treina isso com o conjunto "Inéditas Literais (AFTM Pref Santos)", todas Certo/Errado.

## Direito Financeiro — erra o eixo e o número

Metade dos erros é **troca de eixo ou de "qual lei faz o quê"**; um quarto é número, prazo ou limite da LRF; o resto é lançamento contábil. Erros que voltaram: PPA × LDO (2 vezes seguidas, 16/09) e revisão geral anual (16/09 e 26/09).

| Família | O que confunde | Como virar item |
| --- | --- | --- |
| Quem faz o quê nas leis orçamentárias | PPA (médio prazo, art. 165, §1º, CF) × LDO (metas e prioridades, Anexo de Metas Fiscais) × LOA; processo legislativo e emendas (art. 166) | múltipla escolha "qual lei traz…" + card de contraste A × B |
| Eixos de classificação | origem (originária × derivada) é um eixo; categoria econômica (corrente × capital) é outro; programa × projeto × atividade × operação especial; inversão financeira (aquisição de imóveis) | card "em que eixo está X"; **nunca misture eixos no mesmo distrator** |
| Número ou prazo da LRF | RREO em até 30 dias após o bimestre; despesa obrigatória continuada: mais de 2 exercícios; 95% do limite; municípios 6% Legislativo + 54% Executivo; operação de crédito com menos de 12 meses entra na dívida consolidada | card de número com o **valor trocado** no verso ("30 dias, não 60") |
| Receita e despesa orçamentária × extraorçamentária | mensalidade sindical retida na folha é extraorçamentária; estágios da receita e da despesa | card de classificação |
| Lançamento contábil | juros e mora da dívida ativa (PCASP); suprimento de fundos na liquidação | **fora do cofre**: sem fonte lida, não vira item |

Todos os números acima foram tirados dos títulos e respostas dos cadernos; reconfira o artigo na nota de estudo antes de virar card.

## Cartas-base

Para o aluno que quer o básico, cada dispositivo errado rende até 5 cards. Só faça o tipo que o texto sustenta, e cada card sai com fonte.

| Tipo | Frente | Verso |
| --- | --- | --- |
| **Definição** | "O que é X (art. N)?" | definição com o núcleo em negrito |
| **Número, prazo ou data** | a situação, nunca só o número do artigo ("Perdeu a condição de uso econômico: qual o prazo e a multa?") | o valor **e o valor que a banca troca** ("30 dias, não 15") |
| **Quem ou qual lei** | "Quem decide a impugnação em 1ª instância?" | o órgão + o artigo |
| **Lista fechada** | "Quantos itens tem o rol do art. N e quais?" | a lista inteira, numerada |
| **Contraste A × B** (`type: reversed`) | "Taxa de Expediente × Taxa de Inspeção: qual o fato gerador de cada?" | uma linha para cada lado |

Colher todos os números, prazos e datas de um heading de uma vez (camada base): `awk 'NR>=A && NR<=B' "<nota>" | grep -n -E '[0-9]+ ?(dias|meses|anos|exerc)|[0-9]{1,2}%|[0-9]º de [a-z]+|R\$ ?[0-9]'`, onde A e B vêm do `PY/achar-heading.py` e do próximo heading.
