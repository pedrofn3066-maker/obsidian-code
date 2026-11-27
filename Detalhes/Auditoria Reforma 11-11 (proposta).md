---
tipo: auditoria
data: 2026-11-27
nota: "[[P2 - Reforma Tributária]]"
status: aplicada em 27/11/2026 (itens 1, 2 e 3)
---

> [!done] Aplicado em 27/11/2026
> - **Nota:** revertidos os 50 blocos do commit `1384de6` na parte CGIBS/PAT/Distribuição (arts. 1º a 131).
>   - Voltaram resumos e citações de 10/11.
>   - Foram repostas as 4 citações de 11/11 dessa parte que conferem (arts. 1º com o parágrafo único, 57, 74 e 97–101). A do art. 1º substituiu a antiga, que só tinha o caput.
>   - Entrou o literal do art. 30 (p.53), único heading que ficava sem citação.
>   - Ficaram os 37 grifos vermelhos posteriores, os 126 trackers e todos os headings.
>   - Saíram os 2 grifos de 27/11 no art. 10.
> - **Ficou como estava:** CF (art. 82-A do CTN e art. 155, § 1º, VI) e ITCMD. Ali o commit de 11/11 só acrescentou elaboração do PDF do curso, com página citada, e as citações conferem.
> - **Conferência depois de gravar:**
>   - 84 trechos literais na parte CGIBS/PAT/Distribuição.
>   - 5 ficaram abaixo de 90, só por causa da fragmentação com "(...)". Conferi à mão e batem com a fonte.
>   - `checar-markdown` OK e `checar-pontes` OK.
> - **Registro de 27/11:**
>   - log P3 com gabarito D e resultado certa;
>   - entrada saiu do `ERRO REFORMA TRIBUTÁRIA` (`erros-dias.py` rodado);
>   - `Claude - P2 - Reforma Tributária` e `Controle de Estudos Diários` corrigidos;
>   - Diario regerado (18 de 19).

# Auditoria da reescrita de 11/11 na Reforma Tributária (LC 227/2026)

## Diagnóstico

- Até 10/11 a parte da LC 227 estava certa: os callouts "Texto literal" do absorver de 23/09 (commit `1e48bae`) batem 100% com a fonte.
- O commit `1384de6` (11/11, "Estudo de 11/11: C02 MACRO…", que diz incluir "o estudo de outras matérias feito no dia") mexeu em 761 linhas da nota (+761 / −152). Ele:
  1. **apagou** callouts literais corretos (arts. 1º, 10, 20, 22, 23, 26, 27, 40, 55, 62, 66, 67, 72, 78, 83, 92, 99 e 103);
  2. **reescreveu** os resumos de quase todos os headings da LC 227;
  3. **acrescentou** 39 callouts "Texto literal" e cerca de 25 Lupas.
- Fonte de conferência: `.vault-meta/pdf-md/LC_227-2026_1col_6a83c7.md` (o mesmo PDF citado nos headings). Das 39 citações novas, **9 conferem** e **30 não conferem**: são paráfrases ou textos inventados apresentados como literais.
- O script não pega troca de sujeito. O art. 10 trocado tirou 70, e só 1 dos 9 trechos dele ficou abaixo de 75. Por isso a proposta é **trocar** as 30 citações pelo texto extraído da fonte, e não "aprovar as que parecem boas".
- Erros de conteúdo confirmados à mão:
  - art. 10: população no bloco municipal, quando é no estadual;
  - "60% da população para o Regulamento Único": não existe na LC 227;
  - art. 11: "24 competências", quando são 22 incisos;
  - art. 9º: "eleição a cada 2 anos", quando o art. 9º trata dos requisitos dos membros;
  - art. 7º: estrutura básica diferente da lei;
  - art. 16: "vedada a recondução", quando a lei veda a reeleição na eleição imediatamente subsequente, com ressalva.
