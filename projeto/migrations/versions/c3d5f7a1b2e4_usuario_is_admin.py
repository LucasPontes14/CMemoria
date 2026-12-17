"""Administrador de conteudo: coluna is_admin em usuario

Revision ID: c3d5f7a1b2e4
Revises: b7c1e4a9f2d3
Create Date: 2026-12-16 08:40:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'c3d5f7a1b2e4'
down_revision = 'b7c1e4a9f2d3'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('usuario', schema=None) as batch_op:
        batch_op.add_column(sa.Column('is_admin', sa.Boolean(), server_default=sa.false(), nullable=False))


def downgrade():
    with op.batch_alter_table('usuario', schema=None) as batch_op:
        batch_op.drop_column('is_admin')
