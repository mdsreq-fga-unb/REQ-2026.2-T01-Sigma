"""Busca de alunos sem acentos: habilita a extensão unaccent do PostgreSQL

Revision ID: c2e5a7b9d1f3
Revises: b7d1e4f2a8c9
Create Date: 2026-11-29 10:10:00

RF21: a busca por nome ignora maiúsculas, minúsculas e acentos. O repository usa
`unaccent(...)` para comparar; sem a extensão, `GET /alunos?busca=` falha.
"""
from typing import Sequence, Union

from alembic import op


# revision identifiers, used by Alembic.
revision: str = 'c2e5a7b9d1f3'
down_revision: Union[str, Sequence[str], None] = 'b7d1e4f2a8c9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS unaccent")


def downgrade() -> None:
    # Mantém a extensão: outros objetos do banco podem depender dela.
    pass
