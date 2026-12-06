# Student Management System (SMS)

A modular Python backend application for managing students, courses, enrollments, grade assignments, and automated GPA calculation using a lightweight SQLite database. Built with a Layered Architecture (DAL, BLL, CLI, Testing).

## Project Structure

```text
student_management_system/
│
├── data/
│   └── sms.db                  # SQLite database file (production/dev)
│
├── src/
│   ├── __init__.py
│   ├── database.py             # Database connection handler and schema initializer
│   ├── student.py              # Student CRUD business logic and data access
│   ├── course.py               # Course management business logic and data access
│   ├── enrollment.py           # Enrollment and grade assignment management
│   ├── gpa.py                  # GPA calculation engine
│   └── cli.py                  # Command-line interface for user interaction
│
├── tests/
│   ├── __init__.py
│   ├── test_database.py        # Tests for connection and schema setup
│   ├── test_student.py         # Unit tests for student CRUD operations
│   ├── test_course.py          # Unit tests for course management
│   ├── test_enrollment.py      # Unit tests for enrollments and validations
│   └── test_gpa.py             # Unit tests for GPA computation formulas
│
├── requirements.txt            # Project dependencies (pytest)
└── README.md                   # Setup, execution, and testing instructions
