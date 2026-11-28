# Registros de Validação e Evidências do DoD

Esta seção reúne os checklists de funcionalidades elaborados pela liderança da equipe e validados com a representante da Creche Estação Vida. Os documentos são apresentados em PDF para preservar o registro validado e facilitar sua consulta pela equipe.

Os PDFs disponíveis registram os fluxos e comportamentos funcionais contemplados na validação de cada Caso de Uso. Eles constituem evidências de validação funcional e de alinhamento do escopo com a cliente. **Não substituem, isoladamente, os demais registros técnicos previstos no DoD**, como evidências de testes, integração, revisão de código, análise de requisitos não funcionais e atualização da documentação.

## Identificação mínima de cada registro

Ao consultar um checklist, o registro deve permitir identificar:

- **Objeto:** qual Caso de Uso e quais fluxos foram apresentados;
- **Versão:** qual revisão do caso de uso ou qual versão atualizada do checklist;
- **Participantes:** quem elaborou e quem participou da validação;
- **Resultado:** quais cenários foram aprovados, rejeitados, alterados ou deixados pendentes;
- **Encaminhamento:** decisões adotadas, pendências abertas e sua referência para ata, PR ou revisão posterior.

Os PDFs abaixo identificam o objeto e os fluxos descritos. O texto recuperável dos PDFs não registra data, participantes nem resultado individual por cenário. Essas informações, quando confirmadas em ata ou outra gravação, devem ser relacionadas a este registro e não presumidas.

## Registros disponíveis

| Caso de Uso | Objeto avaliado | Versão/documento | Participantes | Resultado recuperável | Pendências / encaminhamento | Acesso |
|---|---|---|---|---|---|---|
| **UC01 — Gerenciar Autenticação** | Login, logout, credenciais inválidas, acesso não autenticado, falha de conexão, bloqueio temporário e conta inativa. | Checklist de funcionalidades do UC01, versão do PDF correspondente a UC01 v2.0. | Não registrado no conteúdo do PDF. | Apenas os cenários descritos no checklist são recuperáveis; aprovação/rejeição individual não consta do PDF. | Relacionar ata e gravação, se houver validação desse objeto. | [Abrir PDF](pdfs/UC01_Gerenciar_Autenticar.pdf) |
| **UC02 — Gerenciar Usuários Administrativos** | Cadastro, cancelamento, inativação e reativação, e-mail, campos obrigatórios, senha e conectividade. | Checklist de funcionalidades do UC02, versão do PDF correspondente a UC02 v2.0. | Não registrado no conteúdo do PDF. | Os fluxos estão descritos; aprovação/rejeição individual não consta do PDF. | Os fluxos inativação/reativação devem permanecer vinculados à especificação do UC02 até serem formalmente revisados. | [Abrir PDF](pdfs/UC02_Gerenciar_Usuarios_Administrativos.pdf) |
| **UC06 — Gerenciar Estrutura Escolar** | Cadastro de etapas e turmas, cancelamento, operações pós-MVP e requisitos não funcionais. | Checklist atualizado do UC06, versão do PDF atualizada. | Não registrado no conteúdo do PDF. | Os cenários e a separação Pós-MVP estão descritos; aprovação/rejeição individual não consta do PDF. | Vincular os cenários aprovados à ata, à versão do caso de uso e aos testes/PRs correspondentes. | [Abrir PDF](pdfs/UC06_Gerenciar_Estrutura_Escolar_atualizado.pdf) |

## Visualização dos documentos

### UC01 — Gerenciar Autenticação

<details>
<summary>Visualizar checklist validado do UC01</summary>

<iframe src="pdfs/UC01_Gerenciar_Autenticar.pdf" width="100%" height="650" title="Checklist de funcionalidades do UC01" loading="lazy"></iframe>

Caso a visualização incorporada não esteja disponível no navegador, <a href="pdfs/UC01_Gerenciar_Autenticar.pdf" target="_blank" rel="noopener">abra o PDF em uma nova aba</a>.

