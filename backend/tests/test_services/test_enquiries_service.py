"""
Unit tests for the enquiries service layer.
"""

import pytest
from fastapi import HTTPException

from services import enquiries_service


class TestCreateEnquiry:
    def test_success(self, db_session):
        enquiry = enquiries_service.create_enquiry(
            db_session, name="Alice", email="alice@test.com"
        )
        assert enquiry.name == "Alice"
        assert enquiry.email == "alice@test.com"
        assert enquiry.id is not None

    def test_with_optional_fields(self, db_session):
        enquiry = enquiries_service.create_enquiry(
            db_session,
            name="Bob",
            email="bob@test.com",
            phone="123",
            mode="hybrid",
            notes="Notes here",
            target="Web Dev",
            profession="Developer",
        )
        assert enquiry.phone == "123"
        assert enquiry.profession == "Developer"

    def test_empty_name_raises_400(self, db_session):
        with pytest.raises(HTTPException) as exc_info:
            enquiries_service.create_enquiry(
                db_session, name="  ", email="a@b.com"
            )
        assert exc_info.value.status_code == 400

    def test_empty_email_raises_400(self, db_session):
        with pytest.raises(HTTPException) as exc_info:
            enquiries_service.create_enquiry(
                db_session, name="Valid", email=""
            )
        assert exc_info.value.status_code == 400
