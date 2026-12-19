import logging
import os
import secrets
from datetime import timedelta
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent

load_dotenv(PROJECT_ROOT / ".env")
load_dotenv(BASE_DIR / ".env")


def _resolve_db_path(env_name: str, default_relative: str) -> str:
    raw = os.getenv(env_name, default_relative).strip()
    candidate = Path(raw)
    return str(candidate if candidate.is_absolute() else BASE_DIR / candidate)


class Config:
    ENV = os.getenv("FLASK_ENV", "development").strip().lower()
    DEBUG = os.getenv("FLASK_DEBUG", "0") == "1"

    # Secret key from env; fallback generates a process-local random key (warn in prod)
    _env_secret = os.getenv("SECRET_KEY", "").strip()
    if _env_secret and not _env_secret.startswith("replace-with"):
        SECRET_KEY = _env_secret
    else:
        if ENV == "production":
            logging.warning(
                "SECRET_KEY is not set in production! Configure a persistent random SECRET_KEY env var "
                "so user sessions remain valid across restarts."
            )
        SECRET_KEY = secrets.token_hex(32)

    HOST = os.getenv("HOST", "127.0.0.1")
    PORT = int(os.getenv("PORT", "5000"))

    DATABASE_PATH = _resolve_db_path("DATABASE_PATH", "data/ethicalhack_lab.db")
    SQLI_SANDBOX_DB_PATH = _resolve_db_path("SQLI_SANDBOX_DB_PATH", "data/sqli_sandbox.db")

    CORS_ORIGINS = [
        origin.strip().rstrip("/")
        for origin in os.getenv(
            "CORS_ORIGINS",
            "http://localhost:5173,http://127.0.0.1:5173"
        ).split(",")
        if origin.strip()
    ]

    SESSION_COOKIE_NAME = "ethicalhack_session"
    SESSION_COOKIE_HTTPONLY = True
    # Use SameSite=None + Secure=1 when frontend (Vercel) and backend (Render) run on different HTTPS origins
    SESSION_COOKIE_SAMESITE = os.getenv("SESSION_COOKIE_SAMESITE", "Lax")
    SESSION_COOKIE_SECURE = os.getenv("SESSION_COOKIE_SECURE", "0") == "1"
    PERMANENT_SESSION_LIFETIME = timedelta(
        hours=int(os.getenv("PERMANENT_SESSION_LIFETIME_HOURS", "24"))
    )
    MAX_CONTENT_LENGTH = 1 * 1024 * 1024  # 1 MB request body cap


class TestingConfig(Config):
    TESTING = True
    DEBUG = False
    SESSION_COOKIE_SECURE = False