</details>

### UC02 — Gerenciar Usuários Administrativos

<details>
<summary>Visualizar checklist validado do UC02</summary>

<iframe src="pdfs/UC02_Gerenciar_Usuarios_Administrativos.pdf" width="100%" height="650" title="Checklist de funcionalidades do UC02" loading="lazy"></iframe>

Caso a visualização incorporada não esteja disponível no navegador, <a href="pdfs/UC02_Gerenciar_Usuarios_Administrativos.pdf" target="_blank" rel="noopener">abra o PDF em uma nova aba</a>.

</details>

### UC06 — Gerenciar Estrutura Escolar

<details>
<summary>Visualizar checklist atualizado do UC06</summary>

<iframe src="pdfs/UC06_Gerenciar_Estrutura_Escolar_atualizado.pdf" width="100%" height="650" title="Checklist de funcionalidades do UC06" loading="lazy"></iframe>

Caso a visualização incorporada não esteja disponível no navegador, <a href="pdfs/UC06_Gerenciar_Estrutura_Escolar_atualizado.pdf" target="_blank" rel="noopener">abra o PDF em uma nova aba</a>.

</details>

## Relação com os demais critérios do DoD

Os checklists acima registram a validação funcional. A tabela relaciona cada Caso de Uso aos demais critérios do [DoD](../9_dor_dod.md) (testes, integração e regressão, revisão de código, requisitos não funcionais e documentação). Nenhum fluxo é apresentado como tecnicamente concluído enquanto essas evidências não forem registradas.

| Caso de Uso | Fluxos no checklist validado | Implementação (PRs) | Demais evidências do DoD | Situação conforme o DoD |
|---|---|---|---|---|
| **UC01** | FP01, FA01, FE01 a FE05, sessão de 30 min (RN17) e restrição a usuários autenticados (RNF01) | Backend: [PR #55](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/55). Telas: [PR #60](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/60) | Sem registro de testes, integração, revisão e RNFs. O [registro de DoD do UC01](uc01-gerenciar_autenticar.md) existe, mas todos os campos estão "A preencher" | Implementado, com validação funcional. Conclusão técnica pendente de evidências |
| **UC02** | FP01, FA01 a FA03, FE01 a FE06 e restrição ao Administrador | Backend: [PR #61](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/61). Telas: [PR #60](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/60) | Sem registro de testes, integração, revisão e RNFs | Implementado, com validação funcional. Conclusão técnica pendente de evidências |
| **UC06** | FP01, FA01, FA02 e FE01 a FE06; RNF02 e RNF07. O FA03 e o FA04 são pós-MVP e não são considerados concluídos | Backend: [PR #57](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/57). Telas: [PR #60](https://github.com/mdsreq-fga-unb/REQ-2026.2-T01-Sigma/pull/60) | Sem registro de testes, integração, revisão e RNFs; o carregamento em menos de 2 s (RNF07) não tem medição registrada | Implementado, com validação funcional. Conclusão técnica pendente de evidências |

## Inclusão de novos registros

Quando um novo checklist em PDF for elaborado e validado:

1. Salve o PDF na pasta `pdfs/`, utilizando um nome que identifique o Caso de Uso e, quando necessário, a versão ou data do documento.
2. Acrescente uma linha correspondente na tabela **Registros disponíveis**.
3. Inclua uma subseção de visualização, copiando o bloco `<details>` de um registro existente e ajustando o nome e o caminho do arquivo.
4. Registre somente informações confirmadas, como responsável pela elaboração, data e resultado da validação. Não presuma datas ou aprovações que não estejam documentadas.
5. Confira a página localmente com `mkdocs serve` e confirme que o link abre o PDF.

O arquivo [modelo de registro](modelo.md) contém um bloco reutilizável para cadastrar os próximos documentos.
