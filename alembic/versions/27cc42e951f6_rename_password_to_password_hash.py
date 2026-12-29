"""rename password to password_hash

Revision ID: 27cc42e951f6
Revises: 53515e5a525a
Create Date: 2026-09-07 15:21:31.505648

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '27cc42e951f6'
down_revision: Union[str, Sequence[str], None] = '53515e5a525a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column(
        "users",
        "password",
        new_column_name="password_hash",
    )

    op.create_index(
        op.f("ix_users_email"),
        "users",
        ["email"],
        unique=True,
    )


def downgrade() -> None:
    op.drop_index(
        op.f("ix_users_email"),
        table_name="users",
    )

    op.alter_column(
        "users",
        "password_hash",
        new_column_name="password",
    )
