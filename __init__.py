"""Students blueprint.

This blueprint contains routes and forms related to managing students.
It is registered under the URL prefix `/students`.  All views require
authentication via the `login_required` decorator.
"""

from flask import Blueprint


students_bp = Blueprint(
    "students", __name__, url_prefix="/students", template_folder="templates"
)

from . import routes  # noqa: E402  pylint: disable=wrong-import-position
