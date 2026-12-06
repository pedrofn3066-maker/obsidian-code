# Indicações para o Claude Code: inteligência FGV aplicada ao Valt (RFB)

Data: 05/12/2026. Complementa `INSTRUCOES-CLAUDE-CODE.md` (Fase 2). Modo proposta: nada é gravado sem aprovação do Pedro; backup e diff antes de cada edição, com os caminhos informados na resposta; Plano de Fechamento, painéis e Registro de Decisões acompanham cada mudança. Respostas curtas; trabalho braçal por scripts de `PY/`.

## Material desta rodada (já nesta pasta)

- `Inteligencia-FGV-AFRFB.md`: análise da prova AFRFB 2023 (140 objetivas, 2 discursivas).
- `Inteligencia-FGV-SEFAZ-MG-2023.md`: análise da SEFAZ-MG 2023, área Tributação (130 objetivas, 4 discursivas).
- `Inteligencia-FGV-SEFAZ-AM-2022.md` e `Inteligencia-FGV-SEFAZ-ES-2021.md`: mais duas provas FGV de auditor estadual.
- `Inteligencia-FGV-Consolidado-Fiscais.md`: quadro comparativo das quatro provas (RFB, MG, AM, ES).
- `provas-fgv/`: PDFs oficiais de prova, gabarito e edital das quatro, com a URL de cada um dentro das notas.

## O que fazer, nesta ordem (propor antes de executar)

1. Conferir as quatro notas por amostragem: abrir 5 questões de cada prova e comparar disciplina, gabarito e tipo de item. Se divergir, avisar o Pedro antes de usar.
2. Propor a nota `Detalhes/RFB/Inteligência FGV.md` unindo as duas análises, com trechos literais e página. Fonte só vira "fichado" após leitura integral e conferência dos literais.
3. Propor ajuste em `PY/banca_alvo.py` e `PY/plano-dia.py` (manter a lógica FCC; FGV por chave de configuração) para que o plano do dia use cadernos FGV no QuestFlow (Vinteum), com os pesos abaixo como hipótese até sair o edital.
4. Propor a régua FGV equivalente à régua FCC de `Detalhes/SEFAZ RS/`, em `Detalhes/RFB/`, para `/aula`, `/revisao` e `/slot` (aplicar só após diff aprovado).
5. Marcar no banco as questões anuladas para ficarem fora da taxa de acerto: RFB 2023 Manhã 21 e 22, Tarde 49 e 56; SEFAZ-MG Manhã 15, 42, 51, 77, 80, Tarde 9 e 19; SEFAZ-AM Prova I Q47 e Prova II Q68; SEFAZ-ES Prova 1 Q41 e Prova 2 Q8.

## Padrão FGV a incorporar (hipótese)

- Caso concreto com personagens e entes fictícios, fechando em "assinale a afirmativa correta" (Constitucional, Administrativo, Tributário e Processual). Treinar leitura de enunciados acima de 1.000 caracteres com cronômetro.
- Afirmativas "respectivamente", V/F e combinações (Administração, Contabilidade, Estatística, Tributário).
- Negações ("incorreta", "à exceção de") em 10% a 25% das questões.
- Lei, jurisprudência (STF e STJ) e doutrina no mesmo enunciado; atualizações recentes cobradas (LIA 2021, Lei 14.133/21, LC 192/22, LC 160/17).
- Cálculo curto em Contabilidade e Matemática Financeira.
- Discursiva em caso longo com itens fundamentados.

## Prioridades para o plano do dia (hipóteses)

1. Direito Tributário e Processual Tributário em cadernos FGV: execução fiscal (Lei 6.830), cautelar fiscal (Lei 8.397), CDA, depósito x consignação, mandado de segurança, ação anulatória, exceção de pré-executividade, responsabilidade do CTN.
2. Legislação Tributária Federal, Legislação Aduaneira e Comércio Internacional (RFB 2023: LT 8, CI 8, LA 10), em cadernos FGV.
3. Constitucional e Administrativo em formato de caso.
4. Civil, Empresarial e Penal: baixa prioridade. A SEFAZ-MG cobrou muito, mas a RFB 2023 não cobriu essas matérias. Reavaliar quando sair o edital de 2026.
5. Conteúdo de ICMS e legislação de MG: fora do foco; ICMS fica só como noção (parte nacional já no cofre).

## Perguntas abertas para o Pedro

1. Ampliar a amostra com outra FGV fiscal (SEFIN-RO 2018 ou prefeituras)?
2. Quando o edital RFB sair, recalcular pesos e o corte das disciplinas de baixa prioridade?

