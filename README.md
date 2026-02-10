# Student Management System

The **Student Management System** is an advanced web application designed to manage
student records for schools, colleges and training institutes.  It helps
administrators and instructors keep track of student data such as personal
information, courses, grades, attendance and more.  The project is built with
Python’s Flask framework and uses SQLAlchemy for ORM, Flask‑Login for
authentication and Flask‑WTF for form handling.  A modular architecture makes
the code base easy to understand and extend, while a responsive user
interface built on Bootstrap provides a modern look and feel.

## Features

* **Authentication:** Secure user registration, login and logout using hashed
  passwords.  Only authenticated users can access student records.
* **User roles:** Basic support for admin and regular user roles.  Admins can
  manage user accounts and have full CRUD permissions on students.
* **Student CRUD:** Create, read, update and delete student profiles.  Each
  student has fields such as first name, last name, date of birth, email,
  course, enrollment date and notes.
* **Search and filter:** Quickly search students by name or email.  Filters
  allow narrowing down the list by course or enrollment year.
* **Responsive UI:** Templates use [Bootstrap](https://getbootstrap.com/) for a
  responsive and mobile‑friendly layout.  Common components such as tables,
  forms and navigation bars are styled uniformly.
* **Modular structure:** The code is organized into blueprints (`auth` and
  `students`) and separated by concern (models, routes, forms, utilities).
* **Configuration management:** Multiple configuration classes enable
  development, testing and production environments.  Secrets and database
  settings are centralized in `config.py`.
* **Unit tests:** A basic test suite using `pytest` ensures that core
  functionality such as authentication and CRUD operations works as expected.

## Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/student_management_system.git
   cd student_management_system
   ```

2. **Create and activate a virtual environment** (recommended)

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # on Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set environment variables**

   The application requires a few environment variables for configuration:

   - `FLASK_ENV` – set to `development` for local development.
   - `SECRET_KEY` – a random string used to sign session cookies.
   - `DATABASE_URL` – (optional) a database URI.  Defaults to a local
     SQLite file named `app.db`.

   On Unix‑like systems you can export these variables in your shell:

   ```bash
   export FLASK_ENV=development
   export SECRET_KEY='change_this_to_a_random_string'
   export DATABASE_URL='sqlite:///app.db'
   ```

5. **Initialize the database**

   Before running the app for the first time you need to create the database
   and tables:

   ```bash
   flask shell
   >>> from app import db, create_app
   >>> app = create_app()
   >>> with app.app_context():
   ...     db.create_all()
   ...     # optionally create an admin user
   ...     from app.models import User
   ...     admin = User(username='admin')
   ...     admin.set_password('adminpass')
   ...     admin.is_admin = True
   ...     db.session.add(admin)
   ...     db.session.commit()
   ...
   >>> exit()
   ```

6. **Run the application**

   ```bash
   flask --app run.py --debug run
   ```

   The application will be available at `http://localhost:5000/`.

## Project Structure

```
student_management_system/
├── app/                  # Application package
│   ├── __init__.py       # Application factory
│   ├── config.py         # Configuration classes
│   ├── models.py         # SQLAlchemy models
│   ├── auth/             # Authentication blueprint
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── forms.py
│   ├── students/         # Students blueprint
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   ├── forms.py
│   │   └── utils.py
│   ├── templates/        # Jinja2 templates
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── students.html
│   │   ├── student_form.html
│   │   └── student_detail.html
│   └── static/           # CSS and JavaScript
│       └── style.css
├── migrations/           # Database migration scripts (empty by default)
├── tests/                # Unit tests
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_students.py
├── run.py                # Entry point for running the app
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```

## Contributing

Contributions are welcome!  If you find a bug or want to request a feature,
please open an issue or submit a pull request.  When contributing code, be
sure to include appropriate tests and follow the existing coding style.
