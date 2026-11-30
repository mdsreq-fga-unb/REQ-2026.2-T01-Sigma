# 4 ESTRATÉGIAS DE ENGENHARIA DE SOFTWARE

## 4.1 Estratégia Priorizada

**Abordagem:** A equipe optou pela abordagem híbrida. De acordo com essa prática, aspectos ágeis como a importância do produto funcionando e de o cliente estar disponível para comentários também são aplicados. As dimensões de uma abordagem centrada em planos, como fases e marcos, também são preservadas. Essas escolhas surgiram da suposição da equipe de que o cliente estará disponível para comentários durante todo o desenvolvimento do projeto e quererá alterações, mas também dos desafios representados pelo processamento de quantidades substanciais de dados, pela infraestrutura física da instituição de caridade e pelas questões relacionadas à segurança.

**Ciclo de vida:** Como mencionado anteriormente, a abordagem escolhida inclui a incorporação de aspectos iterativos e incrementais ao processo de desenvolvimento do software. Isso significa que, durante todo o ciclo de vida, alguns aspectos do sistema serão priorizados, planejados aprofundadamente, construídos e colocados em produção. Ao mesmo tempo, o escopo do produto a ser desenvolvido crescerá ciclicamente de acordo com os resultados dessas etapas e os feedbacks do cliente (a secretária, a coordenação e a direção da Creche Estação Vida).

**Processo:** Para implementar a estratégia e o ciclo de vida escolhidos, a equipe precisa de um método específico, que, neste caso, é o OpenUP. Esse processo é essencialmente uma variação mais leve do UP original e, como tal, é bem-sucedido em equipes menores e com escopo em transformação. Ele possui os benefícios tanto de uma abordagem centrada em planos quanto de uma abordagem ágil, e a quantidade total de documentação necessária para ele é minimizada sem sacrificar a qualidade.

### 4.1.1 Adaptação do OpenUP ao Projeto

Quando se escolhe um método, ele não é, nem de longe, seguido como um conjunto rígido de regras e regulamentos. A equipe escolheu algumas das opções oferecidas como úteis para o projeto atual, conforme descrito abaixo.

**Fases:**

As fases que serão seguidas são apresentadas na tabela abaixo, juntamente com suas justificativas.

| Fase | Objetivo |
|------|----------|
| Concepção | Compreensão do problema, determinação de requisitos iniciais, conceituação do MVP e delimitação de riscos significativos (segurança, migração e infraestrutura). |
| Elaboração | Refinação dos requisitos significativos, modelagem de casos de uso, prototipagem de interfaces e construção das primeiras definições de arquiteturas de controle de acesso e armazenamento. |
| Construção | Desenvolvimento das funcionalidades priorizadas em uma base iterativa e incremental, com demonstração a partes interessadas e testes de validade. |
| Transição | Validação final com partes interessadas, testes de aceitação, registro de alterações e definição de especificações futuras. |

**Papéis**

| Abordagem adaptada | |
|---------------------|--|
| Analista | Responsável por elicitação, análise e formulação de requisitos; de fato, distribuídos entre os membros da equipe. |
| Desenvolvedor | Responsável por implementação e testes unitários |
| Testador | Responsável por testes de integração e validação com partes interessadas; possivelmente acumulado com o papel de Desenvolvedor |
| Gerente de Projeto | Responsável por planejamento e priorização do backlog, comunicação com o cliente |

> **Evidência de execução dos papéis:** A atuação efetiva de cada integrante nas atividades de análise, revisão, decisão e desenvolvimento é rastreada por meio da seção **Histórico de Versões** ao final de cada página do Documento de Visão (com autor e revisor), do registro de iterações na seção **4.5** e do [repositório de versões arquivadas](../versoes/index.md).

**Artefatos:**

Assim como no nível das fases e dos papéis, os artefatos não são seguidos de forma rígida. Em vez disso, aqueles que ajudam a alcançar as metas do projeto são empregados, conforme mostrado na tabela abaixo.

| Artefato | Objetivo |
|----------|----------|
| Visão | Documentação do problema, dos objetivos e do escopo do projeto |
| Lista de Requisitos (backlog) | Registro e priorização de requisitos |
| Casos de Uso (leves e detalhados) | Descrição do sistema de acordo com suas entidades e ações |
| Protótipos | Validação da arquitetura gráfica antes da construção real |
| Especificações Suplementares | Documentação de requisitos funcionais e não funcionais |

**Práticas**

Igualmente conforme descrito acima, algumas das práticas sugeridas pelo OpenUP foram identificadas como úteis para este projeto. Elas incluem os seguintes aspectos do processamento iterativo e incremental.

- Iterações curtas e baseadas em releases;
- Priorização baseada no valor e nos riscos;
- Validação constante com partes interessadas após cada iteração;
- Documentação leve e em transformação;
- Gestão de mudanças leve e de transformação.

