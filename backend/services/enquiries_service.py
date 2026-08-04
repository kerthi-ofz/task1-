"""
Service layer for Enquiry business logic.
"""

from typing import Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import Enquiry
from repositories import enquiries_repository


def create_enquiry(
    db: Session,
    *,
    name: str,
    email: str,
    phone: Optional[str] = None,
    mode: Optional[str] = None,
    notes: Optional[str] = None,
    target: Optional[str] = None,
    profession: Optional[str] = None,
) -> Enquiry:
    """
    Validate required fields and persist a new enquiry.

    Raises ``400 Bad Request`` if ``name`` or ``email`` are missing,
    matching the Express endpoint's behaviour.
    """
    if not name or not name.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Name and email are required",
        )
    if not email or not email.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Name and email are required",
        )

    return enquiries_repository.create(
        db,
        name=name.strip(),
        email=email.strip(),
        phone=phone,
        mode=mode,
        notes=notes,
        target=target,
        profession=profession,
    )
