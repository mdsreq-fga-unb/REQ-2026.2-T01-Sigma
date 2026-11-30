# SIGMA – Frontend

Interface web do SIGMA (Next.js 16 + React 19 + Axios + TypeScript).

## Como rodar

### Opção 1: com Docker (recomendado)

Na raiz do projeto, crie o arquivo `.env` a partir do exemplo do backend e ajuste os valores
necessários, especialmente `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`,
`JWT_SECRET_KEY`, `ADMIN_EMAIL` e `ADMIN_PASSWORD`.

```bash
cd ..
cp .env.exemple .env
# ajuste as variáveis do .env

docker compose up --build
```

Acesse:

- Frontend: `http://localhost:3000`
- Backend (API): `http://localhost:8001`
- Documentação Swagger: `http://localhost:8001/docs` (ou conforme porta exposta)

O serviço `frontend` no Docker Compose usa a API real via rewrite/proxy (`/api/backend`).
Em banco novo, crie o primeiro admin:

```bash
docker compose exec -T backend python -m app.scripts.seed_admin
```

### Opção 2: localmente com Node.js

Requisitos: Node.js 20+.

```bash
cd frontend
npm install
npm run dev
```

Acesse [http://localhost:3000](http://localhost:3000).

## Backend, mock e integração com a API

O frontend consome a API em `NEXT_PUBLIC_API_URL`. **O padrão agora é o backend real**, via rewrite do Next: o navegador chama `/api/backend/*` (mesma origem) e o servidor Next encaminha para `BACKEND_URL` (`next.config.ts`). O cliente HTTP ([src/services/api.ts](src/services/api.ts)) envia o token `Bearer`, persiste o `X-Renewed-Token` quando presente e redireciona para `/login` em `401` fora da tela de autenticação.

```env
NEXT_PUBLIC_API_URL=/api/backend
BACKEND_URL=http://127.0.0.1:8001   # local; no Docker Compose: http://backend:8000
SIGMA_API_MOCK=false
```

Essas variáveis já estão em `.env.development` (carregado por `npm run dev`). Suba a API com `uvicorn app.main:app --port 8001` (ou `docker compose up backend`, que publica a 8001) e o banco com `alembic upgrade head` + `python -m app.scripts.seed_admin` para criar o primeiro administrador.

- **Modo mock (apenas para prototipar sem API):** troque para `NEXT_PUBLIC_API_URL=/api/mock` e `SIGMA_API_MOCK=true`. As rotas em `src/app/api/mock/*` servem dados em memória; elas respondem 503 quando `SIGMA_API_MOCK=false`.
- Não configure `NEXT_PUBLIC_API_URL=http://localhost:8001` diretamente: o navegador perderia a mesma origem e o header de renovação de token.

**Contratos consumidos do backend:**

| Tela / ação | Endpoint |
| --- | --- |
| Login / sessão / logout | `POST /auth/login`, `GET /auth/me`, `POST /auth/logout` |
| Lista e busca de alunos (RF21) | `GET /alunos?busca=&status=&id_turma=&pagina=&tamanho=` |
| Criar / abrir card (UC04) | `POST /alunos`, `GET /alunos/{id_aluno}` |
| Inativar / reativar card (RF11, RF12) | `PATCH /alunos/{id_aluno}/inativar`, `PATCH /alunos/{id_aluno}/reativar` |
| Vincular / transferir turma (RF13) | `PATCH /alunos/{id_aluno}/turma` `{ id_turma, transferir }` |
| Histórico de edições (RF17) | `GET /alunos/{id_aluno}/historico` |
| Fichas e termos (UC04) | `GET/PUT /matriculas/{id_matricula}/{requerimento\|socioeconomica\|termo-imagem\|termo-saida\|termo-compromisso}` e `.../pdf` |
| Texto oficial do termo de imagem | `GET /termos/uso-imagem/texto` |
| Documentos digitais (UC05) | `GET/POST /alunos/{id}/documentos`, `PUT /alunos/{id}/documentos/{id_doc}`, `GET .../{id_doc}/arquivo` |
| Usuários (UC02) | `GET/POST /usuarios`, `PATCH /usuarios/{id}/inativar\|reativar`, `PUT /usuarios/redefinir-senha` |
| Turmas e etapas (UC06) | `GET/POST /turmas`, `PATCH /turmas/{id}/inativar\|reativar`, `GET/POST /etapas` |

**Observações de contrato:**
- A busca de alunos ignora maiúsculas, minúsculas e acentos (RF21) e devolve `total` (resultado do filtro) e `totalCadastrados` (todos os cards).
- `PATCH /alunos/{id}/turma` exige `transferir: true` quando o aluno já tem turma; o frontend envia automaticamente.
- Erros de negócio com distinção na tela (ex.: `MATRICULA_INATIVA`, `STATUS_INVALIDO`, `TURMA_INATIVA`, `FORMATO_INVALIDO`) chegam como `{ "detail": { "code": "...", "message": "..." } }`; os demais seguem o formato padrão do FastAPI (`detail` string ou lista de validação).
- A reativação de turma existe no backend (`PATCH /turmas/{id}/reativar`) e é usada pelo modal de status.

## Scripts

```bash
npm run dev       # servidor de desenvolvimento
npm run build     # build de produção
npm run start     # inicia build de produção
npm run lint      # ESLint
npm run typecheck # verificação TypeScript
```