### 4.1.2 Relação entre os Artefatos

Como adaptação do OpenUP ao contexto do projeto, a equipe decidiu **não adotar Histórias de Usuário**, centralizando toda a especificação funcional e a organização do backlog nos **Casos de Uso** integrados ao Catálogo Unificado de Requisitos (RFs, RNFs e RNs). Essa escolha evita a duplicação de artefatos, garante rastreabilidade direta entre objetivos, requisitos e fluxos do sistema e mantém o foco na interação entre atores e sistema.

### 4.1.3 Direção dos Riscos

Como mencionado anteriormente, o OpenUP tem sido amplamente orientado por riscos desde seu surgimento. Assim, quando se trata desse projeto, a equipe precisa abordar os riscos significativos que se aplicam a ele primeiro, com aqueles que são menos prováveis sendo abordados posteriormente ou ignorados completamente. Os riscos significativos identificados para este projeto são apresentados na tabela abaixo, juntamente com as formas como eles serão enfrentados.

| Risco | Maneira de Enfrentar |
|-------|----------------------|
| Segurança | Garantir a confidencialidade e a proteção de informações pessoais; controlar quem tem acesso às informações e ao sistema como um todo |
| Migração | Nem todos os documentos físicos serão convertidos: apenas as fichas de 2026 serão migradas (piloto com 5 fichas até 01/12/2026; larga escala em 2027), e o acervo anterior e as fichas não migradas continuam em papel, guardados pela secretaria. O procedimento de guarda e consulta desses documentos e a convivência com o sistema devem ser combinados com a cliente na homologação (ver 2.6 da Solução Proposta). |
| Infraestrutura | Ensinar e treinar os membros da equipe sobre tecnologias que estejam alinhadas às capacidades da Creche Estação Vida |
| Arquitetura de Armazenamento | Definir esse aspecto em uma base iterativa e incremental, em vez de concentrá-lo em uma única etapa, considerando o tamanho e a natureza do projeto. |
| Controle de Acesso | Definir os tipos de permissão para diferentes indivíduos/entidades. |
| Recuperação de Dados | Garantir que a equipe esteja ciente de backup e restauração em caso de perda de dados. |

## 4.2 Comparação

A comparação de dois processos de desenvolvimento de software potenciais é apresentada abaixo. Eles são o OpenUP (a escolha da equipe) e o UP (Unified Process).

| Critérios | OpenUP | UP (Unified Process) |
|---|---|---|
| **Tipo** | Processo de desenvolvimento de software (versão leve do UP) | Processo de desenvolvimento de software (abrangente) |
| **Abordagem** | Abordagem híbrida (combina estrutura do UP com agilidade) | Abordagem dirigida por plano, com ênfase em disciplina e documentação |
| **Ciclo de vida** | Iterativo e incremental, com fases (Concepção, Elaboração, Construção, Transição) | Iterativo e incremental, com as mesmas fases, porém com mais formalidade entre elas |
| **Documentação** | Documentação enxuta, com artefatos mínimos (Visão, Lista de Requisitos, Casos de Uso simplificados) | Documentação extensa e detalhada, com múltiplos artefatos formais |
| **Papéis** | Analista, Desenvolvedor, Testador, Gerente de Projeto, com flexibilidade para adaptação | Papéis bem definidos e especializados (Analista, Arquiteto, Designer, Testador, Gerente, etc.) |
| **Requisitos** | Elicitação gradual, foco em casos de uso leves e orientação por riscos | Elicitação formal e abrangente, com documentação detalhada de requisitos e casos de uso completos |
| **Validação** | Validação contínua e incremental (revisões e demonstrações ao final de cada iteração) | Validação formal em marcos definidos (revisões formais e aprovações) |
| **Adaptabilidade** | Moderadamente alta, com flexibilidade para ajustes entre iterações | Moderada, com maior rigidez no controle de mudanças |
| **Vantagens** | Equilíbrio entre estrutura e agilidade; adequado para equipes pequenas e projetos com escopo bem definido; documentação suficiente sem sobrecarga; introdução suave ao estilo ágil | Processo maduro e amplamente documentado; rastreabilidade robusta; adequado para projetos grandes e críticos; forte ênfase em arquitetura |
| **Desvantagens** | Exige compreensão prévia dos conceitos centrais do UP; menos indicado para sistemas de grande escala ou criticidade elevada | Processo pesado e burocrático para projetos pequenos; excesso de documentação; curva de aprendizado acentuada; pouco adaptável a mudanças frequentes |
| **Foco** | Projetos pequenos a médios, equipes pequenas, documentação leve | Projetos médios a grandes, equipes maiores, ambientes regulados ou críticos |
| **Conclusão** | Adequado ao projeto: o OpenUP oferece estrutura suficiente para orientar a equipe, com documentação enxuta que atende às necessidades do cliente, e flexibilidade para acomodar refinamentos durante o desenvolvimento. | Não adequado ao projeto: o UP seria excessivamente pesado e burocrático para a realidade da Creche Estação Vida, que demanda agilidade, documentação enxuta e adaptabilidade a refinamentos contínuos. |

