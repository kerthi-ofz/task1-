"""
API route for database sync / backup operations.

Endpoints
---------
GET /api/sync/tasks – fetch backed-up tasks
"""

import logging
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from db import get_db
from services import sync_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/sync", tags=["Sync"])


@router.get("/tasks")
def get_synced_tasks(db: Session = Depends(get_db)) -> list[dict[str, Any]]:
    """Return backed-up / synced tasks."""
    try:
        return sync_service.get_synced_tasks(db)
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Error fetching synced tasks")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch synced tasks",
        ) from exc
