"""
Repository for Enquiry persistence against the ``public.enquiries`` table.
"""

from typing import Optional

from sqlalchemy.orm import Session

from models import Enquiry


def create(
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
    """Insert a new enquiry row and return the persisted record."""
    enquiry = Enquiry(
        name=name,
        email=email,
        phone=phone,
        mode=mode,
        notes=notes,
        target=target,
        profession=profession,
    )
    db.add(enquiry)
    db.commit()
    db.refresh(enquiry)
    return enquiry