## 4.3 Justificativa

Os motivos para escolher o OpenUP basearam-se nos seguintes fatores:

## 1. Escala e maturidade da equipe e dos stakeholders do cliente

Tanto o OpenUP quanto o UP têm sido utilizados em projetos envolvendo equipes reduzidas, como neste caso, e oferecem uma abordagem estruturada ao ciclo de vida do projeto, à estrutura gerencial e ao conjunto de artefatos. Isso é particularmente relevante neste projeto, considerando as limitações da nossa equipe de estudantes e a falta de experiência gerencial dos stakeholders do cliente. Embora o UP exija uma quantidade significativa de documentos de apoio e especificações gerenciais detalhadas, esses documentos não são essenciais para um conjunto menor de regras e objetivos bem definidos, como os previstos para este projeto específico.

## 2. Um método de trabalho estabelecido que oferece flexibilidade para mudanças iterativas no processo de desenvolvimento

Além de fornecer um conjunto consistente de documentos para implementar as diretrizes gerenciais básicas, a estrutura operacional iterativa do OpenUP oferece flexibilidade, conforme mencionado acima, em relação aos modelos de trabalho tradicionais do UP. Essa flexibilidade é valiosa para o projeto atual, pois permite o envolvimento dos stakeholders do cliente na maioria das etapas por meio do feedback contínuo, da análise e da revisão. Por exemplo, enquanto os requisitos gerais do projeto foram identificados com precisão durante a etapa de planejamento, novas exigências ainda podem surgir e ser incluídas conforme os stakeholders do cliente intervierem e ajustarem a direção do projeto. Da mesma forma, embora a estrutura de riscos do OpenUP permita que questões relacionadas a migração, segurança de dados e arquitetura recebam atenção durante as fases de conceituação e elaboração, isso não precisa ocorrer apenas uma vez, em uma fase específica.

## 3. A estrutura abrangente para a engenharia de requisitos

Como o OpenUP tem sido utilizado para definir uma abordagem bem-sucedida para as melhores práticas de engenharia de requisitos, ele serve como modelo de referência para aplicar a metodologia de engenharia de requisitos discutida nesta aula do curso. Dessa forma, a etapa de elicitação e descoberta, que utiliza entrevistas individuais e coletivas e a análise de documentação existente, pode ser combinada com as avaliações de análise e consenso, que enfatizam a importância da priorização. Depois disso, as atividades de declaração de requisitos podem ser integradas ao processo iterativo de negociação com os stakeholders do cliente. Em seguida, a descrição detalhada da relação entre casos de uso e usuários ajuda a evitar possíveis confusões e divergências entre os vários documentos. No geral, a descrição do OpenUP fornece uma compreensão detalhada de como os requisitos devem ser elaborados, apresentados e comunicados aos stakeholders do cliente. Da mesma forma, a definição transparente dos tipos de entradas e requisitos, de modo que os documentos sejam distintos, ajuda a diferenciar requisitos funcionais, não funcionais e de negócio, assim como requisitos de implementação e de arquitetura.

## 4. As semelhanças e diferenças tanto com relações gerenciais quanto com práticas de documentação do UP

A principal diferença entre o OpenUP e o UP reside nos objetivos para os quais ambos foram originalmente desenvolvidos. Enquanto o UP visa proporcionar uma estrutura abrangente para atividades de governança e gestão de projetos na implementação de projetos de grande escala, a abordagem OpenUP visa oferecer métodos ágeis e mais leves para o mesmo objetivo. Assim, apesar de a estrutura de documentação e gerenciamento do UP ser extremamente rigorosa e poderosa, ela não se tornaria economicamente viável para um projeto conduzido por uma equipe reduzida de estudantes. No geral, no que diz respeito ao projeto para a Creche Estação Vida, a decisão de seguir o OpenUP se mostrou apropriada, pois oferece uma abordagem razoavelmente simples e ágil para o mesmo escopo e estrutura gerencial do UP.

## 4.4 Decisões de Arquitetura, Segurança e Riscos

Durante a fase de Elaboração, a equipe analisou os riscos técnicos e definiu as seguintes soluções para a arquitetura e infraestrutura do SIGMA, garantindo o embasamento técnico necessário para a etapa de Construção:

