"""Pytest configuration and fixtures for the Student Management System."""

import os
import tempfile
import pytest
from flask import Flask

from app import create_app, db


@pytest.fixture
def app() -> Flask:
    """Create and configure a new app instance for each test."""
    db_fd, db_path = tempfile.mkstemp()
    config = {
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{db_path}",
        "SECRET_KEY": "test_secret",
        "WTF_CSRF_ENABLED": False,
    }
    app = create_app()
    app.config.update(config)

    with app.app_context():
        db.create_all()
        yield app

    os.close(db_fd)
    os.unlink(db_path)


@pytest.fixture
def client(app: Flask):
    """A test client for the app."""
    return app.test_client()