- Efeito no treino: desde 11/11 foram 9 itens nesses headings. 8 conferem com a lei; só o do art. 10 de 27/11 foi corrigido contra o texto falso.

## 1. Art. 10 (gravar já)

No heading `## Conselho Superior do CGIBS: deliberações e competências (arts. 10 e 11)`, voltar ao bloco de 10/11. Isso tira o resumo trocado, o 60%, o literal falso, a Lupa falsa e os 2 grifos vermelhos de hoje. O tracker `- [x] status [dom:: 1] [peso:: 3]` fica.

Texto que volta (é o de 10/11, conferido com a fonte, linha 620):

> Art. 10: a aprovação das deliberações do Conselho Superior exige, cumulativamente, dois quóruns: (I) do conjunto Estados+DF: maioria absoluta dos representantes **e** representantes que somem mais de **50% da população** do País; (II) do conjunto Municípios+DF: maioria absoluta dos representantes.
>
> ⚠️ No art. 10, o DF soma voto nos dois conjuntos. Não confundir com o art. 8º, § 8º: ali o DF não pode votar nas eleições dos representantes municipais.
>
> Art. 11: 22 competências (…). Parágrafo único: reunião ordinária a cada 3 meses.
>
> Texto literal — Art. 10 (p.36): "A aprovação das deliberações do Conselho Superior do CGIBS dar-se-á, cumulativamente, pelos votos: I - em relação ao conjunto dos Estados e do Distrito Federal: a) da maioria absoluta de seus representantes; e b) de representantes de Estados e do Distrito Federal que correspondam a mais de 50% (cinquenta por cento) da população do País; e II - em relação ao conjunto dos Municípios e do Distrito Federal, da maioria absoluta de seus representantes."

## 2. Registro de 27/11 (o item estava certo)

O item P3 da `/slot` S3: você marcou **D**, que é a alternativa certa pela lei, e o gabarito montado com a nota errada deu C.

| Onde | Mudança |
| --- | --- |
| `Questoes/Aula/2026-11-27.md`, linha 115 | Gabarito C → D; `errada` → `certa`; tira o link do ERRO; conceito: "Quórum cumulativo: maioria absoluta dos dois blocos; mais de 50% da população só no bloco estadual" |
| `Erradas/ERRO REFORMA TRIBUTÁRIA.md`, 27/11 | Apagar a entrada do quórum (o dia passa de 2 para 1 dúvida) e rodar `PY/erros-dias.py` |
| `Claude/Claude - P2 - Reforma Tributária.md`, 27/11 | Reescrever o callout: população só no bloco **estadual**, sem a linha do 60% |
| `Questoes/Diario/2026-11-27 Reforma Tributária (aula).md` | Regerar com `PY/aula-diario.py` (acertos 17 → 18) |
| Filas | A `aula-fila.py` e a `revisao-fila.py` passam a ler o item como certo; a Fila de revisão e o Revisar hoje mudam na próxima regeração |

## 3. Resto da LC 227 (por heading, mostrando antes de gravar)

Método proposto para cada heading da LC 227 que o commit de 11/11 tocou:

1. **Resumo:** volta a versão de 10/11, que é a que tinha lastro.
2. **Citações:** as 9 que conferem ficam (tabela abaixo). As 30 que não conferem saem; no lugar entra o literal de 10/11, se havia, ou o texto dos mesmos dispositivos **extraído por script** da fonte.
3. **Lupas de 11/11:** saem. Foram escritas em cima do texto falso. Se quiser lupa num heading, ela é refeita depois, a partir da lei.
4. **Fica tudo o que veio depois de 11/11:** grifos vermelhos dos seus erros (37), status, flashcards e acréscimos de outros dias.

Já testei a reversão numa cópia fora do cofre: os 70 blocos do commit voltam de forma limpa e os 37 grifos vermelhos posteriores ficam. Como a reversão pura também tiraria as 9 citações corretas, elas voltam por cima.

