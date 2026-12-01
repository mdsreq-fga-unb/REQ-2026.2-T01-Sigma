"""Rotas de documentos digitais do card do aluno (UC05 / issue #138)."""
from typing import Annotated

from fastapi import APIRouter, Depends, File, Form, Response, UploadFile, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import Usuario
from app.schemas.documento import DocumentosAlunoResponse
from app.services import service_documento

router = APIRouter(prefix="/alunos", tags=["Documentos"])

_DESCRICAO_TIPO = (
    "Tipo do documento: o nome como aparece na tela ou o código, sem diferença de maiúsculas e acentos. "
    "Opções: " + "; ".join(
        f"{service_documento.ROTULOS_TIPO_DOCUMENTO[tipo]} ({tipo.name})"
        for tipo in service_documento.ORDEM_TIPOS_DOCUMENTO
    ) + "."
)

SessaoBanco = Annotated[Session, Depends(get_db)]
UsuarioAtual = Annotated[Usuario, Depends(get_current_user)]

_RESPOSTAS_AUTENTICACAO = {
    401: {"description": "Token ausente, inválido ou expirado."},
    403: {"description": "Conta inativa."},
}


def _resposta_pdf_anexo(conteudo: bytes, nome_arquivo: str, resposta_base: Response) -> Response:
    resposta = Response(
        content=conteudo,
        media_type="application/pdf",
        headers={
            "Content-Disposition": service_documento.content_disposition_anexo(nome_arquivo),
            "Cache-Control": "no-store",
        },
    )
    for nome, valor in resposta_base.headers.items():
        if nome.lower() not in {"content-length", "content-type"}:
            resposta.headers[nome] = valor
    return resposta


@router.get(
    "/{id_aluno}/documentos",
    response_model=DocumentosAlunoResponse,
    status_code=status.HTTP_200_OK,
    summary="Listar documentos digitais anexados ao card (UC05)",
    responses={
        200: {"description": "Lista de documentos anexados e data do aceite do termo de compromisso."},
        **_RESPOSTAS_AUTENTICACAO,
        404: {"description": "Aluno não encontrado."},
        503: {"description": "Falha de conexão com o banco de dados."},
    },
)
def listar_documentos(id_aluno: int, db: SessaoBanco, _usuario: UsuarioAtual):
    return service_documento.listar_documentos(db, id_aluno)


@router.post(
    "/{id_aluno}/documentos",
    response_model=DocumentosAlunoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Anexar documento digital em PDF (FP01 / RF14)",
    responses={
        201: {"description": "Documento anexado com sucesso."},
        **_RESPOSTAS_AUTENTICACAO,
        404: {"description": "Aluno não encontrado."},
        409: {"description": "Matrícula inativa ou documento desse tipo já anexado."},
        413: {"description": "Arquivo acima do limite permitido."},
        422: {"description": "Formato de arquivo inválido (somente PDF) ou tipo inválido."},
        503: {"description": "Falha ao salvar no armazenamento ou banco de dados."},
    },
)
async def anexar_documento(
    id_aluno: int,
    db: SessaoBanco,
    usuario: UsuarioAtual,
    tipo: Annotated[str, Form(description=_DESCRICAO_TIPO, examples=["Certidão de nascimento"])],
    arquivo: Annotated[UploadFile, File(description="Arquivo em formato PDF.")],
):
    return await service_documento.anexar_documento(db, id_aluno, tipo, arquivo, usuario)


@router.put(
    "/{id_aluno}/documentos/{id_doc}",
    response_model=DocumentosAlunoResponse,
    status_code=status.HTTP_200_OK,
    summary="Substituir documento digital anexado (FA01 / RF15)",
    responses={
        200: {"description": "Documento substituído com sucesso."},
        **_RESPOSTAS_AUTENTICACAO,
        404: {"description": "Aluno ou documento não encontrado."},
        409: {"description": "Matrícula inativa."},
        413: {"description": "Arquivo acima do limite permitido."},
        422: {"description": "Formato de arquivo inválido (somente PDF)."},
        503: {"description": "Falha ao salvar no armazenamento ou banco de dados."},
    },
)
async def substituir_documento(
    id_aluno: int,
    id_doc: int,
    db: SessaoBanco,
    usuario: UsuarioAtual,
    arquivo: Annotated[UploadFile, File(description="Novo arquivo em formato PDF.")],
):
    return await service_documento.substituir_documento(db, id_aluno, id_doc, arquivo, usuario)


@router.get(
    "/{id_aluno}/documentos/{id_doc}/arquivo",
    status_code=status.HTTP_200_OK,
    summary="Baixar documento digital anexado em PDF (FA02 / RF16)",
    responses={
        200: {
            "description": "Arquivo PDF para download.",
            "content": {"application/pdf": {"schema": {"type": "string", "format": "binary"}}},
        },
        **_RESPOSTAS_AUTENTICACAO,
        404: {"description": "Aluno ou documento não encontrado."},
        503: {"description": "Arquivo indisponível no armazenamento ou falha de conexão."},
    },
)
def baixar_documento(
    id_aluno: int,
    id_doc: int,
    db: SessaoBanco,
    _usuario: UsuarioAtual,
    response: Response,
):
    conteudo, nome_arquivo = service_documento.obter_arquivo_documento(db, id_aluno, id_doc)
    return _resposta_pdf_anexo(conteudo, nome_arquivo, response)
