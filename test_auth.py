"""Tests for authentication routes."""

from flask import url_for

from app.models import User
from app import db


def test_register_and_login(client):
    # Register a new user
    response = client.post(
        "/register",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "secret123",
            "password2": "secret123",
        },
        follow_redirects=True,
    )
    assert b"Congratulations" in response.data
    # User should exist in database
    user = User.query.filter_by(username="testuser").first()
    assert user is not None
    # Log in with the new user
    response = client.post(
        "/login",
        data={"username": "testuser", "password": "secret123"},
        follow_redirects=True,
    )
    assert b"Students" in response.data
