# Casos de Uso

Esta seção reúne as especificações detalhadas dos Casos de Uso (UC) do sistema **SIGMA**, desenvolvidos para a **Creche Estação Vida**.

O detalhamento consolidado da hierarquia de requisitos (Problema ➔ Objetivos ➔ Características do Produto ➔ Casos de Uso), as capacidades funcionais associadas, requisitos não funcionais, regras de negócio e planejamento de entrega do MVP estão disponíveis no [Catálogo Unificado de Requisitos](../8_requisitos.md).

---

## Índice de Especificações

Selecione um caso de uso para consultar atores, pré-condições, fluxos principal, alternativos e de exceção, regras de negócio e critérios de aceitação:

| ID | Caso de Uso | Atores Principais | Característica do Produto | MVP |
| :---: | :--- | :--- | :--- | :---: |
| [UC01](uc01.md) | [Gerenciar Autenticação](uc01.md) | Secretária, Administrador | [CP4 - Controle de Acesso](../2_solucao.md#23-caracteristicas-de-produto) | [Sim](../10_backlog.md#102-priorizacao-do-backlog-e-mvp) |
| [UC02](uc02.md) | [Gerenciar Usuários Administrativos](uc02.md) | Administrador | [CP4 - Controle de Acesso](../2_solucao.md#23-caracteristicas-de-produto) | [Sim](../10_backlog.md#102-priorizacao-do-backlog-e-mvp) |
| [UC03](uc03.md) | [Gerenciar Quadro de Avisos](uc03.md) | Secretária, Administrador | [CP6 - Avisos Rápidos](../2_solucao.md#23-caracteristicas-de-produto) | [Não](../10_backlog.md#102-priorizacao-do-backlog-e-mvp) |
| [UC04](uc04.md) | [Gerenciar Fichas de Matrícula](uc04.md) | Secretária, Administrador | [CP1, CP2, CP8](../2_solucao.md#23-caracteristicas-de-produto) | [Parcial](../10_backlog.md#102-priorizacao-do-backlog-e-mvp "FA02 e FA03 (RF11 e RF12) são Pós-MVP") |
| [UC05](uc05.md) | [Gerenciar Documentos Digitais](uc05.md) | Secretária, Administrador | [CP5 - Gerenciamento de Documentos](../2_solucao.md#23-caracteristicas-de-produto) | [Sim](../10_backlog.md#102-priorizacao-do-backlog-e-mvp) |
| [UC06](uc06.md) | [Gerenciar Estrutura Escolar](uc06.md) | Secretária, Administrador | [CP7 - Turmas e Etapas](../2_solucao.md#23-caracteristicas-de-produto) | [Parcial](../10_backlog.md#102-priorizacao-do-backlog-e-mvp "FA03 e FA04 (RF20 e RF19) são Pós-MVP") |
| [UC07](uc07.md) | [Alocar Alunos](uc07.md) | Secretária, Administrador | [CP7, CP1](../2_solucao.md#23-caracteristicas-de-produto) | [Sim](../10_backlog.md#102-priorizacao-do-backlog-e-mvp) |
| [UC08](uc08.md) | [Consultar Registros (Busca)](uc08.md) | Secretária, Administrador | [CP3, CP7](../2_solucao.md#23-caracteristicas-de-produto) | [Sim](../10_backlog.md#102-priorizacao-do-backlog-e-mvp) |

---

<div class="uc-link-grid" markdown="1">

[**UC01 - Gerenciar Autenticação**](uc01.md){ .uc-link-card }

[**UC02 - Gerenciar Usuários Administrativos**](uc02.md){ .uc-link-card }

[**UC03 - Gerenciar Quadro de Avisos**](uc03.md){ .uc-link-card }

[**UC04 - Gerenciar Fichas de Matrícula**](uc04.md){ .uc-link-card }

[**UC05 - Gerenciar Documentos Digitais**](uc05.md){ .uc-link-card }

[**UC06 - Gerenciar Estrutura Escolar**](uc06.md){ .uc-link-card }

[**UC07 - Alocar Alunos**](uc07.md){ .uc-link-card }

[**UC08 - Consultar Registros (Busca)**](uc08.md){ .uc-link-card }

</div>

---

## Diagrama de Casos de Uso do MVP

<figure class="prototipo" markdown="span">
  [![Diagrama de casos de uso do MVP do SIGMA](../../assets/diagramas/casos-uso-mvp.svg){ loading=lazy }](../../assets/diagramas/casos-uso-mvp.svg){ target=_blank }
  <figcaption>Figura 1 – Diagrama de casos de uso do MVP (UML). Clique para ampliar.</figcaption>
</figure>

Como ler o diagrama:

- **Fronteira do sistema:** o retângulo "SIGMA — MVP" contém os sete casos de uso do MVP. O [UC03 — Gerenciar Quadro de Avisos](uc03.md) ficou fora do MVP em 06/10/2026 e por isso não aparece.
- **Atores:** Secretária e Administrador, os dois perfis definidos na reunião de 30/10/2026. O Administrador é uma especialização da Secretária (linha com triângulo vazado): realiza todos os casos de uso dela e, além deles, o UC02, que só ele executa. Os atores de cada caso de uso são os da tabela acima.
- **MVP parcial:** UC04 e UC06 entram no MVP com parte dos fluxos. Os fluxos Pós-MVP estão escritos dentro da elipse.
- **Relações entre casos de uso:** o diagrama não tem «include» nem «extend», porque as especificações não declaram essas relações. A autenticação (UC01) é pré-condição dos demais casos de uso, e não um passo incluído neles. O vínculo do card com uma turma é feito pelo UC07 (RN02), e a busca de alunos e de turmas (RF21 e RF22) é um requisito compartilhado por UC07 e UC08, como decidido na reunião de 12/10/2026.

## Diagramas de atividades

Os diagramas de atividades ficam na seção 6.1 de cada especificação. Cada um indica os fluxos que representa, para não ser lido como representação completa quando é um recorte:

| Caso de uso | Diagramas | Fluxos representados | Fluxos que não aparecem |
|---|---|---|---|
| [UC01](uc01.md#61-diagrama-de-atividades) | 1 | Todos: FP01, FA01, FA02 e FE01 a FE05 | Nenhum |
| [UC02](uc02.md#61-diagrama-de-atividades) | 2 | Diagrama 1: FP01, FA01 e FE01 a FE04. Diagrama 2: FA02, FA03, FE05 e FE06 | Nenhum (os dois juntos cobrem o caso de uso) |
| [UC04](uc04.md#61-diagrama-de-atividades) | 1 | FP01, FA01, FA04, FA05 e FE01 a FE04 (recorte MVP) | FA02 e FA03 (Pós-MVP: inativar e reativar matrícula) |
| [UC05](uc05.md#61-diagrama-de-atividades) | 1 | Todos: FP01, FA01, FA02 e FE01 a FE03 | Nenhum (exclusão não integra o escopo; retenção em RF15 a definir) |
| [UC06](uc06.md#61-diagrama-de-atividades) | 2 | FP01, FA01, FA02, FE01 a FE04 e FE06 | FA03 e FA04 (Pós-MVP) e FE05, que só ocorre no FA03 |
| [UC07](uc07.md#61-diagrama-de-atividades) | 1 | Todos: FP01, FA01, FA02 e FE01 a FE06 | Nenhum |
| [UC08](uc08.md#61-diagrama-de-atividades) | 1 | Todos: FP01, FA01 e FE01 a FE04 | Nenhum |

Os diagramas de atividades em PDF de 16/11/2026 (UC01, UC02 e UC06) foram substituídos pelos diagramas das páginas e estão arquivados no [histórico de versões](../../versoes/index.md). O do UC01 ainda tratava a resposta acima de 2 segundos como falha de conexão.

## Protótipos e validação

Os protótipos de alta fidelidade foram feitos no [Figma](https://www.figma.com/design/99K50wj2mkeuIdAPWrpCBr/Sigma---prot%C3%B3tipo--plano-free-?node-id=6-4&t=SsVQTnArufZAsepm-1). As figuras da seção 9 de cada caso de uso são exportações desse protótipo, publicadas no repositório em 14/11/2026. As tabelas abaixo separam a existência do protótipo do seu uso em reuniões registradas e mostram onde ele ainda difere das decisões vigentes.

### Uso do protótipo nas reuniões

| Data | Reunião | Participantes da creche | O que foi apresentado, segundo a ata | Resultado e ajustes decorrentes |
|---|---|---|---|---|
| 30/10/2026 | [Alinhamento técnico (Ciclo 5)](../../reunioes/unidade3.md#__tabbed_1_1), interna | Nenhum | Primeira versão da prototipação no Figma, apresentada por Jorge Vásquez. A ata cita o login por e-mail e senha, os perfis de usuário e o cadastro de usuário. | Decididos dois perfis (Administrador e Secretaria) e pedido o campo de tipo de conta no cadastro de usuário. O campo "Administrador: Sim/Não" aparece no modal de novo usuário ([UC02, Figura 2](uc02.md#9-prototipo)). |
| 04/11/2026 | [Análise da prototipação](../../reunioes/unidade3.md#__tabbed_1_2), com a cliente | Letícia Pretto | "Prototipação concluída das telas do sistema", apresentada por Gabriel Octacilio. A ata não enumera as telas nem os fluxos examinados. | "Protótipo validado pela cliente". Nenhum ajuste de tela registrado. Decidido iniciar o backend com os tipos de dados definidos na prototipação. |

Como a ata de 04/11 não lista as telas, os registros atuais não permitem dizer quais figuras a cliente viu, nem se a versão exportada em 14/11 é a mesma que foi apresentada. A validação de 04/11 vale, portanto, para a prototipação como um todo, e não para cada figura. Para relacionar cada tela à reunião, é preciso transcrever esse trecho da gravação vinculada à ata, como pede a [seção 9.3 do DoR e DoD](../9_dor_dod.md#validacoes-com-a-representante-do-projeto). Até 29/11/2026 não há registro de avaliação do sistema implementado com a cliente.

### Protótipos e decisões vigentes (29/11/2026)

| Caso de uso | Figuras | O que representam | Diferença em relação à decisão vigente |
|---|---|---|---|
| [UC01](uc01.md#9-prototipo) | 1 a 3 | Login (FP01), erro de credenciais (FE01) e versão mobile (RNF03) | Nenhuma de regra; a mensagem de erro da Figura 2 é mais longa que a do FE01 |
| [UC02](uc02.md#9-prototipo) | 1 a 4 | Listagem, cadastro (FP01), inativação (FA02) e reativação (FA03) | Figura 2: o texto de ajuda da senha cita só letras e números; a RN20 exige também caracteres especiais |
| [UC04](uc04.md#9-prototipo) | 1 a 15 | Cadastro do card, visão geral, fichas, termos, histórico, confirmação de salvamento e modo escuro. As Figuras 3 e 11 representam FA02 e FA03 (Pós-MVP) | Figuras 2, 4 e 10: um card com fichas pendentes aparece como "Ativo"; pela RN03, e no sistema implementado, esse estado é "Pendente". A Figura 12 citava o RF23, consolidado na RN15 |
| [UC05](uc05.md#9-prototipo) | 1 e 2 | Anexar (FP01), substituir (FA01) e baixar (FA02) | As telas afirmam que o arquivo anterior é removido; a especificação mantém essa decisão pendente com a creche |
| [UC06](uc06.md#9-prototipo) | 1 a 4 | Etapas e turmas (FP01, FA02). A Figura 4 e as ações "Inativar" da Figura 1 representam FA04 (Pós-MVP) | A legenda da Figura 3 citava o RF20 (Pós-MVP), mas o modal representa o cadastro de turma já vinculada a uma etapa (RF24) |
| [UC07](uc07.md#9-prototipo) | 1 | Vínculo do aluno a uma turma ativa | O modal é aberto pelo card do aluno (botão "Vincular à turma" do UC04); a pesquisa do aluno dos passos 1 a 4 do FP01 não tem tela no protótipo |
| [UC08](uc08.md#9-prototipo) | 1 e 2 | Lista e busca de alunos (FP01) e busca de turmas sem resultado (FA01, FA03) | Figura 1: um aluno sem turma aparece como "Ativo" e o filtro de status não tem "Pendente" (RN02, RN03) |

As legendas das figuras foram atualizadas para indicar essas diferenças. As imagens não foram alteradas, porque são exportações do Figma: a correção deve ser feita no protótipo e exportada de novo.
