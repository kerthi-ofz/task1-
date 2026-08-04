"""
SQLAlchemy ORM models mapped to the Neon PostgreSQL tables.

Only the ``tasks`` and ``enquiries`` tables in the ``public`` schema are
modelled as full ORM classes.  The ``neon_auth`` schema tables are
accessed via raw SQL in the auth repository because they are managed
externally by Neon and should not be migrated or altered.
"""

from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, Integer, String, Text, func

from db import Base


class Task(Base):
    """Represents a row in the ``public.tasks`` table."""

    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(Text, nullable=False)
    completed = Column(Boolean, default=False, nullable=False)


class Enquiry(Base):
    """Represents a row in the ``public.enquiries`` table."""

    __tablename__ = "enquiries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(Text, nullable=False)
    email = Column(Text, nullable=False)
    phone = Column(Text, nullable=True)
    mode = Column(Text, nullable=True)
    notes = Column(Text, nullable=True)
    target = Column(Text, nullable=True)
    profession = Column(Text, nullable=True)
    created_at = Column(
        DateTime,
        server_default=func.now(),
        default=lambda: datetime.now(timezone.utc),
    )
