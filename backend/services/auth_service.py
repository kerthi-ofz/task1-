"""
Service layer for Neon Auth data retrieval.
"""

from typing import Any, Optional

from sqlalchemy.orm import Session

from repositories import auth_repository


def get_users(db: Session) -> list[dict[str, Any]]:
    """Return all users from the neon_auth schema."""
    return auth_repository.get_all_users(db)


def get_config(db: Session) -> dict[str, Any]:
    """Return project configuration or an empty dict."""
    config = auth_repository.get_project_config(db)
    return config if config is not None else {}
