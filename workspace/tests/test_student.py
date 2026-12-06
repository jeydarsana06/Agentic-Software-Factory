import pytest

from src.database import DatabaseManager
from src.student import StudentManager


@pytest.fixture
def student_mgr(tmp_path):
    db_path = tmp_path / "test_students.db"
    db = DatabaseManager(str(db_path))
    db.initialize_schema()
    return StudentManager(db)


def test_register_and_get_student(student_mgr):
    sid = student_mgr.register_student(
        "Alice", "Smith", "alice@example.com", "2000-01-01"
    )

    assert sid is not None

    student = student_mgr.get_student(sid)

    assert student is not None
    assert student["first_name"] == "Alice"
    assert student["last_name"] == "Smith"
    assert student["email"] == "alice@example.com"
    assert student["date_of_birth"] == "2000-01-01"


def test_duplicate_email_raises_error(student_mgr):
    student_mgr.register_student(
        "Bob", "Jones", "bob@example.com", "1999-05-05"
    )

    with pytest.raises(ValueError, match="already exists"):
        student_mgr.register_student(
            "Bobby", "Jones", "bob@example.com", "1999-05-05"
        )


def test_update_student(student_mgr):
    sid = student_mgr.register_student(
        "Charlie", "Brown", "charlie@example.com", "2001-02-02"
    )

    student_mgr.update_student(
        sid, "Charles", "Brown", "charles@example.com", "2001-02-02"
    )

    student = student_mgr.get_student(sid)

    assert student["first_name"] == "Charles"
    assert student["email"] == "charles@example.com"


def test_delete_student(student_mgr):
    sid = student_mgr.register_student(
        "David", "Lee", "david@example.com", "2002-03-03"
    )

    student_mgr.delete_student(sid)

    assert student_mgr.get_student(sid) is None