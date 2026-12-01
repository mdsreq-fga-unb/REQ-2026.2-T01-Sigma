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
| **UC01 — Gerenciar Autenticação** | Login, logout, credenciais inválidas, acesso não autenticado, falha de conexão, bloqueio temporário e conta inativa. | Checklist de funcionalidades do UC01, versão do PDF correspondente a UC01 v2.0. | Equipe SIGMA e representante da creche (validado em **16/11/2026**). | Cenários funcionais validados em walkthrough pelo sistema em 16/11/2026. | Complementar registro técnico com resultados da apresentação final de 30/11. | [Abrir PDF](pdfs/UC01_Gerenciar_Autenticar.pdf) |
| **UC02 — Gerenciar Usuários Administrativos** | Cadastro, cancelamento, inativação e reativação, e-mail, campos obrigatórios, senha e conectividade. | Checklist de funcionalidades do UC02, versão do PDF correspondente a UC02 v2.0. | Equipe SIGMA e representante da creche (validado em **16/11/2026**). | Cenários funcionais validados em walkthrough pelo sistema em 16/11/2026. | Fluxos de inativação/reativação seguem vinculados à especificação; redefinição de senha integrada no PR `#145`. | [Abrir PDF](pdfs/UC02_Gerenciar_Usuarios_Administrativos.pdf) |
| **UC06 — Gerenciar Estrutura Escolar** | Cadastro de etapas e turmas, cancelamento, operações pós-MVP e requisitos não funcionais. | Checklist atualizado do UC06, versão do PDF atualizada. | Equipe SIGMA e representante da creche (validado em **16/11/2026**). | Cenários e separação Pós-MVP (`FA03`/`FA04`) validados em 16/11/2026. | Medição de `RNF07` registrada em 30/11 (`p95 <= 1,26 s`); aguarda fechamento geral da entrega. | [Abrir PDF](pdfs/UC06_Gerenciar_Estrutura_Escolar_atualizado.pdf) |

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

| Caso de Uso | Fluxos no recorte do MVP | Implementação (PRs na `developer`) | Evidências técnicas e de RNFs (30/11/2026) | Lacunas de DoD em aberto | Situação conforme o DoD |
|---|---|---|---|---|---|
| **UC01** | `FP01`, `FA01`, `FA02`, `FE01`–`FE05` (`RN16`, `RN17`, `RNF01`, `RNF05`) | Backend: `#55`, `#65`; Telas: `#43`, `#60` | Checklist validado em `16/11`; testes `tests/test_auth.py` e `tests/test_security.py`; `RNF02` (`401`) verificado em `30/11`; `RNF05` medido em `30/11` (`3,09`–`6,52 s`, `FA02`) | Sem testes automatizados de frontend; revisão por pares não registrada nos PRs | Implementado e validado em `16/11`; conclusão técnica parcial (sem testes front) |
| **UC02** | `FP01`, `FA01`–`FA03`, `FE01`–`FE06` (`RNF02`, `RN18`, `RN20`) | Backend: `#61`, `#153`; Telas: `#60`, `#145` | Checklist validado em `16/11`; testes `tests/test_usuario.py` e `tests/test_redefinir_senha.py` | Sem testes automatizados de frontend; validação da tela de redefinição de senha prevista para `30/11` | Implementado e integrado; pendente validação final da troca de senha (`30/11`) |
| **UC04** | `FP01`, `FA01`, `FA04`, `FA05`, `FE01`–`FE04` (`FA02`/`FA03` Pós-MVP) | Backend: `#93`–`#99`, `#111`, `#128`, `#130`, `#133`, `#159`; Telas: `#71`, `#78`, `#106`, `#127`, `#135`, `#140`, `#145` | Testes `tests/test_aluno_card.py`, `test_requerimento.py`, `test_socioeconomica.py`, `test_termo_*.py`, `test_historico_*.py`, `test_service_pdf.py` | Sem testes automatizados de frontend; medição de `RNF08` (`< 5 s`) e aceite da cliente previstos para `30/11`; ajuste de nome do PDF (`#136`) | Implementado e integrado; pendente `#136`, medição `RNF08` e validação (`30/11`) |
| **UC05** | `FP01`, `FA01`, `FA02`, `FE01`–`FE03` (`RF14`–`RF16`, `RN05`) | Backend: `#149`, `#153`; Telas: `#142`, `#145` | Testes `tests/test_documentos.py`, `tests/test_documentos_pdf_reais.py`, `tests/test_documentos_tipo.py` | Sem testes automatizados de frontend; decisão final de retenção em `RF15` e aceite da cliente previstos para `30/11` | Implementado e integrado com liberação incremental; pendente validação (`30/11`) |
| **UC06** | `FP01`, `FP02`, `FA01`, `FA02`, `FE01`–`FE06` (`FA03`/`FA04` Pós-MVP) | Backend: `#57`, `#65`; Telas: `#53`, `#60` | Checklist validado em `16/11`; revisão aprovada no `#57` e `#65`; `tests/test_turmas_etapas.py`; `RNF07` medido em `30/11` (`p95 = 1,26 s` turmas / `1,06 s` etapas) | Sem testes automatizados de frontend | Implementado e validado em `16/11`; `RNF07` verificado |
| **UC07** | `FP01`, `FA01`, `FA02`, `FE01`–`FE06` (`RF13`, `RN02`) | Backend: `#148`; Telas: `#71`, `#145` | Testes `tests/test_alocacao_turma.py`; `RNF06` (`p95 = 1,75 s`) e `RNF07` (`p95 <= 1,26 s`) medidos em `30/11` | Sem testes automatizados de frontend; validação com a cliente prevista para `30/11` | Implementado e integrado; pendente validação (`30/11`) |
| **UC08** | `FP01`, `FA01`, `FE01`–`FE04` (`RF21`, `RF22`) | Backend: `#148`, `#153`; Telas: `#53`, `#71`, `#129`, `#145` | Testes `tests/test_lista_alunos.py`, `tests/test_integracao_frontend.py`; `RNF06` (`p95 = 1,75 s`) e `RNF07` (`p95 <= 1,26 s`) medidos em `30/11` | Sem testes automatizados de frontend; validação com a cliente prevista para `30/11` | Implementado e integrado; pendente validação (`30/11`) |

## Inclusão de novos registros

Quando um novo checklist em PDF for elaborado e validado:

1. Salve o PDF na pasta `pdfs/`, utilizando um nome que identifique o Caso de Uso e, quando necessário, a versão ou data do documento.
2. Acrescente uma linha correspondente na tabela **Registros disponíveis**.
3. Inclua uma subseção de visualização, copiando o bloco `<details>` de um registro existente e ajustando o nome e o caminho do arquivo.
4. Registre somente informações confirmadas, como responsável pela elaboração, data e resultado da validação. Não presuma datas ou aprovações que não estejam documentadas.
5. Confira a página localmente com `mkdocs serve` e confirme que o link abre o PDF.

O arquivo [modelo de registro](modelo.md) contém um bloco reutilizável para cadastrar os próximos documentos.
