"""add order_placed status to ck_customer_session_status

Revision ID: 0db8a255b535
Revises: 645fa625f7fd
Create Date: 2026-11-30 13:59:04.816961

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0db8a255b535'
down_revision: Union[str, Sequence[str], None] = '645fa625f7fd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

UPDATED_STATUSES = (
    "'STARTED', 'IMAGE_RECEIVED', 'PROCESSING', "
    "'QUESTIONNAIRE_COMPLETED', 'CONCERNS_COMBINED', "
    "'RECOMMENDATION_GENERATED', 'RETURNED_TO_WIDGET', 'ORDER_PLACED', "
    "'ABANDONED', 'VALIDATION_FAILED', 'ANALYSIS_FAILED', 'ERROR'"
)

PREVIOUS_STATUSES = (
    "'STARTED', 'IMAGE_RECEIVED', 'PROCESSING', "
    "'QUESTIONNAIRE_COMPLETED', 'CONCERNS_COMBINED', "
    "'RECOMMENDATION_GENERATED', 'RETURNED_TO_WIDGET', "
    "'ABANDONED', 'VALIDATION_FAILED', 'ANALYSIS_FAILED', 'ERROR'"
)


def upgrade() -> None:
    """Upgrade schema."""
    op.execute(
        sa.text(
            "ALTER TABLE customer_session "
            "DROP CONSTRAINT IF EXISTS ck_customer_session_status"
        )
    )
    op.execute(
        sa.text(
            f"ALTER TABLE customer_session ADD CONSTRAINT ck_customer_session_status "
            f"CHECK (session_status IN ({UPDATED_STATUSES}))"
        )
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.execute(
        sa.text(
            "ALTER TABLE customer_session "
            "DROP CONSTRAINT IF EXISTS ck_customer_session_status"
        )
    )
    op.execute(
        sa.text(
            f"ALTER TABLE customer_session ADD CONSTRAINT ck_customer_session_status "
            f"CHECK (session_status IN ({PREVIOUS_STATUSES}))"
        )
    )