# 10. Mínimo Produto Viável (MVP)

O escopo do **Mínimo Produto Viável (MVP)** do sistema **SIGMA** foi estruturado a partir do [Catálogo Unificado de Requisitos](8_requisitos.md), tendo os **Casos de Uso (UC)** como representação oficial das necessidades operacionais da Creche Estação Vida.

Esta página documenta as **regras e critérios de priorização** adotados para definir o recorte do produto, justificando os itens selecionados para a primeira entrega operacional e os itens planejados para versões posteriores. A seção [10.4](#104-incremento-disponivel-e-dependencias) mostra o que desse recorte já pode ser usado, verificado com o sistema em execução, e do que o piloto e a operação dependem.

---

<span id="102-priorizacao-do-backlog-e-mvp"></span>
<span id="criterios-priorizacao"></span>
## 10.1 Critérios e Regras de Priorização do MVP

A seleção dos componentes do MVP baseou-se na ponderação conjunta entre o **Valor de Negócio** (demandado pela creche) e o **Esforço Técnico** (avaliado pela equipe de engenharia), complementada por diretrizes de conformidade regulatória.

### 1. Regra de Valor de Negócio (Cliente e Usuários)

O valor de cada necessidade funcional foi qualificado em reuniões participativas com a diretoria e a secretaria da Creche Estação Vida, aplicando os seguintes parâmetros:

- **Escala de Impacto no Negócio (1 a 4):**
    - **Nível 4 (Crítico):** Resolve o gargalo mais severo da instituição (redução da dependência de fichas em papel, prevenção de perda de dados de crianças, proteção de acesso). Sem este item, o sistema é inoperável.
    - **Nível 3 (Alto):** Agrega eficiência expressiva ao fluxo diário (edição segura de fichas, upload/download de comprovantes em PDF, agilidade de busca).
    - **Nível 2 (Médio):** Funcionalidades de conveniência ou processos secundários (quadro de avisos interno, relatórios complementares).
    - **Nível 1 (Baixo):** Ajustes cosméticos ou demandas dispensáveis na fase inicial.

- **Classificação MoSCoW:**
    - **Must Have (Obrigatório):** Essencial para o ciclo de matrículas e gestão escolar básica. Compõe o núcleo do MVP.
    - **Should Have (Importante):** Requisitos altamente recomendados, mantidos no MVP quando não comprometem o cronograma principal.
    - **Could Have (Desejável):** Recursos agregadores de conveniência, incorporados apenas mediante folga técnica.
    - **Won't Have (Pós-MVP):** Funcionalidades explicitamente acordadas com o cliente como escopo futuro.

---

### 2. Regra de Esforço Técnico e Capacidade de Engenharia

O esforço para concretização de cada requisito foi estimado pela equipe técnica considerando três dimensões (escala 1 a 4):

1. **Esforço de Desenvolvimento ($E$):** Volume estimado de horas de codificação e escrita de testes.
2. **Complexidade Algorítmica e de Integração ($C$):** Grau de incerteza da lógica de negócio, persistência de arquivos sensíveis e relacionamentos de dados.
3. **Lacuna de Competência da Equipe ($L$):** Necessidade de curva de aprendizado nas tecnologias e ferramentas empregadas.

O **Esforço Consolidado** resulta da média ponderada dessas dimensões, servindo de base para o cálculo de custo-benefício.

---

### 3. Relação Custo-Benefício (Valor vs. Esforço)

A priorização do MVP busca maximizar a entrega de valor com a menor complexidade de execução no menor ciclo de tempo:

$$\text{Razão de Prioridade} = \frac{\text{Valor de Negócio Médio}}{\text{Esforço Técnico Consolidado}}$$

Itens com razão $\ge 2.0$ e classificados como *Must Have* receberam prioridade imediata para integrar o MVP. Itens com menor razão ou de caráter acessório foram alocados para o backlog pós-MVP.

#### Resumo do cálculo vigente e exceções (referência: [v2.1](../versoes/v2_1/10_backlog.md#consolidacao-das-avaliacoes))

A tabela completa com os valores individuais de **Valor de Negócio** e **Esforço Técnico Consolidado** por requisito encontra-se registrada na [Consolidação das Avaliações (v2.1)](../versoes/v2_1/10_backlog.md#consolidacao-das-avaliacoes). Aplicando $\text{Razão} = \text{Valor} / \text{Esforço}$ sobre aqueles valores:

- **No MVP com razão $\ge 2{,}0$:** `RF05` ($4 / 1{,}3 = 3{,}08$), `RF06` e `RF07` ($4 / 1{,}6 = 2{,}50$), `RF13` ($4 / 1{,}3 = 3{,}08$), `RF14` ($4 / 1{,}6 = 2{,}50$), `RF15` ($3 / 1{,}3 = 2{,}31$), `RF18`, `RF21`, `RF22` e `RF24` ($4 / 1{,}0 = 4{,}00$), além de `RF23` ($3 / 1{,}0 = 3{,}00$, consolidado posteriormente na `RN15`).
- **Exceções incluídas no MVP com razão $< 2{,}0$ (dependência e valor para a jornada):** `RF08` ($4 / 2{,}6 = 1{,}54$), `RF09` ($4 / 2{,}6 = 1{,}54$), `RF10` ($3 / 2{,}6 = 1{,}15$), `RF16` ($3 / 2{,}3 = 1{,}30$) e `RF17` ($3 / 2{,}0 = 1{,}50$) ficaram abaixo do limiar por exigirem maior esforço técnico e integração de fichas/PDFs, mas foram mantidos no MVP por serem *Must Have* e indispensáveis ao ciclo de matrícula.
- **Exceções adiadas para Pós-MVP com razão $\ge 2{,}0$ (acordo de escopo):** `RF11`, `RF12` e `RF19` atingiram razão $2{,}00$ ($2 / 1{,}0$) pelo baixo esforço estimado, mas foram adiados para o Pós-MVP (*Won't Have*) na validação de 06/10/2026 por não serem essenciais à operação inicial de 2026. Já `RF01`–`RF04` ($2 / 2{,}0 = 1{,}00$) e `RF20` ($2 / 1{,}3 = 1{,}54$) ficaram abaixo do limiar e permanecem no Pós-MVP.

---

### 4. Requisitos Não Funcionais Transversais Obrigatórios

Diferente das capacidades funcionais que foram modularizadas em casos de uso, certos requisitos não funcionais constituem **condições de conformidade transversal indispensável** em todos os fluxos do MVP:

- **Proteção e Privacidade de Dados (LGPD):** Obrigação legal absoluta no manuseio de dados de menores e responsáveis vulneráveis.
- **Segurança de Acesso e Autenticação:** Restrição de acessos não autenticados aos registros da creche. Essa restrição é uma das medidas do conjunto descrito em [2.1 da Solução Proposta](2_solucao.md#21-objetivo-geral-do-produto) e, isoladamente, não demonstra que todas as necessidades de privacidade e proteção dos dados estejam atendidas.

---

## 10.2 Integração com o Catálogo Unificado

A indicação individual do recorte de cada Caso de Uso no MVP está consolidada diretamente nos cards do **[Catálogo Unificado de Requisitos](8_requisitos.md)**, identificada visualmente por badges de status e acessível através do filtro de MVP da página.

Para consultar a especificação completa, capacidades funcionais, requisitos de qualidade e regras de negócio de cada item, utilize os modais interativos e as opções de filtragem disponíveis no catálogo unificado. Nos casos de uso com recorte parcial (**UC04** e **UC06**), o catálogo identifica explicitamente os requisitos de Pós-MVP.

### 10.2.1 Ordem de execução, recorte por fluxos e relação com issues

A tabela abaixo explicita a separação entre fluxos do **MVP** e do **Pós-MVP**, a ordem de dependência técnica adotada na Construção e a relação com as issues de implementação abertas durante o ciclo (especialmente `#100`–`#103` e `#108`–`#110`, criadas em 24/11 e já encerradas nas Iterações 8 e 9). A situação detalhada de DoD de cada item é acompanhada em [4.5.2](4_estrategias.md#452-situacao-de-cada-caso-de-uso-do-mvp-29112026).

| Ordem | Caso de Uso / Recorte | Fluxos e RFs no MVP | Fluxos e RFs Pós-MVP | Dependências | Issues relacionadas e estado (29/11/2026) |
|---|---|---|---|---|---|
| 1 | [UC01 — Gerenciar Autenticação](casos-uso/uc01.md) | `FP01`, `FA01`, `FA02`, `FE01`–`FE05` (`RF06`, `RF07`) | Nenhum | Base do sistema | **Implementada** (Iteração 6; `PR #55`, `PR #60`). |
| 2 | [UC02 — Gerenciar Usuários Administrativos](casos-uso/uc02.md) | `FP01`, `FA01`–`FA03`, `FE01`–`FE06` (`RF05`) | Nenhum | `UC01` | **Implementada** (Iteração 6; `PR #61`, `PR #60`). |
| 3 | [UC06 — Gerenciar Estrutura Escolar](casos-uso/uc06.md) *(Parcial)* | `FP01` (`RF18` — Etapa) e `FP02` (`RF24` — Turma já vinculada à etapa) | `FA03`/`FA04` (`RF20` — vínculo separado; `RF19` — inativação) | `UC01` | **Implementada** no recorte MVP (Iteração 6; `PR #57`, `PR #60`). |
| 4 | [UC04 — Gerenciar Fichas de Matrícula](casos-uso/uc04.md) *(Parcial)* | `FP01` (card no estado `"Pendente"` e fichas), `FA01` (edição), `FA04` (histórico), `FA05` (`RF08`–`RF10`, `RF17`) | `FA02`/`FA03`/`FE03` (`RF11` — inativar; `RF12` — reativar) | `UC01`, `UC06` (etapa) | **Implementada** (Iterações 8 e 9): `#101` (novo aluno), `#102` (visão geral do card), `#103` (histórico front), `#107` (termo), `#108` (card/ativação back), `#109` (histórico back), `#110` (integração fichas front) — todas encerradas. Na `developer`, o histórico de edições não funciona pela tela (422 por divergência de contrato); a correção está no PR #145, aberto ([10.4.3](#1043-jornada-no-incremento-atual-29112026)). |
| 5 | [UC05 — Gerenciar Documentos Digitais](casos-uso/uc05.md) | `FP01` (`RF14` — anexar), `FA01` (`RF15` — substituir), `FA02` (`RF16` — baixar PDF) | Exclusão de documentos não integra o escopo | `UC04` | **Implementada no backend** após code freeze (Iteração 9; `#138`, `#141`, `PR #142`, `PR #149`). A tela ainda não envia os arquivos ao backend real; a correção está no PR #145, aberto ([10.4.3](#1043-jornada-no-incremento-atual-29112026)). Decisão de retenção de `RF15` pendente com a creche. |
| 6 | [UC07 — Alocar Alunos](casos-uso/uc07.md) | `FP01`, `FA01`, `FA02`, `FE01`–`FE06` (`RF13`, `RF21`, `RF22`) | Nenhum | `UC04`, `UC06` | **Implementada no backend** (`PR #148`, 28/11); modal no front (`PR #71`) com **integração pendente** (`turmaId` × `id_turma`), confirmada em 29/11 (422); a correção está no PR #145, aberto ([10.4.3](#1043-jornada-no-incremento-atual-29112026)). |
| 7 | [UC08 — Consultar Registros (Busca)](casos-uso/uc08.md) | `FP01`, `FA01`, `FE01`–`FE03` (`RF21`, `RF22`) | Nenhum | `UC04`, `UC06` | **Implementada; integração parcial**: `#100` (lista e busca front, encerrada; `PR #129`) e busca no backend (`PR #148`). A verificação de 29/11 confirmou divergências no link "Abrir card", na data de nascimento, no total de cards, no filtro por turma (`turmaId` × `id_turma`) e no tamanho da página; o PR #145, aberto, corrige todas, exceto o total ([10.4.3](#1043-jornada-no-incremento-atual-29112026)). |
| — | [UC03 — Gerenciar Quadro de Avisos](casos-uso/uc03.md) | Nenhum | `FP01`–`FP04` (`RF01`–`RF04`) | `UC01`, `UC02` | **Pós-MVP** (decisão de 06/10/2026). |

---

## 10.3 Validação do MVP com o Stakeholder

A composição e os critérios do MVP foram formalmente apresentados e validados com **Cirlene Sena**, diretora e coordenadora da **Creche Estação Vida** (stakeholder principal):

- **Aprovação do Recorte:** A coordenadora confirmou que os 7 Casos de Uso selecionados (UC01, UC02, UC04, UC05, UC06, UC07 e UC08) atendem plenamente ao objetivo de *mínimo produto indispensável para operação*, cobrindo o ciclo crítico de matrículas das fichas de 2026 e reduzindo o uso de papel nesse ciclo.
- **Adiamento Consciente:** Foi acordado entre cliente e equipe técnica o adiamento do mural de avisos (UC03) e das operações complexas de inativação/reativação (RF11, RF12, RF19, RF20) para o ciclo pós-MVP.
- **Papel físico durante o piloto e a transição:** O MVP não dispensa o papel. Fichas anteriores a 2026 e fichas de 2026 não migradas continuam físicas; no piloto (5 fichas, até 01/12/2026), os originais físicos permanecem arquivados para conferência; a substituição gradual do papel está prevista para 2027. Detalhes em [2.6 da Solução Proposta](2_solucao.md#26-viabilidade-da-proposta).
- **Exclusão de documentos:** Não faz parte do MVP. O UC05 cobre anexar, substituir e baixar documentos; uma eventual exclusão exigiria novo requisito, com perfil autorizado, confirmação e regra de preservação das informações (ver nota de CP5 em [2.3](2_solucao.md#23-caracteristicas-de-produto)).
- **Evidências:** Os registros detalhados da validação estão disponíveis na seção [Atas de Reunião - Unidade 2](../reunioes/ata1.md).

---

## 10.4 Incremento Disponível e Dependências

As seções anteriores definem o que o MVP deve conter e, na [10.2.1](#1021-ordem-de-execucao-recorte-por-fluxos-e-relacao-com-issues), a ordem de execução e as issues de cada caso de uso. Esta seção mostra o que dele pode ser usado de fato em dois momentos: na entrega da Unidade 3 (16/11/2026) e na base de código atual (29/11/2026). O [cronograma](6_cronograma.md) registra o planejamento, e a existência de um PR ou de uma tela não mostra que o fluxo funciona. Por isso, o sistema foi executado e cada passo da jornada foi registrado com a resposta do backend.

**Como a verificação foi feita (29/11/2026):**

- **Código:** branch `developer` em dois commits:
    - `8082ea1`: merge do [PR #78](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/78) em 16/11, último commit antes da entrega da Unidade 3;
    - `851d73e`: merge do [PR #153](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/153) em 29/11.
- **Ambiente:**
    - PostgreSQL 16, backend e frontend executados localmente com a configuração do `docker-compose.yml`: o frontend chama o backend por `/api/backend`, sem mock.
    - No código de 16/11, o frontend também foi executado no modo de desenvolvimento daquela data, que usava o mock.
- **Dados:** fictícios, criados durante a própria verificação: a aluna "Ana Beatriz de Souza", a responsável e CPFs de teste. Nenhum dado real da creche foi usado.
- **Execução:**
    - A jornada foi percorrida no navegador por um roteiro automatizado (Playwright), que registrou cada requisição e o status HTTP da resposta.
    - Os status citados abaixo são os dessa execução.
    - Quando um passo foi conferido direto na API, sem passar pela tela, a tabela informa.

### 10.4.1 Resultados de verificação

Esta seção usa quatro tipos de resultado. Cada um comprova uma coisa diferente, e nenhum substitui os outros:

| Resultado | O que comprova | O que não comprova |
|---|---|---|
| Testes automatizados | Regras e rotas do backend funcionam isoladamente (Pytest, com banco em memória). | Que a tela chama a rota com os nomes e formatos que a rota espera. |
| Demonstração técnica | O fluxo funciona de ponta a ponta, com tela e backend juntos, no ambiente da equipe e com dados fictícios. | Que o fluxo atende à creche e que o ambiente está pronto para dados reais. |
| Validação com a cliente | A representante usou o sistema e registrou se ele atende (homologação e aceite). | Que existem hospedagem, backup e suporte para operar. |
| Liberação para operação | O sistema está hospedado, com segurança, backup e suporte definidos, e foi aceito para uso com dados reais. | — |

### 10.4.2 Incremento na entrega da Unidade 3 (16/11/2026)

Em 16/11, o backend tinha só as rotas de autenticação, usuários, etapas e turmas. As telas de alunos, card, termos, fichas e vínculo com turma já existiam ([PR #71](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/71) e [PR #78](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/78)), mas funcionavam sobre o **mock**: rotas do próprio frontend com dados fictícios guardados em memória, que se perdem quando o servidor reinicia. O modo de desenvolvimento (`npm run dev`) usava o mock por padrão.

| Passo da jornada | Caso de uso | Com o backend real (configuração do Docker) | No modo de desenvolvimento (mock) |
|---|---|---|---|
| Autenticação | [UC01](casos-uso/uc01.md) | **Falha**: o login responde 503 ("Não foi possível conectar ao servidor") para qualquer usuário. | Entrada com usuários fictícios. |
| Cadastro de usuários | [UC02](casos-uso/uc02.md) | Inacessível, porque depende do login. | Telas com dados fictícios. |
| Cadastro de estrutura escolar | [UC06](casos-uso/uc06.md) | Inacessível, porque depende do login. | Telas com dados fictícios. |
| Criação do card | [UC04](casos-uso/uc04.md) | Sem rota no backend. | Cadastro gravado no mock. |
| Fichas e termos | [UC04](casos-uso/uc04.md) | Sem rota no backend. | Os três termos são gravados no mock. O requerimento e a ficha socioeconômica têm só o formulário: "Salvar" volta ao card sem gravar. |
| Histórico de edições | [UC04](casos-uso/uc04.md) | Sem rota no backend. | Aba "Em construção". |
| Associação à turma | [UC07](casos-uso/uc07.md) | Sem rota no backend. | Modal de vínculo com turmas fictícias. |
| Consulta | [UC08](casos-uso/uc08.md) | Sem rota no backend. | Lista com 10 alunos fictícios. |
| Documentos digitais | [UC05](casos-uso/uc05.md) | Sem rota no backend. | Aba "Em construção". |

**Por que o login falhava com o backend real:**

- O [PR #69](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/69) (15/11) criou a entidade `PessoaAutorizada`, mas não a registrou em `app/models/__init__.py`.
- Com isso, a primeira consulta ao banco falha ao montar os mapeamentos do SQLAlchemy. A rota de login trata essa falha como banco indisponível e responde 503.
- A integração funcionava antes desse PR. No commit do [PR #65](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/65) (12/11), o login e os cadastros de usuário, etapa e turma respondem com sucesso, na mesma verificação.
- O registro da entidade entrou com o [PR #93](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/93), em 20/11. Desde então, o login com o backend real funciona.

**Conclusão para 16/11:**

- O incremento demonstrável era a navegação pelas telas com dados fictícios. Nenhum passo da jornada funcionava com o backend real.
- Nas [situações do DoD](9_dor_dod.md#situacoes-utilizadas-no-acompanhamento-das-iteracoes):
    - UC04, UC07 e UC08 estavam em **interface iniciada**;
    - UC05 estava em **estrutura criada**: tabelas no banco e aba "Em construção";
    - UC01, UC02 e UC06 tinham backend e telas implementados, com a integração interrompida de 15/11 a 20/11.
- O [vídeo da apresentação](../videos/entrega-videos.md#unidade-3) mostra o que foi apresentado naquela data. Esta tabela mostra o que o código da mesma data permite executar.

### 10.4.3 Jornada no incremento atual (29/11/2026)

O Docker chama o backend real desde 12/11 ([PR #65](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/65)), e o modo de desenvolvimento também, desde 27/11. O mock continua no código, mas não é usado. A jornada abaixo foi executada no commit `851d73e`: os passos 1 a 3 usam o administrador, e os demais, a secretária criada no passo 2.

| # | Passo | Caso de uso | Na tela | Resposta do backend | Resultado |
|---|---|---|---|---|---|
| 1 | Login do administrador | UC01 | E-mail e senha | `POST /auth/login` 200 | Funciona |
| 2 | Cadastro da secretária | UC02 | "+ Novo usuário" | `POST /usuarios` 201 | Funciona. Na API, sem sessão as rotas respondem 401, e a secretária recebe 403 na lista de usuários. |
| 3 | Cadastro de etapa e turma | UC06 | "+ Nova etapa" e "+ Nova turma" | `POST /etapas` 201 e `POST /turmas` 201 | Funciona |
| 4 | Criação do card | UC04 | "+ Novo aluno", "Criar card" | `POST /alunos` 201 | Funciona. O card abre como "Pendente" ([RN03](8_requisitos.md#rn03)). |
| 5 | Preenchimento das cinco fichas | UC04 | "Salvar ficha" em cada aba | `PUT /matriculas/{id}/...` 200 nas cinco fichas | Funciona ([Figura 1](#figuras-da-verificacao)). Campos obrigatórios em falta voltam com 422, e a tela lista quais são. |
| 6 | Exportação das fichas em PDF | UC04 | "Baixar PDF" e "Exportar PDF" | `GET .../pdf` 200 nas cinco fichas | Funciona. Os PDFs saem com os dados digitados. |
| 7 | Histórico de edições | UC04 (RF17) | Aba "Histórico" | `GET /alunos/{id}/historico` **422** | **Não funciona.** Veja abaixo. |
| 8 | Associação à turma | [UC07](casos-uso/uc07.md) | "Vincular à turma" | `PATCH /alunos/{id}/turma` **422** | **Não funciona.** Veja abaixo. |
| 9 | Consulta e busca | [UC08](casos-uso/uc08.md) | Lista de alunos, busca e filtros | `GET /alunos` 200 | **Parcial.** Veja abaixo. |
| 10 | Documentos digitais | [UC05](casos-uso/uc05.md) | Aba "Documentos" | Nenhuma chamada | **Não funciona.** Veja abaixo. |

**Passos que não funcionam pela tela** (na `developer`; as correções estão no [PR #145](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/145), ainda aberto; ver [Correções em andamento](#correcoes-em-andamento-no-pr-145)):

- **Histórico de edições (passo 7):**
    - **Causa:** a tela envia `periodo=30_DIAS` ou `TODO`, `pagina` e `tamanhoPagina`. A rota espera `30d` ou `todos`, `page` e `page_size`.
    - **Backend:** o backend registra as alterações. Na API, a consulta com `periodo=todos` devolveu as 18 alterações feitas nos passos 4 e 5.
- **Associação à turma (passo 8):**
    - **Causa:** a tela envia `{"turmaId": ...}`, e a rota exige `{"id_turma": ...}` e recusa campos extras. A tela mostra "Field required".
    - **Backend:** com o corpo correto, enviado direto à API, o vínculo responde 200 e o card passa a "Ativo".
- **Consulta e busca (passo 9):**
    - **Funcionam:** a busca por nome e o filtro de status.
    - **Não funcionam:**
        - o link "Abrir card" leva a `/alunos/undefined/requerimento`, porque a rota devolve `id_aluno` e a tela lê `id`;
        - a data de nascimento aparece como "—", porque a rota devolve `data_nasc` e a tela lê `dataNascimento`;
        - o total de cards no cabeçalho não aparece (`total_cadastrados` × `totalCadastrados`);
        - o filtro por turma é ignorado (`turmaId` × `id_turma`);
        - o tamanho da página é ignorado (`tamanhoPagina` × `tamanho`).
- **Documentos digitais (passo 10):**
    - **Causa:** o serviço de documentos do frontend ([PR #142](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/142)) bloqueia as chamadas quando o backend real está em uso e mostra "Os documentos digitais ainda não estão disponíveis no backend".
    - **Backend:** as rotas de anexar, substituir e baixar funcionam e foram testadas pela API ([PR #149](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/149) e [PR #153](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/153)).

**Consequência:** a jornada completa ainda não pode ser feita só pela interface.

- Sem o vínculo com a turma, nenhum card chega a "Ativo" (RN03).
- Sem o link da lista, um card só é reaberto digitando o endereço.
- Os documentos digitalizados, necessários ao piloto, não podem ser anexados.

**Outros defeitos observados:**

- As mensagens de erro do frontend aparecem com acentos corrompidos, como "Campos obrigatÃ³rios nÃ£o preenchidos".
- Na ficha socioeconômica, a situação da moradia aparece preenchida com "Próprio", mas segue vazia ao salvar até ser escolhida de novo.

| Caso de uso | 16/11/2026 (entrega da Unidade 3) | 29/11/2026 |
|---|---|---|
| UC01, UC02 e UC06 | Backend e telas implementados; integração interrompida (login 503). | Integração demonstrada. |
| UC04 | Interface iniciada (mock). | Card, fichas e PDFs com integração demonstrada; histórico sem integração. |
| UC05 | Estrutura criada. | Backend implementado; a tela não envia os arquivos. |
| UC07 | Interface iniciada (mock). | Backend implementado; a tela não vincula. |
| UC08 | Interface iniciada (mock). | Busca por nome e filtro de status com integração demonstrada; demais itens da lista sem integração. |

Esta demonstração registra uma execução feita pela equipe; ela não é um teste repetível guardado no repositório. Por isso, nenhum caso de uso passa à situação "integrada e verificada" do DoD.

<span id="figuras-da-verificacao"></span>
??? note "Figuras da verificação (dados fictícios)"

    <figure markdown="span">
      [![Card com as cinco fichas preenchidas e a situação Pendente](../assets/mvp-incremento/mvp-29-11-card-fichas.png){ loading=lazy }](../assets/mvp-incremento/mvp-29-11-card-fichas.png){ target=_blank }
      <figcaption>Figura 1 – 29/11: card com as cinco fichas preenchidas pela tela; sem turma, o card continua "Pendente" (passos 4 e 5)</figcaption>
    </figure>

    <figure markdown="span">
      [![Modal de vínculo com a mensagem Field required](../assets/mvp-incremento/mvp-29-11-vinculo-422.png){ loading=lazy }](../assets/mvp-incremento/mvp-29-11-vinculo-422.png){ target=_blank }
      <figcaption>Figura 2 – 29/11: vínculo com a turma recusado pelo backend (passo 8)</figcaption>
    </figure>

    <figure markdown="span">
      [![Aba Histórico com erro de período](../assets/mvp-incremento/mvp-29-11-historico-422.png){ loading=lazy }](../assets/mvp-incremento/mvp-29-11-historico-422.png){ target=_blank }
      <figcaption>Figura 3 – 29/11: histórico de edições recusado pelo backend (passo 7)</figcaption>
    </figure>

    <figure markdown="span">
      [![Aba Documentos com a mensagem de indisponibilidade](../assets/mvp-incremento/mvp-29-11-documentos.png){ loading=lazy }](../assets/mvp-incremento/mvp-29-11-documentos.png){ target=_blank }
      <figcaption>Figura 4 – 29/11: aba de documentos bloqueada pelo frontend (passo 10)</figcaption>
    </figure>

    <figure markdown="span">
      [![Tela de login com a mensagem de servidor indisponível](../assets/mvp-incremento/mvp-16-11-login-503.png){ loading=lazy }](../assets/mvp-incremento/mvp-16-11-login-503.png){ target=_blank }
      <figcaption>Figura 5 – Código de 16/11 com o backend real: o login responde 503</figcaption>
    </figure>

#### Correções em andamento no PR #145

O [PR #145](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/145) (Bryan, aberto) recebeu em 29/11 a integração restante entre frontend e backend. A mesma jornada foi repetida no último commit do PR (`0d81384`, 29/11, que já inclui a `developer`). Os passos 1 a 6 continuam funcionando; nos demais:

| Passo | Na `developer` (`851d73e`) | No PR #145 (`0d81384`) |
|---|---|---|
| 7. Histórico de edições | 422 | Funciona (`GET /alunos/{id}/historico?periodo=30d` 200). |
| 8. Associação à turma | 422 | Funciona (`PATCH /alunos/{id}/turma` 200). Com as cinco fichas, o card passa a "Ativo" pela tela. |
| 9. Consulta e busca | Parcial | O link "Abrir card", a data de nascimento, o filtro por turma e o tamanho da página funcionam. O total de cards no cabeçalho continua sem aparecer, e a busca deixa de achar termos com letra maiúscula ("Ana" não encontra "Ana Beatriz de Souza"; "ana" encontra). |
| 10. Documentos digitais | Bloqueado na tela | Anexar (`POST` 201) e baixar (`GET` 200) funcionam. |

Com o PR, a jornada completa passa a ser possível pela interface. Antes de integrá-lo, ainda é preciso resolver:

- **Migrações:**
    - Há duas pontas no Alembic, `a7c2e9d4f1b3` (PR #153) e `c2e5a7b9d1f3` (PR #145), as duas criadas a partir de `d8e9f0a1b2c3`.
    - O `alembic upgrade head`, que o Docker executa ao subir, falha com "Multiple head revisions", e o backend não inicia. A verificação acima usou `alembic upgrade heads`.
- **Troca da própria senha:**
    - `SenhaAtualIncorretaError` ficou definida duas vezes em `app/core/exceptions.py`, e vale a segunda, que responde 401. Como o frontend trata todo 401 como sessão encerrada, quem erra a senha atual volta para a tela de login.
    - A mesma operação ganhou dois tipos de auditoria (`ALTERACAO_SENHA` e `REDEFINICAO_SENHA`).
- **Busca:** a comparação converte o nome para minúsculas, mas não o termo digitado. Os testes usam SQLite, que segue outro caminho do código, e não detectam o erro.
- **Testes:** 691 passam e 2 falham (`test_inativar_card_aluno_marca_status_e_registra_historico` e `test_senha_atual_incorreta_retorna_400_com_codigo_e_nao_altera`).
- **Outros:** continuam os defeitos das mensagens com acentos corrompidos, da situação da moradia e do total de cards. O PR também inclui o arquivo `docker_build.log`, gerado no build.

### 10.4.4 Verificações realizadas e pendentes

| Verificação | Situação em 29/11/2026 | Referência |
|---|---|---|
| Testes automatizados do backend | 683 testes passam no commit `851d73e`. | Pytest, executado em 29/11 |
| Testes automatizados do frontend | Não existem. | — |
| Demonstração técnica da jornada | Realizada em 29/11 na `developer`: os passos 1 a 6 funcionam, o 9 funciona em parte e os passos 7, 8 e 10 não funcionam. Repetida no PR #145, aberto: com ele, todos os passos funcionam, exceto o total de cards e a busca com letra maiúscula. | [10.4.3](#1043-jornada-no-incremento-atual-29112026) |
| Testes de integração e de regressão registrados (DoD) | Sem registro. | [4.5.3](4_estrategias.md#453-registro-das-etapas-do-ciclo) |
| Validação com a cliente | O recorte do MVP (06/10) e os protótipos (04/11) foram analisados com a representante. O sistema implementado ainda não foi avaliado por ela. | [10.3](#103-validacao-do-mvp-com-o-stakeholder); [Protótipos e validação](casos-uso/index.md#prototipos-e-validacao) |
| Homologação e aceite | Não iniciados. Estão previstos para a Iteração 9, até 01/12. | [6. Cronograma](6_cronograma.md) |
| Liberação para operação | Não ocorreu. Depende das condições de 10.4.5. | — |

### 10.4.5 Piloto de cinco fichas e operação em 2027

O [2.6 da Solução Proposta](2_solucao.md#26-viabilidade-da-proposta) prevê dois usos com dados reais:

- **Piloto (até 01/12/2026):** 5 fichas digitalizadas e digitadas no sistema; os originais em papel ficam arquivados para a conferência.
- **Operação em larga escala (1º semestre de 2027):** começa com as novas turmas.

Mesmo o piloto guarda dados reais de crianças, por isso as condições de segurança valem para os dois.

| Capacidade ou condição | Piloto (5 fichas) | Operação em 2027 | Situação em 29/11/2026 |
|---|---|---|---|
| Funcionalidades | Pela interface: login, card, cinco fichas, vínculo com a turma (para o card ficar "Ativo"), anexo dos documentos digitalizados e reabertura do card pela lista. | Todo o MVP pela interface. Inclui o histórico de edições (RF17), que mostra quem alterou cada ficha quando várias pessoas a editam. | Na `developer`, vínculo, documentos e histórico não funcionam pela tela, e o link da lista está quebrado ([10.4.3](#1043-jornada-no-incremento-atual-29112026)). O PR #145, aberto, corrige esses pontos, mas ainda não pode ser integrado ([Correções em andamento](#correcoes-em-andamento-no-pr-145)). |
| Ambiente | Servidor acessível às secretárias, com os cuidados de produção, porque recebe dados reais. | Hospedagem definitiva em nuvem (estimativa de US$ 5/mês e 20 GB), paga pela creche. | Não há registro da escolha da hospedagem, prevista para a Iteração 8, nem de ambiente provisionado. O sistema só roda localmente ou pelo Docker. |
| Segurança | <ul><li>HTTPS.</li><li>Chave JWT, senha do banco e senha do administrador próprias do ambiente.</li><li>`DEBUG` desligado.</li><li>Banco sem acesso externo.</li><li>Contas só para quem participa do piloto.</li></ul> | As mesmas medidas, mais revisão periódica das contas (inativar quem sai da creche) e atualização das dependências. | <ul><li>**Já existe:** senhas com Bcrypt, sessão por JWT e perfis de acesso (401 sem sessão e 403 para a secretária na lista de usuários, conferidos na API), além do bloqueio após 5 tentativas e da expiração da sessão, com testes automatizados.</li><li>**Falta:** o HTTPS, que depende da hospedagem.</li><li>**A ajustar:** o `docker-compose.yml` publica a porta 5432 do banco, e o `docker-compose.prod.yml` só desliga o `DEBUG`.</li></ul> |
| Backup | Cópia do banco e dos arquivos de documentos (volume `documentos_data`) antes e depois da digitação, com uma restauração testada. Os originais em papel continuam arquivados. | Rotina diária automática, conforme a decisão da [4.4](4_estrategias.md#44-decisoes-de-arquitetura-seguranca-e-riscos), com cópia guardada fora do servidor e restauração testada periodicamente. | Não há rotina de backup no repositório. Os volumes do Docker mantêm os dados quando o container é recriado, mas não são cópias de segurança. Nenhuma restauração foi testada. |
| Suporte e manutenção | A equipe acompanha o piloto e corrige problemas até o fim da disciplina. As secretárias sabem a quem reportar. | Uma pessoa ou equipe assume correções, atualizações e suporte depois da disciplina. | O responsável pela manutenção **não está definido** ([2.6](2_solucao.md#26-viabilidade-da-proposta)). A documentação técnica está no README do repositório. |
| Validação e treinamento | As secretárias conferem as 5 fichas digitadas com os originais, e a conferência é registrada. | Homologação com aceite registrado e treinamento das usuárias. | Nenhuma conferência, homologação ou treinamento registrado. |

**Dependências para o piloto**, na ordem em que uma depende da outra:

1. Concluir o [PR #145](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/145), que corrige na interface o histórico, o vínculo com a turma, a lista de alunos e os documentos. Antes, é preciso resolver as duas pontas de migração, a resposta 401 da troca de senha, a busca com maiúsculas e os testes que falham. Depois de integrá-lo à `developer`, repetir a jornada da 10.4.3.
2. Provisionar o ambiente hospedado com a configuração de produção: HTTPS, segredos próprios e banco sem porta exposta.
3. Criar a cópia de segurança do banco e dos documentos e testar a restauração.
4. Combinar com a creche quem dá suporte durante o piloto e quem assume a manutenção depois.
5. Digitar as 5 fichas, conferi-las com as secretárias e registrar a homologação.

Em 29/11, nenhum desses itens está concluído, e o prazo do piloto é 01/12. A reavaliação do tempo de integração e homologação é tratada na Issue #125. As pendências correspondentes estão em [4.5](4_estrategias.md#pendencias-identificadas).

---

## Histórico de Versões

| Versão | Data | Descrição da Alteração | Autor(es) | Revisor(es) |
|---|---|---|---|---|
| [2.0](../versoes/v2/10_backlog.md) | 12/10/2026 | Backlog V1.1, priorização MoSCoW e definição inicial do MVP (Unidade 2). | Gabriel Octacilio | Equipe SIGMA |
| [2.1](../versoes/v2_1/10_backlog.md) | 07/11/2026 | Reestruturação do backlog e correção dos cálculos de priorização (Issues #31 e #32). | Pedro Luca | Gabriel Octacilio |
| [2.2](../versoes/v2_2/10_backlog.md) | 09/11/2026 | Conversão para critérios do MVP integrados ao Catálogo Unificado ([PR #63](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/63)). | Pedro Luca | Equipe SIGMA |
| [2.3](../versoes/v3_4/10_backlog_v2_3.md) | 26/11/2026 | Correção da revisão da Visão: recorte do MVP não "dispensa" papel físico, exclusão de documentos fora do escopo e segurança apresentada como conjunto de medidas. | Equipe SIGMA | A definir |
| [2.4](../versoes/v3_4/10_backlog.md) | 29/11/2026 | Explicitados os cálculos de prioridade (`Valor / Esforço`, limiar `2,0`) e suas exceções, além da ordem de execução, recorte por fluxos de `UC04`/`UC06` e relação com as issues `#100`–`#103`, `#108`–`#110` e `#138`–`#141` (Issue #123). | Equipe SIGMA | A definir |
| **2.5 (Atual)** | 29/11/2026 | Nova seção 10.4: incremento disponível na entrega da Unidade 3 (16/11) e na base atual (29/11), verificado com o sistema em execução; tipos de verificação; condições do piloto de cinco fichas e da operação em 2027 e dependências do piloto; resultado da mesma jornada no PR #145, aberto; situação dos casos de uso da 10.2.1 alinhada a esse resultado (Issue #124). | Lucas Peixoto | A definir |
