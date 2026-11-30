# Atas de Reunião — Unidade 3 (Construção e Transição)

Registros das reuniões técnicas, validações de protótipo, *walkthrough* do sistema e homologação da Unidade 3, em ordem cronológica.

=== "30/10/2026 — [Interna] Alinhamento técnico (Ciclo 5)"
    # Ata: Alinhamento Técnico e Início do Desenvolvimento (Ciclo 5)

    **Tipo:** Reunião Interna · **Data:** 30/10/2026 · **Duração:** ~1h08min  
    **Tema:** definição de tecnologias (exportação PDF, ORM), modelagem de dados inicial, perfis de acesso e fluxo de desenvolvimento (branches/PRs) para o início da codificação do backend e frontend.  
    **Link do vídeo:** [Gravação da reunião](https://unbbr-my.sharepoint.com/personal/242004706_aluno_unb_br/_layouts/15/stream.aspx?id=%2Fpersonal%2F242004706%5Faluno%5Funb%5Fbr%2FDocuments%2FGrava%C3%A7%C3%B5es%2FCall%20with%20Bryan%20and%205%20others-20261030_093246-Meeting%20Recording%2Emp4&referrer=Teams%2ETEAMS-ELECTRON&referrerScenario=RecapOpenInStreamButton%2Eview)

    ## Participantes

    | Nome | Papel |
    |---|---|
    | Gabriel Vieira Octacilio Pinheiro (condutor) | Representante de desenvolvimento e time |
    | Pedro Luca Rocha Manera | Equipe de desenvolvimento |
    | Lucas Peixoto Rodrigues | Equipe de desenvolvimento |
    | João Gabriel Rolim Veiga | Equipe de desenvolvimento |
    | Jorge Andres Vasquez Vega | Equipe de desenvolvimento (prototipação) |
    | Bryan Smith Rodrigues Cavalcante | Equipe de desenvolvimento |

    ## Pautas

    - **Exportação de PDF (Jinja2 + WeasyPrint):** Gabriel apresentou a solução técnica para a exportação das fichas em PDF. A abordagem utiliza Jinja2 para renderizar templates HTML com dados dinâmicos e WeasyPrint para converter o HTML em PDF. Foram discutidas rotas para visualização e download do arquivo, além da possibilidade de assinatura via Gov.br (ou impressão e digitalização para quem não tem acesso digital). O protótipo de template foi validado.
    - **Validação da prototipação (Figma):** Jorge apresentou a primeira versão da prototipação. A equipe elogiou o resultado. Foram levantadas decisões provisórias a validar: login via e-mail/senha, perfil único vs. múltiplos perfis, e a necessidade de adicionar um campo para escolha do tipo de usuário (Administrador ou Secretaria) no fluxo de cadastro.
    - **Definição de perfis de acesso:** A equipe decidiu que haverá **dois perfis**: **Administrador** (pode criar/excluir outros perfis e realizar todos os fluxos) e **Secretaria** (apenas funções operacionais, sem gerenciar usuários). O perfil de "Coordenação" citado no Figma será tratado como sinônimo de Administrador. A modelagem será feita com um campo booleano (`is_admin`) na entidade `Usuario`.
    - **Modelagem de dados (Entidade Usuário):** Definiu-se que a entidade `Usuario` terá os campos: `id` (PK sequencial), `nome`, `email` (único), `senha` e `is_admin` (booleano). O `id` foi incluído para facilitar buscas e o histórico de edições. Não será utilizado CPF.
    - **Tecnologia de ORM e Banco de Dados:** A equipe utilizará **SQLAlchemy** como ORM, com migrations (provavelmente Alembic) para criação e alteração das tabelas. Discutiu-se que a modelagem será feita via código Python (classes), e não por um SGBD externo. A conexão com o banco será configurada via variáveis de ambiente (`.env`).
    - **Casos de Uso priorizados (Ciclo 5):** A equipe alinhou que o foco inicial será o **UC01 (Gerenciar Autenticação)** e o **UC02 (Gerenciar Usuários Administrativos)**. O backend desses casos é considerado simples e pode ser iniciado imediatamente. Como o backend é rápido, a equipe também pretende adiantar o **UC06 (Gerenciar Estrutura Escolar - Turmas e Etapas)**, que não depende de outros cadastros. O **UC04 (Gerenciar Fichas de Matrícula)** também foi citado como parte do escopo do ciclo.
    - **Aplicação do DoD (Definition of Done):** Revisou-se o DoD acordado. Alguns critérios não se aplicam a casos de uso (ex.: "critérios de aceitação" são do caso de uso, não do DoD). A validação com a cliente será feita em reunião específica. A equipe se comprometeu a aplicar o DoD aos casos de uso desenvolvidos.
    - **Fluxo de desenvolvimento (Git):** Ficou definido que:
        1. Cada desenvolvedor criará uma **branch** a partir da `developer` com nome autoexplicativo (ex.: `feat/usuarios-turmas-etapas`).
        2. O desenvolvimento ocorrerá nessa branch.
        3. Ao final do ciclo, será aberto um **PR (Pull Request)** para a `developer`.
        4. Após testes, a `developer` será mergeada na `main` (ou branch principal) por Gabriel.
    - **Testes unitários:** Gabriel solicitou que os desenvolvedores backend já escrevam **testes unitários** usando **Pytest**. A meta é cobrir 100% das funções, conforme orientação do professor. A equipe pode usar IA para auxiliar na geração dos testes.
    - **Prazos e cronograma:** A equipe está no **Ciclo 5**, com prazo até **05/11**. A meta é concluir os casos de uso 1, 2 e 4 até essa data. Para as **issues do monitor** (correções), a meta é **07/11** (sábado), com cada membro pegando no mínimo 2 issues para revisar.

    ## Decisões

    1. **Exportação de PDF:** adotar a stack **Jinja2 + WeasyPrint**, com templates HTML customizados para cada ficha. A assinatura será via Gov.br ou impressão/digitalização.
    2. **Perfis de acesso:** implementar **dois perfis** (Administrador e Secretaria), modelados como um campo booleano `is_admin` na entidade `Usuario`. O Administrador pode gerenciar usuários; a Secretaria, não.
    3. **Modelagem da entidade `Usuario`:** campos `id` (PK), `nome`, `email` (único), `senha` e `is_admin`. CPF não será utilizado.
    4. **ORM e banco:** utilizar **SQLAlchemy** com migrations para o banco de dados. A modelagem é feita via classes Python, sem necessidade de desenhar tabelas manualmente em SGBD.
    5. **Escopo do Ciclo 5:** focar no backend do **UC01 (Autenticação)** e **UC02 (Gerenciar Usuários)**, e adiantar o **UC06 (Turmas e Etapas)**, que é independente. O **UC04 (Fichas)** também integra o escopo.
    6. **Fluxo de Git:** branches por funcionalidade a partir da `developer`, PRs ao final do ciclo, e merge para a branch principal somente após testes.
    7. **Testes unitários:** obrigatórios para o backend, com **Pytest** e meta de 100% de cobertura.
    8. **Issues do monitor:** cada membro deve pegar no mínimo **2 issues** para corrigir até **07/11**. As correções devem ser comunicadas no grupo.
    9. **DoD:** aplicar o Definition of Done acordado, desconsiderando critérios que não se aplicam a casos de uso. A validação com a cliente será feita em reunião separada.
    10. **Reunião de validação com a cliente:** Gabriel agendará uma reunião com a Letícia para validar a prototipação e os casos de uso de forma justificativa (não apenas "gostei/não gostei"), conforme orientação do professor.

    ## Tarefas realizadas

    - Foi apresentada a solução de exportação de PDF (Jinja2 + WeasyPrint), conduziu as decisões de modelagem e fluxo de Git, e organizará as issues no GitHub.
    - Foi apresentada a prototipação no Figma e concedido acesso de edição à equipe; Jorge ficou responsável por adicionar o campo de tipo de usuário no fluxo de cadastro.
    - Também houve contribuição com a definição do ORM (SQLAlchemy), explicação sobre migrations e reforço da necessidade de testes unitários.
    - João informou que já estava trabalhando no diagrama de banco (Draw.io) e se comprometeu a declarar as entidades `Usuario`, `Turma` e `Etapa` no código.
    - Lucas participou das decisões e confirmou que iniciaria o desenvolvimento no dia seguinte (31/10).

    ## Pendências

    - **Gabriel:** criar as issues de backend e frontend no GitHub, organizar a estrutura de pastas do repositório e enviar o arquivo `.zip` com o exemplo de backend para João.
    - **Jorge:** adicionar o campo de seleção de perfil (Administrador/Secretaria) no modal de cadastro de usuário no Figma.
    - **João:** finalizar o diagrama de banco e iniciar a declaração das entidades `Usuario`, `Turma` e `Etapa` no código (SQLAlchemy).
    - **Pedro Lucas e Lucas Peixoto:** iniciar o desenvolvimento do backend do UC01 e UC02.
    - **Bryan e Jorge:** iniciar o desenvolvimento do frontend das telas de login e cadastro de usuário, seguindo o Figma.
    - **Equipe:** corrigir as issues do monitor até **07/11** e escrever testes unitários (Pytest).
    - **Gabriel:** agendar reunião com a cliente para validação da prototipação e dos casos de uso.

=== "04/11/2026 — [Cliente] Validação do protótipo de telas"
    # Ata: Validação do Protótipo e Alinhamento para Início do Backend

    **Tipo:** Reunião com a Cliente · **Data:** 04/11/2026 · **Duração:** ~55 min (parte do tempo foi conversa informal, omitida desta ata).  
    **Tema:** validação da prototipação das telas com a cliente e alinhamento para início do desenvolvimento do backend.  
    **Link do vídeo:** [Gravação da reunião](https://unbbr-my.sharepoint.com/personal/242004706_aluno_unb_br/_layouts/15/stream.aspx?id=%2Fpersonal%2F242004706%5Faluno%5Funb%5Fbr%2FDocuments%2FGrava%C3%A7%C3%B5es%2FMeeting%20with%20Gabriel%20Vieira%20Octacilio%20Pinheiro%2D20261104%5F194626%2DMeeting%20Recording%2Emp4&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2Efee94704%2D3f9c%2D4bf6%2Db694%2Deb1c112b5345)

    ## Participantes

    | Nome | Papel |
    |---|---|
    | Gabriel Vieira Octacilio Pinheiro (condutor) | Representante de desenvolvimento e time |
    | Letícia Pretto | Cliente/representante da creche |
    | Lucas Peixoto Rodrigues | Equipe de desenvolvimento |
    | João Gabriel Rolim Veiga | Equipe de desenvolvimento |
    | Jorge Vasquez | Equipe de desenvolvimento |

    ## Pautas

    - **Prototipação concluída:** Gabriel informou que as telas do sistema já foram desenhadas e apresentou a prototipação à cliente.
    - **Início do backend:** Gabriel perguntou se a equipe (Pedro Lucas e Lucas Peixoto) já podia iniciar o desenvolvimento do backend com base nos tipos de dados definidos.
    - **Compartilhamento de material técnico:** Gabriel mencionou o envio do arquivo `.zip` com modelagem do banco, esquemas e rotas até a controller, além de dois arquivos Markdown explicativos.
    - **Prazo:** meta de entregar o produto funcional até o dia 10/11.
    - **Canal de comunicação:** dúvidas sobre desenvolvimento devem ser enviadas no WhatsApp ou no grupo.

    ## Objeto e tipo da validação

    - **Objeto avaliado:** análise da prototipação concluída das telas do sistema, não o sistema implementado.
    - **Recorte aprovado anteriormente:** o MVP já havia sido aprovado em 06/10/2026 ([Validação do MVP](../doc-visao/10_backlog.md)).
    - **Participantes registrados:** Gabriel Vieira Octacilio Pinheiro, Letícia Pretto, Lucas Peixoto Rodrigues, João Gabriel Rolim Veiga e Jorge Vasquez.
    - **Resultado registrado:** protótipo validado pela cliente.
    - **Detalhes não recuperáveis desta ata:** a ata não enumera todos os fluxos examinados, comentários individuais ou versões específicas das telas.

    ## Decisões

    1. **Backend pode ser iniciado** com base nos tipos de dado já definidos na prototipação.
    2. **Gabriel enviará o `.zip`** com modelagem de banco, esquemas e rotas para Lucas Peixoto e Pedro Lucas.
    3. **Lucas Peixoto e Pedro Lucas** ficam responsáveis por iniciar o backend.
    4. **Prazo de entrega:** dia 10/11.
    5. **Comunicação de dúvidas** deve ser feita no WhatsApp ou no grupo.

    ## Tarefas realizadas

    - Apresentação do protótipo concluído à cliente e alinhamento do início do backend com a equipe.
    - A cliente validou o protótipo apresentado.
    - Os responsáveis pelo backend confirmaram o início da implementação.

    ## Pendências

    - **Gabriel:** enviar o `.zip` com modelagem do banco, esquemas e rotas para Lucas Peixoto e Pedro Lucas.
    - **Lucas Peixoto e Pedro Lucas:** iniciar o desenvolvimento do backend.
    - **Equipe:** buscar a entrega do produto funcional até o dia 10/11.

    ## Relação com os protótipos (complemento de 29/11/2026)

    - **Telas apresentadas:** a ata não lista as telas. As figuras publicadas nos casos de uso foram exportadas do Figma em 14/11/2026, depois desta reunião.
    - **Ajustes decorrentes:** nenhum ajuste de tela foi registrado nesta reunião. O único ajuste de protótipo registrado em ata é o campo de tipo de conta no cadastro de usuário, pedido na reunião interna de 30/10/2026.
    - **Diferenças conhecidas:** as diferenças entre o protótipo e as decisões vigentes estão em [Protótipos e validação](../doc-visao/casos-uso/index.md#prototipos-e-validacao).
    - **Para completar o registro:** transcrever da gravação quais telas e fluxos foram mostrados e os comentários da cliente.

=== "16/11/2026 — [Cliente] Walkthrough do sistema (UC01, UC02, UC06)"
    # Registro: Walkthrough pelo Sistema e Checklists Funcionais (UC01, UC02, UC06)

    **Tipo:** Validação com a Cliente · **Data:** 16/11/2026  
    **Tema:** demonstração (*walkthrough*) pelo sistema implementado na Iteração 6 para autenticação (`UC01`), gerenciamento de usuários (`UC02`) e estrutura escolar (`UC06`), com validação dos checklists funcionais.  
    **Evidências:** [Registros de DoD e Checklists Funcionais](../doc-visao/registros-dod/index.md)

    ## Objeto e resultado
    - **Objeto avaliado:** funcionalidades implementadas na Iteração 6 (`UC01`, `UC02` e `UC06`) em execução.
    - **Resultado:** checklists funcionais validados com a representante da creche em 16/11/2026 (PDFs publicados nos registros de DoD).
    - **Pendência complementar:** vincular aos registros de DoD as evidências técnicas de testes de integração e verificação dos RNFs.

=== "30/11/2026 — [Cliente] Apresentação final do sistema e UAT"
    # Registro: Apresentação do Sistema Completo e Homologação (UAT)

    **Tipo:** Reunião com a Cliente (Agendada) · **Data:** 30/11/2026  
    **Tema:** apresentação final do sistema completo integrado na branch `developer` (após os PRs `#145`, `#158` e `#159`) para validação dos fluxos de `UC04`, `UC05`, `UC07` e `UC08` e encaminhamento da homologação/piloto.

    ## Pauta prevista
    - Demonstração completa da jornada de matrícula pela interface (`UC01`, `UC02`, `UC04`, `UC05`, `UC06`, `UC07` e `UC08`).
    - Definição final com a cliente sobre retenção ou remoção do arquivo anterior na substituição de documentos (`UC05`, `RF15`).
    - Coleta de aceite/homologação (UAT) e definição de suporte/manutenção para o piloto de 5 fichas.
