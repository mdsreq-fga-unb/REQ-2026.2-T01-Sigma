"""Rotas do card do aluno e visão geral (UC04 / issue #108)."""
from typing import Annotated

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import Usuario
from app.schemas.aluno import (
    AlocacaoAlunoTurma,
    AlunoCardCreate,
    AlunosBuscaResponse,
    AlunoVisaoGeralResponse,
    StatusCardAluno,
)
from app.schemas.historico import FichaHistorico, HistoricoResponse, PeriodoHistorico
from app.services import service_aluno, service_alocacao, service_historico_card

router = APIRouter(prefix="/alunos", tags=["Alunos"])

SessaoBanco = Annotated[Session, Depends(get_db)]
UsuarioAtual = Annotated[Usuario, Depends(get_current_user)]

_RESPOSTAS_AUTENTICACAO = {
    401: {"description": "Token ausente, inválido ou expirado."},
    403: {"description": "Conta inativa."},
}


@router.post(
    "",
    response_model=AlunoVisaoGeralResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar novo card de aluno (FP01 / RF08)",
    responses={
        201: {"description": "Card do aluno, responsável e matrícula criados."},
        **_RESPOSTAS_AUTENTICACAO,
        404: {"description": "Etapa não encontrada."},
        409: {"description": "CPF ou NIS já cadastrado para outro aluno."},
        422: {"description": "Campos obrigatórios faltantes ou dados inválidos."},
        503: {"description": "Falha de conexão com o banco de dados. Nada foi salvo."},
    },
)
def cadastrar_card_aluno(
    dados: AlunoCardCreate,
    db: SessaoBanco,
    usuario: UsuarioAtual,
):
    return service_aluno.criar_card_aluno(db, dados, usuario)


@router.get(
    "/{id_aluno}",
    response_model=AlunoVisaoGeralResponse,
    status_code=status.HTTP_200_OK,
    summary="Obter visão geral do card do aluno (UC04)",
    responses={
        200: {"description": "Visão geral consolidada do card do aluno."},
        **_RESPOSTAS_AUTENTICACAO,
        404: {"description": "Aluno não encontrado."},
        503: {"description": "Falha de conexão com o banco de dados."},
    },
)
def obter_visao_geral(id_aluno: int, db: SessaoBanco, _usuario: UsuarioAtual):
    return service_aluno.obter_visao_geral_aluno(db, id_aluno)


@router.get(
    "/{id_aluno}/historico",
    response_model=HistoricoResponse,
    status_code=status.HTTP_200_OK,
    summary="Consultar o histórico de edições do card do aluno (FA04 / RF17)",
    description="Somente leitura: uma linha por campo alterado, da mais recente para a mais antiga. "
    "Não traz exportações de PDF. Campos sensíveis vêm sem valores (LGPD). Funciona também para card inativo.",
    responses={
        200: {"description": "Histórico (lista vazia se nada combinar com os filtros)."},
        **_RESPOSTAS_AUTENTICACAO,
        404: {"description": "Aluno não encontrado."},
        422: {"description": "Filtro ou paginação inválidos."},
        503: {"description": "Falha de conexão com o banco de dados."},
    },
)
def consultar_historico(
    id_aluno: int,
    db: SessaoBanco,
    _usuario: UsuarioAtual,
    ficha: Annotated[FichaHistorico | None, Query(description="Origem da alteração. Omitido: todas.")] = None,
    usuario_id: Annotated[int | None, Query(ge=1, description="Autor das alterações.")] = None,
    periodo: Annotated[PeriodoHistorico, Query(description="Últimos 7, 30 ou 90 dias, ou todos.")] = PeriodoHistorico.TRINTA_DIAS,
    page: Annotated[int, Query(ge=1)] = 1,
    page_size: Annotated[int, Query(ge=1, le=100)] = 10,
):
    return service_historico_card.consultar_historico(
        db, id_aluno, ficha=ficha, usuario_id=usuario_id, periodo=periodo, page=page, page_size=page_size
    )


