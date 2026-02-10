"""WTForms classes for student management."""

from __future__ import annotations

from datetime import date
from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    DateField,
    TextAreaField,
    SubmitField,
)
from wtforms.validators import DataRequired, Email, Length


class StudentForm(FlaskForm):
    """Form for adding or editing a student."""

    first_name = StringField(
        "First Name",
        validators=[DataRequired(), Length(max=50)],
    )
    last_name = StringField(
        "Last Name",
        validators=[DataRequired(), Length(max=50)],
    )
    date_of_birth = DateField(
        "Date of Birth",
        validators=[DataRequired()],
        default=date(2000, 1, 1),
        format="%Y-%m-%d",
    )
    email = StringField(
        "Email",
        validators=[DataRequired(), Email(), Length(max=120)],
    )
    course = StringField(
        "Course",
        validators=[DataRequired(), Length(max=100)],
    )
    enrollment_date = DateField(
        "Enrollment Date",
        validators=[DataRequired()],
        default=date.today,
        format="%Y-%m-%d",
    )
    notes = TextAreaField(
        "Notes",
        validators=[Length(max=1000)],
    )
    submit = SubmitField("Submit")
