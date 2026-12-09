"""FastAPI application entrypoint for Study App."""

from pathlib import Path

import uvicorn
from fastapi import FastAPI
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment or backend/.env."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Study App API"
    host: str = "127.0.0.1"
    port: int = 8000
    vault_path: Path = Path(__file__).resolve().parents[3] / "vault"
    gemini_api_key: str | None = None


settings = Settings()
app = FastAPI(title=settings.app_name, version="0.1.0")


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return service health and resolved vault directory."""
    return {
        "status": "ok",
        "vault_path": str(settings.vault_path),
    }


def run() -> None:
    """Start the local development server."""
    uvicorn.run(
        "study_app.main:app",
        host=settings.host,
        port=settings.port,
        reload=True,
    )
