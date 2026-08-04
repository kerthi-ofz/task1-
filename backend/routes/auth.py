"""
API routes for Neon Auth schema data.

Endpoints
---------
GET /api/auth/users  – list all auth users
GET /api/auth/config – get project configuration
"""

import logging
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from db import get_db
from services import auth_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/auth", tags=["Auth"])


@router.get("/users")
def get_auth_users(db: Session = Depends(get_db)) -> list[dict[str, Any]]:
    """Return all users from the neon_auth schema."""
    try:
        return auth_service.get_users(db)
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Error fetching auth users")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch auth users",
        ) from exc


@router.get("/config")
def get_auth_config(db: Session = Depends(get_db)) -> dict[str, Any]:
    """Return the project configuration from neon_auth schema."""
    try:
        return auth_service.get_config(db)
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Error fetching auth config")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch auth config",
        ) from exc
