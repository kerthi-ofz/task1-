"""
Repository for Neon Auth schema access.

These tables live in the ``neon_auth`` schema and are managed externally.
We use raw SQL to avoid coupling ORM model migrations to Neon's auth
schema lifecycle.
"""

from typing import Any, Optional

from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all_users(db: Session) -> list[dict[str, Any]]:
    """Return all rows from ``neon_auth.user``."""
    result = db.execute(text("SELECT * FROM neon_auth.user;"))
    columns = result.keys()
    return [dict(zip(columns, row)) for row in result.fetchall()]


def get_project_config(db: Session) -> Optional[dict[str, Any]]:
    """Return the first row from ``neon_auth.project_config``, or ``None``."""
    result = db.execute(
        text("SELECT * FROM neon_auth.project_config LIMIT 1;")
    )
    columns = result.keys()
    row = result.fetchone()
    if row is None:
        return None
    return dict(zip(columns, row))
