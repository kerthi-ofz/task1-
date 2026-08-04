"""
API route for submitting enquiries.

Endpoints
---------
POST /api/enquiries – create a new enquiry
"""

import logging
from typing import Optional
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from db import get_db
from services import enquiries_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/enquiries", tags=["Enquiries"])


# ---------------------------------------------------------------------------
# Pydantic schemas
# ---------------------------------------------------------------------------
class EnquiryCreate(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    mode: Optional[str] = None
    notes: Optional[str] = None
    target: Optional[str] = None
    profession: Optional[str] = None


class EnquiryData(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str] = None
    mode: Optional[str] = None
    notes: Optional[str] = None
    target: Optional[str] = None
    profession: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class EnquiryResponse(BaseModel):
    message: str
    data: EnquiryData


# ---------------------------------------------------------------------------
# Endpoint
# ---------------------------------------------------------------------------
@router.post("", response_model=EnquiryResponse)
def create_enquiry(body: EnquiryCreate, db: Session = Depends(get_db)):
    """Submit a new enquiry."""
    try:
        enquiry = enquiries_service.create_enquiry(
            db,
            name=body.name,
            email=body.email,
            phone=body.phone,
            mode=body.mode,
            notes=body.notes,
            target=body.target,
            profession=body.profession,
        )
        logger.info("Enquiry received and saved: id=%s", enquiry.id)
        return {"message": "Enquiry received and saved", "data": enquiry}
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Error saving enquiry")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save enquiry to database",
        ) from exc