## Rodada 3: material bruto novo (ainda sem análise)

Baixado em `provas-fgv/`, para o Claude Code analisar com o mesmo método das notas existentes (segmentar por disciplina com coluna esquerda e direita, ler gabarito, contar anuladas, medir estilo, resumir discursiva se houver):

| Prova | Arquivos | Por que importa |
| --- | --- | --- |
| SMF Cuiabá 2024, Auditor Fiscal Tributário, área Direito/Processo Tributário (prova de 15/12/2024) | `SMF-Cuiaba-2024-DireitoProcessoTributario-Prova1-Manha-Tipo1.pdf`, `...-Prova2-Tarde-Tipo1.pdf`, `SMF-Cuiaba-2024-Gabarito-Definitivo-v2.pdf`, `SMF-Cuiaba-2024-Edital-retificado.pdf` | A mais recente da FGV e a mais próxima do foco: Direito Tributário II e Processual Tributário valem 20 de 70 questões na tarde (peso 2), com Reforma Tributária no programa; 2 provas de 70 questões |
| SEFIN-RO 2018, Auditor Fiscal de Tributos Estaduais | `SEFIN-RO-2018-AFTE-Tipo1-espelho-qconcursos.pdf`, `SEFIN-RO-2018-Gabarito-Definitivo-espelho-direcao.pdf` | Prova única de 100 questões; mais antiga, serve para ver a evolução do estilo FGV |

Observações para o Claude Code:
1. Os arquivos do RO são espelhos de sites de terceiros; o link oficial da FGV (`http://netstorage.fgv.br/sefinro/...`) falhou no download. Conferir se a prova é a Tipo 1 e se o gabarito definitivo corresponde (o gabarito do Tipo 1 tem a questão 71 anulada).
2. Cuiabá: confirmar se o gabarito `v2` é o retificado de 28/01/2025 (página do concurso: https://conhecimento.fgv.br/concursos/smfcuiaba24). A prova de manhã (Tipo 1) aparece com anuladas nas questões 1, 15 e 18 na primeira versão do gabarito (resultado de busca, não conferido no arquivo v2); conferir no v2.
3. Edital de Cuiabá traz programa de Direito Processual Tributário (processo administrativo fiscal, ações ordinárias, liminares, rescisória, ADI, execução fiscal); usar como lista de temas para os cadernos.
4. Produzir uma nota por prova (`Inteligencia-FGV-SMF-Cuiaba-2024.md`, `Inteligencia-FGV-SEFIN-RO-2018.md`) e atualizar `Inteligencia-FGV-Consolidado-Fiscais.md` com duas linhas novas. Prioridade: Cuiabá.
5. Fora do escopo: Macaé, Nova Iguaçu e Paulínia (municipais) até o Pedro pedir.


## Rodada 4 - PDFs de matéria do Estratégia (pré-edital RFB)

Pastas novas em inbox/RFB/ (nº de PDFs): Administracao-Geral 18, Administracao-Publica 11, Administracao-Compras 8, Administracao-Financeira 3, Analise-Demonstracoes-Contabeis 3, Auditoria 22, Contabilidade-Geral 37, Contabilidade-Publica 21, Direito-Administrativo 23, Direito-Constitucional 23, Direito-Tributario 22, Direito-Tributario-Jurisprudencial 7, Discursivas 6, Economia-AFO-Topicos 2, Economia-Financas-Publicas 24, Estatistica 17, Fluencia-Dados 24, Lingua-Inglesa 8, LTC-Reforma-Consumo 7, Portugues-Luccas 16, Raciocinio-Logico-Matematico 25.

Instruções ao Claude Code:
1. Converter em lote com /absorver-pdf, por pasta, começando por: Direito-Tributario, LTC-Reforma-Consumo, Economia-Financas-Publicas, Fluencia-Dados, Contabilidade-Geral, Auditoria, Discursivas.
2. Diagnosticar em modo somente leitura: cobertura por disciplina versus lacunas do cofre, duplicatas e PDFs ilegíveis.
3. Propor o que entra no cofre e onde. Nada gravado sem aprovação; backup e diff antes de cada edição, com caminhos informados.
4. Nenhuma fonte vira fichado sem leitura integral e conferência dos trechos literais.
5. Observação: Fluencia-Dados tem arquivos grandes (zip de ~546 MB); converter por último.
Fora desta rodada: Contabilidade Geral (Cardozo/Rosa/Sande), segundo Língua Inglesa, Português (Adriana Figueiredo, curso em vídeo), Previdenciário (Adriana Menezes) e LC 227/2026, já no cofre.
