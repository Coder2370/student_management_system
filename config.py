"""Configuration classes for the Student Management System.

The app uses a simple object‑based configuration pattern.  There is a base
`Config` class that reads settings from environment variables, and derived
classes for development, testing and production environments.  Add or
override settings as needed.
"""

from __future__ import annotations

import os
from pathlib import Path


class Config:
    """Base configuration loaded in all environments."""

    # Secret key used to sign session cookies.  In production set this via
    # environment variable `SECRET_KEY`.  A default is provided for convenience
    # when running locally, but you should override it.
    SECRET_KEY: str = os.environ.get("SECRET_KEY", "change-this-secret")

    # Determine database URI from `DATABASE_URL` env var.  Fallback to a
    # SQLite database stored in the instance folder.
    INSTANCE_PATH = Path(os.environ.get("FLASK_INSTANCE", "."))
    DEFAULT_SQLITE = f"sqlite:///{(INSTANCE_PATH / 'app.db').absolute()}"
    SQLALCHEMY_DATABASE_URI: str = os.environ.get("DATABASE_URL", DEFAULT_SQLITE)

    # Disable SQLAlchemy modification tracking to save memory
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False

    # Configure Flask‑Login
    REMEMBER_COOKIE_DURATION = 60 * 60 * 24 * 7  # one week


class DevelopmentConfig(Config):
    """Configuration for local development."""

    DEBUG: bool = True
    ENV: str = "development"


class TestingConfig(Config):
    """Configuration used during testing."""

    TESTING: bool = True
    SQLALCHEMY_DATABASE_URI: str = "sqlite:///:memory:"
    WTF_CSRF_ENABLED: bool = False  # Simplify form testing


class ProductionConfig(Config):
    """Production configuration with sensible defaults."""

    DEBUG: bool = False
    ENV: str = "production"
