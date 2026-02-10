"""Tests for student management routes."""

import datetime

from app import db
from app.models import User, Student


def login(client, username: str, password: str) -> None:
    client.post(
        "/register",
        data={
            "username": username,
            "email": f"{username}@example.com",
            "password": password,
            "password2": password,
        },
        follow_redirects=True,
    )
    client.post(
        "/login",
        data={"username": username, "password": password},
        follow_redirects=True,
    )


def test_student_crud(client):
    login(client, "admin", "pass1234")
    # Create a new student
    dob = datetime.date(2001, 5, 15)
    enrollment = datetime.date(2020, 9, 1)
    response = client.post(
        "/students/new",
        data={
            "first_name": "John",
            "last_name": "Doe",
            "date_of_birth": dob.isoformat(),
            "email": "john.doe@example.com",
            "course": "Computer Science",
            "enrollment_date": enrollment.isoformat(),
            "notes": "Excellent student",
        },
        follow_redirects=True,
    )
    assert b"Student created successfully" in response.data
    # List students should show the new student
    response = client.get("/students/", follow_redirects=True)
    assert b"John Doe" in response.data
    # Edit the student
    student = Student.query.filter_by(email="john.doe@example.com").first()
    response = client.post(
        f"/students/{student.id}/edit",
        data={
            "first_name": "Johnny",
            "last_name": "Doe",
            "date_of_birth": dob.isoformat(),
            "email": "johnny.doe@example.com",
            "course": "Software Engineering",
            "enrollment_date": enrollment.isoformat(),
            "notes": "Updated notes",
        },
        follow_redirects=True,
    )
    assert b"Student updated successfully" in response.data
    # Delete the student
    response = client.post(
        f"/students/{student.id}/delete",
        follow_redirects=True,
    )
    assert b"Student deleted successfully" in response.data