@router.get(
    "",
    response_model=AlunosBuscaResponse,
    status_code=status.HTTP_200_OK,
    summary="Listar e buscar alunos, com filtros e paginação (UC08 / RF21)",
    description="Lista os cards de aluno em ordem de nome. Busca opcional por nome completo ou parcial "
    "e filtros por status do card (ATIVO, PENDENTE ou INATIVO, RN03) e por turma. "
    "`total` conta os resultados do filtro; `total_cadastrados`, todos os cards. "
    "Sem resultado, devolve 200 com lista vazia.",
    responses={
        200: {"description": "Página de alunos (lista vazia se nada combinar com os filtros)."},
        **_RESPOSTAS_AUTENTICACAO,
        422: {"description": "Filtro ou paginação inválidos."},
        503: {"description": "Falha de conexão com o banco de dados."},
    },
)
def buscar_alunos(
    db: SessaoBanco,
    _usuario: UsuarioAtual,
    busca: Annotated[str | None, Query(max_length=100, description="Trecho do nome do aluno.")] = None,
    status_aluno: Annotated[
        StatusCardAluno | None, Query(alias="status", description="Status do card: ATIVO, PENDENTE ou INATIVO.")
    ] = None,
    id_turma: Annotated[int | None, Query(ge=1, description="Alunos alocados nesta turma.")] = None,
    pagina: Annotated[int, Query(ge=1)] = 1,
    tamanho: Annotated[int, Query(ge=1, le=100)] = 20,
):
    return service_alocacao.buscar_alunos(db, busca, status_aluno, id_turma, pagina, tamanho)


@router.patch(
    "/{id_aluno}/turma",
    response_model=AlunoVisaoGeralResponse,
    status_code=status.HTTP_200_OK,
    summary="Alocar o aluno em uma turma ou transferi-lo (FP01 / FA02 / RF13)",
    description="Vincula o aluno a uma turma ativa da mesma etapa da matrícula. Se o aluno já tem turma, "
    "só troca com `transferir: true`. Tudo roda em uma transação: em caso de falha, nada é alterado.",
    responses={
        200: {"description": "Visão geral do card, já com turma, etapa e status recalculados."},
        **_RESPOSTAS_AUTENTICACAO,
        404: {"description": "Aluno ou turma não encontrado."},
        409: {"description": "Card inativo, turma inativa ou aluno já alocado sem `transferir: true`."},
        422: {"description": "Turma de outra etapa ou corpo inválido (ex.: `id_turma` ausente)."},
        503: {"description": "Falha de conexão com o banco de dados. Nada foi alterado."},
    },
)
def alocar_aluno_turma(
    id_aluno: int,
    dados: AlocacaoAlunoTurma,
    db: SessaoBanco,
    _usuario: UsuarioAtual,
):
    return service_alocacao.alocar_turma(db, id_aluno, dados.id_turma, dados.transferir)


@router.patch(
    "/{id_aluno}/inativar",
    response_model=AlunoVisaoGeralResponse,
    status_code=status.HTTP_200_OK,
    summary="Inativar o card do aluno (FA02 / RF11)",
    description="Os dados não são apagados. O card passa a ser somente consulta (RN10).",
    responses={
        200: {"description": "Visão geral do card, já com status INATIVO."},
        **_RESPOSTAS_AUTENTICACAO,
        404: {"description": "Aluno não encontrado."},
        409: {"description": "O card já está inativo."},
        503: {"description": "Falha de conexão com o banco de dados. Nada foi alterado."},
    },
)
def inativar_aluno(
    id_aluno: int,
    db: SessaoBanco,
    usuario: UsuarioAtual,
):
    return service_aluno.inativar_card_aluno(db, id_aluno, usuario)


@router.patch(
    "/{id_aluno}/reativar",
    response_model=AlunoVisaoGeralResponse,
    status_code=status.HTTP_200_OK,
    summary="Reativar o card do aluno (FA03 / RF12)",
    description="O card volta a ficar editável; o status é recalculado pelas fichas e pela turma.",
    responses={
        200: {"description": "Visão geral do card, já com o status recalculado."},
        **_RESPOSTAS_AUTENTICACAO,
        404: {"description": "Aluno não encontrado."},
        409: {"description": "O card já está ativo."},
        503: {"description": "Falha de conexão com o banco de dados. Nada foi alterado."},
    },
)
def reativar_aluno(
    id_aluno: int,
    db: SessaoBanco,
    usuario: UsuarioAtual,
):
    return service_aluno.reativar_card_aluno(db, id_aluno, usuario)
