"""adiciona o tipo de auditoria para a troca da própria senha (issue #136)

Revision ID: a7c2e9d4f1b3
Revises: c2e5a7b9d1f3
Create Date: 2026-11-29 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op


revision: str = "a7c2e9d4f1b3"
down_revision: Union[str, Sequence[str], None] = "c2e5a7b9d1f3"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    bind = op.get_bind()
    if bind.engine.name == "postgresql":
        op.execute("ALTER TYPE tipo ADD VALUE IF NOT EXISTS 'ALTERACAO_SENHA'")


def downgrade() -> None:
    # O PostgreSQL não remove valores de um enum; registros com esse tipo continuariam válidos.
    pass
