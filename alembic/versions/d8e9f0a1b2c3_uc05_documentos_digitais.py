"""uc05: documentos digitais ligados à matrícula, novos tipos e auditoria

Revision ID: d8e9f0a1b2c3
Revises: c1d2e3f4a5b6
Create Date: 2026-11-28 22:45:00
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "d8e9f0a1b2c3"
down_revision: Union[str, Sequence[str], None] = "c1d2e3f4a5b6"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

NOVOS_TIPOS_OPERACAO = ("ANEXACAO_DOCUMENTO", "SUBSTITUICAO_DOCUMENTO")
NOVOS_TIPOS_DOCUMENTO = (
    "REQUERIMENTO_ASSINADO",
    "SOCIOECONOMICA_ASSINADA",
    "USO_IMAGEM_ASSINADO",
    "SAIDA_ASSINADO",
    "COMPROMISSO_ASSINADO",
)


def upgrade() -> None:
    for valor in NOVOS_TIPOS_OPERACAO:
        op.execute(f"ALTER TYPE tipo ADD VALUE IF NOT EXISTS '{valor}'")
    for valor in NOVOS_TIPOS_DOCUMENTO:
        op.execute(f"ALTER TYPE tipo_documento ADD VALUE IF NOT EXISTS '{valor}'")

    op.alter_column(
        "Documento",
        "nome",
        existing_type=sa.String(length=100),
        type_=sa.String(length=255),
        existing_nullable=False,
    )

    op.add_column("Documento", sa.Column("id_matricula", sa.Integer(), nullable=True))
    op.execute(
        """
        UPDATE "Documento" d
           SET id_matricula = rm.id_matricula
          FROM "RequerimentoMatricula" rm
         WHERE d.id_rm = rm.id
        """
    )
    op.alter_column("Documento", "id_matricula", existing_type=sa.Integer(), nullable=False)
    op.create_foreign_key(
        "fk_documento_matricula",
        "Documento",
        "Matricula",
        ["id_matricula"],
        ["id"],
    )
    op.create_unique_constraint(
        "uq_documento_matricula_tipo",
        "Documento",
        ["id_matricula", "tipo"],
    )
    op.drop_column("Documento", "id_rm")


def downgrade() -> None:
    op.add_column("Documento", sa.Column("id_rm", sa.Integer(), nullable=True))
    op.execute(
        """
        UPDATE "Documento" d
           SET id_rm = rm.id
          FROM "RequerimentoMatricula" rm
         WHERE rm.id_matricula = d.id_matricula
        """
    )
    op.alter_column("Documento", "id_rm", existing_type=sa.Integer(), nullable=False)
    op.create_foreign_key(
        "Documento_id_rm_fkey",
        "Documento",
        "RequerimentoMatricula",
        ["id_rm"],
        ["id"],
    )
    op.drop_constraint("uq_documento_matricula_tipo", "Documento", type_="unique")
    op.drop_constraint("fk_documento_matricula", "Documento", type_="foreignkey")
    op.drop_column("Documento", "id_matricula")
    op.alter_column(
        "Documento",
        "nome",
        existing_type=sa.String(length=255),
        type_=sa.String(length=100),
        existing_nullable=False,
    )