Tabela das citações criadas em 11/11 (nota = semelhança com a fonte, 0–100; linhas de ponte ignoradas):

| Callout "Texto literal" criado em 11/11 | Trechos | Não conferem (<75) | Pior nota | Proposta |
| --- | --- | --- | --- | --- |
| Art. 82-A do CTN (COSIP na LC nº 227/2026) | 1 | 0 | 92 | manter (confere) |
| Art. 155, § 1º, VI (CF/88, EC 132/23) e Súmula 112/STF | 3 | 0 | 96 | manter (confere) |
| Art. 1º, caput e parágrafo único | 4 | 0 | 100 | manter (confere) |
| Art. 2º, caput e §§ 1º e 8º | 5 | 1 | 64 | trocar pelo texto extraído da fonte |
| Arts. 3º, 4º e 6º | 10 | 7 | 62 | trocar pelo texto extraído da fonte |
| Art. 7º, caput e §§ 3º, 4º e 7º | 5 | 5 | 55 | trocar pelo texto extraído da fonte |
| Arts. 8º e 9º | 4 | 2 | 59 | trocar pelo texto extraído da fonte |
| Arts. 10 e 11 | 9 | 1 | 70 | trocar (é o do erro de hoje; ver item 1) |
| Arts. 12 a 17 | 7 | 5 | 62 | trocar pelo texto extraído da fonte |
| Arts. 18, 19 e 20, parágrafo único | 3 | 2 | 71 | trocar pelo texto extraído da fonte |
| Arts. 21 e 22 | 6 | 4 | 56 | trocar pelo texto extraído da fonte |
| Arts. 23 e 24 | 7 | 4 | 54 | trocar pelo texto extraído da fonte |
| Art. 28, caput e §§ 1º a 3º | 4 | 2 | 61 | trocar pelo texto extraído da fonte |
| Art. 27, caput e incisos I, IV e XXIII | 4 | 3 | 54 | trocar pelo texto extraído da fonte |
| Art. 30 (9 Diretorias) | 10 | 6 | 62 | trocar pelo texto extraído da fonte |
| Art. 40, caput e §§ 1º e 2º | 3 | 3 | 61 | trocar pelo texto extraído da fonte |
| Arts. 41, 42 e 43 | 3 | 2 | 56 | trocar pelo texto extraído da fonte |
| Arts. 45 a 48 | 10 | 4 | 55 | trocar pelo texto extraído da fonte |
| Arts. 49, 50, 51 e 53 | 7 | 4 | 49 | trocar pelo texto extraído da fonte |
| Art. 74 | 8 | 0 | 96 | manter (confere) |
| Art. 54 | 5 | 2 | 54 | trocar pelo texto extraído da fonte |
| Art. 57 | 2 | 0 | 100 | manter (confere) |
| Art. 62 | 9 | 4 | 61 | trocar pelo texto extraído da fonte |
| Art. 64 | 5 | 1 | 66 | trocar pelo texto extraído da fonte |
| Arts. 65 e 66 | 11 | 3 | 67 | trocar pelo texto extraído da fonte |
| Arts. 67, 68, 70 e 71 | 7 | 2 | 61 | trocar pelo texto extraído da fonte |
| Arts. 72 e 73 | 8 | 3 | 59 | trocar pelo texto extraído da fonte |
| Arts. 75, 77, 78 e 80 | 12 | 2 | 66 | trocar pelo texto extraído da fonte |
| Art. 81 | 6 | 3 | 63 | trocar pelo texto extraído da fonte |
| Arts. 88, 92 e 96 | 9 | 2 | 68 | trocar pelo texto extraído da fonte |
| Arts. 97, 99, 100 e 101 | 10 | 0 | 100 | manter (confere) |
| Arts. 103 e 104 | 6 | 1 | 66 | trocar pelo texto extraído da fonte |
| Arts. 105, 106, 107, 109 e 110 | 8 | 6 | 61 | trocar pelo texto extraído da fonte |
| Arts. 114 e 115 | 7 | 4 | 62 | trocar pelo texto extraído da fonte |
| Art. 117, caput e §§ 1º e 2º | 3 | 3 | 60 | trocar pelo texto extraído da fonte |
| Arts. 118, 128 e 129 | 14 | 8 | 66 | trocar pelo texto extraído da fonte |
| Arts. 10 e 12 da Lei 14.754/2023 (trust) | 8 | 0 | 94 | manter (confere) |
| Art. 1.784 do Código Civil (saisine) | 1 | 0 | 100 | manter (confere) |
| CC arts. 1.804, 794 e 1.951 | 4 | 0 | 100 | manter (confere) |

