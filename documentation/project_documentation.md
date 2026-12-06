# STUDENT MANAGEMENT SYSTEM
## Technical Documentation

### 1. Project Overview

The Student Management System is a Python-based application designed to manage student records, course information, student enrollments, academic grades, and GPA calculations.

The application uses SQLite for persistent data storage and follows a layered software architecture that separates database operations, data access, and business logic.

The system was generated as part of the Agentic Software Factory project, which uses multiple AI agents to analyse requirements, design architecture, generate source code, test the application, analyse errors, and generate documentation.

### 2. Project Objectives

- Manage student records through CRUD operations.
- Create, retrieve, and delete course records.
- Enroll students in available courses.
- Prevent duplicate student registrations and course enrollments.
- Assign and update academic grades.
- Calculate student GPA using course credits and grade points.
- Maintain data consistency using database constraints and transactions.

### 3. System Architecture

The application follows a three-layer architecture.

#### 3.1 Database Layer

The database layer is implemented in `src/database.py`.

Responsibilities:
- Establish SQLite database connections.
- Initialize the required database tables.
- Enable foreign-key constraints.
- Manage database transactions.
- Commit successful transactions and roll back failed transactions.

#### 3.2 Repository Layer

The repository layer handles communication between the application and the database.

It consists of:

**StudentRepository – `student_repo.py`**
- Create student records.
- Retrieve students using ID or email.
- Retrieve all students.
- Update student details.
- Delete student records.

**CourseRepository – `course_repo.py`**
- Create course records.
- Retrieve courses using ID or course code.
- Retrieve all courses.
- Delete course records.

**EnrollmentRepository – `enrollment_repo.py`**
- Enroll students in courses.
- Retrieve enrollment records.
- Retrieve courses associated with a student.
- Retrieve students associated with a course.
- Assign or update grades.

#### 3.3 Service Layer

The service layer implements the application's business rules and validation.

**StudentService – `student_service.py`**

Handles student registration, retrieval, listing, updating, deletion, and validation of student information.

**CourseService – `course_service.py`**

Handles course creation, retrieval, listing, deletion, validation of course credits, and duplicate course-code prevention.

**AcademicService – `academic_service.py`**

Handles student enrollment, enrollment validation, grade assignment, and GPA calculation.

#### 3.4 Application Entry Point

The `src/main.py` file connects the database, repository, and service layers.

It demonstrates:
1. Student registration.
2. Course creation.
3. Student enrollment.
4. Grade assignment.
5. GPA calculation.

### 4. Project Directory Structure

```text
Agentic-Software-Factory/
│
├── agents/
├── orchestrator/
├── tools/
├── documentation/
│   └── project_documentation.md
│
└── workspace/
    │
    ├── README.md
    ├── requirements.txt
    │
    ├── src/
    │   ├── __init__.py
    │   ├── main.py
    │   ├── database.py
    │   │
    │   ├── repositories/
    │   │   ├── __init__.py
    │   │   ├── student_repo.py
    │   │   ├── course_repo.py
    │   │   └── enrollment_repo.py
    │   │
    │   └── services/
    │       ├── __init__.py
    │       ├── student_service.py
    │       ├── course_service.py
    │       └── academic_service.py
    │
    └── tests/
        ├── __init__.py
        ├── test_students.py
        ├── test_courses.py
        ├── test_enrollments.py
        └── test_academic.py
```

The SQLite database file is created under `workspace/data/sms.db` when the application initializes its default database.

The root-level `agents`, `orchestrator`, and `tools` directories belong to the Agentic Software Factory framework. The `workspace` directory contains the generated Student Management System.

### 5. Database Design

The application uses SQLite with four related tables.

#### 5.1 Students Table

| Column | Data Type | Constraint |
|---|---|---|
| student_id | INTEGER | Primary Key, Auto Increment |
| first_name | TEXT | NOT NULL |
| last_name | TEXT | NOT NULL |
| email | TEXT | UNIQUE, NOT NULL |
| date_of_birth | TEXT | NOT NULL |

#### 5.2 Courses Table

| Column | Data Type | Constraint |
|---|---|---|
| course_id | INTEGER | Primary Key, Auto Increment |
| course_code | TEXT | UNIQUE, NOT NULL |
| course_name | TEXT | NOT NULL |
| credits | INTEGER | NOT NULL, CHECK 1–5 |

#### 5.3 Enrollments Table

| Column | Data Type | Constraint |
|---|---|---|
| enrollment_id | INTEGER | Primary Key, Auto Increment |
| student_id | INTEGER | Foreign Key |
| course_id | INTEGER | Foreign Key |

