"""Calidad (bueno, regular, corriente) y rendimiento (%) de cada precio de comprador.

Los compradores de Jaén pagan según la calidad y el rendimiento del pergamino; el estimado
usa la calidad regular. Los precios anteriores quedan sin calidad (se toman como regulares).

Revision ID: 0015
Revises: 0014
"""

import sqlalchemy as sa
from alembic import op

revision = "0015"
down_revision = "0014"


def upgrade() -> None:
    with op.batch_alter_table("local_price_observations") as batch:
        batch.add_column(sa.Column("quality", sa.String(12), nullable=True))
        batch.add_column(sa.Column("yield_pct", sa.Numeric(5, 2), nullable=True))


def downgrade() -> None:
    with op.batch_alter_table("local_price_observations") as batch:
        batch.drop_column("yield_pct")
        batch.drop_column("quality")
