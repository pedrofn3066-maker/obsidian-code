# -*- coding: utf-8 -*-
"""
Script de absorção cirúrgica dos 15 PDFs de Direito Administrativo
em MATERIAS/P1 - Direito Administrativo.md
"""

import sys

def build_blocks():
    # Dicionário com os blocos de conteúdo mapeados por heading alvo
    blocks = {}

    # 1. Conceito de Administração Pública
    blocks['## - Conceito de administração pública sob os aspectos orgânico, formal e material.'] = """
- **Conceito de Administração Pública**: a expressão comporta dois sentidos fundamentais na doutrina clássica:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Sentido formal, subjetivo ou orgânico</mark>: conjunto de órgãos, pessoas jurídicas e agentes públicos incumbidos da função administrativa. No Brasil, o critério adotado é o **formal** — somente é Administração Pública quem a lei e a Constituição definem expressamente como tal (pessoas jurídicas de direito público e privado da Administração Direta e Indireta). Concessionários e delegatários de serviços privados exercem atividade material administrativa, mas **não integram** a Administração Pública em sentido formal.
  - <mark style="background:rgba(240, 200, 0, 0.2)">Sentido material, objetivo ou funcional</mark>: a própria atividade administrativa em si (serviço público, polícia administrativa, fomento e intervenção no domínio público/econômico), independentemente de quem a execute.
- **Regime Jurídico-Administrativo (Bipilaridade)**:
  - <mark style="background:rgba(240, 167, 216, 0.55)">Supremacia do interesse público sobre o privado</mark>: prerrogativas conferidas ao Estado em prol da coletividade (presunção de legitimidade dos atos, autoexecutoriedade, cláusulas exorbitantes, desapropriação).
  - <mark style="background:rgba(240, 167, 216, 0.55)">Indisponibilidade do interesse público</mark>: sujeições e restrições impostas à Administração (dever de licitar, concurso público, processo administrativo prévio, estrita legalidade, prestação de contas). O administrador não é dono da coisa pública; gerencia patrimônio alheio.
- **Princípios Expressos (CF, art. 37, caput — LIMPE)**:
  - **Legalidade**: para a Administração, só é permitido fazer o que a lei expressamente autoriza ou determina (*legalidade estrita*), diferentemente do particular, que pode fazer tudo o que a lei não proíbe (CF, art. 5º, II).
  - **Impessoalidade**: finalidade pública obrigatória; vedação à perseguição ou favoritismo; vedação absoluta à promoção pessoal de agentes ou autoridades em publicidade estatal (CF, art. 37, § 1º).
  - **Moralidade**: probidade, boa-fé e lealdade administrativa. A imoralidade não se confunde necessariamente com improbidade: a improbidade administrativa requer violação dolosa qualificada dos deveres legais (Lei 8.429/92 alterada pela Lei 14.230/2021).
  - **Publicidade**: transparência como regra; sigilo é exceção estrita, reservado apenas à segurança da sociedade/Estado ou intimidade/vida privada.
  - **Eficiência** (EC 19/98): rendimento funcional, economicidade, presteza e qualidade na prestação dos serviços públicos; avaliação periódica de desempenho (CF, art. 41, § 1º, III).
- **Princípios Implícitos Relevantes**:
  - **Autotutela**: poder-dever da Administração de rever seus próprios atos, revogando os inoportunos/inconvenientes e anulando os ilegais (Súmulas 346 e 473 do STF).
  - **Segurança Jurídica / Proteção à Confiança Legítima**: vedação à aplicação retroativa de nova interpretação jurídica da norma pela Administração Pública (Lei 9.784/99, art. 2º, parágrafo único, XIII; LINDB, art. 24).
  - **Proporcionalidade e Razoabilidade**: adequação dos meios aos fins, necessidade da medida adotada e proporcionalidade em sentido estrito (vedação ao excesso de poder).

> [!tip]- Lupa: Critério Formal vs. Material no Brasil
> - **A ideia em uma frase**: No Brasil adota-se o critério **formal** para definir Administração Pública: é Administração quem a Constituição diz que é (órgãos e entidades diretas e indiretas), mesmo que exerça atividade privada; e não é Administração o particular que presta serviço público.
> - **Passo a passo / exemplo concreto**: A concessionária privada de ônibus presta serviço público (atividade materialmente administrativa), mas pertence à iniciativa privada (não é Administração em sentido formal). Já uma estatal exploradora de petróleo é Administração em sentido formal, mesmo exercendo atividade econômica sob direito privado.
> - **O erro clássico**: Considerar que concessionárias, permissionárias ou entidades do Terceiro Setor (OS/OSCIP) integram a Administração Pública Indireta em razão do serviço prestado. Elas apenas **colaboram** com o Poder Público, mantendo personalidade de direito privado alheia ao quadro estatal.

> [!quote]- Texto literal: CF, art. 37, caput e § 1º; STF Súmulas 346 e 473 (PDF 1 p. 8; PDF 2 p. 14)
> Art. 37. A administração pública direta e indireta de qualquer dos Poderes da União, dos Estados, do Distrito Federal e dos Municípios obedecerá aos princípios de legalidade, impessoalidade, moralidade, publicidade e eficiência e, também, ao seguinte:
> § 1º A publicidade dos atos, programas, obras, serviços e campanhas dos órgãos públicos deverá ter caráter educativo, informativo ou de orientação social, dela não podendo constar nomes, símbolos ou imagens que caracterizem promoção pessoal de autoridades ou servidores públicos.
> Súmula 346/STF: A Administração Pública pode declarar a nulidade dos seus próprios atos.
> Súmula 473/STF: A Administração pode anular seus próprios atos, quando eivados de vícios que os tornam ilegais, porque deles não se originam direitos; ou revogá-los, por motivo de conveniência ou oportunidade, respeitados os direitos adquiridos, e ressalvada, em todos os casos, a apreciação judicial.

> [!info]- Ponte
> - [[P1 - Direito Administrativo#- Fontes do direito administrativo: doutrina e jurisprudência na formação do direito administrativo. Lei formal. Regulamentos administrativos, estatutos e regimentos; instruções; princípios gerais; tratados internacionais; costume.]]: a hierarquia das fontes e o papel das súmulas vinculantes decorrem do princípio da legalidade.
> - [[P1 - Direito Administrativo#- Centralização e descentralização da atividade administrativa do Estado. Administração pública direta e indireta.]]: a distinção orgânica entre entidades diretas e indiretas concretiza o sentido formal da Administração.
> - [[P1 - Direito Administrativo#- Ato administrativo e fatos da administração pública.]]: os princípios da autotutela, legalidade e moralidade regem a invalidação e convalidação dos atos.
"""

    # 2. Fontes do Direito Administrativo
    blocks['## - Fontes do direito administrativo: doutrina e jurisprudência na formação do direito administrativo. Lei formal. Regulamentos administrativos, estatutos e regimentos; instruções; princípios gerais; tratados internacionais; costume.'] = """
- **Fontes do Direito Administrativo**: classificam-se quanto à força cogente originária:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Fontes Primárias (Diretas ou Imediatas)</mark>:
    - **Lei em sentido amplo** (CF, leis complementares, leis ordinárias, leis delegadas e medidas provisórias): única fonte com capacidade de inovar na ordem jurídica de forma originária, criando obrigações primárias para Administração e cidadãos (CF, art. 5º, II e art. 37, *caput*).
    - **Súmulas Vinculantes** (CF, art. 103-A): editadas pelo STF por quórum qualificado de dois terços; possuem eficácia cogente e efeito vinculante em relação a toda a Administração Pública (direta e indireta) e aos demais órgãos do Poder Judiciário.
    - **Tratados e Convenções Internacionais**: quando internalizados no direito brasileiro com quórum qualificado de EC (art. 5º, § 3º) assumem estatura constitucional; se versarem sobre direitos humanos comuns são supralegais; e os demais têm força de lei ordinária.
  - <mark style="background:rgba(240, 200, 0, 0.2)">Fontes Secundárias (Indiretas ou Mediatas)</mark>:
    - **Doutrina**: produção teórica dos juristas e doutrinadores; subsidia a produção legislativa, fundamenta atos administrativos e orienta interpretações dos tribunais, mas **não vincula** o aplicador do direito.
    - **Jurisprudência Ordinária**: decisões reiteradas dos tribunais; atua como fonte hermenêutica; em regra não tem efeito vinculante para o administrador (salvo controle concentrado de constitucionalidade perante o STF e incidentes de resolução de demandas repetitivas).
    - **Costumes (Praxe Administrativa)**: práticas e rotinas administrativas reiteradas uniformemente; só são admitidos *secundum legem* (segundo a lei) ou *praeter legem* (para colmatar lacuna); **nunca** *contra legem* (o costume administrativo não pode revogar nem contrariar a lei).
    - **Princípios Gerais do Direito**: postulados fundamentais de justiça, igualdade e segurança que informam o sistema jurídico.

> [!tip]- Lupa: Eficácia Vinculante no Direito Administrativo
> - **A ideia em uma frase**: Apenas a **lei** e as **Súmulas Vinculantes do STF** (além das decisões em ADI/ADC/ADPF) vinculam compulsoriamente a atuação da Administração Pública; doutrina, jurisprudência comum e praxe administrativa jamais criam obrigação originária.
> - **Passo a passo / exemplo concreto**: Se o STF edita súmula vinculante (ex.: Súmula Vinculante nº 13 - nepotismo), o administrador que a descumprir responde por reclamação constitucional perante o STF e processo administrativo. Já súmulas não vinculantes do STJ/STF orientam, mas não autorizam o ajuizamento de reclamação direta por si sós.
> - **O erro clássico**: Dizer que a jurisprudência pacífica ou o costume administrativo reiterado revoga a lei por desuso (*desuetudo*). No direito público brasileiro vige o princípio da legalidade estrita e a regra do art. 2º da LINDB: a lei só deixa de vigorar quando outra expressamente a revogue.

> [!quote]- Texto literal: CF, art. 103-A (PDF 2 p. 45)
> Art. 103-A. O Supremo Tribunal Federal poderá, de ofício ou por provocação, mediante decisão de dois terços dos seus membros, após reiteradas decisões sobre matéria constitucional, aprovar súmula que, a partir de sua publicação na imprensa oficial, terá efeito vinculante em relação aos demais órgãos do Poder Judiciário e à administração pública direta e indireta, nas esferas federal, estadual e municipal, bem como proceder à sua revisão ou cancelamento, na forma estabelecida em lei.

> [!info]- Ponte
> - [[P1 - Direito Administrativo#- Lei de Introdução às Normas do Direito Brasileiro (arts. 20 a 30 do Decreto-Lei nº 4.657/1942). Decreto nº 9.830/2019.]]: os arts. 20 a 24 da LINDB disciplinam os reflexos práticos das orientações gerais e jurisprudência vinculante na segurança jurídica.
> - [[P1 - Direito Constitucional#Poder Judiciário e Súmula Vinculante]]: o rito de edição, revisão e reclamação contra descumprimento de SV.
"""

    # 3. Ausência de Competência: Agente de Fato
    blocks['## - Ausência de Competência: agente de fato.'] = """
- **Agentes de Fato**: indivíduos que desempenham função pública em situação de irregularidade formal de investidura. Dividem-se em duas categorias na doutrina:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Agente de fato putativo</mark>: indivíduo cuja investidura no cargo ou função foi aparentemente legal, mas apresenta vício de legalidade insanável que acarreta anulação posterior (ex.: servidor aprovado fora do número de vagas por critério inconstitucional, ou nomeado sem preencher requisito de escolaridade descoberto anos depois).
    - **Validade dos atos perante terceiros**: em homenagem à **Teoria da Aparência**, à **Boa-Fé Objetiva** e à **Segurança Jurídica**, os atos praticados pelo agente putativo são considerados **válidos e eficazes** em relação a terceiros de boa-fé.
    - **Direito à remuneração**: o agente putativo tem direito à percepção da remuneração pelo período em que trabalhou, impedindo o locupletamento ilícito (enriquecimento sem causa) da Administração Pública.
  - <mark style="background:rgba(240, 200, 0, 0.2)">Agente de fato necessário (ou de emergência)</mark>: indivíduo que atua em situações de crise extrema, calamidade pública, desastres naturais ou comoção social, assumindo funções públicas momentaneamente para proteger a comunidade ante a ausência temporária de autoridade constituída. Seus atos são plenamente aproveitados e confirmados pelo Poder Público.
- **Distinção com o Usurpador de Função Pública**:
  - O usurpador não possui qualquer vínculo com o Estado nem aparência de legitimidade na investidura (ex.: particular que veste uniforme da polícia ou da fiscalização tributária para exigir dinheiro na rua).
  - Configura crime contra a administração pública tipificado no art. 328 do Código Penal (*Usurpação de função pública*).
  - **Efeitos dos atos**: são atos **inexistentes**, destituídos de qualquer eficácia jurídica, não admitindo convalidação sob nenhuma hipótese.

> [!tip]- Lupa: Agente Putativo vs. Usurpador de Função Pública
> - **A ideia em uma frase**: O agente putativo tem aparência de legitimidade e seus atos valem para proteger o cidadão de boa-fé; o usurpador é um farsante criminoso e seus atos são inexistentes.
> - **Passo a passo / exemplo concreto**: O fiscal que realizou auto de infração após ter sua nomeação anulada por fraude na homologação do concurso é agente putativo; a autuação praticada é válida perante o contribuinte e a remuneração pelo trabalho prestado é devida ao fiscal. Já o estelionatário que emite falso auto de infração para extorquir comerciantes comete crime e o ato é juridicamente inexistente.
> - **O erro clássico**: Anular todos os atos praticados por agente cuja investidura foi julgada nula anos depois. A invalidação da investidura não invalida automaticamente os atos expedidos que atingiram terceiros de boa-fé.

> [!quote]- Texto literal: Código Penal, art. 328 e Lei 9.784/99, art. 2º (PDF 7 pp. 24–27)
> Art. 328 (CP). Usurpar o exercício de função pública: Pena - detenção, de três meses a dois anos, e multa. Parágrafo único. Se do fato o agente aufere vantagem: Pena - reclusão, de dois a cinco anos, e multa.
> Art. 2º, parágrafo único, XIII (Lei 9.784/99). Interpretação da norma administrativa da forma que melhor garanta o atendimento do fim público a que se dirige, vedada aplicação retroativa de nova interpretação.

> [!info]- Ponte
> - [[P1 - Direito Administrativo#Competência, delegação e avocação (arts. 11 a 17)]]: o elemento competência e suas características de irrenunciabilidade e intransferibilidade.
> - [[P1 - Direito Administrativo#- Ato administrativo e fatos da administração pública.]]: a teoria da aparência protege os atos do agente putativo contra a nulidade retroativa genérica.
"""

    # 4. Poderes da Administração
    blocks['## - Poderes da Administração.'] = """
- **Poderes Administrativos**: instrumentos conferidos pelo ordenamento jurídico para que o Estado execute suas tarefas e satisfaça o interesse público coletivo. Têm a natureza de **poder-dever** (poderes instrumentais e irrenunciáveis; a autoridade não tem a faculdade de omitir seu exercício).
- **Abuso de Poder (Gênero)**: subdivide-se em duas espécies clássicas:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Excesso de Poder</mark>: vício no elemento **competência** (o agente atua além dos limites atribuídos pela lei ou pratica ato que refoge às suas atribuições).
  - <mark style="background:rgba(240, 200, 0, 0.2)">Desvio de Finalidade (ou Desvio de Poder)</mark>: vício no elemento **finalidade** (o agente é competente para praticar o ato, mas o realiza visando a fim diverso do previsto na lei ou buscando interesse privado/vingança).
- **Poder Vinculado vs. Poder Discricionário**:
  - **Vinculado**: a lei estabelece de forma taxativa e prévia a única conduta cabível; preenchidos os requisitos objetivos, a prática do ato é obrigatória (ex.: concessão de aposentadoria ao servidor que cumpriu os requisitos; expedição de licença para construir). Controle judicial pleno de legalidade.
  - **Discricionário**: a lei confere à autoridade margem de liberdade para valoração de oportunidade e conveniência (**mérito administrativo**), dentro dos limites estritos previstos em lei. O Poder Judiciário analisa a legalidade, a moralidade e os limites da proporcionalidade, mas **não pode substituir o mérito administrativo** da decisão do Executivo.
- **Poder Hierárquico**:
  - Relação de coordenação e subordinação existente entre órgãos e agentes públicos no âmbito interno de uma mesma pessoa jurídica (não há hierarquia entre entes políticos distintos, nem entre a Administração Direta e a Indireta — entre estas há apenas *tutela ou controle finalístico*).
  - Prerrogativas: dar ordens, fiscalizar condutas, rever atos, delegar e avocar competências.
  - **Vedações à Delegação (Lei 9.784/99, art. 13 — Mnemônico NOREX)**:
    1. **NO** — edição de atos **NO**rmativos;
    2. **RE** — decisão de **RE**cursos administrativos;
    3. **EX** — matérias de competência **EX**clusiva.
- **Poder Disciplinar**:
  - Prerrogativa de apurar infrações e aplicar sanções disciplinares àqueles que possuem **vínculo jurídico específico** com a Administração Pública (servidores estatutários, empregados públicos e particulares sujeitos a contrato/convênio administrativo).
  - *Distinção com o Poder de Polícia*: o poder de polícia incide sobre particulares em geral (vínculo genérico de cidadania); o poder disciplinar exige vínculo interno ou negocial prévio.
  - Vinculado quanto ao dever de apurar a falta (obrigatoriedade de deflagração do PAD ou sindicância); discricionário quanto à dosimetria da sanção quando a lei admitir gradação de penalidade.
- **Poder Regulamentar (ou Normativo)**:
  - Prerrogativa do Chefe do Poder Executivo de editar decretos e regulamentos gerais e abstratos para a fiel execução da lei (CF, art. 84, IV). O regulamento de execução não pode inovar na ordem jurídica originariamente nem criar direitos ou obrigações novas (*secundum legem*).
  - **Decreto Autônomo (CF, art. 84, VI)**: única hipótese constitucional em que o Chefe do Executivo inova primariamente por decreto sem lei prévia, restrito a:
    - (a) organização e funcionamento da administração federal, **quando não implicar aumento de despesa nem criação ou extinção de órgãos públicos**;
    - (b) extinção de funções ou cargos públicos, **quando vagos**.
- **Poder de Polícia**:
  - Conceito legal (CTN, art. 78): atividade estatal que restringe, condiciona ou disciplina direitos, liberdades ou o exercício da propriedade em prol do bem-estar coletivo, saúde pública, meio ambiente, ordem econômica e costumes.
  - **Atributos do Poder de Polícia**:
    - **Discricionariedade** (regra geral): liberdade na escolha do momento, meio e intensidade da fiscalização/sanção;
    - **Autoexecutoriedade**: faculdade da Administração de executar diretamente suas decisões sem intervenção prévia do Poder Judiciário. Presente quando expressamente autorizada por lei ou em situações urgentes de iminente perigo coletivo (subdivide-se em exigibilidade e executoriedade; *não se aplica à cobrança forçada de multa pecuniária*, que exige execução fiscal perante o Judiciário);
    - **Coercibilidade**: imposição forçada e coativa das determinações administrativas aos particulares.
  - **Ciclo de Polícia (4 Fases)**:
    1. *Ordem de polícia*: norma/lei limitadora originária (privativa de pessoa política);
    2. *Consentimento de polícia*: autorização ou licença prévia expedida pela Administração;
    3. *Fiscalização de polícia*: atos materiais de inspeção, vistoria e verificação de conformidade;
    4. *Sanção de polícia*: aplicação de penalidades coercitivas (multa, interdição de estabelecimento, apreensão de mercadorias).
  - **Delegação a Pessoas Jurídicas de Direito Privado (STF — Tema 532 de Repercussão Geral)**:
    - É constitucional a delegação do poder de polícia, por meio de lei, a pessoas jurídicas de direito privado integrantes da Administração Pública Indireta de capital majoritariamente público que prestem exclusivamente serviços públicos de atuação própria do Estado e em regime não concorrencial (abrangendo inclusive as fases de consentimento, fiscalização e sanção pecuniária/multa).

> [!tip]- Lupa: Ciclo de Polícia e Delegação a Estatais (Tema 532 STF)
> - **A ideia em uma frase**: Apenas estatais não concorrenciais, de capital social majoritariamente público e prestadoras de serviço público exclusivo podem exercer fases do poder de polícia (consentimento, fiscalização e sanção).
> - **Passo a passo / exemplo concreto**: A CET/SP ou BHTRANS (empresas públicas de controle de trânsito em regime não concorrencial) podem aplicar multas de trânsito válidas. Porém, estatais que exploram atividade econômica concorrencial (ex.: Petrobras, Banco do Brasil) jamais podem exercer poder de polícia.
> - **O erro clássico**: Dizer que o Poder de Polícia é absolutamente indelegável em todas as fases a qualquer entidade de direito privado. O STF assentou que estatais não concorrenciais de capital público podem exercer até mesmo a fase sancionatória.

> [!quote]- Texto literal: CTN, art. 78; CF, art. 84, VI; STF Tema 532 (PDF 6 pp. 26–52)
> Art. 78 (CTN). Considera-se poder de polícia atividade da administração pública que, limitando ou disciplinando direito, interêsse ou liberdade, regula a prática de ato ou abstenção de fato, em razão de intêresse público concernente à segurança, à higiene, à ordem, aos costumes, à disciplina da produção e do mercado, ao exercício de atividades econômicas dependentes de concessão ou autorização do Poder Público, à tranqüilidade pública ou ao respeito à propriedade e aos direitos individuais ou coletivos.
> Art. 84 (CF). Compete privativamente ao Presidente da República: VI - dispor, mediante decreto, sobre: a) organização e funcionamento da administração federal, quando não implicar aumento de despesa nem criação ou extinção de órgãos públicos; b) extinção de funções ou cargos públicos, quando vagos.
> STF Tema 532: É constitucional a delegação do poder de polícia, por meio de lei, a pessoas jurídicas de direito privado integrantes da Administração Pública indireta de capital social majoritariamente público que prestem exclusivamente serviço público de atuação própria do Estado e em regime não concorrencial.

> [!info]- Ponte
> - [[P1 - Direito Administrativo#Poderes e deveres administrativos; poder de polícia]]: consolidação das questões jurisprudenciais da FGV sobre poder disciplinar e polícia.
> - [[P1 - Direito Administrativo#Competência, delegação e avocação (arts. 11 a 17)]]: o detalhamento das regras da Lei 9.784/99 sobre delegação e avocação.
"""

    # 5. Terceiro Setor
    blocks['## - Terceiro Setor (OS, OSCIP, OSC, ...)'] = """
- **Terceiro Setor**: pessoas jurídicas de direito privado, sem fins lucrativos, instituídas por iniciativa de particulares, que desempenham atividades de utilidade pública ou interesse social em cooperação com o Estado, recebendo fomento público. Não integram a Administração Pública (nem direta nem indireta).
- **Quadro Geral dos Vínculos de Fomento no Terceiro Setor**:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Organizações Sociais (OS — Lei nº 9.637/1998)</mark>:
    - **Qualificação**: ato discricionário do Chefe do Poder Executivo;
    - **Áreas de atuação expressas**: ensino, pesquisa científica, desenvolvimento tecnológico, proteção ao meio ambiente, cultura e saúde;
    - **Vínculo formal**: <mark style="background:rgba(240, 167, 216, 0.55)">Contrato de Gestão</mark>;
    - **Governança**: exige Conselho de Administração colegiado composto por 20% a 40% de representantes do Poder Público e da sociedade civil;
    - **Fomento estatal**: destinação de dotações orçamentárias, cessão especial de bens públicos e cessão de servidores públicos com ônus para a origem;
    - **Dispensa de licitação**: o Poder Público pode celebrar contrato de gestão com OS com dispensa de licitação fundamentada em lei (STF, ADI 1.923).
  - <mark style="background:rgba(240, 200, 0, 0.2)">Organizações da Sociedade Civil de Interesse Público (OSCIP — Lei nº 9.790/1999)</mark>:
    - **Qualificação**: ato <mark style="background:rgba(240, 167, 216, 0.55)">vinculado</mark> outorgado pelo Ministério da Justiça (preenchidos os requisitos legais, o administrador é obrigado a conceder a qualificação);
    - **Vedações de qualificação**: entidades sindicais, partidos políticos, cooperativas, instituições financeiras e entidades de assistência social vinculadas a empresas privadas;
    - **Vínculo formal**: <mark style="background:rgba(240, 167, 216, 0.55)">Termo de Parceria</mark>;
    - **Governança**: Conselho Fiscal obrigatório; admite remuneração dos dirigentes estatutários que atuem efetivamente na gestão executiva;
    - **Seleção**: escolha mediante procedimento público prévio (Concurso de Projetos).
  - <mark style="background:rgba(240, 200, 0, 0.2)">Organizações da Sociedade Civil (OSC — Lei nº 13.019/2014 — MROSC)</mark>:
    - Abrange entidades privadas sem fins lucrativos, cooperativas sociais e organizações religiosas voltadas a finalidades de interesse público;
    - **Instrumentos de parceria do Marco Regulatório (MROSC)**:
      - **Termo de Colaboração**: formalizado quando o plano de trabalho e a iniciativa decorrem de proposta do próprio Poder Público, envolvendo repasse de recursos financeiros;
      - **Termo de Fomento**: formalizado quando a iniciativa do plano de trabalho decorre de proposta da OSC, envolvendo repasse de recursos financeiros;
      - **Acordo de Cooperação**: parceria que **não envolve** transferência de recursos financeiros públicos (pode haver compartilhamento de bens móveis ou imóveis).
    - **Seleção**: exige procedimento de **Chamamento Público** como regra geral; a dispensa e inexigibilidade são excepcionais e restritas às hipóteses expressas dos arts. 30 e 31 da Lei 13.019/2014.
  - <mark style="background:rgba(240, 200, 0, 0.2)">Serviços Sociais Autônomos (Sistema S — ex.: SENAI, SESI, SENAC, SEST, SEBRAE)</mark>:
    - Pessoas jurídicas de direito privado instituídas por autorização legal para prestar assistência ou formação profissional a categorias econômicas;
    - Custeados mediante contribuições corporativas e parafiscais compulsórias (CF, art. 240);
    - Regime de pessoal celetista (CLT); não realizam concurso público típico, bastando processo seletivo público simplificado;
    - Licitações: sujeitam-se a regulamentos próprios de licitação simplificados (não se subordinam compulsoriamente à Lei 14.133/2021);
    - Controle: sujeitam-se à prestação de contas e fiscalização do Tribunal de Contas da União (TCU).

> [!tip]- Lupa: Quadro Comparativo dos Instrumentos de Parceria do 3º Setor
> - **A ideia em uma frase**: OS usa Contrato de Gestão (discricionário); OSCIP usa Termo de Parceria (vinculado pelo Min. da Justiça); OSC usa Colaboração/Fomento/Acordo (MROSC).
> - **Passo a passo / exemplo concreto**: O hospital público que entrega toda a gestão administrativa e médica a uma entidade sem fins lucrativos firma Contrato de Gestão com uma OS qualificada pelo Estado. Se uma ONG de proteção animal busca verba pública para projeto desenhado por ela própria, firma Termo de Fomento com base no MROSC.
> - **O erro clássico**: Dizer que a qualificação como OS é ato vinculado. Apenas a qualificação como OSCIP perante o Ministério da Justiça é ato vinculado; a qualificação como OS é discricionária e privativa do Chefe do Executivo.

> [!quote]- Texto literal: Lei 9.637/98, arts. 1º e 5º; Lei 9.790/99, art. 1º; Lei 13.019/14, art. 2º (PDF 5 pp. 6–35)
> Art. 1º (Lei 9.637/98). O Poder Executivo poderá qualificar como organizações sociais pessoas jurídicas de direito privado, sem fins lucrativos, cujas atividades sejam dirigidas ao ensino, à pesquisa científica, ao desenvolvimento tecnológico, à proteção e preservação do meio ambiente, à cultura e à saúde, atendidos aos requisitos previstos nesta Lei.
> Art. 5º (Lei 9.637/98). Para os efeitos desta Lei, entende-se por contrato de gestão o instrumento firmado entre o Poder Público e a entidade qualificada como organização social, com vistas à formação de parceria entre as partes para fomento e execução de atividades relativas às áreas referidas no art. 1º.
> Art. 1º (Lei 9.790/99). Podem qualificar-se como Organizações da Sociedade Civil de Interesse Público as pessoas jurídicas de direito privado, sem fins lucrativos, que tenham sido constituídas e se encontrem em funcionamento regular há, no mínimo, 3 (três) anos, desde que os respectivos objetivos sociais e normas estatutárias atendam aos requisitos instituídos por esta Lei.

> [!info]- Ponte
> - [[P1 - Direito Administrativo#- Centralização e descentralização da atividade administrativa do Estado. Administração pública direta e indireta.]]: entidades do 3º setor não são descentralização por outorga e não integram a Administração Indireta.
> - [[P1 - Direito Administrativo#- Convênios, Consórcios e Instrumentos Congêneres.]]: a Lei 13.019/2014 substituiu os antigos convênios pelas parcerias com OSCs.
"""

    # 6. Bens Públicos
    blocks['## - Bens Públicos.'] = """
- **Classificação dos Bens Públicos (Código Civil, art. 99)**:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Bens de uso comum do povo</mark>: rios, mares, praias, estradas, ruas, praças e parques públicos; destinados à fruição indiscriminada da coletividade (o uso pode ser gratuito ou retribuído, mediante taxa ou preço público);
  - <mark style="background:rgba(240, 200, 0, 0.2)">Bens de uso especial</mark>: edifícios, terrenos e bens móveis destinados a serviço ou estabelecimento da Administração (escolas públicas, hospitais públicos, delegacias, viaturas, prédios ministeriais);
  - <mark style="background:rgba(240, 200, 0, 0.2)">Bens dominicais</mark>: constituem o patrimônio disponível das pessoas jurídicas de direito público, com valor financeiro ou patrimonial, mas sem destinação pública específica (terrenos baldios do Estado, imóveis desafetados, títulos da dívida pública, bens desapropriados ainda não afetados).
- **Afetação e Desafetação**:
  - **Afetação**: destinação fática ou jurídica do bem a uma finalidade de interesse público (passando a integrar a classe de bem de uso comum ou de uso especial);
  - **Desafetação**: retirada formal ou fática da destinação pública do bem, convertendo-o em bem dominical. A desafetação de imóvel público exige autorização legislativa como regra.
- **Regime Jurídico dos Bens Públicos (Prerrogativas)**:
  - **Inalienabilidade Relativa**: os bens de uso comum e os de uso especial são inalienáveis enquanto mantiverem essa condição (art. 100 do CC). Apenas os bens **dominicais** podem ser alienados, observados os requisitos da Lei 14.133/2021 (interesse público justificado, avaliação prévia, autorização legislativa para imóveis e modalidade leilão).
  - **Imprescritibilidade**: bens públicos são insuscetíveis de usucapião, independentemente de serem de uso comum, uso especial ou dominicais (CF, art. 183, § 3º e art. 191, parágrafo único; Súmula 340 do STF).
  - **Impenhorabilidade**: bens públicos não admitem penhora em execuções judiciais; as condenações judiciais contra o Poder Público e suas autarquias são quitadas pelo regime de precatórios (CF, art. 100).
  - **Não-Oneração**: bens públicos não podem ser gravados com direitos reais de garantia (hipoteca, penhor, anticrese).
- **Ocupação Irregular de Bem Público por Particular**:
  - A ocupação não autorizada de imóvel público constitui **mera detenção precária**, não gerando **posse jurídica** (*animus domini* insubsistente contra a coisa pública).
  - **Efeitos Jurídicos (STJ — Súmula 619)**: o ocupante irregular de bem público não tem direito à proteção possessória (interdito proibitório ou reintegração de posse) contra o Poder Público, nem tem direito a indenização ou retenção por benfeitorias necessárias ou úteis realizadas no imóvel.

> [!tip]- Lupa: Ocupação Irregular de Bem Público (Detenção vs. Posse)
> - **A ideia em uma frase**: Contra bem público não existe posse de particular, mas mera detenção precária; o ocupante clandestino não tem direito a reter nem a receber indenização por benfeitorias.
> - **Passo a passo / exemplo concreto**: O particular que invade terreno público dominical e constrói casa de alvenaria não adquire posse nem direito a usucapião; quando a Administração ordenar a demolição e desocupação, o invasor não pode reter o imóvel nem pleitear indenização pelo valor construído (Súmula 619 do STJ).
> - **O erro clássico**: Achar que bem público dominical admite usucapião por não estar afetado a serviço público. A imprescritibilidade atinge **todos** os bens públicos (CF art. 183, § 3º e Súmula 340/STF).

> [!quote]- Texto literal: CC, arts. 99 e 100; STF Súmula 340; STJ Súmula 619 (PDF 13 pp. 5–15)
> Art. 99 (CC). São bens públicos: I - os de uso comum do povo, tais como os rios, mares, estradas, ruas e praças; II - os de uso especial, tais como edifícios ou terrenos destinados a serviço ou estabelecimento da administração federal, estadual, territorial ou municipal, inclusive os de suas autarquias; III - os dominicais, que constituem o patrimônio das pessoas jurídicas de direito público, como objeto de direito pessoal, ou real, de cada uma dessas entidades.
> Art. 100 (CC). Os bens públicos de uso comum do povo e os de uso especial são inalienáveis, enquanto conservarem a sua qualificação, na forma que a lei dispuser.
> Súmula 340/STF: Desde a vigência do Código Civil, os bens dominicais, como os demais bens públicos, não podem ser adquiridos por usucapião.
> Súmula 619/STJ: A ocupação indevida de bem público configura mera detenção, de natureza precária, insuscetível de retenção ou indenização por benfeitorias.

> [!info]- Ponte
> - [[P1 - Direito Administrativo#Alienação de bens (arts. 76 e 77)]]: o leilão e os requisitos de desafetação para alienação na Lei 14.133/2021.
> - [[ERRO DIREITO ADMINISTRATIVO#💭 Dúvidas respondidas]]: caderno de erros com a questão sobre detenção de bem público e súmula 619 do STJ.
"""

    # 7. Intervenção do Estado na Propriedade
    blocks['## - Intervenção do Estado na propriedade.'] = """
- **Intervenção do Estado na Propriedade Privada**: decorre do princípio da função social da propriedade (CF, art. 5º, XXIII) e da supremacia do interesse público. Classifica-se em restritiva e supressiva:
- **1. Modalidades Restritivas (Mantêm o domínio com o particular)**:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Servidão Administrativa</mark>: direito real público sobre coisa alheia; incide sobre imóvel determinado para viabilizar obras e serviços de interesse coletivo (ex.: passagem de rede elétrica de alta tensão, tubulação de saneamento básico, gasoduto). Indenização apenas se houver prejuízo efetivo demonstrado; perpétua em regra; registrada no Cartório de Registro de Imóveis (CRI).
  - <mark style="background:rgba(240, 200, 0, 0.2)">Requisição Administrativa</mark>: utilização coercitiva e temporária de bens móveis, imóveis ou serviços particulares em situação de **iminente perigo público** (guerra, epidemia, calamidade pública). Autoexecutória; indenização **ulterior** (posterior) e somente se houver dano efetivo decorrente do uso (CF, art. 5º, XXV).
  - <mark style="background:rgba(240, 200, 0, 0.2)">Ocupação Temporária</mark>: utilização transitória de propriedade privada imóvel não edificada para servir de apoio operacional à realização de obras e serviços públicos vizinhos (ex.: canteiro de obras, depósito transitório de máquinas da rodovia). Indenização devida se houver prejuízo comprovado.
  - <mark style="background:rgba(240, 200, 0, 0.2)">Tombamento</mark>: intervenção voltada à preservação da memória histórica, cultural, arquitetônica, artística ou paisagística de bens móveis ou imóveis, materiais ou imateriais. Não retira o domínio; impõe restrições de reforma e dever de conservação; averbado no registro imobiliário; indenização apenas se houver esvaziamento econômico total da exploração do bem.
  - <mark style="background:rgba(240, 200, 0, 0.2)">Limitação Administrativa</mark>: imposição geral, abstrata e gratuita a número indeterminado de propriedades urbanas ou rurais, decorrente do poder de polícia da Administração (ex.: recuo de calçada, limite de altura de gabarito de prédios, proibição de queimar vegetação). Em regra, **não gera qualquer indenização**.
- **2. Modalidade Supressiva — Desapropriação (Transfere o domínio ao Estado)**:
  - Ato unilateral pelo qual o Poder Público retira a propriedade do particular por motivo de **necessidade pública**, **utilidade pública** ou **interesse social** (CF, art. 5º, XXIV).
  - **Regra Geral de Indenização**: deve ser **prévia, justa e em dinheiro**.
  - **Desapropriações Sancionatórias Especiais**:
    - *Imóvel Urbano que não cumpre a função social* (CF, art. 182, § 4º): desapropriação sucessiva paga mediante títulos da dívida pública municipal (resgatáveis em até 10 anos);
    - *Imóvel Rural para reforma agrária* (CF, art. 184): paga mediante Títulos da Dívida Agrária (TDA), resgatáveis em até 20 anos (benfeitorias úteis e necessárias pagas em dinheiro);
    - *Confisco / Expropriação Confiscatória* (CF, art. 243): glebas com culturas ilegais de plantas psicotrópicas ou exploração de trabalho escravo (sem qualquer indenização ao proprietário).
  - **Fases do Procedimento Expropriatório**:
    1. *Fase Declaratória*: expedição de decreto pelo Poder Executivo (ou lei pelo Legislativo) declarando o imóvel de utilidade/interesse público; prazo de caducidade do decreto: 5 anos na utilidade pública (DL 3.365/41) e 2 anos no interesse social (Lei 4.132/62);
    2. *Fase Executória*: via administrativa (acordo amigável) ou ação judicial de desapropriação (o Judiciário apenas fixa o valor da indenização, vedado discutir o mérito da utilidade pública na ação, salvo vício formal).
  - **Tredestinação e Retrocessão**:
    - *Tredestinação Lícita*: a Administração destina o bem a fim público diferente daquele indicado no decreto declaratório, mantendo o interesse público (válido; não enseja retrocessão).
    - *Tredestinação Ilícita*: o Poder Público desvia o bem para finalidade puramente privada ou o transfere a terceiro sem finalidade pública coletiva.
    - *Retrocessão*: direito do expropriado de exigir de volta o bem desapropriado que não foi utilizado para fins públicos, pelo preço atualizado, ou pleitear indenização por perdas e danos caso o bem tenha se tornado irreversível.

> [!tip]- Lupa: Quadro Comparativo das Intervenções na Propriedade
> - **A ideia em uma frase**: Desapropriação tira a propriedade (indenização prévia em dinheiro); Servidão grava o imóvel para obra perpétua; Requisição é para perigo iminente (indenização posterior se houver dano); Limitação é regra geral urbanística gratuita.
> - **Passo a passo / exemplo concreto**: O Estado que precisa abrir uma avenida desapropria os imóveis do trajeto (transfere o domínio). Para passar fios de luz sobre uma fazenda, institui servidão administrativa (o fazendeiro continua dono do terreno). Na enchente que ameaça a cidade, o prefeito requisita barcos particulares para resgate (devolve após a crise; só indeniza se o barco avariar).
> - **O erro clássico**: Confundir Tredestinação Lícita com Ilícita. Se o imóvel desapropriado para construir escola municipal for utilizado para construir hospital público regional, houve tredestinação **lícita** (o interesse público foi plenamente preservado; não cabe retrocessão).

> [!quote]- Texto literal: CF, art. 5º, XXIV e XXV; DL 3.365/41, arts. 2º, 3º e 5º (PDF 14 pp. 4–40)
> Art. 5º (CF). XXIV - a lei estabelecerá o procedimento para desapropriação por necessidade ou utilidade pública, ou por interesse social, mediante justa e prévia indenização em dinheiro, ressalvados os casos previstos nesta Constituição;
> XXV - no caso de iminente perigo público, a autoridade competente poderá usar de propriedade particular, assegurada ao proprietário indenização ulterior, se houver dano;
> Art. 5º (DL 3.365/41). Consideram-se casos de utilidade pública: a) a segurança nacional e a defesa do Estado; b) a salubridade pública; i) a abertura, conservação e melhoramento de vias ou logradouros públicos; a execução de planos de urbanização; o parcelamento do solo, com ou sem edificação, para sua melhor utilização econômica, higiênica ou estética.

> [!info]- Ponte
> - [[P1 - Direito Administrativo#- Bens Públicos.]]: a desapropriação converte bem particular em bem público dominical ou de uso especial.
> - [[P1 - Direito Constitucional#Direitos e Deveres Individuais e Coletivos]]: o regime constitucional da função social da propriedade e garantias fundamentais.
"""

    # 8. Serviços Públicos e PPPs
    blocks['## - Serviço Público.'] = """
- **Serviço Público**: atividade material prestada pelo Estado ou por seus delegatários com o objetivo de satisfazer necessidades essenciais da coletividade sob regime jurídico de direito público.
- **Princípios do Serviço Público (Lei nº 8.987/1995, art. 6º)**:
  - Serviço adequado é o que satisfaz as condições de regularidade, continuidade, eficiência, segurança, atualidade, generalidade, cortesia e modicidade das tarifas.
  - **Continuidade e Interrupção do Fornecimento (art. 6º, § 3º)**:
    - O serviço não pode ser interrompido sem respaldo legal;
    - É lícita a interrupção temporária em duas hipóteses: (I) em situações de emergência (acidente na rede); ou (II) após **prévio aviso formal ao usuário**, por razões de ordem técnica/segurança das instalações ou por **inadimplemento do usuário**;
    - *Travas da Jurisprudência (STF e STJ)*: não se admite corte por dívida pretérita (exige cobrança judicial comum); é vedado o corte de energia ou água que atinja unidades de atendimento hospitalar, postos de saúde de emergência e estabelecimentos prisionais, em razão da prevalência da vida e segurança coletiva.
- **Formas de Extinção da Concessão de Serviço Público (Lei nº 8.987/1995, art. 35)**:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Advento do Termo Contratual</mark>: término normal do prazo de vigência estipulado em contrato;
  - <mark style="background:rgba(240, 167, 216, 0.55)">Encampação (ou Resgate)</mark>: retomada coativa do serviço pelo poder concedente antes do término do contrato, por **motivo de interesse público superveniente**. Requisitos indispensáveis: (1) **lei autorizativa específica** aprovada pelo Poder Legislativo; e (2) **prévio pagamento de indenização** das parcelas de investimentos ainda não amortizadas;
  - <mark style="background:rgba(240, 167, 216, 0.55)">Caducidade</mark>: extinção unilateral decretada pelo poder concedente em razão da **inexecução total ou descumprimento culposo reiterado do contrato pela concessionária**; exige processo administrativo prévio com contraditório e ampla defesa; a indenização dos bens reversíveis não é prévia (desconta multas e prejuízos causados);
  - <mark style="background:rgba(240, 200, 0, 0.2)">Rescisão</mark>: extinção postulada em **ação judicial movida pela concessionária** contra o Poder Público em caso de inadimplemento deste. A concessionária **não pode paralisar** a prestação dos serviços até a sentença judicial transitada em julgado;
  - <mark style="background:rgba(240, 200, 0, 0.2)">Anulação</mark>: declaração de invalidade da licitação ou do contrato por vício de legalidade insanável;
  - <mark style="background:rgba(240, 200, 0, 0.2)">Falência ou Extinção da Empresa Concessionária</mark>.
- **Parcerias Público-Privadas (PPPs — Lei nº 11.079/2004)**:
  - Modalidades contratuais de concessão especial:
    - **Concessão Patrocinada**: concessão de serviços ou obras públicas que envolve, além da tarifa cobrada dos usuários, contraprestação pecuniária mensal/periódica do parceiro público ao parceiro privado;
    - **Concessão Administrativa**: contrato de prestação de serviços de que a Administração Pública seja a usuária direta ou indireta, ainda que envolva execução de obra ou fornecimento de bens (o parceiro privado é remunerado exclusivamente pelos cofres públicos).
  - **Vedações Expressas da Lei de PPP (art. 2º, § 4º)**:
    - Contratos com valor total inferior a **R$ 10 milhões**;
    - Contratos com período de vigência inferior a **5 anos** (e superior a 35 anos);
    - Contratos que tenham como objeto único o fornecimento de mão de obra, instalação de equipamentos ou execução de obra pública isolada.

> [!tip]- Lupa: Extinção da Concessão (Encampação vs. Caducidade)
> - **A ideia em uma frase**: Encampação decorre de conveniência de interesse público e exige lei autorizativa e indenização prévia; Caducidade decorre de culpa/inadimplemento da concessionária e dispensa lei e prévia indenização.
> - **Passo a passo / exemplo concreto**: O Estado que resolve reestatizar uma rodovia por motivos de interesse público antes do prazo precisa de lei aprovada na Assembleia Legislativa e depositar previamente a indenização dos investimentos não amortizados (encampação). Já se a concessionária abandona a manutenção da pista e descumpre o contrato, o governador instaura processo administrativo e declara a caducidade do contrato.
> - **O erro clássico**: Dizer que a concessionária pode rescindir unilateralmente o contrato administrativo e paralisar a rodovia quando o Poder Público atrasar os pagamentos. A rescisão pela concessionária exige **ação judicial** prévia e não autoriza paralisação imediata até decisão judicial transitada em julgado.

> [!quote]- Texto literal: Lei 8.987/95, arts. 6º, 35 a 40; Lei 11.079/04, arts. 2º e 4º (PDF 11 pp. 12–50)
> Art. 6º (Lei 8.987/95). Toda concessão ou permissão pressupõe a prestação de serviço adequado ao pleno atendimento dos usuários, conforme estabelecido nesta Lei, nas normas pertinentes e no respectivo contrato. § 3º Não se caracteriza como descontinuidade do serviço a sua interrupção em situação de emergência ou após prévio aviso, quando: I - motivada por razões de ordem técnica ou de segurança das instalações; e, II - por inadimplemento do usuário, considerado o interesse da coletividade.
> Art. 36 (Lei 8.987/95). A encampação é a retomada do serviço pelo poder concedente durante o prazo da concessão, por motivo de interesse público, mediante lei autorizativa específica e após prévio pagamento da indenização, na forma do artigo anterior.
> Art. 38 (Lei 8.987/95). A inexecução total ou parcial do contrato acarretará, a critério do poder concedente, a declaração de caducidade da concessão ou a aplicação das sanções contratuais (...).
> Art. 2º, § 4º (Lei 11.079/04). É vedada a celebração de contrato de parceria público-privada: I - cujo valor do contrato seja inferior a R$ 10.000.000,00 (dez milhões de reais); II - cujo período de prestação dos serviços seja inferior a 5 (cinco) anos; ou III - que tenha por objeto único o fornecimento de mão-de-obra, o fornecimento e instalação de equipamentos ou a execução de obra pública.

> [!info]- Ponte
> - [[P1 - Direito Administrativo#- Responsabilidade Civil do Estado.]]: concessionárias respondem objetivamente inclusive por danos causados a terceiros não usuários (STF, Tema 130).
> - [[P1 - Direito Administrativo#- Licitações e Contratos Administrativos (Lei nº 14.133/2021).]] e [[P1 - Direito Administrativo#- Parcerias Público-Privadas (Lei nº 11.079/2004).]]: as normas gerais de licitações aplicam-se subsidiariamente às concessões e PPPs (art. 186 da NLLC).
"""

    # 9. Convênios e Consórcios Públicos
    blocks['## - Convênios, Consórcios e Instrumentos Congêneres.'] = """
- **Convênios Administrativos**:
  - Ajustes celebrados pelo Poder Público para a consecução de objetivos de interesse comum dos partícipes.
  - **Distinção Fundamental entre Contrato e Convênio**:
    - **Contrato**: interesses opostos e contraditórios (sinalagma genético: o contratante quer o serviço/obra; o contratado quer a contraprestação pecuniária com margem de lucro);
    - **Convênio**: interesses **comuns, coincidentes e recíprocos**; cooperação mútua para um resultado compartilhado; ausência de contraprestação onerosa lucrativa; os partícipes somam esforços e recursos.
  - **Esvaziamento pelo Marco Regulatório das OSCs (Lei nº 13.019/2014 — MROSC)**:
    - O conceito de convênio foi significativamente reduzido com a publicação da Lei 13.019/2014, que disciplinou as parcerias com Organizações da Sociedade Civil (Termos de Colaboração, Termos de Fomento e Acordos de Cooperação).
    - O convênio administrativo remanesce aplicado a ajustes celebrados entre **entes públicos entre si** (União, Estados, Municípios) ou ajustes com serviços complementares de saúde do SUS (CF, art. 199, § 1º).
  - **Aplicação Subsidiária da Lei 14.133/2021 (arts. 184 e 184-A)**:
    - O art. 184 aplica as disposições da Lei de Licitações subsidiariamente aos convênios, acordos e ajustes congêneres no que couber;
    - O art. 184-A (acrescido pela LC 213/2025) instituiu procedimento simplificado para transferências e convênios da União com valores inferiores a R$ 1.500.000,00.
- **Consórcios Públicos (Lei nº 11.107/2005)**:
  - Instrumento de cooperação federativa firmado exclusivamente entre entes políticos (União, Estados, DF e Municípios) para gestão compartilhada de serviços e obras públicas.
  - *Regra Federativa*: a União só participará de consórcio público em que também façam parte todos os Estados em cujos territórios estejam situados os Municípios consorciados.
  - **Processo de Constituição**:
    1. Subscrição do **Protocolo de Intenções** pelos Chefes dos Poderes Executivos;
    2. **Ratificação por lei** por cada parlamento consorciado (converte o protocolo em Contrato de Consórcio Público);
    3. Criação da pessoa jurídica:
       - **Direito Público**: adquire natureza de **associação pública**, integrando a Administração Indireta de todos os entes consorciados como entidade autárquica;
       - **Direito Privado**: pessoa jurídica de direito privado sem fins lucrativos.
  - **Prerrogativas Especiais na Lei 14.133/2021**:
    - Limites de valor de dispensa de licitação duplicados (art. 75, § 2º) para consórcios públicos;
    - Dispensa de licitação para contratação do próprio consórcio público por seus entes consorciados (art. 75, XI).

> [!tip]- Lupa: Contrato vs. Convênio vs. Consórcio Público
> - **A ideia em uma frase**: Contrato tem interesses opostos (lucro); Convênio tem interesses convergentes (cooperação); Consórcio Público cria uma pessoa jurídica federativa autárquica de cooperação regional.
> - **Passo a passo / exemplo concreto**: O Estado do RS repassa recursos para que a Prefeitura de Pelotas amplie um hospital municipal: celebram **convênio** (ambos têm o mesmo objetivo de saúde pública). Dez municípios vizinhos criam o "Consórcio Intermunicipal de Saúde" para gerenciar o SAMU regional: criam uma **associação pública** autárquica consorciada com limites de dispensa de licitação dobrados.
> - **O erro clássico**: Dizer que convênio cria pessoa jurídica nova. O convênio é mero ajuste transitório; quem cria nova pessoa jurídica de cooperação interfederativa é o **Consórcio Público** de direito público.

> [!quote]- Texto literal: Lei 11.107/2005, arts. 1º e 6º; Lei 14.133/2021, arts. 184 e 184-A (PDF 10 pp. 25–28; PDF 12 pp. 3–15)
> Art. 1º (Lei 11.107/05). Esta Lei estabelece normas gerais para a União, os Estados, o Distrito Federal e os Municípios contratarem consórcios públicos para a realização de objetivos de interesse comum e dá outras providências. § 2º A União somente participará de consórcios públicos em que também façam parte todos os Estados em cujos territórios estejam situados os Municípios consorciados.
> Art. 6º (Lei 11.107/05). O consórcio público adquirirá personalidade jurídica: I – de direito público, no caso de constituir associação pública, mediante a vigência das leis de ratificação do protocolo de intenções; II – de direito privado, mediante o atendimento dos requisitos da legislação civil. § 1º O consórcio público com personalidade jurídica de direito público integra a administração indireta de todos os entes da Federação consorciados.
> Art. 184 (Lei 14.133/21). Aplicam-se as disposições desta Lei, no que couber e na ausência de norma específica, aos convênios, acordos, ajustes e outros instrumentos congêneres celebrados por órgãos e entidades da Administração Pública, na forma estabelecida em regulamento do Poder Executivo federal.

> [!info]- Ponte
> - [[P1 - Direito Administrativo#Contratação direta (arts. 72 a 75)]]: limites de valor dobrados para consórcios públicos no art. 75, § 2º da NLLC.
> - [[P1 - Direito Administrativo#- Centralização e descentralização da atividade administrativa do Estado. Administração pública direta e indireta.]]: o consórcio de direito público integra a Administração Indireta de todos os entes consorciados como autarquia interfederativa.
"""

    # 10. Empresas Estatais (Lei 13.303/2016 e Dec. 8.945/2016)
    blocks['## - Empresas estatais: normas constitucionais, Lei nº 13.303/2016 e Decreto nº 8.945/2016.'] = """
- **Empresas Estatais**: pessoas jurídicas de direito privado integrantes da Administração Pública Indireta, cuja criação é autorizada por lei específica (CF, art. 37, XIX) e concretizada com o registro de seus atos constitutivos no órgão competente. Compreendem as Empresas Públicas (EP) e as Sociedades de Economia Mista (SEM).
- **Distinções Constitucionais Fundamentais (EP vs. SEM)**:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Empresa Pública (EP)</mark>:
    - **Capital social**: 100% público (admite coparticipação de mais de uma entidade da administração direta ou indireta de qualquer ente da federação, vedada participação de particulares);
    - **Forma societária**: **qualquer forma admitida em direito** (LTDA, S.A., sociedade simples etc.);
    - **Foro processual federal**: <mark style="background:rgba(240, 167, 216, 0.55)">Justiça Federal (CF, art. 109, I)</mark>, quando envolver Empresa Pública federal (ex.: Caixa Econômica Federal, Correios/ECT, BNDES, exceto falência, acidentes de trabalho e causas da JE e JT).
  - <mark style="background:rgba(240, 200, 0, 0.2)">Sociedade de Economia Mista (SEM)</mark>:
    - **Capital social**: público e privado, com a **maioria do capital votante pertencendo obrigatoriamente ao Poder Público**;
    - **Forma societária**: **obrigatoriamente Sociedade Anônima (S.A.)**, submetida às regras da Lei das S.A. (Lei 6.404/76);
    - **Foro processual federal**: <mark style="background:rgba(240, 167, 216, 0.55)">Justiça Estadual (Súmula 556 do STF)</mark>, mesmo quando se tratar de SEM federal (ex.: Petrobras, Banco do Brasil). *Ressalva*: a causa só vai para a Justiça Federal se a União intervir expressamente como assistente ou opoente (CF art. 109, I c/c Súmula 517 do STF).
- **Regime Jurídico Híbrido**:
  - **Estatais Prestadoras de Serviço Público**: regime predominantemente de direito público derrogado (responsabilidade civil objetiva, CF art. 37, § 6º; imunidade tributária recíproca reconhecida pelo STF ex.: ECT e Infraero; impenhorabilidade de seus bens afetados ao serviço; execução pelo regime de precatórios se o serviço for prestado em regime de monopólio ou não concorrencial).
  - **Estatais Exploradoras de Atividade Econômica**: sujeitam-se ao regime próprio das empresas privadas (CF, art. 173, § 1º, II), inclusive quanto aos direitos e obrigações civis, comerciais, trabalhistas e tributários; **vedados privilégios fiscais não extensivos ao setor privado** (CF, art. 173, § 2º); responsabilidade civil subjetiva regida pelo Código Civil.
  - **Regra Falimentar Comum**: as empresas públicas e as sociedades de economia mista **NÃO se sujeitam à falência nem à recuperação judicial** (Lei nº 11.101/2005, art. 2º, I).
- **Estatuto Jurídico das Empresas Estatais (Lei nº 13.303/2016 e Dec. nº 8.945/2016)**:
  - **Licitações Próprias**: as estatais regem suas licitações pelos arts. 28 a 91 da Lei 13.303/2016 (não pela Lei 14.133/2021, salvo matérias penais e critérios subsidiários expressos).
  - **Dispensa de Licitação para Atividade-Fim e Oportunidades de Negócio**: é dispensada a licitação para a comercialização, prestação ou execução direta de produtos e serviços ligados ao seu objeto social, e para parcerias/aquisições societárias estratégicas (art. 28, § 3º).
  - **Governança Corporativa**: exigência de Conselho de Administração com membros independentes (mínimo de 25%), Comitê de Auditoria Estatutário, Comitê de Elegibilidade e vedações de indicação política (art. 17).

> [!tip]- Lupa: Foro Competente das Estatais Federais (EP vs. SEM)
> - **A ideia em uma frase**: Empresa Pública federal litiga na Justiça Federal (art. 109, I); Sociedade de Economia Mista federal litiga na Justiça Estadual (Súmula 556 do STF).
> - **Passo a passo / exemplo concreto**: Se um correntista processa a Caixa Econômica Federal (EP federal), a ação tramita perante a **Justiça Federal**. Se o mesmo cliente processa o Banco do Brasil (SEM federal), a ação tramita perante a **Justiça Estadual** da comarca local.
> - **O erro clássico**: Generalizar a competência da Justiça Federal para todas as estatais federais. A SEM é exceção expressa do art. 109, I da CF ("empresa pública federal forem interessadas..."), sendo julgada pela Justiça Estadual conforme a Súmula 556 do STF.

> [!quote]- Texto literal: CF, art. 37, XIX, art. 109, I e art. 173; STF Súmula 556 (PDF 4 pp. 25–48)
> Art. 37, XIX (CF). Somente por lei específica poderá ser criada autarquia e autorizada a instituição de empresa pública, de sociedade de economia mista e de fundação, cabendo à lei complementar, neste último caso, definir as áreas de sua atuação;
> Art. 109, I (CF). Aos juízes federais compete processar e julgar: I - as causas em que a União, entidade autárquica ou empresa pública federal forem interessadas na condição de autoras, rés, assistentes ou oponentes, exceto as de falência, de acidentes de trabalho e as sujeitas à Justiça Eleitoral e à Justiça do Trabalho;
> Súmula 556/STF: É competente a Justiça comum para julgar as causas em que é parte sociedade de economia mista.
> Art. 2º, I (Lei 11.101/05). Esta Lei não se aplica a: I – empresa pública e sociedade de economia mista.

> [!info]- Ponte
> - [[P1 - Direito Administrativo#- Centralização e descentralização da atividade administrativa do Estado. Administração pública direta e indireta.]]: o quadro comparativo consolidado da Administração Indireta.
> - [[P1 - Direito Tributário#Imunidades Tributárias (CF art. 150, VI)]]: a imunidade tributária recíproca conferida pelo STF às estatais prestadoras de serviço público não concorrencial.
"""

    # 11. Complementações em Licitações (Lei 14.133/2021)
    # Subheading arts. 7º a 10 (Agentes)
    blocks['### Agentes da contratação (arts. 7º a 10)'] = """
- **Quadro de Qualificação dos Agentes Públicos na Lei 14.133/2021**:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Obrigatoriamente Servidor Efetivo ou Empregado Público Permanente</mark>:
    - **Agente de Contratação** (art. 8º): toma decisões, acompanha o trâmite da licitação e executa atos até a homologação;
    - **Membros da Comissão de Contratação do Diálogo Competitivo** (art. 32, § 1º, XI): comissão de pelo menos 3 membros efetivos/permanentes.
  - <mark style="background:rgba(240, 200, 0, 0.2)">Preferencialmente Servidor Efetivo ou Permanente</mark>:
    - Membros da comissão especial de contratação para bens e serviços especiais; fiscais e gestores de contratos (art. 7º, I).
- **Defesa por Advocacia Pública (art. 10 — Esquema pdf8_p66.png)**:
  - As autoridades e servidores que tiverem participado de licitações ou contratos serão defendidos pela advocacia pública em procedimentos administrativos, disciplinares, de controle externo (TCU/TCE) ou judiciais;
  - **A critério do próprio agente público** (ele tem a faculdade de optar por defesa privada se preferir);
  - Abrange defesa judicial e extrajudicial, **inclusive após o agente ter deixado o cargo, emprego ou função pública**;
  - *Hipóteses em que NÃO se aplica a defesa*: (1) se o agente praticou o ato em desconformidade com parecer jurídico emitido pela assessoria jurídica do órgão; ou (2) se houver provas incontestes da prática de ato ilícito **doloso**.
"""

    # Subheading arts. 28 a 32 (Modalidades)
    blocks['### Modalidades de licitação (arts. 28 a 32)'] = """
- **Quadro Comparativo de Modalidades na Lei 14.133/2021**:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Pregão vs. Concorrência</mark>:
    - Ambas seguem o rito procedimental comum do art. 17;
    - **Pregão**: obrigatório para aquisição de bens e serviços comuns; admite exclusivamente os critérios de menor preço e maior desconto;
    - **Concorrência**: destinada a bens e serviços especiais e obras e serviços de arquitetura e engenharia; admite menor preço, maior desconto, melhor técnica/artístico, técnica e preço, e maior retorno econômico;
    - *Serviços Comuns de Engenharia (art. 29, parágrafo único)*: a Administração pode escolher livremente entre licitar por **Pregão** ou por **Concorrência**.
  - <mark style="background:rgba(240, 200, 0, 0.2)">Leilão</mark>:
    - Modalidade exclusiva para alienação de quaisquer bens móveis e imóveis da Administração; critério exclusivo do maior lance; dispensa registro cadastral prévio e fase de habilitação; conduzido por leiloeiro oficial (selecionado por pregão com maior desconto ou credenciamento) ou servidor designado.
  - <mark style="background:rgba(240, 167, 216, 0.55)">Diálogo Competitivo (art. 32 — Fluxograma pdf8_p97.png)</mark>:
    - Restrito a contratações que envolvam inovação tecnológica/técnica, impossibilidade do órgão definir objetivamente a solução técnica ou impossibilidade de fixar especificações de mercado;
    - **Etapa 1**: Edital de pré-seleção com prazo mínimo de **25 dias úteis**;
    - **Etapa 2**: Pré-seleção objetiva (todos os licitantes que atenderem aos critérios são admitidos);
    - **Etapa 3**: Diálogos individuais gravados em áudio e vídeo, sob estrito sigilo comercial;
    - **Etapa 4**: Edital da fase competitiva contendo a solução consolidada, com prazo mínimo de **60 dias úteis** para propostas;
    - **Etapa 5**: Julgamento por comissão de contratação composta por pelo menos **3 servidores efetivos ou empregados permanentes**.
"""

    # Subheading arts. 33 a 39 (Critérios de julgamento)
    blocks['### Critérios de julgamento (arts. 33 a 39)'] = """
- **Sistematização dos Critérios de Julgamento da Lei 14.133/2021 (pdf8_p125.png)**:
  - **Menor preço e maior desconto**: critérios de menor dispêndio financeiro; o desconto incide sobre o preço global de referência do edital e **estende-se obrigatoriamente a eventuais termos aditivos** (art. 34, § 2º);
  - **Melhor técnica ou conteúdo artístico**: avalia exclusivamente a proposta técnica ou artística, atribuindo prêmio ou remuneração ao vencedor; cabível em concurso ou concorrência;
  - **Técnica e preço**: ponderação objetiva de notas técnicas e preços; fator de ponderação máximo para técnica de **até 70%** (o preço não possui teto expresso, variando conforme edital); cabível na concorrência;
  - **Maior retorno econômico**: aplicável **exclusivamente aos contratos de eficiência**; critério de julgamento baseado na economia estimada trazida na proposta de trabalho menos o preço cobrado; se o contratado não gerar a economia garantida, a diferença é descontada da sua remuneração e são aplicadas sanções;
  - **Maior lance**: critério exclusivo da modalidade leilão.
"""

    # Subheading arts. 72 a 75 (Contratação direta)
    blocks['### Contratação direta (arts. 72 a 75)'] = """
- **Classificação Tripartite da Contratação Direta (pdf9_p27.png e pdf9_p60.png)**:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Inexigibilidade (art. 74)</mark>: inviabilidade fática ou jurídica de competição; **rol exemplificativo** ("em especial"):
    - I — Fornecedor exclusivo (vedada preferência de marca);
    - II — Artista consagrado pela crítica especializada, contratado diretamente ou por empresário exclusivo com representação contínua;
    - III — Serviços técnicos especializados (STE) de natureza predominantemente intelectual com profissional/empresa de **notória especialização** (vedada inexigibilidade para publicidade e vedada subcontratação);
    - IV — Credenciamento (ausência de competição, contratação de todos os interessados aptos);
    - V — Aquisição ou locação de imóvel com características singulares de localização e instalações (na Lei 8.666 era dispensa; na Lei 14.133 tornou-se **inexigibilidade**).
  - <mark style="background:rgba(240, 200, 0, 0.2)">Licitação Dispensável (art. 75)</mark>: a competição é materialmente viável, mas a lei autoriza a contratação direta mediante **decisão discricionária**; **rol taxativo**:
    - **Inciso I**: obras e serviços de engenharia ou manutenção de veículos até R$ 100 mil (atualizado para **R$ 130.984,20** pelo Decreto nº 12.807/2025);
    - **Inciso II**: compras e outros serviços até R$ 50 mil (atualizado para **R$ 65.492,11** pelo Decreto nº 12.807/2025);
    - *Aferição dos limites*: somatório no exercício financeiro pela mesma unidade gestora de despesas com objetos de mesma natureza (duplicado para consórcios públicos e agências executivas);
    - **Inciso III**: Licitação deserta (não acudiram interessados) ou fracassada (todos desclassificados/inabilitados) realizada há **menos de 1 ano**, mantidas as condições do edital;
    - **Inciso VIII — Emergência ou calamidade pública**: prazo de vigência máximo de **1 ano** contado do fato; parcelas estritamente necessárias ao atendimento da urgência; <mark style="background:rgba(240, 167, 216, 0.55)">vedada a prorrogação do contrato e vedada a recontratação de empresa já contratada com base neste inciso</mark>.
- **Jurisprudência Vinculante do STF sobre Dispensa Emergencial (ADI 6.890, julgada em 06/09/2024)**:
  - O STF julgou **constitucional** a vedação à recontratação de empresa contratada por dispensa emergencial (art. 75, VIII da Lei 14.133/2021).
  - *Tese fixada*: a vedação restringe-se à **mesma situação emergencial que supere o prazo de 1 ano**, **não impedindo** que a referida empresa participe do procedimento licitatório substitutivo nem que seja contratada para o atendimento de nova emergência autônoma.
- **Atenção para Pegadinhas de Prova no art. 75**:
  - A contratação de profissional de **notória especialização para compor comissão de julgamento de técnica** é caso de **DISPENSA** de licitação (art. 75, XIII), e não de inexigibilidade!
  - O remanescente de obra ou serviço deixou de figurar no rol de dispensa do art. 75 e foi transferido para o regime do **art. 90, § 7º**.
"""

    # Subheading arts. 76 e 77 (Alienação de bens)
    blocks['### Alienação de bens (arts. 76 e 77)'] = """
- **Regras de Alienação de Bens Públicos na Lei 14.133/2021 (pdf9_p75.png)**:
  - **Bens Imóveis**: interesse público justificado + avaliação prévia + **autorização legislativa** + modalidade **leilão** (ressalvada licitação dispensada);
  - **Bens Móveis**: interesse público justificado + avaliação prévia + modalidade **leilão** (dispensa autorização legislativa);
  - **As Duas Dações em Pagamento do art. 76 (Pegadinha clássica da FGV)**:
    - *Hipótese 1 (art. 76, I, "a")*: A Administração Pública **entrega um imóvel seu** a um credor para quitar dívida estatal -> caso de <mark style="background:rgba(240, 200, 0, 0.2)">Licitação Dispensada</mark>, mas **exige autorização legislativa**!
    - *Hipótese 2 (art. 76, § 1º)*: A Administração Pública **recebeu um imóvel de um particular** em dação em pagamento ou procedimento judicial e deseja **aliená-lo posteriormente** -> **dispensa autorização legislativa**, mas **exige licitação obrigatória na modalidade leilão**!
"""

    # Subheading arts. 89 a 95 (Formalização)
    blocks['### Formalização dos contratos (arts. 89 a 95)'] = """
- **Solenidades e Instrumento Contratual (pdf10_p55.png)**:
  - A formalização escrita é regra geral; escritura pública em tabelião de notas é obrigatória para direitos reais sobre imóveis (art. 89, § 2º);
  - **Contrato Verbal**: é **nulo e sem eficácia**, salvo para pequenas compras ou prestação de serviços de pronto pagamento com valor até R$ 10.000,00 (atualizado para **R$ 13.098,41** pelo Decreto nº 12.807/2025) feitas em regime de adiantamento (art. 95, § 2º);
  - **Dispensa do Termo de Contrato (art. 95)**: admite-se a substituição do instrumento de contrato por carta-contrato, nota de empenho ou ordem de serviço: (1) nas dispensas por valor (art. 75, I e II); ou (2) nas compras com entrega imediata e integral (em até 30 dias) sem obrigações futuras, **independentemente do valor da contratação**!
- **Escada de Convocação dos Remanescentes (art. 90, §§ 2º e 4º)**:
  - Se o licitante vencedor não assinar o contrato ou não comprovar condições de habilitação no prazo fixado:
    - 1º: A Administração convoca os licitantes remanescentes na ordem de classificação para assinar o contrato **nas mesmas condições propostas pelo licitante vencedor** (mesmo preço e vantagens);
    - 2º: Se nenhum licitante aceitar a contratação nas condições do primeiro colocado, a Administração pode negociar o valor com os demais classificados segundo suas próprias propostas, desde que não ultrapasse o orçamento estimado da licitação;
    - *Sem sanção ao remanescente*: o licitante remanescente que se recusar a assinar o contrato nas condições do vencedor não comete infração e **não sofre qualquer penalidade** (art. 90, § 6º).
"""

    # Subheading arts. 105 a 123 (Duração e execução)
    blocks['### Duração e execução dos contratos (arts. 105 a 123)'] = """
- **Regras de Duração Contratual na Lei 14.133/2021 (arts. 105 a 114)**:
  - **Regra Geral**: a vigência contratual é atrelada aos créditos orçamentários do exercício financeiro (art. 105);
  - **Serviços e Fornecimentos Contínuos (art. 106)**: prazo de vigência inicial de até **5 anos**, prorrogável sucessivamente até o limite máximo de **10 anos**, desde que vantajoso para a Administração;
  - **Contratos de Receita ou com Escopo de Investimento Privado (art. 110)**: contratos que geram receita para a Administração ou concessões de uso têm prazo de até **10 anos** (ou até **35 anos** se houver investimento particular relevante amortizável);
  - **Contratos por Prazo Indeterminado (art. 109)**: a Administração Pública pode celebrar contrato de vigência indeterminada exclusivamente nos casos em que atue como **usuária de serviço público prestado sob regime de monopólio** (ex.: fornecimento de energia elétrica pela distribuidora monopolista, água e esgoto), com direito de resilição unilateral a qualquer momento.
"""

    # Subheading arts. 124 a 136 (Alterações contratuais)
    blocks['### Alteração dos contratos e dos preços (arts. 124 a 136)'] = """
- **Quadro Trifásico do Equilíbrio Econômico-Financeiro (arts. 124 a 136)**:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Reajuste em Sentido Estrito</mark>:
    - Reposição da perda do poder aquisitivo da moeda por índices inflacionários setoriais ou gerais previstos no edital;
    - Interregno mínimo de **1 ano**, contado da **data do orçamento estimado** pela Administração;
    - Formalizado por simples <mark style="background:rgba(240, 167, 216, 0.55)">apostila</mark> (não exige termo aditivo).
  - <mark style="background:rgba(240, 200, 0, 0.2)">Repactuação</mark>:
    - Exclusiva para serviços contínuos com dedicação exclusiva ou predominante de mão de obra;
    - Variação analítica detalhada dos componentes de custo (salários, encargos, benefícios acordados em negociação coletiva);
    - Interregno mínimo de 1 ano, contado da **apresentação da proposta** (para insumos) ou da **data-base da convenção coletiva/acordo trabalhista** (para mão de obra);
    - Formalizada por <mark style="background:rgba(240, 167, 216, 0.55)">apostila</mark>.
  - <mark style="background:rgba(240, 200, 0, 0.2)">Revisão / Recomposição (Reequilíbrio Extraordinário)</mark>:
    - Decorre de álea extraordinária extracontratual (fatos imprevisíveis ou previsíveis de consequências incalculáveis);
    - **Não exige interregno mínimo de 1 ano** (pode ocorrer a qualquer momento da execução);
    - Formalizada obrigatoriamente por <mark style="background:rgba(240, 167, 216, 0.55)">termo aditivo</mark>.
- **Teoria da Imprevisão e Classificação das Áleas**:
  - **Fato do Príncipe**: ato de autoridade estatal geral, exterior e superveniente ao contrato, que onera reflexamente a execução (ex.: criação ou majoração de tributo por lei após a proposta — art. 134);
  - **Fato da Administração**: ação ou omissão direta e específica do órgão contratante que inviabiliza a execução contratual nos moldes acordados (ex.: atraso na desapropriação da área ou falta de entrega do local da obra);
  - **Interferências / Sujeições Imprevistas**: fatos materiais preexistentes à celebração do contrato, porém ocultos e desconhecidos pelas partes contratantes (ex.: terreno rochoso maciço não detectado na sondagem do projeto básico).
"""

    # Subheading arts. 147 a 150 (Nulidade dos contratos)
    blocks['### Nulidade dos contratos (arts. 147 a 150)'] = """
- **Regime da Nulidade Modulada pelo Interesse Público na Lei 14.133/2021**:
  - A declaração de nulidade de contrato administrativo **não opera de forma cega ou automática**: a autoridade deve ponderar os impactos econômicos e sociais da paralisação contra a manutenção temporária do ajuste (art. 147);
  - Se a paralisação imediata causar prejuízo desproporcional ao interesse público (ex.: interrupção de atendimento hospitalar ou abandono de obra de contenção de encostas), o Poder Público pode optar pela continuidade da execução ou indenização por perdas e danos;
  - **Eficácia Diferida da Nulidade (art. 148, § 2º)**: a autoridade competente pode modular os efeitos da anulação do contrato, diferindo-os pelo prazo de **até 6 meses, prorrogável uma única vez**, tempo necessário para realizar nova contratação sem descontinuidade dos serviços públicos essenciais.
"""

    # 12. Agentes Públicos e Regime Jurídico
    blocks['### Conceito para Agentes Públicos'] = """
- **Conceito de Agente Público**: toda pessoa física que exerce, ainda que transitoriamente ou sem remuneração, por eleição, nomeação, designação, contratação ou qualquer outra forma de investidura ou vínculo, mandato, cargo, emprego ou função nas entidades estatais (CF, art. 37 c/c Lei 8.429/92, art. 2º).
- **Categorias Doutrinárias Clássicas de Agentes Públicos**:
  - <mark style="background:rgba(240, 200, 0, 0.2)">Agentes Políticos</mark>: ocupam os escalões superiores do Estado e definem as políticas públicas fundamentais (Chefes do Executivo e vices, Ministros e Secretários de Estado, membros do Poder Legislativo, membros da Magistratura e membros do Ministério Público). Vinculados por mandato ou investidura constitucional especial;
  - <mark style="background:rgba(240, 200, 0, 0.2)">Agentes Administrativos</mark>: prestam serviços à Administração Direta e Indireta com vínculo profissional e hierárquico permanente ou temporário:
    - *Servidores Estatutários*: titulares de cargos públicos efetivos ou em comissão, regidos por estatuto próprio (ex.: Lei 8.112/90);
    - *Empregados Públicos*: titulares de empregos públicos na administração direta ou indireta, regidos pela CLT (concurso público obrigatório);
    - *Servidores Temporários*: contratados por tempo determinado para atender a necessidade temporária de excepcional interesse público (CF, art. 37, IX);
  - <mark style="background:rgba(240, 200, 0, 0.2)">Agentes Honoríficos</mark>: cidadãos convocados ou nomeados para prestar serviços públicos específicos e relevantes transitoriamente, sem remuneração e sem vínculo permanente (ex.: jurados do Tribunal do Júri, mesários da Justiça Eleitoral);
  - <mark style="background:rgba(240, 200, 0, 0.2)">Agentes Delegados</mark>: particulares que recebem a incumbência de executar um serviço público em nome próprio e por sua conta e risco (concessionários, permissionários e autorizatários de serviços públicos, tabeliães e oficiais de registro);
  - <mark style="background:rgba(240, 200, 0, 0.2)">Agentes Credenciados</mark>: pessoas incumbidas de representar o Estado em missão ou ato formal determinado.
"""

    # Subheading Funções, Cargos e Empregos Públicos
    blocks['### Funções, Cargos e Empregos Públicos'] = """
- **Fim da Obrigatoriedade do Regime Jurídico Único (STF — Julgamento da ADI 2.135 em 2024)**:
  - O STF validou a redação dada pela Emenda Constitucional nº 19/1998 ao *caput* do art. 39 da CF, assentando que **não há mais obrigatoriedade constitucional de instituição de Regime Jurídico Único estatutário** para todos os servidores da administração direta, autarquias e fundações.
  - Cada ente federativo pode prever em lei a admissão de empregados públicos celetistas (CLT) para áreas administrativas gerais, resguardando o regime estatutário privativo apenas para as carreiras típicas de Estado.
- **Acumulação Constitucional de Cargos (CF, art. 37, XVI; EC 138/2025)**:
  - A regra geral é a **vedação de acumulação remunerada de cargos públicos** (estendida a empregos e funções na administração direta e indireta);
  - Exceções constitucionais expressas (desde que haja compatibilidade de horários):
    - (a) dois cargos de professor;
    - (b) um cargo de professor com outro técnico ou científico (e inovação da EC 138/2025 para professores);
    - (c) dois cargos ou empregos privativos de profissionais de saúde, com profissões regulamentadas.
  - **Teto Constitucional na Cumulação Lícita (STF — Tema 377 de Repercussão Geral)**:
    - Nas hipóteses em que a Constituição autoriza a acumulação lícita de cargos públicos, o teto remuneratório constitucional (subsídio dos Ministros do STF — art. 37, XI) **incide isoladamente sobre a remuneração de cada um dos cargos**, e não sobre o somatório dos proventos recebidos.
"""

    # Subheading Regime Disciplinar Lei 8.112/90
    blocks['### Regime disciplinar (arts. 116 a 142 e 172)'] = """
- **Independência das Instâncias e Incomunicabilidade (Lei nº 8.112/1990, art. 126)**:
  - As sanções civis, penais e administrativas cumulam-se e são independentes entre si;
  - Uma mesma conduta pode gerar responsabilidade civil (ressarcimento de dano), penal (crime) e administrativa (demissão/suspensão);
  - <mark style="background:rgba(240, 167, 216, 0.55)">Exceções Categóricas em que a Sentença Penal Vincula a Instância Administrativa</mark>:
    - A absolvição criminal só repercute obrigatoriamente no Processo Administrativo Disciplinar (PAD), impedindo a punição disciplinar do servidor, quando fundada expressamente em:
      1. **Inexistência material do fato** (o fato nunca existiu); OU
      2. **Negativa categórica de autoria** (o servidor comprovadamente não foi o autor do fato).
    - *Não vinculam o PAD*: a absolvição criminal por **falta de provas** (art. 386, VII do CPP) ou por **atipicidade penal** (o fato não constitui crime, mas configura ilícito administrativo residual) **NÃO impede a demissão ou aplicação de sanção disciplinar** no âmbito administrativo.

> [!tip]- Lupa: Incomunicabilidade de Instâncias e as Duas Exceções Penais
> - **A ideia em uma frase**: A esfera penal só amarra a esfera administrativa se o juiz criminal disser com certeza absoluta que o fato não existiu ou que o servidor não foi o autor; falta de provas não salva no PAD.
> - **Passo a passo / exemplo concreto**: O servidor acusado de peculato é absolvido na vara criminal por "falta de provas suficientes para a condenação". A comissão do PAD, que reuniu provas testemunhais e documentais do desvio, pode validamente aplicar a pena de demissão administrativa. Já se o juiz penal absolver porque a perícia provou que o dinheiro nunca saiu dos cofres (inexistência do fato), o PAD é obrigatoriamente arquivado.
> - **O erro clássico**: Dizer que qualquer absolvição criminal extingue o processo administrativo disciplinar. A absolvição por falta de provas (o caso mais frequente em provas) mantém íntegra a competência punitiva administrativa.

> [!quote]- Texto literal: Lei 8.112/90, arts. 125 e 126 (PDF 15 pp. 140–158)
> Art. 125. As sanções civis, penais e administrativas poderão cumular-se, sendo independentes entre si.
> Art. 126. A responsabilidade administrativa do servidor será afastada no caso de absolvição criminal que negue a existência do fato ou sua autoria.
"""

    # 13. Jurisprudência em Matéria Administrativa
    blocks['# Jurisprudência em Matéria Administrativa'] = """
- **STF — RE 1.298.647 / Tema 1.118 de Repercussão Geral (Julgado em 13/02/2025)**:
  - *Tese 1*: Não se admite a transferência automática da responsabilidade pelos encargos trabalhistas à Administração Pública contratante, nem a fixação de responsabilidade com base na inversão do ônus da prova em desfavor do ente público.
  - *Tese 2*: O encargo de comprovar a conduta culposa/negligente da Administração e o nexo de causalidade com o dano recai sobre o trabalhador demandante.
  - *Tese 3*: Configura comportamento negligente passível de gerar responsabilidade subsidiária quando o Poder Público contratante **permanecer inerte após ter sido notificado formalmente** de infração trabalhista pelo trabalhador, sindicato, Ministério do Trabalho e Emprego, Ministério Público ou Defensoria Pública.
  - *Tese 4*: A Administração responde ainda por assegurar condições de salubridade e segurança nas dependências onde o serviço terceirizado é executado (art. 5º-A da Lei 6.019/74) e exigir regularidade na retenção dos encargos contratuais.
- **STF — ADI 6.890 (06/09/2024)**:
  - Declarou a constitucionalidade da vedação legal à recontratação de empresa dispensada de licitação por emergência (art. 75, VIII da Lei 14.133/2021) quando fundada na mesma situação fática emergencial que ultrapasse 1 ano, permitindo a participação da empresa no certame licitatório substitutivo.
- **STF — Tema 1.001 de Repercussão Geral (RE 910.552)**:
  - Leis municipais podem proibir a participação de empresas pertencentes a parentes de prefeito, vice, vereadores e secretários em licitações locais (nepotismo); mas **não podem estender essa vedação genérica a parentes de servidores públicos efetivos que não exerçam cargos em comissão ou função de confiança**.
"""

    return blocks

print("build_blocks function ready")
