import pytest

from src.database import DatabaseManager
from src.student import StudentManager
from src.course import CourseManager
from src.enrollment import EnrollmentManager
from src.gpa import GPACalculator


@pytest.fixture
def gpa_setup(tmp_path):
    db_path = tmp_path / "test_gpa.db"
    db = DatabaseManager(str(db_path))
    db.initialize_schema()

    student_mgr = StudentManager(db)
    course_mgr = CourseManager(db)
    enrollment_mgr = EnrollmentManager(db)
    gpa_calc = GPACalculator(db)

    return student_mgr, course_mgr, enrollment_mgr, gpa_calc


def test_gpa_calculation_zero_credits(gpa_setup):
    student_mgr, _, _, gpa_calc = gpa_setup

    sid = student_mgr.register_student(
        "Test", "Student", "test@example.com", "2000-01-01"
    )

    assert gpa_calc.calculate_gpa(sid) == 0.0


def test_gpa_weighted_calculation(gpa_setup):
    student_mgr, course_mgr, enrollment_mgr, gpa_calc = gpa_setup

    sid = student_mgr.register_student(
        "GPA", "Student", "gpa@example.com", "2000-01-01"
    )

    course_mgr.create_course("C1", "Course 1", "Description", 3)
    enrollment_mgr.enroll_student(sid, "C1")
    enrollment_mgr.assign_grade(sid, "C1", "A")

    course_mgr.create_course("C2", "Course 2", "Description", 4)
    enrollment_mgr.enroll_student(sid, "C2")
    enrollment_mgr.assign_grade(sid, "C2", "B")

    # GPA = (3 * 4.0 + 4 * 3.0) / 7 = 3.43
    gpa = gpa_calc.calculate_gpa(sid)

    assert gpa == 3.43