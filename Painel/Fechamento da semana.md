---
tipo: fechamento
semana_inicio: 2026-11-16
gerado_em: 2026-11-10
---
# Fechamento da semana

<div class="botoes-painel"><a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=planodia01">📅 Plano do dia</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=s1ontem01">🧠 S1 - Revisão de ontem</a> <a class="botao" href="obsidian://shell-commands/?vault=nexus&amp;execute=fechasemana01">📊 Fechamento da semana</a></div>

Semana de **16/11/2026** · fechado em 10/11/2026 · janela de 30 dias (199 cadernos) · meta 85%.

<div class="nx-cards"><div class="nx-card"><div class="nx-num">2170</div><div class="nx-rot">Questões em 30 dias</div></div><div class="nx-card"><div class="nx-num">199</div><div class="nx-rot">Cadernos</div></div><div class="nx-card"><div class="nx-num"><span class="nx-selo medio">75,6%</span></div><div class="nx-rot">Acerto médio</div></div><div class="nx-card"><div class="nx-num">Legislação Tributária</div><div class="nx-rot">Prioridade nº 1</div></div></div>

Gerado por `PY/fechamento-semana.py` — não edite à mão, [▶ rode de novo](obsidian://shell-commands/?vault=nexus&execute=fechasemana01). O [[Plano do dia]] lê o bloco `json` no fim desta nota e só o aplica nos dias da semana acima.

A grade continua sendo o piso: o fechamento só decide o rodízio de S5, a ordem dos tópicos dentro do slot e o item extra de questões/revisão dos 3 primeiros blocos.

## Ganho potencial

`pontos × máx(0, 85% − acerto)`. O acerto é **suavizado** com 60 questões fantasma na média geral (75,6%): bloco com poucas questões não sobe nem some por acaso, e bloco sem caderno usa a média.

| # | Bloco | Pontos | Questões | Cadernos | Acerto (bruto) | Acerto (usado) | Ganho | Amostra |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Legislação Tributária | 40 | 326 | 18 | <span class="nx-selo medio">73,6%</span> | 73,9% | 4,43 | ok |
| 2 | Cont. Avançada e de Custos | 40 | 73 | 14 | <span class="nx-selo medio">72,6%</span> | 74,0% | 4,41 | ok |
| 3 | Direito Tributário | 40 | 563 | 35 | <span class="nx-selo medio">77,8%</span> | 77,6% | 2,96 | ok |
| 4 | Finanças Públicas | 20 | 11 | 3 | <span class="nx-selo medio">72,7%</span> | 75,2% | 1,97 | baixa |
| 5 | Const./Adm./Civil/Penal | 12 | 516 | 50 | <span class="nx-selo medio">71,7%</span> | 72,1% | 1,55 | ok |
| 6 | Economia | 10 | 59 | 11 | <span class="nx-selo medio">69,5%</span> | 72,6% | 1,24 | baixa |
| 7 | Cont. Geral e Pública | 10 | 209 | 22 | <span class="nx-selo medio">74,2%</span> | 74,5% | 1,05 | ok |
| 8 | Fluência de Dados | 20 | 149 | 13 | <span class="nx-selo bom">81,9%</span> | 80,1% | 0,98 | ok |
| 9 | Adm. e Governança | 10 | 12 | 5 | <span class="nx-selo medio">75,0%</span> | 75,5% | 0,95 | baixa |
| 10 | Direito Financeiro | 8 | 51 | 7 | <span class="nx-selo medio">70,6%</span> | 73,3% | 0,94 | baixa |
| 11 | Mat. Fin./Estat./RLM | 12 | 40 | 6 | <span class="nx-selo bom">85,0%</span> | 79,4% | 0,68 | baixa |
| 12 | Auditoria | 8 | 127 | 12 | <span class="nx-selo bom">81,9%</span> | 79,9% | 0,41 | ok |
| 13 | Língua Portuguesa | 10 | 34 | 3 | <span class="nx-selo bom">91,2%</span> | 81,2% | 0,38 | baixa |

**Prioridade da semana:** 1. Legislação Tributária, 2. Cont. Avançada e de Custos, 3. Direito Tributário.

## Slots da semana

`#` é a posição do bloco no ranking. Rodízios de S5 mostram a matéria escolhida.

| Dia | S2 | S3 | S4 | S5 |
| --- | --- | --- | --- | --- |
| Segunda | LTE gaúcha (RS) · #1 | Contabilidade Avançada · #2 | Constitucional e Administrativo · #5 | Direito Tributário · #3 |
| Terça | LTE nacional · #1 | Contabilidade Avançada e Custos · #2 | Rodízio: Empresarial, Civil, Penal → **Direito Empresarial** · #5 | Fluência de Dados · #8 |
| Quarta | LTE gaúcha (RS) · #1 | Direito Tributário · #3 | Economia e Finanças Públicas · #4 | Reforma Tributária · #3 |
| Quinta | Contabilidade Avançada · #2 | LTE (RS): ITCD, IPVA, PAT · #1 | Mat. Financeira/Estatística/RLM · #11 | Auditoria fiscal (EFD/NF-e) · #12 |
| Sexta | LTE gaúcha (RS) · #1 | Direito Tributário · #3 | Português, Inglês e Administração · #13 | Fluência de Dados e TI · #8 |
| Sábado | Contabilidade de Custos · #2 | LTE: questões FCC · #1 | Direito Financeiro e CASP · #10 | Discursiva |

### Rodízios

- **Rodízio 4 (S5 de quarta)**: Direito Civil — acerto 65% (39 questões em 30d), lacuna do edital 39,1%, escolhida há 4 semanas · fechamento de domingo
- **Cont. Geral/Pública (S3 de sábado)**: Contabilidade Geral — acerto 77% (132 questões em 30d), lacuna do edital 44,7%, escolhida há 7 semanas · fechamento de domingo
- **Micro/Macro (S4 de sábado)**: Macro Economia — acerto 68% (50 questões em 30d), lacuna do edital 41,8%, escolhida há 2 semanas · fechamento de domingo
- **rodizio santos (rlm/estatistica/mat. financeira, portugues)**: Matemática Financeira — acerto 83% (6 questões em 30d), lacuna do edital 26,9%, escolhida na semana passada · fechamento de domingo
- **rodizio: empresarial, civil, penal**: Direito Empresarial — acerto 68% (28 questões em 30d), lacuna do edital —, sem escolha recente · fechamento de domingo

## Fila de reforço

Cadernos dos últimos 30 dias abaixo de 70%: abaixo de 60% volta para releitura; entre os dois, nova bateria em 7 dias. O plano do dia já puxa isso **por tópico**, ao vivo (seção *Revisar*, mesmo corte) — esta tabela é o mapa da semana.

| Data | Matéria | Assuntos | % | Ação |
| --- | --- | --- | --- | --- |
| 01/11 | Macro Economia | - Balanço de Pagamentos; | <span class="nx-selo ruim">0,0%</span> | Releitura |
| 03/11 | Direito Civil | - Prescrição e decadência; | <span class="nx-selo ruim">0,0%</span> | Releitura |
| 03/11 | Macro Economia | - Balanço de Pagamentos; | <span class="nx-selo ruim">0,0%</span> | Releitura |
| 06/11 | CASP | - Balanço Orçamentário | <span class="nx-selo ruim">0,0%</span> | Releitura |
| 06/11 | Direito Administrativo | Julgamento, habilitação e encerramento (arts. 55 a 71) | <span class="nx-selo ruim">0,0%</span> | Releitura |
| 06/11 | Direito Constitucional | - Intervenção Federal e Estadual (arts. 34 a 36 da CF/1988); | <span class="nx-selo ruim">0,0%</span> | Releitura |
| 08/11 | CASP | - Balanço Orçamentário | <span class="nx-selo ruim">0,0%</span> | Releitura |
| 08/11 | Direito Financeiro | Estágios da despesa | <span class="nx-selo ruim">0,0%</span> | Releitura |
| 14/10 | Direito Tributário | Decadência e prescrição (arts. 173 e 174) | <span class="nx-selo ruim">16,7%</span> | Releitura |
| 09/11 | Contabilidade Geral | DMPL | <span class="nx-selo ruim">25,0%</span> | Releitura |
| 12/10 | Contabilidade Avançada e de Custos | - Demonstração de Fluxo de Caixa (CPC 03) | <span class="nx-selo ruim">33,3%</span> | Releitura |
| 21/10 | Reforma Tributária | Split payment: procedimento simplificado e regras gerais (arts. 33 a 35) | <span class="nx-selo ruim">33,3%</span> | Releitura |
| 29/10 | Contabilidade Avançada e de Custos | Escrituração (Lei 6.404/76); Livros contábeis | <span class="nx-selo ruim">33,3%</span> | Releitura |
| 10/11 | Contabilidade Geral | DMPL | <span class="nx-selo ruim">33,3%</span> | Releitura |
| 12/10 | Direito Administrativo | Julgamento, habilitação e encerramento (arts. 55 a 71); Contratação direta (arts. 72 a 75) | <span class="nx-selo ruim">42,9%</span> | Releitura |
| 14/10 | Tecnologia da Informação | Certificação digital e assinatura eletrônica | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 24/10 | Legislação Tributária Estadual (RS) | - Lei 8.821/89 e Decreto 33.156/89 | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 27/10 | Penal | Lei Penal (Conceito, Classificação, Características, Interpretação); Tentativa (Crime) (art. 14, inciso II e parágrafo único, do CP) | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 28/10 | Direito Empresarial | Sociedade em conta de participação | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 28/10 | Macro Economia | Conceitos e Identidades Macroeconômicos; Balanço de Pagamentos; Modelo Keynesiano | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 30/10 | Contabilidade Avançada e de Custos | Livros contábeis; - Demonstração de Fluxo de Caixa (CPC 03) | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 31/10 | Legislação Tributária Estadual (RS) | - Lei 6.537/73: infrações e penalidades | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 01/11 | Fluência de Dados BD | Transformação | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 01/11 | Penal | Conflitos de Leis Penais no Tempo (arts. 1º e 2º do CP) | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 04/11 | Finanças Públicas | Despesa pública: classificação e estágios | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 04/11 | Macro Economia | - Balanço de Pagamentos;; - Dívida Pública, NFSP e Tipos de Déficit Público no Brasil | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 05/11 | Penal | Prescrição da Pretensão Punitiva (arts. 109 a 119 do CP) | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 05/11 | Reforma Tributária | Ressarcimento: prazos (art. 39, §§ 3º a 11) | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 06/11 | Administração e Governança Pública | 1. REFORMAS ADMINISTRATIVAS | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 06/11 | Contabilidade Avançada e de Custos | - Tributos sobre Lucro (CPC 32); e | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 06/11 | Reforma Tributária | Ressarcimento: prazos (art. 39, §§ 3º a 11) | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 08/11 | Macro Economia | - Dívida Pública, NFSP e Tipos de Déficit Público no Brasil | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 10/11 | Direito Constitucional | Resumo do capítulo | <span class="nx-selo ruim">50,0%</span> | Releitura |
| 12/10 | Direito Financeiro | Lei de Responsabilidade Fiscal (LRF) - Bloco VII (disposições, planejamento, receita, despesa) | <span class="nx-selo ruim">52,4%</span> | Releitura |
| 28/10 | Direito Tributário | Jurisprudência dos Tribunais Superiores sobre Taxas, Preços Públicos e Pedágio; Jurisprudência dos Tribunais Superiores sobre Princípios … | <span class="nx-selo ruim">52,6%</span> | Releitura |
| 09/11 | Direito Civil | - Responsabilidade Civil;; Dos Direitos Reais (arts. 1.225 a 1.510) | <span class="nx-selo ruim">52,9%</span> | Releitura |
| 03/11 | Penal | Conflitos de Leis Penais no Tempo (arts. 1º e 2º do CP); Prescrição da Pretensão Punitiva (arts. 109 a 119 do CP); - Concurso de crimes | <span class="nx-selo ruim">54,5%</span> | Releitura |
| 24/10 | Direito Administrativo | Julgamento, habilitação e encerramento (arts. 55 a 71); - Controle da administração pública no direito brasileiro. | <span class="nx-selo ruim">55,6%</span> | Releitura |
| 10/11 | Legislação Tributária Estadual (RS) | - Lei 6.537/73: início do procedimento, lançamento, intimações e nulidades; - ICMS na CF/88 e leis complementares nacionais: combustíveis… | <span class="nx-selo ruim">55,6%</span> | Releitura |
| 12/10 | CASP | - Balanço Orçamentário; Restos a pagar - os dois quadros | <span class="nx-selo ruim">56,5%</span> | Releitura |
| 12/10 | Auditoria | 1. DECRETO Nº 6.022/2007; 1.1 Conceitos de SPED e seus Módulos | <span class="nx-selo ruim">57,1%</span> | Releitura |
| 23/10 | Direito Constitucional | Dos Princípios Fundamentais da Constituição (arts. 1º a 4º da CF/1988); Características (Direitos Fundamentais); Dos Direitos e Deveres I… | <span class="nx-selo ruim">57,7%</span> | Releitura |
| 04/11 | Penal | Prescrição da Pretensão Punitiva (arts. 109 a 119 do CP) | <span class="nx-selo ruim">57,9%</span> | Releitura |
| 03/11 | Contabilidade Avançada e de Custos | - Políticas, erros e estimativas contábeis (CPC 23); | <span class="nx-selo medio">60,0%</span> | Refazer em 7d |
| 03/11 | Contabilidade Geral | Estrutura Conceitual Básica da Contabilidade (CPC 00); Escrituração: Normas, Livros Contábeis, Lançamentos, Método das Partidas Dobradas | <span class="nx-selo medio">60,0%</span> | Refazer em 7d |
| 05/11 | Contabilidade Geral | Tributos sobre Lucro (IRPJ, CSLL, Lucro Real, Presumido e Arbitrado) | <span class="nx-selo medio">60,0%</span> | Refazer em 7d |
| 09/11 | CASP | - Balanço Orçamentário | <span class="nx-selo medio">60,0%</span> | Refazer em 7d |
| 21/10 | Legislação Tributária Estadual (RS) | - Lei 8.820/89 e RICMS (Decreto 37.699/97): estrutura | <span class="nx-selo medio">61,1%</span> | Refazer em 7d |
| 04/11 | Legislação Tributária Estadual (RS) | - Lei Complementar nº 87/96; - Lei 8.115/85 e Decreto 32.144/85: isenções (art. 4º); - Lei 8.115/85 e Decreto 32.144/85: base de cálculo,… | <span class="nx-selo medio">62,1%</span> | Refazer em 7d |
| 01/11 | Direito Civil | - Prescrição e decadência;; - Obrigações; | <span class="nx-selo medio">63,6%</span> | Refazer em 7d |
| 07/11 | Direito Tributário | Jurisprudência em Matéria Tributária; Dos Tributos e Contribuições (arts. 12 a 41 da LC nº 123/2006) | <span class="nx-selo medio">64,3%</span> | Refazer em 7d |
| 03/11 | Penal | Concurso de Pessoas (arts. 29 a 31 do CP); Concurso de Crimes (arts. 69 a 76 do CP); Da Prescrição (arts. 108 a 119 do CP) | <span class="nx-selo medio">64,7%</span> | Refazer em 7d |
| 12/10 | Reforma Tributária | Recolhimento pelo adquirente e pelo responsável (arts. 36 e 37); Pagamento indevido ou a maior (art. 38); Split payment: procedimento sim… | <span class="nx-selo medio">65,0%</span> | Refazer em 7d |
| 05/11 | Legislação Tributária Estadual (RS) | - Lei Complementar nº 87/96; - Lei 8.109/85: renovação, pagamento e mora (arts. 4º a 7º); - Lei 6.537/73: infrações e penalidades | <span class="nx-selo medio">65,0%</span> | Refazer em 7d |
| 14/10 | Reforma Tributária | Ressarcimento: prazos (art. 39, §§ 3º a 11) | <span class="nx-selo medio">66,7%</span> | Refazer em 7d |
| 25/10 | Direito Administrativo | - Controle da administração pública no direito brasileiro. | <span class="nx-selo medio">66,7%</span> | Refazer em 7d |
| 26/10 | Direito Civil | - Prescrição e decadência; | <span class="nx-selo medio">66,7%</span> | Refazer em 7d |
| 26/10 | Direito Tributário | Decadência e prescrição (arts. 173 e 174) | <span class="nx-selo medio">66,7%</span> | Refazer em 7d |
| 27/10 | Direito Constitucional | Da Repartição das Receitas Tributárias (arts. 157 a 162 da CF/1988) | <span class="nx-selo medio">66,7%</span> | Refazer em 7d |
| 27/10 | Direito Empresarial | Do Registro (arts. 1.150 a 1.154 do CC); Dos Prepostos (arts. 1.169 a 1.178 do CC); Da Escrituração (arts. 1.179 a 1.195 do CC) | <span class="nx-selo medio">66,7%</span> | Refazer em 7d |
| 30/10 | Auditoria | 2. AJUSTE SINIEF Nº 02/2009 - EFD | <span class="nx-selo medio">66,7%</span> | Refazer em 7d |
| 01/11 | Auditoria | - Amostragem em Auditoria; | <span class="nx-selo medio">66,7%</span> | Refazer em 7d |
| 03/11 | Direito Constitucional | - Intervenção Federal e Estadual (arts. 34 a 36 da CF/1988); | <span class="nx-selo medio">66,7%</span> | Refazer em 7d |
| 30/10 | Reforma Tributária | Recolhimento pelo adquirente e pelo responsável (arts. 36 e 37) | <span class="nx-selo medio">69,2%</span> | Refazer em 7d |

## Ordem das notas dentro do slot

`peso_ordem = 0.7 × necessidade (erro em questões, suavizado) + 0.3 × lacuna do edital` (ambos relativos ao maior). Vale só quando o slot tem mais de uma nota; multiplica o score dos tópicos por 1 + 0,5 × peso_ordem. Lacuna do edital = média de (5 − dom)/5 ponderada pelo peso VINTEUM do checklist.

| Nota | Bloco | Questões (30d) | Acerto usado | Lacuna do edital | peso_ordem |
| --- | --- | --- | --- | --- | --- |
| Penal | Const./Adm./Civil/Penal | 82 | <span class="nx-selo medio">67,5%</span> | 81,9% | 0,90 |
| Direito Civil | Const./Adm./Civil/Penal | 39 | <span class="nx-selo medio">64,7%</span> | 39,1% | 0,84 |
| Direito Empresarial | Const./Adm./Civil/Penal | 28 | <span class="nx-selo medio">68,3%</span> | — | 0,79 |
| Direito Financeiro | Direito Financeiro | 51 | <span class="nx-selo medio">71,6%</span> | 79,8% | 0,75 |
| Macro Economia | Economia | 50 | <span class="nx-selo medio">68,5%</span> | 41,8% | 0,72 |
| CASP | Cont. Geral e Pública | 77 | <span class="nx-selo medio">70,4%</span> | 52,1% | 0,69 |
| Contabilidade Avançada e de Custos | Cont. Avançada e de Custos | 73 | <span class="nx-selo medio">73,0%</span> | 72,5% | 0,68 |
| Reforma Tributária | Direito Tributário | 204 | <span class="nx-selo medio">74,9%</span> | 80,0% | 0,64 |
| Direito Administrativo | Const./Adm./Civil/Penal | 160 | <span class="nx-selo medio">72,4%</span> | 47,2% | 0,61 |
| Legislação Tributária Estadual (RS) | Legislação Tributária | 326 | <span class="nx-selo medio">73,7%</span> | — | 0,60 |
| Finanças Públicas | Finanças Públicas | 10 | <span class="nx-selo medio">73,9%</span> | — | 0,59 |
| Administração e Governança Pública | Adm. e Governança | 6 | <span class="nx-selo medio">74,0%</span> | — | 0,59 |
| Direito Constitucional | Const./Adm./Civil/Penal | 206 | <span class="nx-selo medio">76,1%</span> | 66,6% | 0,55 |
| Administração Geral | Adm. e Governança | 6 | <span class="nx-selo medio">76,8%</span> | — | 0,49 |
| Micro e Finanças Públicas | Economia | 10 | <span class="nx-selo medio">76,9%</span> | — | 0,49 |
| Tecnologia da Informação | Fluência de Dados | 22 | <span class="nx-selo medio">78,9%</span> | 68,9% | 0,46 |
| Contabilidade Geral | Cont. Geral e Pública | 132 | <span class="nx-selo medio">76,8%</span> | 44,7% | 0,45 |
| Raciocínio Lógico | Mat. Fin./Estat./RLM | 0 | <span class="nx-selo medio">79,4%</span> | 62,8% | 0,42 |
| Estatística | Mat. Fin./Estat./RLM | 34 | <span class="nx-selo bom">81,0%</span> | 77,7% | 0,42 |
| Estatística Aplicada | Mat. Fin./Estat./RLM | 34 | <span class="nx-selo bom">81,0%</span> | 77,7% | 0,42 |
| Direito Tributário | Direito Tributário | 359 | <span class="nx-selo medio">79,5%</span> | 37,4% | 0,33 |
| Fluência de Dados BD | Fluência de Dados | 127 | <span class="nx-selo bom">82,2%</span> | 60,2% | 0,32 |
| Fluência de Dados CD | Fluência de Dados | 127 | <span class="nx-selo bom">82,2%</span> | 60,2% | 0,32 |
| Fluência de Dados SGE | Fluência de Dados | 127 | <span class="nx-selo bom">82,2%</span> | 60,2% | 0,32 |
| Fluência de Dados SGE-C | Fluência de Dados | 127 | <span class="nx-selo bom">82,2%</span> | 60,2% | 0,32 |
| Auditoria | Auditoria | 127 | <span class="nx-selo bom">81,5%</span> | 38,3% | 0,26 |
| Matemática Financeira | Mat. Fin./Estat./RLM | 6 | <span class="nx-selo bom">82,8%</span> | 26,9% | 0,17 |
| Língua Portuguesa | Língua Portuguesa | 34 | <span class="nx-selo bom">86,5%</span> | 30,9% | 0,11 |

## Avisos

- Micro e Finanças Públicas: cadernos com bloco 'Finanças Públicas', mas a nota 'P1 - Micro e Finanças Públicas' está fixa em 'Economia' — crédito dado à nota mesmo assim (confira NOTA_BLOCO ou o `bloco` do caderno)

## Dados (lidos pelo plano-dia.py)

```json
{
 "versao": 1,
 "semana_inicio": "2026-11-16",
 "gerado_em": "2026-11-10",
 "janela_dias": 30,
 "meta": 0.85,
 "top": [
  "Legislação Tributária",
  "Cont. Avançada e de Custos",
  "Direito Tributário"
 ],
 "blocos": [
  {
   "bloco": "Legislação Tributária",
   "pontos": 40,
   "questoes": 326,
   "cadernos": 18,
   "acerto_bruto": 0.7362,
   "acerto": 0.7393,
   "ganho": 4.43,
   "amostra": "ok",
   "posicao": 1
  },
  {
   "bloco": "Cont. Avançada e de Custos",
   "pontos": 40,
   "questoes": 73,
   "cadernos": 14,
   "acerto_bruto": 0.726,
   "acerto": 0.7396,
   "ganho": 4.41,
   "amostra": "ok",
   "posicao": 2
  },
  {
   "bloco": "Direito Tributário",
   "pontos": 40,
   "questoes": 563,
   "cadernos": 35,
   "acerto_bruto": 0.778,
   "acerto": 0.7759,
   "ganho": 2.96,
   "amostra": "ok",
   "posicao": 3
  },
  {
   "bloco": "Finanças Públicas",
   "pontos": 20,
   "questoes": 11,
   "cadernos": 3,
   "acerto_bruto": 0.7273,
   "acerto": 0.7517,
   "ganho": 1.97,
   "amostra": "baixa",
   "posicao": 4
  },
  {
   "bloco": "Const./Adm./Civil/Penal",
   "pontos": 12,
   "questoes": 516,
   "cadernos": 50,
   "acerto_bruto": 0.7171,
   "acerto": 0.7211,
   "ganho": 1.55,
   "amostra": "ok",
   "posicao": 5
  },
  {
   "bloco": "Economia",
   "pontos": 10,
   "questoes": 59,
   "cadernos": 11,
   "acerto_bruto": 0.6949,
   "acerto": 0.7258,
   "ganho": 1.24,
   "amostra": "baixa",
   "posicao": 6
  },
  {
   "bloco": "Cont. Geral e Pública",
   "pontos": 10,
   "questoes": 209,
   "cadernos": 22,
   "acerto_bruto": 0.7416,
   "acerto": 0.7449,
   "ganho": 1.05,
   "amostra": "ok",
   "posicao": 7
  },
  {
   "bloco": "Fluência de Dados",
   "pontos": 20,
   "questoes": 149,
   "cadernos": 13,
   "acerto_bruto": 0.8188,
   "acerto": 0.8008,
   "ganho": 0.98,
   "amostra": "ok",
   "posicao": 8
  },
  {
   "bloco": "Adm. e Governança",
   "pontos": 10,
   "questoes": 12,
   "cadernos": 5,
   "acerto_bruto": 0.75,
   "acerto": 0.7552,
   "ganho": 0.95,
   "amostra": "baixa",
   "posicao": 9
  },
  {
   "bloco": "Direito Financeiro",
   "pontos": 8,
   "questoes": 51,
   "cadernos": 7,
   "acerto_bruto": 0.7059,
   "acerto": 0.7331,
   "ganho": 0.94,
   "amostra": "baixa",
   "posicao": 10
  },
  {
   "bloco": "Mat. Fin./Estat./RLM",
   "pontos": 12,
   "questoes": 40,
   "cadernos": 6,
   "acerto_bruto": 0.85,
   "acerto": 0.7937,
   "ganho": 0.68,
   "amostra": "baixa",
   "posicao": 11
  },
  {
   "bloco": "Auditoria",
   "pontos": 8,
   "questoes": 127,
   "cadernos": 12,
   "acerto_bruto": 0.8189,
   "acerto": 0.7988,
   "ganho": 0.41,
   "amostra": "ok",
   "posicao": 12
  },
  {
   "bloco": "Língua Portuguesa",
   "pontos": 10,
   "questoes": 34,
   "cadernos": 3,
   "acerto_bruto": 0.9118,
   "acerto": 0.8125,
   "ganho": 0.38,
   "amostra": "baixa",
   "posicao": 13
  }
 ],
 "notas": {
  "P2 - Contabilidade Avançada e de Custos": {
   "bloco": "Cont. Avançada e de Custos",
   "questoes": 73,
   "acerto": 0.73,
   "necessidade": 0.12,
   "lacuna_edital": 0.7254,
   "peso_ordem": 0.6792
  },
  "P2 - Direito Tributário": {
   "bloco": "Direito Tributário",
   "questoes": 359,
   "acerto": 0.7951,
   "necessidade": 0.0549,
   "lacuna_edital": 0.3735,
   "peso_ordem": 0.326
  },
  "P2 - Reforma Tributária": {
   "bloco": "Direito Tributário",
   "questoes": 204,
   "acerto": 0.749,
   "necessidade": 0.101,
   "lacuna_edital": 0.8,
   "peso_ordem": 0.6411
  },
  "P2 - Legislação Tributária Estadual (RS)": {
   "bloco": "Legislação Tributária",
   "questoes": 326,
   "acerto": 0.7365,
   "necessidade": 0.1135,
   "lacuna_edital": null,
   "peso_ordem": 0.6021
  },
  "P2 - Finanças Públicas": {
   "bloco": "Finanças Públicas",
   "questoes": 10,
   "acerto": 0.7388,
   "necessidade": 0.1112,
   "lacuna_edital": null,
   "peso_ordem": 0.5942
  },
  "P2 - Fluência de Dados BD": {
   "bloco": "Fluência de Dados",
   "questoes": 127,
   "acerto": 0.8218,
   "necessidade": 0.0282,
   "lacuna_edital": 0.6021,
   "peso_ordem": 0.3177
  },
  "P2 - Fluência de Dados CD": {
   "bloco": "Fluência de Dados",
   "questoes": 127,
   "acerto": 0.8218,
   "necessidade": 0.0282,
   "lacuna_edital": 0.6021,
   "peso_ordem": 0.3177
  },
  "P2 - Fluência de Dados SGE": {
   "bloco": "Fluência de Dados",
   "questoes": 127,
   "acerto": 0.8218,
   "necessidade": 0.0282,
   "lacuna_edital": 0.6021,
   "peso_ordem": 0.3177
  },
  "P2 - Fluência de Dados SGE-C": {
   "bloco": "Fluência de Dados",
   "questoes": 127,
   "acerto": 0.8218,
   "necessidade": 0.0282,
   "lacuna_edital": 0.6021,
   "peso_ordem": 0.3177
  },
  "P2 - Tecnologia da Informação": {
   "bloco": "Fluência de Dados",
   "questoes": 22,
   "acerto": 0.7889,
   "necessidade": 0.0611,
   "lacuna_edital": 0.6893,
   "peso_ordem": 0.463
  },
  "P2 - Matemática Financeira": {
   "bloco": "Mat. Fin./Estat./RLM",
   "questoes": 6,
   "acerto": 0.8281,
   "necessidade": 0.0219,
   "lacuna_edital": 0.2688,
   "peso_ordem": 0.1739
  },
  "P1 - Estatística": {
   "bloco": "Mat. Fin./Estat./RLM",
   "questoes": 34,
   "acerto": 0.8095,
   "necessidade": 0.0405,
   "lacuna_edital": 0.7767,
   "peso_ordem": 0.424
  },
  "P2 - Estatística Aplicada": {
   "bloco": "Mat. Fin./Estat./RLM",
   "questoes": 34,
   "acerto": 0.8095,
   "necessidade": 0.0405,
   "lacuna_edital": 0.7767,
   "peso_ordem": 0.424
  },
  "P1 - Raciocínio Lógico": {
   "bloco": "Mat. Fin./Estat./RLM",
   "questoes": 0,
   "acerto": 0.7937,
   "necessidade": 0.0563,
   "lacuna_edital": 0.6281,
   "peso_ordem": 0.4241
  },
  "P1 - Direito Constitucional": {
   "bloco": "Const./Adm./Civil/Penal",
   "questoes": 206,
   "acerto": 0.7612,
   "necessidade": 0.0888,
   "lacuna_edital": 0.6664,
   "peso_ordem": 0.5501
  },
  "P1 - Direito Administrativo": {
   "bloco": "Const./Adm./Civil/Penal",
   "questoes": 160,
   "acerto": 0.7244,
   "necessidade": 0.1256,
   "lacuna_edital": 0.4717,
   "peso_ordem": 0.6056
  },
  "P1 - Direito Civil": {
   "bloco": "Const./Adm./Civil/Penal",
   "questoes": 39,
   "acerto": 0.6469,
   "necessidade": 0.2031,
   "lacuna_edital": 0.3905,
   "peso_ordem": 0.843
  },
  "P1 - Penal": {
   "bloco": "Const./Adm./Civil/Penal",
   "questoes": 82,
   "acerto": 0.6753,
   "necessidade": 0.1747,
   "lacuna_edital": 0.8192,
   "peso_ordem": 0.9021
  },
  "P1 - Direito Empresarial": {
   "bloco": "Const./Adm./Civil/Penal",
   "questoes": 28,
   "acerto": 0.6833,
   "necessidade": 0.1667,
   "lacuna_edital": null,
   "peso_ordem": 0.7855
  },
  "P1 - Língua Portuguesa": {
   "bloco": "Língua Portuguesa",
   "questoes": 34,
   "acerto": 0.8652,
   "necessidade": 0.0,
   "lacuna_edital": 0.3094,
   "peso_ordem": 0.1133
  },
  "P1 - Administração e Governança Pública": {
   "bloco": "Adm. e Governança",
   "questoes": 6,
   "acerto": 0.7404,
   "necessidade": 0.1096,
   "lacuna_edital": null,
   "peso_ordem": 0.5887
  },
  "P1 - Administração Geral": {
   "bloco": "Adm. e Governança",
   "questoes": 6,
   "acerto": 0.7682,
   "necessidade": 0.0818,
   "lacuna_edital": null,
   "peso_ordem": 0.4928
  },
  "P1 - Macro Economia": {
   "bloco": "Economia",
   "questoes": 50,
   "acerto": 0.6847,
   "necessidade": 0.1653,
   "lacuna_edital": 0.4181,
   "peso_ordem": 0.7228
  },
  "P1 - Micro e Finanças Públicas": {
   "bloco": "Economia",
   "questoes": 10,
   "acerto": 0.7693,
   "necessidade": 0.0806,
   "lacuna_edital": null,
   "peso_ordem": 0.4887
  },
  "P1 - Contabilidade Geral": {
   "bloco": "Cont. Geral e Pública",
   "questoes": 132,
   "acerto": 0.7676,
   "necessidade": 0.0824,
   "lacuna_edital": 0.4466,
   "peso_ordem": 0.4475
  },
  "P2 - CASP": {
   "bloco": "Cont. Geral e Pública",
   "questoes": 77,
   "acerto": 0.7042,
   "necessidade": 0.1458,
   "lacuna_edital": 0.5208,
   "peso_ordem": 0.6932
  },
  "P1 - Direito Financeiro": {
   "bloco": "Direito Financeiro",
   "questoes": 51,
   "acerto": 0.716,
   "necessidade": 0.134,
   "lacuna_edital": 0.7981,
   "peso_ordem": 0.7541
  },
  "P1 - Auditoria": {
   "bloco": "Auditoria",
   "questoes": 127,
   "acerto": 0.8151,
   "necessidade": 0.0349,
   "lacuna_edital": 0.3828,
   "peso_ordem": 0.2605
  }
 },
 "rodizios": {
  "rodizio 4 (constitucional, administrativo, civil, penal)": {
   "escolha": [
    [
     "P1 - Direito Civil",
     null
    ]
   ],
   "motivo": "Direito Civil — acerto 65% (39 questões em 30d), lacuna do edital 39,1%, escolhida há 4 semanas · fechamento de domingo"
  },
  "cont. geral (impares)/cont. publica (pares)": {
   "escolha": [
    [
     "P1 - Contabilidade Geral",
     null
    ]
   ],
   "motivo": "Contabilidade Geral — acerto 77% (132 questões em 30d), lacuna do edital 44,7%, escolhida há 7 semanas · fechamento de domingo"
  },
  "micro (impares)/macro (pares)": {
   "escolha": [
    [
     "P1 - Macro Economia",
     null
    ]
   ],
   "motivo": "Macro Economia — acerto 68% (50 questões em 30d), lacuna do edital 41,8%, escolhida há 2 semanas · fechamento de domingo"
  },
  "rodizio santos (rlm/estatistica/mat. financeira, portugues)": {
   "escolha": [
    [
     "P2 - Matemática Financeira",
     null
    ],
    [
     "P1 - Estatística",
     null
    ],
    [
     "P2 - Estatística Aplicada",
     null
    ],
    [
     "P1 - Raciocínio Lógico",
     null
    ]
   ],
   "motivo": "Matemática Financeira — acerto 83% (6 questões em 30d), lacuna do edital 26,9%, escolhida na semana passada · fechamento de domingo"
  },
  "rodizio: empresarial, civil, penal": {
   "escolha": [
    [
     "P1 - Direito Empresarial",
     null
    ]
   ],
   "motivo": "Direito Empresarial — acerto 68% (28 questões em 30d), lacuna do edital —, sem escolha recente · fechamento de domingo"
  }
 },
 "historico_rodizios": {
  "rodizio 4 (constitucional, administrativo, civil, penal)": [
   "P1 - Direito Civil",
   "P1 - Penal",
   "P1 - Direito Administrativo",
   "P1 - Direito Constitucional",
   "P1 - Direito Civil",
   "P1 - Penal",
   "P1 - Direito Administrativo",
   "P1 - Direito Constitucional"
  ],
  "cont. geral (impares)/cont. publica (pares)": [
   "P1 - Contabilidade Geral",
   "P2 - CASP",
   "P2 - CASP",
   "P2 - CASP",
   "P2 - CASP",
   "P2 - CASP",
   "P2 - CASP",
   "P1 - Contabilidade Geral"
  ],
  "micro (impares)/macro (pares)": [
   "P1 - Macro Economia",
   "P1 - Micro e Finanças Públicas",
   "P1 - Macro Economia",
   "P1 - Micro e Finanças Públicas",
   "P1 - Macro Economia",
   "P1 - Micro e Finanças Públicas",
   "P1 - Macro Economia",
   "P1 - Micro e Finanças Públicas"
  ],
  "rodizio santos (rlm/estatistica/mat. financeira, portugues)": [
   "P2 - Matemática Financeira",
   "P2 - Matemática Financeira",
   "P2 - Matemática Financeira",
   "P1 - Língua Portuguesa",
   "P2 - Matemática Financeira"
  ],
  "rodizio: empresarial, civil, penal": [
   "P1 - Direito Empresarial",
   "P1 - Direito Civil",
   "P1 - Penal"
  ]
 }
}
```
