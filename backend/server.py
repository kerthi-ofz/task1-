"""
FastAPI application entry point.

Creates the application, registers middleware, includes routers,
and ensures database tables exist on startup.

Run from the ``backend/`` directory with:

    uvicorn server:app --reload
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import settings
from db import engine, Base
from models import Task, Enquiry  # noqa: F401 – ensure models are registered
from routes import tasks as tasks_routes
from routes import enquiries as enquiries_routes
from routes import auth as auth_routes
from routes import sync as sync_routes

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
)
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Lifespan – run once at startup / shutdown
# ---------------------------------------------------------------------------
@asynccontextmanager
async def lifespan(application: FastAPI):
    """Create tables (if they don't already exist) when the app starts."""
    logger.info("Initialising database tables …")
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables checked / created.")
    yield
    logger.info("Application shutting down.")


# ---------------------------------------------------------------------------
# Application factory
# ---------------------------------------------------------------------------
app = FastAPI(
    title="ENDZ API",
    description="Backend API for the ENDZ training & software solutions platform.",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS – allow configured origins (React dev server, etc.)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Routers
# ---------------------------------------------------------------------------
app.include_router(tasks_routes.router)
app.include_router(enquiries_routes.router)
app.include_router(auth_routes.router)
app.include_router(sync_routes.router)


# ---------------------------------------------------------------------------
# Health check
# ---------------------------------------------------------------------------
@app.get("/health", tags=["Health"])
def health_check():
    """Simple liveness probe."""
    return {"status": "healthy"}
