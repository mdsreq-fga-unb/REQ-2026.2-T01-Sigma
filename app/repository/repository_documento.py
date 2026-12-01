"""Acesso ao banco para documentos digitais do aluno (UC05).

Este módulo não faz `commit`: a transação é controlada pelo service (FE03).
"""
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.models.aluno import Aluno
from app.models.documento import Documento, TipoDocumento
from app.models.matricula import Matricula
from app.repository.repository_matricula import id_possivel


def buscar_aluno_com_documentos(db: Session, id_aluno: int) -> Aluno | None:
    """Carrega o aluno com suas matrículas, termo de compromisso e documentos anexados."""
    if not id_possivel(id_aluno):
        return None
    consulta = (
        select(Aluno)
        .where(Aluno.id == id_aluno)
        .options(
            selectinload(Aluno.matriculas).joinedload(Matricula.termo_compromisso),
            selectinload(Aluno.matriculas).selectinload(Matricula.documentos),
        )
    )
    return db.scalars(consulta).unique().first()


def buscar_documento_da_matricula(db: Session, id_matricula: int, id_doc: int) -> Documento | None:
    if not id_possivel(id_doc):
        return None
    consulta = select(Documento).where(
        Documento.id == id_doc,
        Documento.id_matricula == id_matricula,
    )
    return db.scalars(consulta).first()


def buscar_documento_por_tipo(db: Session, id_matricula: int, tipo: TipoDocumento) -> Documento | None:
    consulta = select(Documento).where(
        Documento.id_matricula == id_matricula,
        Documento.tipo == tipo,
    )
    return db.scalars(consulta).first()
