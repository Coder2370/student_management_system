"""Run the Student Management System application.

This module provides a simple entry point for running the Flask application
defined in the `app` package.  It uses the application factory pattern to
create an instance of the app with the default configuration.
"""

from app import create_app


app = create_app()


if __name__ == "__main__":
    # Use built‑in development server.  In production a WSGI server such as
    # Gunicorn or uWSGI should be used instead.
    app.run(host="0.0.0.0", port=5000)
