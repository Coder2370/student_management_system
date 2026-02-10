"""Views for student management blueprint."""

from __future__ import annotations

from flask import (
    render_template,
    redirect,
    url_for,
    flash,
    request,
)
from flask_login import login_required

from . import students_bp
from .forms import StudentForm
from .utils import search_students
from .. import db
from ..models import Student


@students_bp.route("/", methods=["GET"])
@login_required
def list_students() -> str:
    """Show a list of students with optional search and filtering."""
    query = request.args.get("q", default="", type=str)
    students = search_students(query) if query else search_students()
    return render_template(
        "students.html",
        title="Students",
        students=students,
        search_query=query,
    )


@students_bp.route("/new", methods=["GET", "POST"])
@login_required
def new_student() -> str:
    """Create a new student."""
    form = StudentForm()
    if form.validate_on_submit():
        student = Student(
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            date_of_birth=form.date_of_birth.data,
            email=form.email.data,
            course=form.course.data,
            enrollment_date=form.enrollment_date.data,
            notes=form.notes.data,
        )
        db.session.add(student)
        db.session.commit()
        flash("Student created successfully!", "success")
        return redirect(url_for("students.list_students"))
    return render_template(
        "student_form.html",
        title="Add Student",
        form=form,
        action="new",
    )


@students_bp.route("/<int:student_id>", methods=["GET"])
@login_required
def view_student(student_id: int) -> str:
    """View details of a single student."""
    student = Student.query.get_or_404(student_id)
    return render_template(
        "student_detail.html",
        title=student.full_name(),
        student=student,
    )


@students_bp.route("/<int:student_id>/edit", methods=["GET", "POST"])
@login_required
def edit_student(student_id: int) -> str:
    """Edit an existing student."""
    student = Student.query.get_or_404(student_id)
    form = StudentForm(obj=student)
    if form.validate_on_submit():
        form.populate_obj(student)
        db.session.commit()
        flash("Student updated successfully!", "success")
        return redirect(url_for("students.view_student", student_id=student.id))
    return render_template(
        "student_form.html",
        title=f"Edit {student.full_name()}",
        form=form,
        action="edit",
    )


@students_bp.route("/<int:student_id>/delete", methods=["POST"])
@login_required
def delete_student(student_id: int) -> str:
    """Delete a student after user confirmation."""
    student = Student.query.get_or_404(student_id)
    db.session.delete(student)
    db.session.commit()
    flash("Student deleted successfully!", "success")
    return redirect(url_for("students.list_students"))
