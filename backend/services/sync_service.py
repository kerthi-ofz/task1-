"""
Service layer for database sync / backup operations.
"""

from typing import Any

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from repositories import sync_repository


def get_synced_tasks(db: Session) -> list[dict[str, Any]]:
    """
    Return backed-up tasks or raise 404 if the backup table
    does not exist yet.
    """
    if not sync_repository.backup_table_exists(db):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Backup tasks table not found. Please run sync first.",
        )
    return sync_repository.get_backup_tasks(db)