A UNIQUE constraint on `(student_id, course_id)` prevents duplicate enrollments.

#### 5.4 Grades Table

| Column | Data Type | Constraint |
|---|---|---|
| grade_id | INTEGER | Primary Key, Auto Increment |
| enrollment_id | INTEGER | Unique Foreign Key |
| letter_grade | TEXT | NOT NULL, CHECK constraint |
| grade_points | REAL | NOT NULL, CHECK constraint |

The supported grades are:

| Letter Grade | Grade Points |
|---|---:|
| A | 4.0 |
| B | 3.0 |
| C | 2.0 |
| D | 1.0 |
| F | 0.0 |

#### 5.5 Relationships

- One student can have multiple enrollments.
- One course can have multiple enrollments.
- Each enrollment belongs to one student and one course.
- Each enrollment can have one associated grade.
- Foreign-key constraints with `ON DELETE CASCADE` maintain referential integrity.

### 6. Functional Modules

#### 6.1 Student Management

- Register a student.
- Retrieve a student by ID.
- Retrieve all registered students.
- Update student details.
- Delete a student.
- Prevent duplicate email registration.

#### 6.2 Course Management

- Create a course.
- Retrieve course details.
- List all courses.
- Delete a course.
- Validate course credits between 1 and 5.
- Normalize course codes and prevent duplicates.

#### 6.3 Enrollment Management

- Enroll a student in a course.
- Validate student and course existence.
- Prevent duplicate enrollments.
- Retrieve courses enrolled by a student.
- Retrieve students enrolled in a course.

#### 6.4 Grade Management

- Assign grades to enrolled students.
- Update previously assigned grades.
- Validate supported letter grades.
- Convert letter grades into grade points.

#### 6.5 GPA Calculation

The application calculates GPA using a credit-weighted average.

**Formula:**

GPA = Total (Grade Points × Course Credits) / Total Graded Course Credits

Courses without assigned grades are excluded from the calculation.

If a student has no graded courses, the GPA is returned as 0.0.

### 7. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Database management |
| sqlite3 | Python database connectivity |
| unittest | Unit testing |
| pytest | Additional testing dependency declared in requirements |
| Gemini API | AI-powered development within the Agentic Software Factory |

The generated Student Management System uses Python's standard library for its core application and unittest-based test suite.

### 8. Installation and Execution

#### Step 1: Activate the virtual environment

From the Agentic Software Factory project root:

```powershell
.\venv\Scripts\Activate.ps1
```

#### Step 2: Install generated application requirements

```powershell
cd workspace
pip install -r requirements.txt
```

#### Step 3: Run the application

```powershell
python -m src.main
```

The application initializes the SQLite database and demonstrates student registration, course creation, enrollment, grade assignment, and GPA calculation.

### 9. Testing and Validation

The application contains four unit test modules.

| Test Module | Testing Coverage |
|---|---|
| `test_students.py` | Student CRUD operations and validation |
| `test_courses.py` | Course creation, duplicate codes, credit validation, listing and deletion |
| `test_enrollments.py` | Enrollment, duplicate prevention, invalid records and cascading deletion |
| `test_academic.py` | Grade assignment, invalid grades and GPA calculation |

#### Test Execution

From the `workspace` directory, execute:

```powershell
python -m unittest discover -s tests -v
```

#### Verified Test Results

The latest manual test execution reported:

- Total test cases: 21
- Passed test cases: 21
- Failed test cases: 0
- Execution status: PASSED

The duplicate course-code validation issue identified during testing was corrected in `course_service.py` by normalizing course codes before checking for duplicates.

These results represent the manually verified application test run after that correction.

### 10. Error Handling and Data Integrity

The application incorporates:

- Input validation in service modules.
- ValueError exceptions for invalid operations.
- SQLite integrity constraints.
- Foreign-key validation.
- Transaction commit and rollback handling.
- Duplicate record prevention.
- Cascading deletion for dependent records.

### 11. Limitations and Future Enhancements

Possible future improvements include:

- Interactive menu-driven user interface.
- Web-based frontend.
- Student and administrator authentication.
- Search and filtering facilities.
- Academic reports and downloadable transcripts.
- Additional grade scales and GPA policies.
- Improved validation and error messages.

### 12. Conclusion

The Student Management System demonstrates the implementation of a modular Python application using SQLite and a layered architecture.

It supports student management, course management, enrollment processing, grade assignment, and GPA calculation.

The application was validated using 21 unit test cases covering its major functional modules.

The project also demonstrates how an Agentic Software Factory can coordinate multiple AI agents across requirements analysis, architecture design, code generation, application testing, debugging analysis, and documentation generation.