"""Alocação de alunos em turmas e busca de alunos (UC07 / RF13 / RF21).

As regras de alocação são checadas nesta ordem (ver a issue do UC07). Erros de negócio sobem
como ErroNegocio e viram HTTP em `tratar_erro_negocio`. Toda falha antes do commit faz rollback,
para liberar os bloqueios de linha.
"""
import logging

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.exceptions import (
    AlunoJaAlocadoError,
    AlunoNaoEncontradoError,
    ErroNegocio,
    ServidorIndisponivelError,
    TurmaDeOutraEtapaError,
    TurmaInativaError,
    TurmaNaoEncontradaError,
)
from app.models.aluno import Aluno, StatusAluno
from app.models.turma import StatusTurma
from app.repository import repository_aluno
from app.schemas.aluno import (
    AlunoBuscaItem,
    AlunoVisaoGeralResponse,
    AlunosBuscaResponse,
    TurmaResumoCard,
)
from app.schemas.etapa import EtapaResumo
from app.services import service_aluno, service_status_matricula

logger = logging.getLogger(__name__)

MENSAGEM_ALOCACAO_FALHOU = "Não foi possível concluir a alocação. Tente novamente."


def alocar_turma(
    db: Session,
    id_aluno: int,
    id_turma: int,
    transferir: bool,
) -> AlunoVisaoGeralResponse:
    """Vincula o aluno à turma (ou troca de turma, com `transferir`). Tudo em uma transação."""
    try:
        # Regra 1: o aluno precisa existir. O bloqueio de linha é mantido até o commit.
        aluno = repository_aluno.buscar_aluno_para_alocacao(db, id_aluno)
        if aluno is None:
            raise AlunoNaoEncontradoError()

        matricula = service_aluno._selecionar_matricula(aluno)
        if matricula is None:
            raise AlunoNaoEncontradoError("Matrícula do aluno não encontrada.")

        # Regra 2: card inativo não altera alocação (RN10).
        service_status_matricula.garantir_editavel(matricula)

        # Regra 3: a turma precisa existir.
        turma = repository_aluno.buscar_turma_para_alocacao(db, id_turma)
        if turma is None:
            raise TurmaNaoEncontradaError()

        # Regra 4: a turma precisa estar ativa (RN11).
        if turma.status != StatusTurma.ATIVO:
            raise TurmaInativaError()

        # Regra 5: a turma precisa ser da etapa da matrícula do aluno.
        if turma.id_etapa != matricula.id_etapa:
            raise TurmaDeOutraEtapaError()

        # Regra 7: já está nessa turma; nada muda.
        if aluno.turma_id == turma.id:
            db.commit()
        # Regra 6: já tem outra turma e não pediu transferência.
        elif aluno.turma_id is not None and not transferir:
            raise AlunoJaAlocadoError()
        # Alocação ou transferência.
        else:
            aluno.turma_id = turma.id
            db.commit()
    except ErroNegocio:
        db.rollback()  # libera os bloqueios antes de devolver o erro
        raise
    except SQLAlchemyError as exc:
        db.rollback()
        logger.error("Falha ao alocar aluno em turma: %s", type(exc).__name__)
        raise ServidorIndisponivelError(MENSAGEM_ALOCACAO_FALHOU) from exc

    return service_aluno.obter_visao_geral_aluno(db, id_aluno)


def _item_busca(aluno: Aluno) -> AlunoBuscaItem:
    """Uma linha da busca: turma e etapa vêm da matrícula e da turma atuais; status é o do card."""
    matricula = service_aluno._selecionar_matricula(aluno)
    turma = aluno.turma

    if matricula is None:
        status_card = "INATIVO" if aluno.status == StatusAluno.INATIVO else "PENDENTE"
        etapa = None
    else:
        fichas = service_status_matricula.status_fichas_matricula(matricula)
        status_card = service_status_matricula.calcular_status_matricula(matricula, fichas)
        etapa = EtapaResumo(id=matricula.etapa.id, nome=matricula.etapa.nome) if matricula.etapa else None

    turma_resumo = (
        TurmaResumoCard(
            id=turma.id,
            nome=turma.nome,
            turno=turma.turno.value if turma.turno else None,
            status=turma.status.value,
        )
        if turma is not None
        else None
    )

    return AlunoBuscaItem(
        id_aluno=aluno.id,
        nome=aluno.nome,
        data_nasc=aluno.data_nasc,
        turma=turma_resumo,
        etapa=etapa,
        status=status_card,
    )


def buscar_alunos(
    db: Session,
    busca: str | None,
    status: StatusAluno | None,
    id_turma: int | None,
    pagina: int,
    tamanho: int,
) -> AlunosBuscaResponse:
    """Busca paginada de alunos por nome (RF21), com filtros opcionais de status e turma."""
    alunos, total = repository_aluno.listar_alunos(db, busca, status, id_turma, pagina, tamanho)
    return AlunosBuscaResponse(
        itens=[_item_busca(aluno) for aluno in alunos],
        total=total,
        totalCadastrados=repository_aluno.contar_alunos(db),
        pagina=pagina,
        tamanho=tamanho,
    )