## Fora do escopo desta proposta

- Os callouts do ITCMD do commit `78cebae` (07/10) tiveram algumas notas baixas no script. Não são da reescrita de 11/11 e podem ser só ruído da formatação do PDF. Ficam para uma conferência separada, se você quiser.
- O mesmo commit acrescentou callouts "Texto literal" e Lupas em outras notas. Não foram conferidos ainda:

  | Nota | Citações novas | Lupas novas | Linhas apagadas |
  | --- | --- | --- | --- |
  | `P2 - Contabilidade Avançada e de Custos` | 69 | 40 | 932 |
  | `P1 - Língua Portuguesa` | 11 | 10 | 0 |
  | `P2 - Direito Tributário` | 3 | 4 | 2 |
  | `P1 - Macro Economia` | 0 | 2 | 10 |

  A de Contabilidade Avançada é a mais preocupante: o padrão é o mesmo, e com mais linhas apagadas do que na Reforma.

## Reauditoria sem o HTML (27/11, depois da aplicação)

A primeira conferência normalizava o texto sem tirar o HTML: o `<mark style=…>` dos grifos entrava na comparação e derrubava a nota de todo trecho grifado (achado na [[Auditoria Contabilidade Avançada - literais antigos (proposta)]]). Refeita na nota **inteira** (não só CGIBS/PAT/Distribuição), sem o HTML, contra todo o `.vault-meta/pdf-md/`.

- **91 callouts "Texto literal", 552 trechos.** 81 callouts dão 90 ou mais em todos os trechos.
- **10 callouts** têm 1 a 3 trechos abaixo de 90 (62–87). Em todos, o motivo é o corte com "(...)", que o `partial_ratio` não atravessa. Partido nos "(...)", cada pedaço dá **96–100** contra o `LC_227-2026_1col_6a83c7.md` (ou o resumo da LC 214), exceto os rótulos da própria nota ("Art. 110, caput:", "Art. 128:", "Art. 129, § 2º:") e uma emenda do art. 101, § 1º.
- **Conferido à mão** (número, prazo e percentual): art. 110 (5% de 2029 a 2077; redução de 1/20 por ano de 2078 a 2096); art. 128 (80% população, 10% aprendizagem e equidade, 5% preservação ambiental, 5% em montantes iguais); art. 129, § 2º (3/4 em 2033–2040, metade em 2041–2048, 1/4 em 2049–2056, 1% a partir de 2057); art. 116, §§ 7º–8º (30 e 90 dias); art. 137 e 139, § 1º (240 parcelas, 90 dias); art. 72, II, "c"; art. 8º, § 7º (30%); art. 2º, §§ 4º e 8º (12 meses); art. 46, § 4º; arts. 97–101. **Todos batem com a lei.**
- **Origem:** 8 do absorver de 23–24/09 (`1e48bae`, `ed76172`, `3bf4217`), o art. 72 da correção de hoje (`653f779`) e os arts. 97–101 de 11/11 (`1384de6`, repostos por conferirem).
- **Nada a corrigir.** A conclusão da conferência anterior se mantém. A nota não foi tocada nesta reauditoria.
