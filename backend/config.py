import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL

# Load settings from backend/.env (copy .env.example to create it)
load_dotenv(Path(__file__).resolve().parent / ".env")


def require_env(name):
    """Return a required setting, or stop with a clear message if it is missing."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Missing setting {name}. Copy .env.example to .env and fill it in."
        )
    return value


class Config:
    SECRET_KEY = require_env("SECRET_KEY")

    # URL.create safely handles special characters in the password
    SQLALCHEMY_DATABASE_URI = URL.create(
        "postgresql+psycopg2",
        username=require_env("DB_USER"),
        password=require_env("DB_PASSWORD"),
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=require_env("DB_NAME"),
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
