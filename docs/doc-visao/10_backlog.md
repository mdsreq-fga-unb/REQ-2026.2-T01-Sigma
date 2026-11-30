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

1. **Esforço de Desenvolvimento (`E`):** Volume estimado de horas de codificação e escrita de testes.
2. **Complexidade Algorítmica e de Integração (`C`):** Grau de incerteza da lógica de negócio, persistência de arquivos sensíveis e relacionamentos de dados.
3. **Lacuna de Competência da Equipe (`L`):** Necessidade de curva de aprendizado nas tecnologias e ferramentas empregadas.

O **Esforço Consolidado** resulta da média ponderada dessas dimensões, servindo de base para o cálculo de custo-benefício.

---

### 3. Relação Custo-Benefício (Valor vs. Esforço)

A priorização do MVP busca maximizar a entrega de valor com a menor complexidade de execução no menor ciclo de tempo:

> **Razão de Prioridade = Valor de Negócio Médio / Esforço Técnico Consolidado**

Itens com razão **≥ 2,0** e classificados como *Must Have* receberam prioridade imediata para integrar o MVP. Itens com menor razão ou de caráter acessório foram alocados para o backlog pós-MVP.

#### Resumo do cálculo vigente e exceções (referência: [v2.1](../versoes/v2_1/10_backlog.md#consolidacao-das-avaliacoes))

