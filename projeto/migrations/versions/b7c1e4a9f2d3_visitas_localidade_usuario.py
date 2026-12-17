"""Visitas por QR code: tabelas localidade e visita, e coluna nome em usuario

Revision ID: b7c1e4a9f2d3
Revises: 72cf06d85b9c
Create Date: 2026-12-15 17:40:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'b7c1e4a9f2d3'
down_revision = '72cf06d85b9c'
branch_labels = None
depends_on = None


def _tabela_vazia(bind, nome):
    return bind.execute(sa.text(f"SELECT COUNT(*) FROM {nome}")).scalar() == 0


def upgrade():
    bind = op.get_bind()
    insp = sa.inspect(bind)
    tabelas = insp.get_table_names()


    if 'usuario' not in tabelas:
        op.create_table(
            'usuario',
            sa.Column('id', sa.Integer(), nullable=False),
            sa.Column('nome', sa.String(length=120), nullable=True),
            sa.Column('email', sa.String(length=120), nullable=False),
            sa.Column('password_hash', sa.String(length=256), nullable=False),
            sa.PrimaryKeyConstraint('id'),
        )
        op.create_index(op.f('ix_usuario_email'), 'usuario', ['email'], unique=True)
    elif 'nome' not in {c['name'] for c in insp.get_columns('usuario')}:
        with op.batch_alter_table('usuario', schema=None) as batch_op:
            batch_op.add_column(sa.Column('nome', sa.String(length=120), nullable=True))


    for nome in ('visita', 'localidade'):
        if nome in tabelas:
            if not _tabela_vazia(bind, nome):
                raise RuntimeError(
                    f"A tabela '{nome}' já tem dados e tem um formato antigo; ajuste-a manualmente "
                    "(colunas novas: localidade.slug único, localidade.conteudo_id/endereco opcionais)."
                )
            op.drop_table(nome)

    op.create_table(
        'localidade',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('slug', sa.String(length=80), nullable=False),
        sa.Column('nome', sa.String(length=120), nullable=False),
        sa.Column('endereco', sa.String(length=120), nullable=True),
        sa.Column('conteudo_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['conteudo_id'], ['conteudo.id']),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('slug'),
    )
    op.create_table(
        'visita',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('usuario_id', sa.Integer(), nullable=False),
        sa.Column('localidade_id', sa.Integer(), nullable=False),
        sa.Column('data_hora', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['localidade_id'], ['localidade.id']),
        sa.ForeignKeyConstraint(['usuario_id'], ['usuario.id']),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('usuario_id', 'localidade_id', name='uq_visita_usuario_localidade'),
    )


def downgrade():

    op.drop_table('visita')
    op.drop_table('localidade')
