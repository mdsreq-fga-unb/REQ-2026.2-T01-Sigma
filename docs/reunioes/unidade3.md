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
    # Ata: Walkthrough pelo Sistema e Checklists Funcionais (UC01, UC02, UC06)

    **Tipo:** Reunião com a Cliente · **Data:** 16/11/2026 · **Duração:** ~39 min.  
    **Tema:** apresentação à cliente dos três primeiros casos de uso implementados (UC01, UC02 e UC06) e alinhamento interno sobre o checklist de DoR/DoD.  
    **Link do vídeo:** [Gravação da reunião](https://unbbr-my.sharepoint.com/personal/242004706_aluno_unb_br/_layouts/15/stream.aspx?id=%2Fpersonal%2F242004706%5Faluno%5Funb%5Fbr%2FDocuments%2FGrava%C3%A7%C3%B5es%2FMeeting%20with%20Gabriel%20Vieira%20Octacilio%20Pinheiro%2D20261116%5F193716%2DMeeting%20Recording%2Emp4&ga=1&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2E19da3e69%2D9167%2D4fc2%2Dae1b%2Ddbb669f5e240)

    ## Participantes

    | Nome | Papel |
    |---|---|
    | Gabriel Vieira Octacilio Pinheiro (condutor) | Representante de desenvolvimento e time |
    | Letícia Pretto | Cliente/representante da creche |
    | Pedro Lucas Rocha Manera | Equipe de desenvolvimento |
    | Lucas Peixoto Rodrigues | Equipe de desenvolvimento |
    | João Gabriel Rolim Veiga | Equipe de desenvolvimento |
    | Jorge Vasquez | Equipe de desenvolvimento |
    | Bryan Smith Rodrigues Cavalcante | Equipe de desenvolvimento |

    ## Pautas

    - **Entrega dos três casos de uso:** Gabriel informou que os três módulos combinados com a cliente (UC01, UC02 e UC06) estão prontos e funcionando.
    - **Mudança de cor:** a mudança de cor pedida pela cliente ainda não foi implementada; Gabriel a classificou como uma alteração simples.
    - **Acesso ao sistema:** Gabriel enviaria o link do sistema à cliente para a demonstração.
    - **Checklist de DoR/DoD (conversa interna):** Lucas tirou dúvidas sobre o preenchimento do checklist dos casos de uso validados.

    ## Objeto e tipo da validação

    - **Objeto avaliado:** sistema implementado, com os casos de uso 1, 2 e 6. Pela ata de 30/11, a reunião anterior apresentou os módulos de usuários e de turmas e etapas.
    - **Resultado registrado:** na conversa interna, a equipe tratou os três casos de uso como validados pela cliente.

    ## Conversa interna da equipe (após a demonstração)

    - **Data de início dos casos de uso:** Lucas precisava informar no checklist a data em que a equipe começou a implementar os UC01, UC02 e UC06, mas ninguém lembrava. Ele usou 05/11 como valor provisório. Pedro disse que as datas que tinha colocado antes, com base nos commits, também eram estimadas, e que o certo é conferir pela reunião em que isso foi decidido. Pedro lembrou que foi para isso que pediu que todas as reuniões fossem registradas no GitHub Pages.
    - **Responsável pela avaliação:** Lucas registrou a Letícia como representante e perguntou se o responsável pela avaliação deveria ser parte da equipe ou a equipe inteira. Como todos estavam presentes, ficou a equipe inteira.
    - Pedro sugeriu pausar a gravação, e a reunião foi encerrada.

    ## Decisões

    1. **UC01, UC02 e UC06** foram considerados validados pela cliente.
    2. **Mudança de cor** pedida pela cliente fica para implementação posterior.
    3. **Responsável pela avaliação** no checklist de DoR/DoD: toda a equipe de desenvolvimento; representante da cliente: Letícia.
    4. **Data de início** dos casos de uso deve ser confirmada pelas atas e gravações das reuniões, não estimada.

    ## Tarefas realizadas

    - Apresentação dos casos de uso 1, 2 e 6 à cliente.
    - Preenchimento do checklist de DoR/DoD dos casos de uso validados (data de início ainda provisória).

    ## Pendências

    - **Equipe de desenvolvimento:** implementar a mudança de cor pedida pela cliente.
    - **Lucas:** substituir a data provisória (05/11) no checklist pela data real de início, conferindo nas atas. A ata de 04/11 registra a liberação do início do backend nesse dia.

=== "30/11/2026 — [Cliente] Apresentação final do sistema e UAT"
    # Ata: Apresentação do Sistema Completo e Homologação (UAT)

    **Tipo:** Reunião com a Cliente · **Data:** 30/11/2026  
    **Tema:** apresentação final do sistema completo integrado na branch `developer` (após os PRs `#145`, `#158` e `#159`) para validação dos fluxos de `UC04`, `UC05`, `UC07` e `UC08` e encaminhamento da homologação/piloto.

    ## Pauta prevista
    - Demonstração completa da jornada de matrícula pela interface (`UC01`, `UC02`, `UC04`, `UC05`, `UC06`, `UC07` e `UC08`).
    - Definição final com a cliente sobre retenção ou remoção do arquivo anterior na substituição de documentos (`UC05`, `RF15`).
    - Coleta de aceite/homologação (UAT) e definição de suporte/manutenção para o piloto de 5 fichas.

    **Tipo:** Reunião com a Cliente · **Data:** 30/11/2026 · **Duração:** ~44 min (≈38 min com a cliente e ≈6 min de conversa interna da equipe; trechos informais foram omitidos desta ata).  
    **Tema:** demonstração e validação, com a cliente, das funcionalidades implementadas de fichas, documentos digitais, alocação de alunos em turmas e consulta de registros; levantamento de melhorias.  
    **Link do vídeo:** [Gravação da reunião](https://unbbr-my.sharepoint.com/personal/242004706_aluno_unb_br/_layouts/15/stream.aspx?id=%2Fpersonal%2F242004706%5Faluno%5Funb%5Fbr%2FDocuments%2FGrava%C3%A7%C3%B5es%2FMeeting%20with%20Gabriel%20Vieira%20Octacilio%20Pinheiro%2D20261130%5F195113%2DGrava%C3%A7%C3%A3o%20de%20Reuni%C3%A3o%2Emp4&ga=1&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2E59af1212%2D3284%2D451a%2D910b%2D7307937d3ca9)

    ## Participantes

    | Nome | Papel |
    |---|---|
    | Gabriel Vieira Octacilio Pinheiro (condutor) | Representante de desenvolvimento e time |
    | Letícia Pretto | Cliente/representante da creche |
    | Pedro Lucas Rocha Manera | Equipe de desenvolvimento |
    | Lucas Peixoto Rodrigues | Equipe de desenvolvimento |
    | João Gabriel Rolim Veiga | Equipe de desenvolvimento (entrou por volta dos 17 min) |
    | Jorge Vasquez | Equipe de desenvolvimento |
    | Bryan Smith Rodrigues Cavalcante | Equipe de desenvolvimento |

    ## Pautas

    - **Acesso da cliente ao sistema:** Gabriel enviou o link do sistema no WhatsApp e criou um usuário para a Letícia. O primeiro login falhou por divergência no e-mail cadastrado; após a correção, a cliente conseguiu entrar.
    - **Retomada:** na reunião anterior foram apresentados os módulos de usuários e de turmas e etapas. Nesta reunião foram apresentados o caso de uso 4 (fichas de matrícula), o caso de uso 5 (documentos digitais), a alocação de alunos em turmas e a consulta de registros.
    - **Roteiro de validação:** Gabriel percorreu o sistema em produção seguindo um checklist de cenários (fluxo principal, fluxos de exceção e regras), marcando o que funcionou e o que precisa de ajuste.
    - **Visual:** confirmação com a cliente sobre o visual mais infantil (nuvens e tons mais claros) pedido anteriormente.
    - **Uso futuro:** entrega do projeto na disciplina nesta semana e intenção da creche de usar o sistema no 1º semestre de 2027.

    ## Objeto e tipo da validação

    - **Objeto avaliado:** sistema implementado e publicado na nuvem (não mais o protótipo), acessado pela cliente com usuário próprio.
    - **Forma:** demonstração guiada por Gabriel com usuário administrador, com a cliente acompanhando e podendo testar com o próprio login.
    - **Resultado registrado:** a cliente validou as funcionalidades apresentadas e afirmou que, para a demanda atual de alunos da creche, o sistema já pode ser usado. Pediu duas melhorias e uma funcionalidade nova (ver Decisões).

    ## Cenários demonstrados

    ### Fichas de matrícula (UC04)

    | Cenário | Resultado |
    |---|---|
    | Criar card de aluno com dados básicos (nome, nascimento, sexo, NIS com 11 dígitos, CPF, naturalidade, responsável, telefone) e etapa desejada | Funciona |
    | Validação de CPF inválido | Funciona (erro exibido ao criar o card) |
    | Listar, pesquisar por nome e filtrar alunos por turma | Funciona |
    | Preencher fichas obrigatórias (socioeconômica, uso de imagem, saída, compromisso escolar e requerimento), com reaproveitamento dos dados pessoais já cadastrados | Funciona |
    | Campos obrigatórios marcados com asterisco; impedir salvamento com obrigatórios em branco | Funciona |
    | Salvar ficha, reabrir com os dados mantidos e status "preenchida" no card | Funciona |
    | Baixar ficha em PDF no layout da ficha atual da creche, com espaços de assinatura | Funciona |
    | Vincular aluno a uma turma da etapa informada no cadastro | Funciona |
    | Editar ficha (ex.: endereço de QNM para QNO), com reflexo no histórico e no PDF | Funciona |
    | Confirmar/cancelar antes de gravar; cancelar não salva nada | Funciona |
    | Impedir CPF duplicado e bloquear edição de matrícula inativa | Funciona |
    | Restringir fichas a usuários autenticados | Funciona |
    | Mensagem de erro específica prevista no caso de uso | Parcial: aparece outra mensagem, sem prejuízo ao funcionamento |
    | Inativar e reativar matrícula | Fora do MVP (pós-MVP) |

    ### Documentos digitais (UC05)

    | Cenário | Resultado |
    |---|---|
    | Anexar PDF arrastando o arquivo e escolhendo o tipo (ficha assinada ou documento entregue, ex.: certidão de nascimento); o item sai de "pendente" | Funciona |
    | Substituir documento existente | Funciona |
    | Baixar documento anexado e baixar as fichas | Funciona |
    | Histórico do sistema (quem alterou, qual campo, valor anterior e novo), visível para todos os usuários | Funciona |
    | Rejeitar arquivo fora do formato PDF (teste com `.txt`) | Funciona |
    | Aceitar fotos em JPEG | Não implementado; pedido pela cliente nesta reunião |
    | Falha no download: informar "arquivo indisponível" | Parcial: o download é interrompido, mas a mensagem exibida é "erro de conexão com o sistema" |
    | Falha no upload/substituição sem registro parcial | Funciona, com a mesma ressalva de mensagem |
    | Restringir upload/download a usuários autenticados e bloquear anexos em matrícula inativa | Regra registrada para o time de desenvolvimento |

    ### Alocação de alunos em turmas

    | Cenário | Resultado |
    |---|---|
    | Buscar aluno pelo nome e ver turma e etapa atuais | Funciona |
    | Selecionar nova turma e transferir o aluno (teste da turma A para a turma B) | Funciona |
    | Cancelar a alteração | Funciona |
    | Aluno não encontrado | Funciona |
    | Turma inativada não aparece como destino (teste inativando a turma A) | Funciona |
    | Turma de destino igual à atual não pode ser escolhida (já vem selecionada) | Funciona |
    | Impedir alteração em matrícula não ativa | Funciona |
    | Aluno fica em exatamente uma turma e uma etapa; alocação inicial ocorre no cadastro do card | Funciona |

    ### Consulta de registros

    | Cenário | Resultado |
    |---|---|
    | Buscar aluno pelo nome completo ou por trecho do nome | Funciona |
    | Informar quando nenhum registro é encontrado | Funciona |
    | Retornar a lista em menos de 2 segundos | No limite: lentidão causada pelo plano gratuito da hospedagem |
    | Bloquear acesso sem autenticação (após sair, acessar `/alunos` pela URL) | Funciona |
    | Usuário com conta inativa não consegue entrar | Funciona |

    ## Discussões

    - **Lentidão do sistema:** Gabriel explicou que o sistema está hospedado em nuvem (Vercel) no plano gratuito, que suspende após alguns minutos (cerca de 5 a 10) sem uso, deixando a próxima interação mais lenta. Se a creche precisar, é possível migrar para um plano pago ou outra nuvem dedicada, decisão que fica para depois.
    - **Fotos 3x4:** a cliente explicou que os responsáveis entregam as fotos em papel e a secretaria tira foto delas, por isso o sistema precisa aceitar JPEG além de PDF.
    - **Validação de idade na matrícula:** a cliente sugeriu que cada turma tenha a faixa de idade (ano de nascimento) e que o sistema recuse a matrícula de um aluno cuja data de nascimento não se encaixe, evitando matricular uma criança na turma errada.
    - **Visual:** a cliente aprovou o visual com nuvens e tons mais claros.
    - **Documentos administrativos:** a cliente lembrou que, na primeira reunião, foi pedido o arquivamento digital de documentos administrativos da escola, além dos documentos de alunos: ofícios, memorandos, notas fiscais e comprovantes recebidos com frequência (ex.: entrega semanal de merenda, entrega de gás, atestados). Hoje tudo é arquivado em pastas físicas, e o sistema atual da creche atende só a parte de alunos. Gabriel disse não se lembrar desse pedido e que levará o assunto à equipe. Isso fica fora do escopo entregue na disciplina.
    - **Uso pela creche:** a entrega na disciplina acontece nesta semana. A creche pretende começar a usar o sistema no 1º semestre de 2027, e a equipe fica à disposição para demandas futuras.

    ## Conversa interna da equipe (após a saída da cliente)

    - Ninguém da equipe se lembrava do pedido de documentos administrativos; Lucas considerou que pode ter sido citado na primeira reunião e passado despercebido pelo volume de informação.
    - Lucas e Pedro avaliaram que a cliente validou o que foi feito, que não houve erros na demonstração e que o sistema está pronto para a apresentação na disciplina.
    - Bryan apontou que, antes de propor uma solução para os documentos administrativos, é preciso saber se eles seguem um modelo fixo (como as fichas) ou se são avulsos, pois isso muda a solução.
    - A equipe concordou que o escopo fechado com a cliente foi entregue e que novos pedidos ficam para uma eventual continuação.
    - Pedro informou que o deploy está todo em seu nome; a equipe decidiu transferi-lo para a cliente após a disciplina, criando uma conta na Vercel para ela.
    - Todas as issues do projeto foram fechadas.

    ## Decisões

    1. **Funcionalidades validadas:** fichas, documentos digitais, alocação em turmas e consulta de registros foram aceitas pela cliente como apresentadas.
    2. **Aceitar JPEG** no anexo de documentos, além de PDF (para as fotos 3x4).
    3. **Validação de idade na matrícula** registrada como melhoria: a turma deve ter faixa etária e o sistema deve recusar alunos fora dela.
    4. **Documentos administrativos** (ofícios, memorandos, notas fiscais e comprovantes) ficam fora do escopo da disciplina; Gabriel levará a ideia ao grupo para avaliar continuidade.
    5. **Hospedagem:** o sistema segue no plano gratuito; a migração para um plano pago fica para quando a creche precisar.
    6. **Deploy:** será transferido para uma conta da cliente na Vercel ao fim da disciplina.

    ## Tarefas realizadas

    - Criação de usuário e acesso da cliente ao sistema publicado.
    - Demonstração dos casos de uso de fichas, documentos digitais, alocação de alunos e consulta de registros, seguindo o checklist de cenários.
    - Validação do visual com a cliente.
    - Levantamento de duas melhorias (JPEG e validação de idade) e de uma funcionalidade nova (documentos administrativos).

    ## Pendências

    - **Equipe de desenvolvimento:** permitir anexos em JPEG.
    - **Equipe de desenvolvimento:** implementar a validação de idade por turma na matrícula.
    - **Equipe de desenvolvimento:** ajustar as mensagens de erro que diferem do caso de uso ("arquivo indisponível" no download e a mensagem marcada nas fichas).
    - **Gabriel:** levar ao grupo a demanda de documentos administrativos e avaliar a continuidade do projeto.
    - **Equipe:** se houver continuidade, confirmar com a cliente se os documentos administrativos seguem modelo fixo ou são avulsos.
    - **Equipe:** gravar o vídeo da entrega e fazer a apresentação na disciplina.
    - **Pedro e equipe:** transferir o deploy para uma conta da cliente na Vercel após a disciplina.