A tabela completa com os valores individuais de **Valor de Negócio** e **Esforço Técnico Consolidado** por requisito encontra-se registrada na [Consolidação das Avaliações (v2.1)](../versoes/v2_1/10_backlog.md#consolidacao-das-avaliacoes). Aplicando `Razão = Valor / Esforço` sobre aqueles valores:

- **No MVP com razão ≥ 2,0:** `RF05` (4 / 1,3 = 3,08), `RF06` e `RF07` (4 / 1,6 = 2,50), `RF13` (4 / 1,3 = 3,08), `RF14` (4 / 1,6 = 2,50), `RF15` (3 / 1,3 = 2,31), `RF18`, `RF21`, `RF22` e `RF24` (4 / 1,0 = 4,00), além de `RF23` (3 / 1,0 = 3,00, consolidado posteriormente na `RN15`).
- **Exceções incluídas no MVP com razão < 2,0 (dependência e valor para a jornada):** `RF08` (4 / 2,6 = 1,54), `RF09` (4 / 2,6 = 1,54), `RF10` (3 / 2,6 = 1,15), `RF16` (3 / 2,3 = 1,30) e `RF17` (3 / 2,0 = 1,50) ficaram abaixo do limiar por exigirem maior esforço técnico e integração de fichas/PDFs, mas foram mantidos no MVP por serem *Must Have* e indispensáveis ao ciclo de matrícula.
- **Exceções adiadas para Pós-MVP com razão ≥ 2,0 (acordo de escopo):** `RF11`, `RF12` e `RF19` atingiram razão 2,00 (2 / 1,0) pelo baixo esforço estimado, mas foram adiados para o Pós-MVP (*Won't Have*) na validação de 06/10/2026 por não serem essenciais à operação inicial de 2026. Já `RF01`–`RF04` (2 / 2,0 = 1,00) e `RF20` (2 / 1,3 = 1,54) ficaram abaixo do limiar e permanecem no Pós-MVP.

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

| Ordem | Caso de Uso / Recorte | Fluxos e RFs no MVP | Fluxos e RFs Pós-MVP | Dependências | Issues relacionadas e estado (30/11/2026) |
|---|---|---|---|---|---|
| 1 | [UC01 — Gerenciar Autenticação](casos-uso/uc01.md) | `FP01`, `FA01`, `FA02`, `FE01`–`FE05` (`RF06`, `RF07`) | Nenhum | Base do sistema | **Implementada** (Iteração 6; `PR #55`, `PR #60`). |
| 2 | [UC02 — Gerenciar Usuários Administrativos](casos-uso/uc02.md) | `FP01`, `FA01`–`FA03`, `FE01`–`FE06` (`RF05`) | Nenhum | `UC01` | **Implementada** (Iteração 6; `PR #61`, `PR #60`). Troca da própria senha integrada na Iteração 9 (`PR #153`, `PR #145`). |
| 3 | [UC06 — Gerenciar Estrutura Escolar](casos-uso/uc06.md) *(Parcial)* | `FP01` (`RF18` — Etapa) e `FP02` (`RF24` — Turma já vinculada à etapa) | `FA03`/`FA04` (`RF20` — vínculo separado; `RF19` — inativação) | `UC01` | **Implementada** no recorte MVP (Iteração 6; `PR #57`, `PR #60`). |
| 4 | [UC04 — Gerenciar Fichas de Matrícula](casos-uso/uc04.md) *(Parcial)* | `FP01` (card no estado `"Pendente"` e fichas), `FA01` (edição), `FA04` (histórico), `FA05` (`RF08`–`RF10`, `RF17`) | `FA02`/`FA03`/`FE03` (`RF11` — inativar; `RF12` — reativar) | `UC01`, `UC06` (etapa) | **Implementada e integrada na `developer`** (Iterações 8 e 9): `#101`–`#103`, `#107`–`#110` (encerradas), padronização de templates (`PR #159`) e ajuste de integração do histórico (`PR #145`, mergeado em 30/11). Resta ajustar o padrão de nome na exportação de PDF (`#136`). |
| 5 | [UC05 — Gerenciar Documentos Digitais](casos-uso/uc05.md) | `FP01` (`RF14` — anexar), `FA01` (`RF15` — substituir), `FA02` (`RF16` — baixar PDF) | Exclusão de documentos não integra o escopo | `UC04` | **Implementada e integrada na `developer`** (Iteração 9; `#138`, `#141`, `PR #142`, `PR #149` e integração no `PR #145`, mergeado em 30/11). Decisão de retenção do arquivo anterior em `RF15` pendente com a creche. |
| 6 | [UC07 — Alocar Alunos](casos-uso/uc07.md) | `FP01`, `FA01`, `FA02`, `FE01`–`FE06` (`RF13`, `RF21`, `RF22`) | Nenhum | `UC04`, `UC06` | **Implementada e integrada na `developer`** (`PR #148`, `PR #71` e ajuste de contrato no `PR #145`, mergeado em 30/11). |
| 7 | [UC08 — Consultar Registros (Busca)](casos-uso/uc08.md) | `FP01`, `FA01`, `FE01`–`FE03` (`RF21`, `RF22`) | Nenhum | `UC04`, `UC06` | **Implementada e integrada na `developer`** (`#100`, `PR #129`, `PR #148`, `PR #153` e `PR #145`, mergeado em 30/11), restando validar em tela o total de cards e a busca sensível a maiúsculas após o merge. |
| — | [UC03 — Gerenciar Quadro de Avisos](casos-uso/uc03.md) | Nenhum | `FP01`–`FP04` (`RF01`–`RF04`) | `UC01`, `UC02` | **Pós-MVP** (decisão de 06/10/2026). |

---

## 10.3 Validação do MVP com o Stakeholder

A composição e os critérios do MVP foram formalmente apresentados e validados com **Cirlene Sena**, diretora e coordenadora da **Creche Estação Vida** (stakeholder principal):

- **Aprovação do Recorte:** A coordenadora confirmou que os 7 Casos de Uso selecionados (UC01, UC02, UC04, UC05, UC06, UC07 e UC08) atendem plenamente ao objetivo de *mínimo produto indispensável para operação*, cobrindo o ciclo crítico de matrículas das fichas de 2026 e reduzindo o uso de papel nesse ciclo.
- **Adiamento Consciente:** Foi acordado entre cliente e equipe técnica o adiamento do mural de avisos (UC03) e das operações complexas de inativação/reativação (RF11, RF12, RF19, RF20) para o ciclo pós-MVP.
- **Papel físico durante o piloto e a transição:** O MVP não dispensa o papel. Fichas anteriores a 2026 e fichas de 2026 não migradas continuam físicas; no piloto (5 fichas, até 01/12/2026), os originais físicos permanecem arquivados para conferência; a substituição gradual do papel está prevista para 2027. Detalhes em [2.6 da Solução Proposta](2_solucao.md#26-viabilidade-da-proposta).
- **Exclusão de documentos:** Não faz parte do MVP. O UC05 cobre anexar, substituir e baixar documentos; uma eventual exclusão exigiria novo requisito, com perfil autorizado, confirmação e regra de preservação das informações (ver nota de CP5 em [2.3](2_solucao.md#23-caracteristicas-de-produto)).
- **Evidências:** Os registros detalhados da validação estão disponíveis na seção [Atas de Reunião](../reunioes/index.md).

---

## 10.4 Incremento Disponível e Dependências

Esta seção apresenta o que do recorte do MVP já está disponível e verificado com o sistema em execução, comparando a entrega da Unidade 3 (16/11/2026) com a base atual da branch `developer` (30/11/2026), além das condições necessárias para o piloto e a operação definitiva.

### 10.4.1 Níveis de verificação adotados

| Nível | O que comprova | O que não comprova |
|---|---|---|
| **Testes automatizados** | Regras de negócio e rotas do backend funcionam isoladamente (Pytest). | Que a interface chama as rotas com os contratos esperados. |
| **Demonstração técnica** | O fluxo funciona de ponta a ponta (frontend + backend) em ambiente da equipe, com dados fictícios. | Atendimento pleno à rotina da creche e prontidão de produção. |
| **Validação com a cliente** | Uso e aceite registrado pela representante da creche (homologação). | Disponibilidade de hospedagem, backup e suporte em produção. |
| **Liberação para operação** | Sistema hospedado com segurança, backup, suporte definidos e aceite para dados reais. | — |

### 10.4.2 Incremento na entrega da Unidade 3 (16/11/2026)

Na entrega da Unidade 3 (`8082ea1`, [PR #78](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/78)), o backend possuía apenas as rotas de autenticação, usuários, etapas e turmas (`UC01`, `UC02` e `UC06`), e uma falha de mapeamento da entidade `PessoaAutorizada` ([PR #69](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/69)) fazia o login retornar `503` com o banco real — problema corrigido em 20/11 no [PR #93](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/93). Naquela data, as demais telas (`UC04`, `UC07` e `UC08`) operavam apenas sobre dados fictícios em memória (*mock*), enquanto `UC05` tinha apenas estrutura de banco e aba *"Em construção"*. O [vídeo da apresentação](../videos/entrega-videos.md#unidade-3) registra a demonstração realizada na data.

<span id="1043-jornada-no-incremento-atual-29112026"></span>
### 10.4.3 Incremento atual na branch `developer` (30/11/2026)

Na verificação de 29/11 (commit `851d73e`, [PR #153](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/153)), já rodavam de ponta a ponta pela interface o login (`UC01`), o cadastro de usuários (`UC02`), etapas e turmas (`UC06`), criação do card, preenchimento das cinco fichas e exportação em PDF (`UC04`). Faltavam integrar o histórico de edições (`UC04`), o vínculo com a turma (`UC07`), o envio de documentos (`UC05`) e ajustes de contrato na lista/busca (`UC08`).

Em **30/11/2026**, essas pendências de integração e ajustes visuais foram integradas à `developer` por meio dos seguintes PRs mergeados:

- **[PR #145](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/145):** Integrou na interface o histórico de edições (`UC04`), a vinculação de alunos à turma (`UC07`), o upload/download de documentos (`UC05`), a página de redefinição de senha (`UC02`) e os ajustes de contrato da listagem/busca (`UC08`), além de resolver os conflitos de migração do Alembic.
- **[PR #158](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/158):** Aplicou ajustes visuais no frontend.
- **[PR #159](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/159):** Padronizou os templates HTML/PDF das cinco fichas no backend.

| Caso de uso | Situação em 16/11 (Unidade 3) | Situação atual na `developer` (30/11) |
|---|---|---|
| `UC01`, `UC02`, `UC06` | Backend e telas criados; integração interrompida (503). | Integrados pela interface (incluindo troca da própria senha). |
| `UC04` | Interface iniciada (*mock*). | Card, fichas, histórico de edições e templates padronizados integrados; pendente apenas o padrão de nome do PDF exportado (`#136`). |
| `UC05` | Estrutura criada no banco. | Anexar, substituir e baixar documentos integrados; pendente a definição da creche sobre retenção do arquivo anterior (`RF15`). |
| `UC07` | Interface iniciada (*mock*). | Alocação de alunos em turmas integrada pela interface (`PR #145`). |
| `UC08` | Interface iniciada (*mock*). | Listagem, busca e filtros integrados; pendente revalidar em tela a contagem total de cards e a busca sem distinção de maiúsculas/minúsculas após o merge. |

> **Observação:** Os detalhes técnicos de commits e logs de requisições dessas entregas estão registrados diretamente nos respectivos Pull Requests no GitHub. Como ainda não há registro formal de suíte de testes de integração automatizados no repositório, os casos de uso permanecem aguardando evidência formal de verificação para atingir a situação *"integrada e verificada"* do DoD.

### 10.4.4 Verificações realizadas e pendentes

| Verificação | Situação (30/11/2026) | Referência |
|---|---|---|
| Testes automatizados do backend | Executados via Pytest nos PRs de backend (`#153`, `#145`). | Repositório (`tests/`) |
| Testes automatizados do frontend | Não implementados. | — |
| Demonstração técnica da jornada | Fluxos principais demonstrados em 29/11 na `developer` e no `PR #145`; pendente repetir a gravação/registro completo após os merges de 30/11 (`#145`, `#158`, `#159`). | [4.5.2](4_estrategias.md#452-situacao-de-cada-caso-de-uso-do-mvp-29112026) |
| Testes de integração e regressão (DoD) | Sem registro formal nos documentos de DoD. | [4.5.3](4_estrategias.md#453-registro-das-etapas-do-ciclo) |
| Validação com a cliente | Recorte do MVP (06/10) e protótipos (04/11) validados; sistema implementado ainda sem homologação formal registrada. | [10.3](#103-validacao-do-mvp-com-o-stakeholder) |
| Liberação para operação | Não iniciada; depende das condições da seção `10.4.5`. | — |

### 10.4.5 Piloto de cinco fichas e operação em 2027

Conforme a [viabilidade da proposta (2.6)](2_solucao.md#26-viabilidade-da-proposta), o uso com dados reais prevê o **piloto com 5 fichas** (com arquivamento dos originais em papel para conferência) e a **operação em larga escala no 1º semestre de 2027**.

| Condição | Piloto (5 fichas) | Operação em 2027 | Situação atual (30/11/2026) |
|---|---|---|---|
| **Funcionalidades** | Login, card, cinco fichas, vínculo com turma, documentos digitais e reabertura pela lista. | Todo o MVP, incluindo histórico de edições (`RF17`). | Fluxos integrados na `developer` após os PRs `#145`, `#158` e `#159`; pendente ajuste do nome do PDF (`#136`) e revalidação pós-merge. |
| **Ambiente** | Servidor acessível às secretárias com configuração de produção. | Hospedagem definitiva em nuvem (estimativa US$ 5/mês, 20 GB), custeada pela creche. | Sistema executando localmente via Docker; ambiente hospedado ainda não provisionado. |
| **Segurança** | HTTPS, segredos próprios, `DEBUG` desligado, banco sem porta exposta e contas restritas ao piloto. | Mesmas medidas, mais revisão periódica de contas e atualização de dependências. | **Implementado:** Bcrypt, JWT, perfis de acesso, bloqueio por tentativas e expiração de sessão. **Pendente:** HTTPS na hospedagem e fechamento da porta `5432` no Docker de produção. |
| **Backup** | Cópia do banco e do volume `documentos_data` antes e depois da digitação, com restauração testada. | Rotina diária automática com cópia externa e testes periódicos de restauração ([4.4](4_estrategias.md#44-decisoes-de-arquitetura-seguranca-e-riscos)). | Sem rotina automatizada de backup no repositório; volumes Docker apenas preservam dados entre reinícios. |
| **Suporte e manutenção** | Equipe acompanha o piloto até o encerramento da disciplina. | Responsável ou equipe definida após a disciplina. | Responsável pós-disciplina ainda **não definido** ([2.6](2_solucao.md#26-viabilidade-da-proposta)). |
| **Validação e treinamento** | Conferência das 5 fichas digitadas com os originais em papel. | Homologação formal registrada e treinamento das usuárias. | Sem registro de conferência, homologação ou treinamento até o momento. |

**Ordem de dependências para liberar o piloto:**

1. Concluir o ajuste restante de exportação de PDF (`#136`) e validar a jornada completa na `developer` após os merges de 30/11.
2. Provisionar o ambiente hospedado com HTTPS, segredos próprios e banco isolado.
3. Configurar a cópia de segurança do banco e dos documentos e testar a restauração.
4. Acordar com a creche o suporte durante o piloto e a responsabilidade de manutenção pós-disciplina.
5. Digitar as 5 fichas, conferir com as secretárias e registrar a homologação.

As pendências correspondentes são acompanhadas na seção [4.5 — Pendências identificadas](4_estrategias.md#pendencias-identificadas).

---

## Histórico de Versões

| Versão | Data | Descrição da Alteração | Autor(es) | Revisor(es) |
|---|---|---|---|---|
| [2.0](../versoes/v2/10_backlog.md) | 12/10/2026 | Backlog V1.1, priorização MoSCoW e definição inicial do MVP (Unidade 2). | Gabriel Octacilio | Equipe SIGMA |
| [2.1](../versoes/v2_1/10_backlog.md) | 07/11/2026 | Reestruturação do backlog e correção dos cálculos de priorização (Issues #31 e #32). | Pedro Luca | Gabriel Octacilio |
| [2.2](../versoes/v2_2/10_backlog.md) | 09/11/2026 | Conversão para critérios do MVP integrados ao Catálogo Unificado ([PR #63](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/63)). | Pedro Luca | Equipe SIGMA |
| [2.3](../versoes/v3_4/10_backlog_v2_3.md) | 26/11/2026 | Correção da revisão da Visão: recorte do MVP não "dispensa" papel físico, exclusão de documentos fora do escopo e segurança apresentada como conjunto de medidas. | Equipe SIGMA | A definir |
| [2.4](../versoes/v3_4/10_backlog.md) | 29/11/2026 | Explicitados os cálculos de prioridade (`Valor / Esforço`, limiar `2,0`) e suas exceções, além da ordem de execução, recorte por fluxos de `UC04`/`UC06` e relação com as issues `#100`–`#103`, `#108`–`#110` e `#138`–`#141` (Issue #123). | Equipe SIGMA | A definir |
| 2.5 | 29/11/2026 | Nova seção 10.4: incremento disponível na entrega da Unidade 3 (16/11) e na base de 29/11, tipos de verificação, condições do piloto e dependências (Issue #124). | Lucas Peixoto | A definir |
| **2.6 (Atual)** | 30/11/2026 | Correção da formatação matemática em 10.1 e das tabelas em 10.4.5; enxugamento da seção 10.4 com voz da equipe e atualização do status dos PRs `#145`, `#158` e `#159` mergeados em 30/11 (Issues #112, #123, #124, #125). | Equipe SIGMA | A definir |
