# Student Management System (SMS)

A robust backend-driven Student Management System built in Python and SQLite, adhering to a Modular Layered Architecture (Service-Repository pattern).

## Features
- **Student Management (CRUD):** Register, view, update, and delete student profiles with cascade deletion of enrollments.
- **Course Management:** Create and list courses with credit limits (1-5 credits) and unique course codes.
- **Enrollment System:** Enroll students in courses with built-in duplicate enrollment prevention.
- **Grade Assignment:** Assign/update valid letter grades (`A`, `B`, `C`, `D`, `F`) mapped to quality points.
- **GPA Calculation:** Automatically compute cumulative GPAs based on course credits and grade points, excluding un-graded courses.

## Project Directory Structure
```text
student_management_system/
│
├── data/
│   └── sms.db                  # SQLite database file (created at runtime if missing)
│
├── src/
│   ├── __init__.py
│   ├── database.py             # SQLite connection management & schema initialization
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── student_repo.py     # Data access for students table
│   │   ├── course_repo.py      # Data access for courses table
│   │   └── enrollment_repo.py  # Data access for enrollments and grades
│   ├── services/
│   │   ├── __init__.py
│   │   ├── student_service.py  # Business logic for student operations
│   │   ├── course_service.py   # Business logic for course operations
│   │   └── academic_service.py # Business logic for enrollments, grades, and GPA
│   └── main.py                 # CLI demonstration entry point
│
├── tests/
│   ├── __init__.py
│   ├── test_students.py        # Unit tests for student CRUD
│   ├── test_courses.py         # Unit tests for course management
│   ├── test_enrollments.py     # Unit tests for enrollments & duplicates
│   └── test_academic.py        # Unit tests for grading & GPA calculations
│
├── requirements.txt            # Project dependencies
└── README.md                   # Project documentation
