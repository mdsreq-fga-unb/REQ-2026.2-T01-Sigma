"""UC02/UC04: novos tipos de Operacao (inativar/reativar aluno, reativar turma, redefinir senha)

Revision ID: b7d1e4f2a8c9
Revises: d8e9f0a1b2c3
Create Date: 2026-11-29 10:00:00

O Alembic não detecta valores novos em enum do PostgreSQL, por isso o comando é escrito à mão.
"""
from typing import Sequence, Union

from alembic import op


# revision identifiers, used by Alembic.
revision: str = 'b7d1e4f2a8c9'
down_revision: Union[str, Sequence[str], None] = 'd8e9f0a1b2c3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

NOVOS_TIPOS = (
    'INATIVACAO_ALUNO',
    'REATIVACAO_ALUNO',
    'REATIVACAO_TURMA',
    'REDEFINICAO_SENHA',
)


def upgrade() -> None:
    for valor in NOVOS_TIPOS:
        op.execute(f"ALTER TYPE tipo ADD VALUE IF NOT EXISTS '{valor}'")


def downgrade() -> None:
    # PostgreSQL não remove valor de enum. Recria o tipo sem os novos valores.
    # Falha se ainda existir registro de Operacao com algum deles (não apaga auditoria).
    lista_novos = ', '.join(f"'{v}'" for v in NOVOS_TIPOS)
    op.execute(
        """
        DO $$
        DECLARE
            valores text;
        BEGIN
            IF EXISTS (SELECT 1 FROM "Operacao" WHERE tipo::text IN (""" + lista_novos + """)) THEN
                RAISE EXCEPTION 'Existem registros de Operacao com os novos tipos: remova ou ajuste antes do downgrade';
            END IF;

            SELECT string_agg(quote_literal(e.enumlabel), ',' ORDER BY e.enumsortorder)
              INTO valores
              FROM pg_enum e
              JOIN pg_type t ON t.oid = e.enumtypid
             WHERE t.typname = 'tipo' AND e.enumlabel NOT IN (""" + lista_novos + """);

            ALTER TYPE tipo RENAME TO tipo_antigo;
            EXECUTE 'CREATE TYPE tipo AS ENUM (' || valores || ')';
            ALTER TABLE "Operacao" ALTER COLUMN tipo TYPE tipo USING tipo::text::tipo;
            DROP TYPE tipo_antigo;
        END $$;
        """
    )
