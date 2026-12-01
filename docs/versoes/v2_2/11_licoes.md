!!! info "Versão Arquivada (v2.2 — 17/11/2026)"
    Esta é uma cópia histórica anterior às correções da revisão da Engenharia de Requisitos (Issue #114). [Acessar a versão atual](../../doc-visao/11_licoes.md).

# 11. Lições Aprendidas

## 11.1 Unidade 1

Durante esta unidade, tivemos dificuldades em relacionar as atividades de Engenharia de Requisitos às fases e iterações do OpenUP. Superamos essa dificuldade ao compreender que os requisitos são levantados, refinados e validados de forma progressiva ao longo do processo.

Também tivemos dificuldades na definição do problema da Creche Estação Vida e na organização das causas do diagrama de Ishikawa. Inicialmente, o problema estava muito abrangente e algumas causas não estavam diretamente relacionadas a ele. Revisamos o diagrama e direcionamos o problema para a organização e gerenciamento das fichas de matrícula, tornando a relação entre causas e problemas mais clara.

Por fim, aprendemos a importância de utilizar descrições objetivas nos requisitos e documentos, evitando adjetivos subjetivos, aprendemos também a como aplicar as responsabilidades relacionadas à engenharia de requisitos de forma inicial. Para as próximas unidades, pretendemos realizar como ação prioritária manter um desenvolvimento responsável e adequado da engenharia de requisitos, além de revisões mais frequentes entre a equipe, registrar as decisões tomadas e manter maior alinhamento entre os requisitos, o processo OpenUP e as necessidades da creche.

Acreditamos que todos os membros do grupo são responsáveis pela aplicação dos respectivos aprendizados da Unidade 1, dado que é responsabilidade da equipe, como um todo: garantir a correta aplicação da engenharia de requisitos durante todo o ciclo de vida do projeto; participar das reuniões e atender às demandas estabelecidas e clarificadas; e aplicar corretamente as especificações do projeto com base na arquitetura, metodologia e processo escolhidos. 

As evidências das revisões e tomadas de decisão podem ser conferidas em "Atas de Reunião". 

---

## 11.2 Unidade 2

Durante esta unidade, aprendemos que existem diferentes níveis de abstração e técnicas de declaração de requisitos, e que cada um deles deve ser utilizado no contexto correto ([Atividade 5](../atividades/atividade_5.md)). Compreendemos que declarações em nível de usuário são mais adequadas para alinhar expectativas e validar o escopo com as representantes da Creche Estação Vida, enquanto declarações em nível de produto, [Casos de Uso](casos-uso/index.md) e [Regras de Negócio](8_requisitos.md) são necessários para orientar os desenvolvedores na implementação e nos testes. Além disso, a revisão por pares ([Atividade 3](../atividades/atividade_3.md)) nos ensinou a desmembrar requisitos compostos, explicitar os perfis de usuário e definir métricas verificáveis para os Requisitos Não Funcionais, mantendo tudo conectado na [Árvore de Rastreabilidade](8_requisitos.md#83-arvore-de-rastreabilidade).

Também passamos por dificuldades para priorizar os requisitos devido à dificuldade de explicar o método MoSCoW para a cliente por meio de um formulário assíncrono, no qual quase todas as funcionalidades pareciam essenciais ([Atividade 4](../atividades/atividade_4.md)). Superamos esse problema cruzando as respostas do formulário com as entrevistas anteriores, avaliando o esforço técnico na Matriz 4x4 e realizando uma reunião síncrona de validação do MVP em 06/10/2026, na qual apresentamos o escopo de forma acessível, confirmamos a retirada do quadro de avisos do MVP e identificamos a necessidade de manter o histórico de dados editados.

Para a próxima unidade, definimos ações futuras prioritárias com responsáveis, prazos e critérios de sucesso: (1) **Bryan Rodrigues e Jorge Vásquez** serão responsáveis por elaborar os protótipos de tela e validá-los com as secretárias da creche até **19/10/2026** (Iteração 3), tendo como critério de sucesso a aprovação em reunião gravada dos fluxos dos casos de uso do MVP antes da codificação; (2) **Lucas Peixoto e João Rolim** ficarão responsáveis por atualizar continuamente a [Árvore de Rastreabilidade](8_requisitos.md#83-arvore-de-rastreabilidade), o [Backlog](10_backlog.md) e as [Regras de Negócio](8_requisitos.md) ao final de cada iteração de construção (**29/10, 05/11, 12/11 e 19/11/2026**), tendo como critério de sucesso 100% dos requisitos refinados rastreados e sem divergências de IDs; e (3) **Gabriel Vieira e Pedro Rocha** serão responsáveis por aplicar o checklist de [DoR e DoD](9_dor_dod.md) e conduzir as revisões e demonstrações incrementais com a cliente nas mesmas datas (**até 19/11/2026**), tendo como critério de sucesso que nenhuma funcionalidade seja iniciada ou entregue sem cumprir todos os critérios de aceitação, testes e revisão por pares.

As evidências das revisões frequentes, da priorização e das validações com a cliente já incorporadas nesta unidade podem ser conferidas em [Atas de Reunião da Unidade 2](../reunioes/ata1.md) (reuniões de 18/09, 23/09, 06/10 e 11/10) e na [Tabela de Decisão dos Feedbacks](../atividades/atividade_3.md).

---

## 11.3 Unidade 3

Durante esta unidade, com o avanço da Elaboração para a Construção do sistema, percebemos na prática a importância de manter uma **organização única e centralizada** da documentação para eliminar repetições e acabar com inconsistências entre artefatos. No início da unidade, requisitos, regras de negócio, critérios do MVP e casos de uso estavam distribuídos em múltiplas páginas, o que gerava divergências de IDs, informações desatualizadas e retrabalho na manutenção. Superamos esse problema consolidando o escopo no [Catálogo Unificado de Requisitos](8_requisitos.md) (PR #50 e PR #63), que passou a centralizar em uma única fonte de verdade os Objetivos Específicos (`OE`), Características do Produto (`CP`), Requisitos Funcionais (`RF`), Requisitos Não Funcionais (`RNF`), Regras de Negócio (`RN`), Casos de Uso (`UC`), filtros de MVP e a [Árvore de Rastreabilidade](8_requisitos.md#83-arvore-de-rastreabilidade). Além disso, decidimos não adotar Histórias de Usuário ([Estratégias de Engenharia de Software](4_estrategias.md#412-relacao-entre-os-artefatos)) e integramos as páginas de [Regras de Negócio](Regras-Negocio.md) e [MVP](10_backlog.md) ao catálogo, removendo declarações duplicadas.

Também aprendemos a relevância da **atualização contínua e do versionamento rigoroso do projeto**. Para evitar que o escopo vigente ficasse poluído por versões antigas sem perder a memória das decisões, estruturamos o repositório de baselines em [Histórico de Versões dos Artefatos](../versoes/index.md) (`v1.0`, `v2.0`, `v2.1` e `v2.2`), mantendo em cada documento um histórico de alterações com data, autor, revisor e vínculo com Issues e Pull Requests. Essa disciplina permitiu atualizar o [Cronograma e Entregas](6_cronograma.md) e o [Acompanhamento das Iterações](4_estrategias.md#45-acompanhamento-das-iteracoes) conforme os avanços reais das Iterações 4 a 7 (rastreando diretamente do `PR #41` ao `PR #71`), além de alinhar as práticas de [Engenharia de Requisitos](5_requisitos.md) e registrar sistematicamente as avaliações de [DoR](9_dor_dod.md) nos Casos de Uso e os checklists funcionais em [Registros de Validação e Evidências do DoD](registros-dod/index.md).

Outro aprendizado fundamental desta unidade foi o impacto da **validação constante com a cliente** durante o refinamento e a construção do produto. As sessões contínuas com a representante da Creche Estação Vida e as secretárias, desde a validação do MVP (06/10) até a validação dos protótipos de alta fidelidade e fluxos (04/11), os walkthroughs pelo sistema em Construção e os checklists de validação dos Casos de Uso ([Atas de Reunião](../reunioes/ata1.md)), nos fizeram descobrir **novas regras de negócio** e ajustar comportamentos essenciais antes que gerassem retrabalho no código. Entre os avanços trazidos por esse contato próximo e pela aplicação dos checklists de DoR, destacam-se o detalhamento da preservação de histórico de dados editados como inativos (`RN12`), a formalização de novas regras de negócio (`RN19` a `RN22`, cobrindo unicidade de e-mail, complexidade de senha, inativação lógica de usuários e campos obrigatórios de estrutura escolar), a identificação de contradições em aberto antes da implementação (como entre `RN02` e `RN03` no [UC07](casos-uso/uc07.md)) e o alinhamento do escopo da migração piloto de 5 fichas na Transição.

Para a reta final da Construção e a fase de Transição, definimos ações futuras prioritárias com responsáveis, prazos e critérios de sucesso: (1) **Equipe de Desenvolvimento** concluirá a integração e os testes de regressão dos fluxos pendentes do MVP (`UC04`, `UC05`, `UC07` e `UC08`) até **26/11/2026** (Iteração 8, *code freeze*), tendo como critério de sucesso todos os Casos de Uso do MVP integrados em ambiente Docker e implantados em pré-produção; (2) **Gabriel Vieira, Pedro Rocha e equipe** conduzirão os testes de aceitação do usuário (UAT) e walkthroughs finais pelo sistema com as secretárias entre **27/11 e 01/12/2026** (Iteração 9, Transição), tendo como critério de sucesso a homologação do MVP, a migração e conferência das 5 fichas piloto e o registro do aceite final; e (3) **Lucas Peixoto e João Rolim** atualizarão a rastreabilidade, os registros completos de DoD e o backlog de melhorias futuras (itens pós-MVP) até **01/12/2026**, garantindo 100% dos artefatos alinhados ao sistema entregue.

As evidências da consolidação, do versionamento e das validações realizadas nesta unidade podem ser conferidas no [Catálogo Unificado de Requisitos](8_requisitos.md), no [Histórico de Versões dos Artefatos](../versoes/index.md), no [Cronograma e Entregas](6_cronograma.md), nos [Registros de Validação e Evidências do DoD](registros-dod/index.md) e nas [Atas de Reunião](../reunioes/ata1.md).


---

## Histórico de Versões

| Versão | Data | Descrição da Alteração | Autor(es) | Revisor(es) |
|---|---|---|---|---|
| [1.0](../versoes/v1/11_licoes.md) | 07/09/2026 | Registro inicial das lições aprendidas (Unidade 1). | Gabriel Octacilio | Equipe SIGMA |
| [2.0](../versoes/v2/11_licoes.md) | 12/10/2026 | Correção da Issue #9 e adição das lições aprendidas da Unidade 2. | João Rolim, Pedro Luca | Equipe SIGMA |
| 2.1 | 09/11/2026 | Remoção de referências redundantes após consolidação do Catálogo Unificado ([PR #63](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/63)). | Pedro Luca | Equipe SIGMA |
| **2.2 (Atual)** | 17/11/2026 | Adição das lições aprendidas da Unidade 3. | Equipe SIGMA | Equipe SIGMA |
