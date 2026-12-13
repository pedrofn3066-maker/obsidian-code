---
tipo: nota-tematica
concurso: RFB
banca: FGV
disciplina: Fluência de Dados
prioridade: media
status: fichado
fontes:
  - inbox/RFB/Fluencia-Dados/27. Microsoft Fabric.pdf
  - inbox/RFB/Fluencia-Dados/md/27. Microsoft Fabric.md
  - inbox/RFB/Fluencia-Dados/28. Versionamento de códigos- ferram.pdf
  - inbox/RFB/Fluencia-Dados/md/28. Versionamento de códigos- ferram.md
atualizado: 2026-12-13
---

# 11 - Microsoft Fabric e Versionamento de Código

Ficha criada em **13/12/2026** a partir do curso do Estratégia RFB (2 PDFs, 108 p.). Leitura integral e distribuição concluídas em **13/12/2026**.

## Pontes no cofre

- [[P2 - Fluência de Dados CD#Microsoft Fabric]] (novo heading no Bloco E, com lupa e pontes)
- [[P2 - Fluência de Dados CD#- Ferramentas de BI e Visualização de Dados]]
- [[P2 - Fluência de Dados CD#- ETL (Extração, Transformação e Carga)]]
- [[P2 - Fluência de Dados BD#Versionamento de Código: Git e GitLab]] (novo heading ao final, com 3 `###`, 3 lupas e 14 FGV)
- [[P2 - Fluência de Dados BD#Git: estados, comandos, branches e reversão]]
- [[P2 - Fluência de Dados BD#GitFlow, Trunk-Based Development e GitHub]]
- [[P2 - Fluência de Dados BD#GitLab CI/CD: pipeline, executores, artifacts × cache e merge]]
- [[P2 - Fluência de Dados BD#- Definições e Funções de Data Warehouse e Data Mart]]

## Tópicos centrais (sumário da fonte)

- **PDF 27, Microsoft Fabric** (22 p.): plataforma unificada 100% SaaS; OneLake (formato padrão Delta Lake); convivência DW × Data Lake × Lakehouse; 5 experiências integradas (Data Engineering, Data Science, Data Warehouse, Real-Time Analytics, Power BI); governança nativa (Purview, RBAC, Data Lineage); ETL × ELT; camada semântica.
- **PDF 28, Versionamento de códigos- ferram** (86 p.): Git (snapshots, estados `modified`/`staged`/`commited`, comandos essenciais e avançados, `HEAD`, `merge` × `rebase`, `reset` × `revert`, `fetch` × `pull` × `push`, `bisect`, `blame`, `stash`); GitFlow × Trunk-Based Development e GitHub (Actions, Pages, Fork); GitLab CI/CD (`.gitlab-ci.yml`, `stages`, `jobs`, `workflow: rules`, runners e executores, `artifacts` × `cache` × `services`, Merge Requests e estratégias de merge).

## Padrão de cobrança da FGV

- RFB 2023: nenhuma.
- **Microsoft Fabric (PDF 27):** 0 questões FGV (tema novo, incidência baixíssima; PDF traz 20 questões inéditas do Prof. Diego, 2025).
- **Git (PDF 28):** foco total em **comandos práticos e cenários**: `git reset` (SEFAZ-MG 2023), `git status`, `git checkout -b`, `git push origin <branch>`, `git branch -m`, `git bisect`, `git stash`, `git blame`, os 3 estados (`commited`, `modified`, `staged`) e branches de suporte do GitFlow (`feature`, `hotfix`, `release`).
- **GitLab CI/CD (PDF 28):** foco em configuração de **`.gitlab-ci.yml`** (`workflow: rules`, `image` × `services`), escolha de **executor** (`shell` para acesso físico sem isolamento) e **estratégia de merge** (`fast-forward merge` mantendo hash e linearidade).
- Fiscais e controle: SEFAZ-MG 2023 (AFR-TI) e TCE-SP 2023 (Agente da Fiscalização TI).

## Questões

- **PDF 27:** **0 questões FGV** (apenas 20 questões inéditas do Prof. Diego, p. 14–21).
- **PDF 28:** **14 questões FGV únicas** (17 ocorrências no texto, pois 3 questões de GitLab se repetem entre a teoria e a seção de questões comentadas):
  - **10 FGV de Git:** 9 em `### Git: estados, comandos, branches e reversão` (`4001301594` SEFAZ-MG 2023, `4001245803` TRT-16 2022, `4001888337` Câmara 2023, `4001368168` TJ-RN 2023, `4001424555` TJ-SE 2023, `4001574578` TJ-AP 2024, `4001379328` BBTS 2023, `4001094088` TJ-TO 2022, `4001247769` TRT-16 2022) + 1 em `### GitFlow, Trunk-Based Development e GitHub` (`4001243988` Senado 2022).
  - **4 FGV únicas de GitLab:** em `### GitLab CI/CD: pipeline, executores, artifacts × cache e merge` (`4001784099` TRF-1 2024, `4001789969` TRF-1 2024, `4001469805` TCE-SP 2023, `4001417545` PGM Niterói 2023).
- Total absorvido em 13/12/2026: **14 FGV únicas** nos callouts *Cobrado em prova*.

## Pendências

- **PDF 27 (Microsoft Fabric):** o PDF do curso (22 p.) não traz questões FGV e descreve 5 experiências integradas com formato Delta Lake, sem detalhar termos adicionais da documentação oficial (*shortcuts*, *Direct Lake*, *Data Activator*).
- Sem texto literal: conteúdo técnico/operacional, sem dispositivo legal.