| Categoria | Decisão Tomada | Risco Mitigado |
| :--- | :--- | :--- |
| **Arquitetura** | Backend em FastAPI (Python) e Frontend em Next.js, comunicando-se via API REST. | Facilita a separação de responsabilidades e a manutenção. |
| **Banco de Dados** | PostgreSQL (relacional). | Garante integridade dos dados e suporta consultas complexas (RN02). |
| **Segurança** | Autenticação via JWT e senhas criptografadas com Bcrypt. | Contribui para impedir acessos não autorizados (RNF01, RNF02) e vazamento de senhas. |
| **Controle de acesso** | Dois perfis (Administrador e Secretaria), bloqueio de rotas internas sem sessão ativa, bloqueio de contas inativas e bloqueio temporário após 5 tentativas de login inválidas. | Limita quem acessa e altera os dados (RNF02, RN16, RN18). |
| **Sessão** | Encerramento da sessão após 30 minutos de inatividade. | Reduz a exposição de dados em terminal abandonado (RN17). |
| **Rastreabilidade** | Histórico de edições e confirmação ao salvar. | Permite identificar alterações indevidas (RF17, CP8). |
| **Backup** | Rotina de backup diário do banco de dados via volumes do Docker. | Mitiga a perda de dados em caso de falha no servidor. |
| **Hospedagem** | Conteinerização com Docker. | Garante que o sistema rode de forma idêntica em qualquer ambiente. |

## 4.5 Acompanhamento das Iterações

