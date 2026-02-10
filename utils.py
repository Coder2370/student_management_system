"""Utility functions for student management."""

from __future__ import annotations

from typing import Iterable

from sqlalchemy import or_, func

from ..models import Student


def search_students(query: str | None = None) -> Iterable[Student]:
    """Return a list of students matching the given search query.

    The search looks for matches in the first name, last name and email
    fields (case‑insensitive).  If the query is empty or None, all
    students are returned.

    Args:
        query: Partial string to search for.

    Returns:
        An iterable of `Student` objects.
    """
    if not query:
        return Student.query.order_by(Student.last_name, Student.first_name).all()
    ilike = f"%{query.strip().lower()}%"
    return (
        Student.query.filter(
            or_(
                func.lower(Student.first_name).like(ilike),
                func.lower(Student.last_name).like(ilike),
                func.lower(Student.email).like(ilike),
            )
        )
        .order_by(Student.last_name, Student.first_name)
        .all()
    )
