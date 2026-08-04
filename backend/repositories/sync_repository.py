"""
Repository for database sync / backup table operations.
"""

from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session


def backup_table_exists(db: Session) -> bool:
    """Check whether ``public.tasks_backup`` exists."""
    result = db.execute(
        text(
            """
            SELECT EXISTS (
                SELECT FROM information_schema.tables
                WHERE table_schema = 'public'
                  AND table_name   = 'tasks_backup'
            );
            """
        )
    )
    return result.scalar()


def get_backup_tasks(db: Session) -> list[dict[str, Any]]:
    """Return all rows from ``tasks_backup`` ordered by ``id``."""
    result = db.execute(
        text("SELECT * FROM tasks_backup ORDER BY id ASC;")
    )
    columns = result.keys()
    return [dict(zip(columns, row)) for row in result.fetchall()]
