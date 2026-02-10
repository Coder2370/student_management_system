"""Database models for the Student Management System.

This module defines SQLAlchemy models representing users and students.
It also includes helper methods for working with passwords and full names.
"""

from __future__ import annotations

from datetime import date, datetime
from typing import Optional

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from . import db


class User(UserMixin, db.Model):
    """User account model.

    Inherits from Flask‑Login’s `UserMixin` to provide default
    implementations of authentication methods.  Each user has a unique
    username, an optional email address, a hashed password and a boolean
    flag indicating whether they have administrative privileges.
    """

    id: int = db.Column(db.Integer, primary_key=True)
    username: str = db.Column(db.String(64), unique=True, nullable=False)
    email: str = db.Column(db.String(120), unique=True)
    password_hash: str = db.Column(db.String(128), nullable=False)
    is_admin: bool = db.Column(db.Boolean, default=False)
    created_at: datetime = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password: str) -> None:
        """Hash and store the given plaintext password."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        """Return True if the given plaintext password matches the stored hash."""
        return check_password_hash(self.password_hash, password)

    def __repr__(self) -> str:  # pragma: no cover - repr is trivial
        return f"<User {self.username}>"


class Student(db.Model):
    """Model representing a student record."""

    id: int = db.Column(db.Integer, primary_key=True)
    first_name: str = db.Column(db.String(50), nullable=False)
    last_name: str = db.Column(db.String(50), nullable=False)
    date_of_birth: date = db.Column(db.Date, nullable=False)
    email: str = db.Column(db.String(120), unique=True, nullable=False)
    course: str = db.Column(db.String(100), nullable=False)
    enrollment_date: date = db.Column(db.Date, nullable=False, default=date.today)
    notes: Optional[str] = db.Column(db.Text)
    created_at: datetime = db.Column(db.DateTime, default=datetime.utcnow)

    def full_name(self) -> str:
        """Return the full name of the student."""
        return f"{self.first_name} {self.last_name}"

    def __repr__(self) -> str:  # pragma: no cover - repr is trivial
        return f"<Student {self.full_name()}>"
