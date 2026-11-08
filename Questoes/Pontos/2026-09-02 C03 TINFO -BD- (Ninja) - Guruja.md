---
tipo: pontos-tec
data: 2026-09-02
idCaderno: 102392047
caderno: C03. TINFO [BD] (Ninja) - Guruja
materia: Fluência de Dados BD
banca: FCC
questoes: 25
nota_caderno: "[[Questoes/Cadernos/Fluência de Dados BD/2026-09-02 C03 TINFO -BD- (Ninja) - Guruja]]"
---
# Pontos cobrados — C03. TINFO [BD] (Ninja) - Guruja (02/09/2026)

Extraídos do caderno 102392047 pela `/absorver-caderno` em 06/11/2026 (JSON `M10-TINFO … (1).json`, 25 questões; o outro JSON tinha 17). Só as 5 erradas (20 acertadas). Todas têm entrada em [[ERRO Fluência de Dados BD]] (3 gravadas hoje). Sem texto de questão do TEC.

| # | Heading | Ponto cobrado | Detalhe que a banca troca | Vezes | Pedro | Ref. TEC | Lastro |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [[P2 - Fluência de Dados BD#- Cloud Computing (Computação em Nuvem)]] | **Nuvem:** IaaS = o cliente ainda cuida de VM, SO e software, o provedor só da infraestrutura física; zona de disponibilidade = datacenters próprios, não compartilhados. | PaaS no lugar de IaaS; negar o isolamento da AZ. | 2 | errou 2 de 2 | #3052940 #2589560 | 783, 800-806 |
| 2 | [[P2 - Fluência de Dados BD#- Modelagem Dimensional]] | **Esquema estrela:** fato central, dimensões ao redor, FK da fato para as dimensões; desnormalizar **cria** redundância. | Dizer que desnormalizar elimina redundância. | 1 | errou (B→A) | #2271546 | 626-639 |
| 3 | [[P2 - Fluência de Dados BD#- OLAP e suas diferenças com OLTP]] | **OLAP, slice/dice (decomposição):** seleciona dimensões e gera visão bidimensional do cubo. | Trocar por drill-down ou roll-up. | 1 | errou (B→A) | #3663365 | 715 |
| 4 | [[P2 - Fluência de Dados BD#- Otimização (Tuning) em Banco de Dados]] | **Tuning:** JOIN é das operações mais caras; otimizador por custo compara planos; índice só ajuda em atributo usado em junção ou seleção. | "Índice otimiza todos os caminhos igualmente". | 1 | errou (A→D) | #3517897 | 776 |

**Padrão da FCC neste caderno:** FGV e FURB pedem **classificação do caso** (qual modelo de nuvem); o mini-item FCC deve trocar o **nível de responsabilidade** (IaaS × PaaS × SaaS).
