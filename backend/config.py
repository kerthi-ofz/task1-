"""
Centralised application settings loaded from environment variables.

Uses ``pydantic-settings`` with ``python-dotenv`` so that every
configuration value is validated at startup and available as a
typed attribute on the ``settings`` singleton.
"""

from typing import Optional
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    All environment variables consumed by the backend.

    Values are read from the ``.env`` file in the project root
    (``backend/.env``) and can be overridden by real environment
    variables.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # ignore unknown keys in .env
    )

    # ------------------------------------------------------------------
    # Database
    # ------------------------------------------------------------------
    NEON_DATABASE_URL: str
    """Raw Neon PostgreSQL connection string (``postgresql://…``)."""

    # ------------------------------------------------------------------
    # Server
    # ------------------------------------------------------------------
    PORT: int = 3000
    """Port for uvicorn (informational — uvicorn reads its own CLI args)."""

    # ------------------------------------------------------------------
    # Optional services
    # ------------------------------------------------------------------
    NEON_API_URL: Optional[str] = None
    """Neon REST API base URL (used by sync utilities)."""

    # ------------------------------------------------------------------
    # CORS
    # ------------------------------------------------------------------
    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
    ]
    """Origins allowed by the CORS middleware."""

    # ------------------------------------------------------------------
    # Derived / computed
    # ------------------------------------------------------------------
    @property
    def database_url(self) -> str:
        """
        Return a SQLAlchemy-compatible connection string.

        * Swaps ``postgresql://`` → ``postgresql+psycopg://`` so
          SQLAlchemy uses the psycopg v3 driver.
        * Strips the ``ssl`` query parameter that psycopg does not
          recognise (Neon's Node.js driver needs it, but psycopg
          uses ``sslmode`` instead).
        """
        url = self.NEON_DATABASE_URL

        if url.startswith("postgresql://"):
            url = "postgresql+psycopg://" + url[len("postgresql://"):]

        parsed = urlparse(url)
        query_params = parse_qs(parsed.query)
        query_params.pop("ssl", None)
        cleaned_query = urlencode(query_params, doseq=True)
        return urlunparse(parsed._replace(query=cleaned_query))


settings = Settings()