Esta seção registra o **resultado** de cada iteração. A numeração, o período, a fase e o escopo planejado são os do [6. Cronograma e Entregas](6_cronograma.md), que é a referência dos ciclos; as mudanças de plano estão em [Replanejamentos](6_cronograma.md#replanejamentos). Para cada iteração, a tabela informa o que foi realizado, as evidências de construção e verificação, a avaliação interna e a validação registradas e a decisão de continuidade ou de replanejamento.

A situação das funcionalidades segue as [situações definidas no DoD (9.2)](9_dor_dod.md#situacoes-utilizadas-no-acompanhamento-das-iteracoes). Quando uma etapa do ciclo não tem registro (ata, teste, revisão), a tabela diz **sem registro**, em vez de presumir que ela ocorreu. Levantamento feito em 29/11/2026 a partir do repositório (branches `developer` e `docs`), das issues e das [atas de reunião](../reunioes/ata1.md).

### 4.5.1 Resultados por iteração

| Iteração | Resultado (situação conforme o DoD) | Evidências de construção e verificação | Avaliação interna e validação | Decisão de continuidade / replanejamento | Responsáveis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** (13/08 a 08/09) | Documento de Visão e Rich Picture entregues em 07/09. | [Versões arquivadas v1](../versoes/index.md). | Reunião de levantamento com a diretora em 24/08 ([ata](../reunioes/ata1.md)). | Sem decisão registrada; a Iteração 2 seguiu o cronograma. | Gabriel Octacilio, João Rolim, Jorge Vásquez, Bryan, Pedro Luca |
| **2** (09/09 a 29/09) | Requisitos documentados (v2.0, 24/09) e matriz de priorização. | [Requisitos v2.0](../versoes/v2/8_requisitos.md), [Atividade 2](../atividades/atividade_2.md). | Reunião interna de priorização com o monitor em 23/09 ([ata](../reunioes/ata1.md)). | Matriz de priorização ajustada após feedback (ajustes publicados em 12/10); proposta de MVP levada à cliente na Iteração 3. | Equipe SIGMA |
| **3** (30/09 a 19/10) | MVP validado com a diretora em 06/10; backlog, priorização e casos de uso da Unidade 2 publicados em 12/10. Protótipos e modelo de dados **não concluídos** no período. | [PR #20](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/20), [PR #21](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/21); [10.3](10_backlog.md#103-validacao-do-mvp-com-o-stakeholder). | Validação do recorte do MVP com a diretora em 06/10; reuniões internas de casos de uso e backlog em 11/10 e 12/10 ([atas](../reunioes/ata1.md)). | UC03 fora do MVP (06/10). Protótipos passaram para as Iterações 4 e 5 e o modelo de dados para a Iteração 6. | Equipe SIGMA |
| **4** (20/10 a 29/10) | **Sem registro no repositório** (nenhum commit entre 13/10 e 29/10). O trabalho do período foi apresentado em 30/10: primeira versão dos protótipos (Figma), solução de exportação em PDF (Jinja2 + WeasyPrint) e diagrama do banco em andamento. | Apresentações registradas na [ata de 30/10](../reunioes/ata1.md). | A reunião interna de 30/10 avaliou esses resultados e planejou o ciclo seguinte. | Decisões de 30/10: dois perfis de acesso, entidade `Usuario`, SQLAlchemy com migrações, branches e PRs para a `developer`, testes com Pytest obrigatórios no backend. A preparação do ambiente passou para a Iteração 5. | Jorge Vásquez (protótipos), Gabriel Octacilio (PDF), João Rolim (banco) |
| **5** (30/10 a 05/11) | Estrutura do repositório e dos testes: **estrutura criada**. UC01 e UC02: **interface iniciada** (telas com mocks). Catálogo Unificado publicado. Backend de UC01, UC02 e UC04 (meta do ciclo) e adiantamento do backend de UC06: **não iniciados** no período. | Commits `6b12574`, `ea24ba0` (30/10), `09a5f3e`, `3ba3173`, `85b737f`, `11edec2`, `108f8ac` (02/11), `0bad795` (04/11); telas integradas depois pelo [PR #60](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/60). | Planejamento do ciclo em 30/10; **análise dos protótipos** com a representante da creche em 04/11, com resultado "protótipo validado" ([ata de 04/11](../reunioes/ata1.md)). | Em 04/11: iniciar o backend (Lucas Peixoto e Pedro Luca) com meta de produto funcional até 10/11. O backend de UC01, UC02 e UC06 passou para a Iteração 6; o do UC04 teve a estrutura de banco nas Iterações 6 e 7 e foi implementado na Iteração 8. | Gabriel Octacilio, Jorge Vásquez, Pedro Luca |
| **6** (06/11 a 12/11) | UC01, UC02 e UC06: **implementada** (backend e telas). Banco inicial: **estrutura criada**. UC04 e UC08: **interface iniciada**. A meta de produto funcional até 10/11 não foi atingida para UC04, UC05, UC07 e UC08. | Migrações ([PR #41](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/41), [PR #54](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/54)); backend UC01 ([PR #55](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/55)), UC02 ([PR #61](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/61)) e UC06 ([PR #57](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/57)), todos com testes Pytest; telas ([PR #43](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/43), [PR #53](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/53), [PR #60](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/60)); integração via Docker ([PR #65](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/65)). Revisão aprovada no GitHub só em #57 e #65. | **Sem ata.** Checklists funcionais de UC01, UC02 e UC06 validados com a representante ([registros de DoD](registros-dod/index.md); PDFs publicados em 16/11, data da validação não registrada). | Sem decisão registrada; endpoints de UC04 e telas restantes seguiram para a Iteração 7. | Equipe SIGMA |
| **7** (13/11 a 19/11) | UC04 e UC05: **estrutura criada** (tabelas de fichas, termos, histórico e documentos). UC04, UC07 e UC08: **interface iniciada**. Endpoints não implementados no período. | Tabelas ([PR #69](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/69), com teste); telas de cadastro, termos, busca e vínculo com turma ([PR #71](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/71)) e das fichas socioeconômica e de requerimento ([PR #78](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/78)). | **Sem ata.** Revisão da documentação em 16/11 (cronograma v2.3). A integração com o backend real, feita em 12/11 ([PR #65](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/65)), ficou interrompida de 15/11 a 20/11: o PR #69 deixou de registrar a entidade `PessoaAutorizada`, e o login passou a responder 503. Na entrega da Unidade 3, só a navegação com dados fictícios (mock) era demonstrável ([10.4.2](10_backlog.md#1042-incremento-na-entrega-da-unidade-3-16112026)). | Em 16/11: endpoints e integração passaram para a Iteração 8, que virou Construção; a Transição ficou na Iteração 9 ([Replanejamentos](6_cronograma.md#replanejamentos)). | Gabriel Octacilio, João Rolim, Jorge Vásquez, Bryan |
| **8** (20/11 a 26/11) | UC04: **implementada** no backend (banco ajustado, termos, requerimento, ficha socioeconômica, card e ativação, termo de compromisso, histórico estruturado e consulta do histórico); telas de requerimento, ficha socioeconômica e termos de imagem e de saída ligadas às rotas reais (PR #127, 25/11). UC08: telas de lista e busca, sem o endpoint. UC05, UC07, pré-produção e testes integrados e de regressão: **não entregues** até o code freeze. | Planejamento nas issues #100 a #110 (23 e 24/11). Backend: [PR #93](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/93), [#94](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/94), [#97](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/97), [#98](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/98), [#99](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/99), [#111](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/111), [#128](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/128), [#130](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/130), [#133](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/133), com testes Pytest (exceto #98, só o schema). Telas: [#95](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/95), [#96](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/96), [#106](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/106), [#127](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/127), [#129](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/129). | **Sem ata.** Revisão de código sem aprovação registrada no GitHub (PRs integrados pelo líder). Sem registro de testes de integração ou de regressão. | O desenvolvimento continuou depois do code freeze: UC05, UC07 e a busca do UC08 entraram em 27 e 28/11 (Iteração 9). A reavaliação do tempo de integração e homologação é tratada na Issue #125. | Gabriel Octacilio, Lucas Peixoto, Pedro Luca, Jorge Vásquez, Bryan |
| **9** (27/11 a 01/12) | **Em andamento.** Até 29/11: UC05 **implementada** no backend, com a tela criada, mas ainda sem enviar os arquivos ao backend real; UC07 e busca do UC08 **implementadas** no backend; filtro de status e total de cards na busca e troca da própria senha no backend ([PR #153](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/153)); tela do histórico de edições, ligação do termo de compromisso e do cadastro de alunos às rotas reais. Homologação, migração piloto, backup e implantação: **sem registro**. | [PR #135](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/135), [#140](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/140) (27/11); [#142](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/142), [#148](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/148), [#149](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/149) (28/11); [#153](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/153) (29/11), com testes Pytest nos PRs de backend; issues #136, #138, #139 e #141. | Demonstração técnica da jornada em 29/11, com o sistema em execução: login, usuários, estrutura escolar, card, fichas e PDFs funcionam pela tela; histórico, vínculo com a turma e documentos não; a busca funciona em parte ([10.4.3](10_backlog.md#1043-jornada-no-incremento-atual-29112026)). Sem homologação até 29/11. | Corrigir as divergências de contrato e registrar os testes antes da homologação (ver pendências). | Jorge Vásquez, Gabriel Octacilio, Bryan, Pedro Luca, Lucas Peixoto |

### 4.5.2 Situação de cada caso de uso do MVP (29/11/2026)

Um PR, uma tabela ou uma tela mostram avanço, mas não comprovam sozinhos que a capacidade de negócio funciona de ponta a ponta. Por isso a tabela separa backend, frontend, integração e validação. Nenhum caso de uso tem registro de testes de integração ou de regressão, portanto nenhum chegou a "integrada e verificada". A coluna de integração traz também o resultado da demonstração técnica de 29/11, em que a jornada foi executada com o sistema em funcionamento ([10.4.3](10_backlog.md#1043-jornada-no-incremento-atual-29112026)).

| Caso de uso | Backend | Frontend | Integração e verificação | Validação com a representante | Situação (DoD) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [UC01](casos-uso/uc01.md) — Autenticação | [PR #55](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/55), com testes | [PR #43](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/43), [PR #60](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/60) | Integração via Docker ([PR #65](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/65)), interrompida de 15/11 a 20/11; login e perfis demonstrados em 29/11; sem registro de teste integrado | Checklist funcional ([registros de DoD](registros-dod/index.md)) | Implementada |
| [UC02](casos-uso/uc02.md) — Usuários | [PR #61](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/61), com testes | [PR #60](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/60) | Cadastro demonstrado em 29/11; sem registro de teste integrado | Checklist funcional | Implementada |
| [UC04](casos-uso/uc04.md) — Fichas de matrícula | PRs #93, #94, #97, #98, #99, #111, #128, #130 e #133, com testes | PRs #43, #71, #78, #95, #96, #106, #127, #135 e #140 | Card, cinco fichas e PDFs demonstrados em 29/11. **Histórico de edições com divergência de contrato**, confirmada em 29/11 (422 por período e paginação com nomes diferentes; tela do [PR #135](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/135) × rota do [PR #133](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/133)); correção no [PR #145](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/145), aberto | Protótipo analisado em 04/11; sistema implementado ainda não avaliado | Implementada; integração do histórico pendente |
| [UC05](casos-uso/uc05.md) — Documentos digitais | [PR #149](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/149), com testes | [PR #142](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/142) | **A tela não envia os arquivos**: o serviço de documentos do frontend bloqueia as chamadas quando o backend real está em uso (confirmado em 29/11). As rotas funcionam pela API. Correção no [PR #145](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/145), aberto | Não avaliado | Implementada no backend (após o code freeze); integração pendente |
| [UC06](casos-uso/uc06.md) — Estrutura escolar | [PR #57](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/57), com testes e revisão aprovada | [PR #53](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/53), [PR #60](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/60) | Cadastro de etapa e turma demonstrado em 29/11; sem registro de teste integrado | Checklist funcional | Implementada |
| [UC07](casos-uso/uc07.md) — Alocação em turmas | [PR #148](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/148), com testes | Modal de vínculo ([PR #71](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/71)) | **Divergência de contrato**: a tela envia `turmaId` e a rota exige `id_turma` (confirmada em 29/11: 422). Correção no [PR #145](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/145), aberto | Não avaliado | Implementada no backend; integração pendente |
| [UC08](casos-uso/uc08.md) — Consulta | Busca no [PR #148](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/148), com testes | [PR #53](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/53), [PR #71](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/71), [PR #129](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/129) | Busca por nome e filtro de status demonstrados em 29/11 (status compatível desde o [PR #153](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/153)). **Divergem**: identificador do aluno (link "Abrir card" quebrado), data de nascimento, total de cards, filtro por turma e tamanho da página. O [PR #145](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/145), aberto, corrige todos, exceto o total de cards | Não avaliado | Implementada; integração parcial |

As divergências de contrato foram identificadas em 29/11 pela leitura do código da `developer` (serviços do frontend e rotas do backend) e confirmadas no mesmo dia com o sistema em execução ([10.4.3](10_backlog.md#1043-jornada-no-incremento-atual-29112026)). A execução também mostrou o bloqueio da tela de documentos e as divergências da lista de alunos. Todas precisam ser corrigidas e verificadas com um teste do fluxo completo.

### 4.5.3 Registro das etapas do ciclo

O [ciclo de cada iteração](6_cronograma.md#ciclo-de-cada-iteracao) e a [seção 7](7_interacao.md) preveem planejamento, avaliação interna e validação ao final das iterações. Os registros existentes são:

| Etapa | Registros existentes | Lacuna |
| :--- | :--- | :--- |
| Planejamento | Ata de 30/10 (Ciclo 5); issues do GitHub a partir de 23/11 (#100 a #110, #138, #139 e #141). | Iterações 6 e 7 sem registro de planejamento. |
| Avaliação interna | Atas de 23/09, 11/10, 12/10 e 30/10. | Nenhuma ata de avaliação interna a partir de 05/11 (Iterações 5 a 8). |
| Revisão de código | Aprovação registrada no GitHub nos PRs #57 e #65. | Os demais PRs foram integrados pelo líder sem aprovação registrada. |
| Testes | Testes Pytest nos PRs de backend a partir do PR #55. | Frontend sem testes automatizados; nenhum registro de teste de integração ou de regressão. |
| Validação com a cliente | Levantamento (24/08), recorte do MVP (06/10), análise dos protótipos (04/11) e checklists de UC01, UC02 e UC06. | Nenhuma avaliação do sistema implementado registrada; homologação prevista na Iteração 9. |

### Pendências identificadas

A classificação abaixo é uma proposta, a ser confirmada pela equipe. Pendências impeditivas permanecem visíveis até serem resolvidas.

| Pendência | Classificação | Encaminhamento |
|---|---|---|
| Testes integrados e de regressão do MVP (nenhum registro) | Impeditiva para "integrada e verificada" e para a homologação | Iteração 9, antes da homologação |
| Divergências entre frontend e backend, confirmadas com o sistema em execução em 29/11 ([10.4.3](10_backlog.md#1043-jornada-no-incremento-atual-29112026)): histórico de edições (PR #135 × PR #133; correção no PR #145, aberto), alocação (PR #71 × PR #148), lista e busca (identificador do aluno, data de nascimento, total de cards, filtro por turma e tamanho da página; PR #129 × PR #148) e tela de documentos que não chama o backend (PR #142). O PR #145, aberto, corrige quase todas, mas antes de ser integrado precisa resolver as duas pontas de migração (o Docker não sobe), a resposta 401 da troca de senha (encerra a sessão) e a busca com maiúsculas ([10.4.3](10_backlog.md#correcoes-em-andamento-no-pr-145)) | Impeditiva: RF17, a alocação e o anexo de documentos são fluxos essenciais do MVP e do piloto | Concluir e integrar o PR #145 na Iteração 9 e repetir a jornada da 10.4.3, registrando o teste de cada fluxo |
| Registros de DoD de UC04, UC05, UC07 e UC08 (não existem) e evidências complementares de UC01, UC02 e UC06 (testes, integração, revisão e RNFs) | Impeditiva para a conclusão técnica | Preencher os [registros de DoD](registros-dod/index.md) |
| Homologação com a representante, migração piloto (5 fichas) e verificação de backup e restauração | Impeditiva para a Transição | Iteração 9 (até 01/12); tempo disponível reavaliado na Issue #125 |
| Ambiente hospedado com configuração de produção: HTTPS, segredos próprios do ambiente e banco sem porta exposta (hoje o `docker-compose.yml` publica a porta 5432) | Impeditiva para o piloto, que usa dados reais | Iteração 9 (ver [10.4.5](10_backlog.md#1045-piloto-de-cinco-fichas-e-operacao-em-2027)) |
| Responsável pela manutenção e pelo suporte após a disciplina | Impeditiva para a operação em 2027; para o piloto, basta definir o suporte durante a disciplina | Confirmar com a cliente até o aceite (ver [2.6](2_solucao.md#26-viabilidade-da-proposta)) |
| Tratamento do arquivo anterior na substituição de documentos (UC05, RF15) | Não impeditiva para anexar e baixar; define o comportamento final de RF15 | Decisão da creche (ver [UC05](casos-uso/uc05.md)) |
| Protótipos que divergem das decisões vigentes: card "Ativo" com fichas pendentes (o sistema usa "Pendente"), texto da regra de senha e remoção do arquivo anterior na substituição de documentos | Não impeditiva | Atualizar no Figma e exportar de novo (ver [Protótipos e validação](casos-uso/index.md#prototipos-e-validacao)) |
| Telas apresentadas à cliente em 04/11 não registradas na ata | Não impeditiva | Transcrever da gravação as telas e os comentários (ver [ata de 04/11](../reunioes/ata1.md)) |
| Mensagens de erro do frontend com acentos corrompidos e situação da moradia, na ficha socioeconômica, que aparece preenchida mas segue vazia ao salvar | Não impeditiva | Corrigir junto com as divergências de contrato |

Resolvidas desde a versão anterior: backend e tela do histórico de edições (issues #103 e #109; PRs #133 e #135), integração das fichas do UC04 (issue #110; PR #140) e implementação de anexar, substituir e baixar documentos (issues #138 e #141; PRs #149 e #142). Na versão 3.4 (Issue #118): valor do timeout do login registrado no UC01 (10 segundos, conforme a implementação) e nome "Pendente" para o estado anterior à ativação, adotado na implementação (PR #128). A verificação integrada dessas entregas continua nas pendências acima. Na versão 3.5 (Issue #124): divergências confirmadas com o sistema em execução e ampliadas com a lista de alunos e a tela de documentos; incluídos o ambiente hospedado, o responsável pela manutenção e os defeitos de mensagens.

---

## Histórico de Versões

| Versão | Data | Descrição da Alteração | Autor(es) | Revisor(es) |
|---|---|---|---|---|
| [1.0](../versoes/v1/4_estrategias.md) | 07/09/2026 | Criação inicial da seção de estratégias e escolha do OpenUP (Unidade 1). | Gabriel Octacilio | Equipe SIGMA |
| [2.0](../versoes/v2/4_estrategias.md) | 12/10/2026 | Refinamento da adaptação do OpenUP, papéis e riscos (Unidade 2). | Bryan | Gabriel Octacilio |
| [2.1](../versoes/v2_1/4_estrategias.md) | 08/11/2026 | Inclusão das seções 4.1.2, 4.4 (decisões de arquitetura) e 4.5 (acompanhamento das iterações) (Issue #23). | Bryan | Equipe SIGMA |
| 2.2 | 16/11/2026 | Atualização das Iterações 4 a 7 no acompanhamento, registro de responsáveis/evidências e histórico de versões (Issue #23 / [PR #73](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/73)). | Pedro Luca | Equipe SIGMA |
| [2.3](../versoes/v2_3/4_estrategias.md) | 16/11/2026 | Remoção de Histórias de Usuário da lista de artefatos e explicitação da adoção exclusiva de Casos de Uso (Issue #23). | Pedro Luca | Equipe SIGMA |
| [3.0](../versoes/v3/4_estrategias.md) | 26/11/2026 | Correção da revisão da Visão: decisão sobre documentos físicos que continuam fora do sistema (risco de Migração) e medidas de controle de acesso, sessão e rastreabilidade na tabela 4.4. | Equipe SIGMA | A definir |
| 3.1 | 27/11/2026 | Correção da revisão do DoD: o acompanhamento das iterações (4.5) passou a informar a situação conforme o DoD (estrutura criada, interface iniciada, implementada etc.) em vez de "concluída", incluiu a Iteração 8 e a tabela de pendências classificadas. | Equipe SIGMA | A definir |
| [3.2](../versoes/v3_2/4_estrategias.md) | 28/11/2026 | Correção de termos na categoria Segurança da seção 4.4 (Decisões de Arquitetura): JWT e Bcrypt compõem a solução, mas evitar tratá-las como garantia suficiente por si só, agora passam a ser descritos como medidas que contribuem para impedir acessos não autorizados e vazamento de senhas. | Jorge Vásquez | Equipe SIGMA |
| [3.3](../versoes/v3_3/4_estrategias.md) | 29/11/2026 | Conciliação do Acompanhamento das Iterações (4.5) com o cronograma: mesma numeração e períodos do cronograma; 4.5 passa a registrar resultados, evidências (PRs, testes, revisões e atas), avaliação e decisões de cada iteração; novas subseções com a situação de cada caso de uso do MVP e o registro das etapas do ciclo; pendências atualizadas. Restaurada na 4.4 a redação da versão 3.2 sobre Segurança, perdida na resolução de um conflito de merge (Issue #113). | Lucas Peixoto | A definir |
| [3.4](../versoes/v3_4/4_estrategias.md) | 29/11/2026 | Pendências da 4.5 atualizadas após o alinhamento das representações: resolvidos o valor do timeout do login e o nome do estado anterior à ativação; incluídas a atualização dos protótipos divergentes e a transcrição das telas apresentadas em 04/11 (Issue #118). | Lucas Peixoto | A definir |
| **3.5 (Atual)** | 29/11/2026 | Resultado da demonstração técnica de 29/11 (seção 10.4) levado ao acompanhamento: interrupção da integração de 15/11 a 20/11 na Iteração 7; Iteração 9 com o PR #153 e a demonstração; 4.5.2 corrigida (a tela de documentos não chama o backend) e com as divergências confirmadas; pendências do ambiente hospedado, da manutenção e de mensagens; situação das correções do PR #145, aberto (Issue #124). | Lucas Peixoto | A definir |
