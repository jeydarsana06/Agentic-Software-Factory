import pytest

from src.database import DatabaseManager
from src.student import StudentManager
from src.course import CourseManager
from src.enrollment import EnrollmentManager


@pytest.fixture
def managers(tmp_path):
    db_path = tmp_path / "test_enrollments.db"
    db = DatabaseManager(str(db_path))
    db.initialize_schema()

    return (
        StudentManager(db),
        CourseManager(db),
        EnrollmentManager(db)
    )


def test_enroll_and_unenroll(managers):
    student_mgr, course_mgr, enrollment_mgr = managers

    sid = student_mgr.register_student(
        "Jane", "Doe", "jane@example.com", "2000-01-01"
    )

    course_mgr.create_course(
        "BIO101", "Biology", "Life sciences", 4
    )

    enrollment_mgr.enroll_student(sid, "bio101")

    enrollments = enrollment_mgr.get_student_enrollments(sid)

    assert len(enrollments) == 1
    assert enrollments[0]["course_code"] == "BIO101"

    with pytest.raises(ValueError, match="already enrolled"):
        enrollment_mgr.enroll_student(sid, "BIO101")

    enrollment_mgr.unenroll_student(sid, "BIO101")

    assert len(enrollment_mgr.get_student_enrollments(sid)) == 0


def test_assign_grade_validation(managers):
    student_mgr, course_mgr, enrollment_mgr = managers

    sid = student_mgr.register_student(
        "John", "Doe", "john@example.com", "2000-01-01"
    )

    course_mgr.create_course(
        "CHEM101", "Chemistry", "General Chemistry", 3
    )

    with pytest.raises(ValueError, match="not actively enrolled"):
        enrollment_mgr.assign_grade(sid, "CHEM101", "A")

    enrollment_mgr.enroll_student(sid, "CHEM101")

    with pytest.raises(ValueError, match="Invalid letter grade"):
        enrollment_mgr.assign_grade(sid, "CHEM101", "X")

    enrollment_mgr.assign_grade(sid, "CHEM101", "A")

    enrollments = enrollment_mgr.get_student_enrollments(sid)

    assert enrollments[0]["letter_grade"] == "A"
    assert enrollments[0]["grade_points"] == 4.0