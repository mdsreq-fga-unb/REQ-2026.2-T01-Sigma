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
| **Segurança** | Autenticação via JWT e senhas criptografadas com Bcrypt. | Impede acessos não autorizados (RNF01, RNF02) e vazamento de senhas. |
| **Controle de acesso** | Dois perfis (Administrador e Secretaria), bloqueio de rotas internas sem sessão ativa, bloqueio de contas inativas e bloqueio temporário após 5 tentativas de login inválidas. | Limita quem acessa e altera os dados (RNF02, RN16, RN18). |
| **Sessão** | Encerramento da sessão após 30 minutos de inatividade. | Reduz a exposição de dados em terminal abandonado (RN17). |
| **Rastreabilidade** | Histórico de edições e confirmação ao salvar. | Permite identificar alterações indevidas (RF17, CP8). |
| **Backup** | Rotina de backup diário do banco de dados via volumes do Docker. | Mitiga a perda de dados em caso de falha no servidor. |
| **Hospedagem** | Conteinerização com Docker. | Garante que o sistema rode de forma idêntica em qualquer ambiente. |

## 4.5 Acompanhamento das Iterações

Para garantir a transparência do processo OpenUP e rastrear a execução das atividades, a equipe mantém o seguinte registro de acompanhamento. A situação de cada item segue as [situações definidas no DoD (9.2)](9_dor_dod.md#situacoes-utilizadas-no-acompanhamento-das-iteracoes): "concluída", sem qualificação, só se aplica à conclusão técnica com evidências registradas. Nas entregas parciais, a tabela informa o nível alcançado (estrutura criada, interface iniciada, implementada, integrada e verificada) e o que falta. A conclusão técnica e a homologação pela cliente são acompanhadas separadamente.

| Iteração | Planejado | Situação e evidências (conforme o DoD) | Replanejado / Pendências | Responsáveis / Evidências |
| :--- | :--- | :--- | :--- | :--- |
| **Iteração 1** | Documento de Visão, Rich Picture | Entregue no prazo (07/09). | - | Gabriel Octacilio, João Rolim, Jorge Vásquez, Bryan, Pedro Luca |
| **Iteração 2** | Backlog inicial, priorização MoSCoW | Entregue (24/09 e ajustes em 12/10). | Matriz de priorização ajustada após feedback. | Equipe SIGMA ([Snapshots v2.0](../versoes/index.md)) |
| **Iteração 3** | Prototipação e decisões de arquitetura | **Concluída em 04/11**. | Protótipos validados com a cliente. Decisões de arquitetura documentadas. | Lucas Peixoto (protótipos), Bryan (arquitetura), Pedro Luca |
| **Iteração 4** | Cadastro de cards (CP1) e controle de acesso (CP4) | **Parcial.** Controle de acesso (CP4): **implementado**, com autenticação JWT ([PR #55](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/55)) e cadastro de usuários ([PR #61](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/61), [PR #60](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/60)); os checklists funcionais de UC01 e UC02 foram validados com a representante ([registros de DoD](registros-dod/index.md)), mas testes, revisão, integração e RNFs não têm registro. Cadastro de cards (CP1): **estrutura criada** (migrações PostgreSQL, [PR #41](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/41) e [PR #54](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/54)) e **interface iniciada** (telas de cadastro de aluno e termos, [PR #71](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/71)); a integração do UC04 não está concluída. | Registrar as evidências do DoD de UC01 e UC02. Concluir a integração do UC04 (issue aberta em 24/11), prevista na Iteração 8. | João Rolim, Gabriel Octacilio, Pedro Luca, Jorge Vásquez |
| **Iteração 5** | Edição e atualização de cards com histórico (CP2) | **Parcial: estrutura criada e interface iniciada.** As tabelas de histórico e fichas ([PR #69](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/69)) são estrutura criada e o fluxo de edição nas telas de matrícula ([PR #71](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/71)) é interface iniciada. A edição integrada e o histórico de edições não foram demonstrados nem verificados. | Finalizar as fichas e o histórico de edições do UC04 na Iteração 8 (issue aberta em 23/11). | João Rolim, Jorge Vásquez |
| **Iteração 6** | Gerenciamento de documentos digitais (CP5) | **Parcial: estrutura criada e infraestrutura de integração.** As tabelas de documentos no banco ([PR #69](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/69)) são estrutura criada e a integração frontend/backend via Docker ([PR #65](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/65)) é infraestrutura. Nenhuma das duas demonstra anexar, substituir ou baixar documentos (UC05), que ainda não está implementado. | Implementar upload, substituição e download (UC05) na Iteração 8. A exclusão está fora do MVP e o tratamento do arquivo anterior aguarda decisão da creche. | João Rolim, Bryan |
| **Iteração 7** | Consulta (CP3) e turmas/etapas (CP7) | **Parcial (período encerrado em 19/11).** Turmas e etapas (CP7): backend e frontend do UC06 **implementados** ([PR #57](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/57), [PR #60](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/60)), com checklist funcional validado e sem registro dos demais critérios do DoD. Consulta (CP3): telas de busca com **interface iniciada** ([PR #71](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/71)). A integração Docker ([PR #65](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/65)) é infraestrutura. | Integração dos fluxos finais e testes, antes previstos até 19/11, transferidos para a Iteração 8. | Bryan, Pedro Luca, Jorge Vásquez, João Rolim, Gabriel Octacilio |
| **Iteração 8** | Conclusão e integração de UC04, UC05, UC07 e UC08, com testes integrados e de regressão (code freeze em 26/11) | **Prazo encerrado em 26/11; conclusão técnica ainda não registrada.** Há issues abertas para o histórico de edições (23/11) e para a integração do UC04 (24/11). | Registrar, para cada fluxo, se está tecnicamente concluído ou pendente, com as evidências do DoD. O que não foi concluído deve ser replanejado e não pode constar como concluído. | A registrar |

### Pendências identificadas

A classificação abaixo é uma proposta, a ser confirmada pela equipe. Pendências impeditivas permanecem visíveis até serem resolvidas.

| Pendência | Classificação | Encaminhamento |
|---|---|---|
| Fichas e histórico de edições do UC04 (RF17) | Impeditiva: fluxo essencial e regra obrigatória do MVP ainda não verificados | Issue aberta em 23/11 (número a registrar); Iteração 8 |
| Integração do UC04 | Impeditiva: fluxo essencial | Issue aberta em 24/11 (número a registrar); Iteração 8 |
| Upload, substituição e download de documentos (UC05) | Impeditiva: fluxo essencial | Iteração 8; a decisão da creche sobre o arquivo anterior segue pendente (RF15) |
| Evidências do DoD de UC01, UC02 e UC06 (testes, integração, revisão de código e RNFs) | Impeditiva para a conclusão técnica; os fluxos já têm validação funcional | Preencher os [registros de DoD](registros-dod/index.md) |
| Valor do timeout do login (UC01) | Não impeditiva | Registrar o valor; consta no DoR do UC01 |
| Nome do estado de matrícula anterior à ativação e atualização do protótipo "Card do aluno" (UC04) | Não impeditiva | Consta no DoR do UC04 |

Esta tabela acompanha o planejamento por Característica de Produto. Os períodos e o escopo vigentes de cada iteração estão em [6. Cronograma e Entregas](6_cronograma.md); onde a numeração das duas divergir, vale o cronograma e a diferença deve ser corrigida na próxima revisão.

---

## Histórico de Versões

| Versão | Data | Descrição da Alteração | Autor(es) | Revisor(es) |
|---|---|---|---|---|
| [1.0](../versoes/v1/4_estrategias.md) | 07/09/2026 | Criação inicial da seção de estratégias e escolha do OpenUP (Unidade 1). | Gabriel Octacilio | Equipe SIGMA |
| [2.0](../versoes/v2/4_estrategias.md) | 12/10/2026 | Refinamento da adaptação do OpenUP, papéis e riscos (Unidade 2). | Bryan | Gabriel Octacilio |
| [2.1](../versoes/v2_1/4_estrategias.md) | 08/11/2026 | Inclusão das seções 4.1.2, 4.4 (decisões de arquitetura) e 4.5 (acompanhamento das iterações) (Issue #23). | Bryan | Equipe SIGMA |
| 2.2 | 16/11/2026 | Atualização das Iterações 4 a 7 no acompanhamento, registro de responsáveis/evidências e histórico de versões (Issue #23 / [PR #73](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/73)). | Pedro Luca | Equipe SIGMA |
| [2.3](../versoes/v2_3/4_estrategias.md) | 16/11/2026 | Remoção de Histórias de Usuário da lista de artefatos e explicitação da adoção exclusiva de Casos de Uso (Issue #23). | Pedro Luca | Equipe SIGMA |
<<<<<<< HEAD
| [3.0](../versoes/v3/4_estrategias.md) | 26/11/2026 | Correção da revisão da Visão: decisão sobre documentos físicos que continuam fora do sistema (risco de Migração) e medidas de controle de acesso, sessão e rastreabilidade na tabela 4.4. | Equipe SIGMA | A definir |
| **3.1 (Atual)** | 27/11/2026 | Correção da revisão do DoD: o acompanhamento das iterações (4.5) passou a informar a situação conforme o DoD (estrutura criada, interface iniciada, implementada etc.) em vez de "concluída", incluiu a Iteração 8 e a tabela de pendências classificadas. | Equipe SIGMA | A definir |
=======
| 3.0 | 26/11/2026 | Correção da revisão da Visão: decisão sobre documentos físicos que continuam fora do sistema (risco de Migração) e medidas de controle de acesso, sessão e rastreabilidade na tabela 4.4. | Equipe SIGMA | A definir |
| **3.1 (Atual)** | 28/11/2026 | Correção de termos na categoria Segurança da seção 4.4 (Decisões de Arquitetura): JWT e Bcrypt compõem a solução, mas evitar tratá-las como garantia suficiente por si só, agora passam a ser descritos como medidas que contribuem para impedir acessos não autorizados e vazamento de senhas. | Jorge Vásquez | Equipe SIGMA |
>>>>>>> docs
