import pytest

from src.database import DatabaseManager
from src.course import CourseManager


@pytest.fixture
def course_mgr(tmp_path):
    db_path = tmp_path / "test_courses.db"
    db = DatabaseManager(str(db_path))
    db.initialize_schema()
    return CourseManager(db)


def test_create_and_get_course(course_mgr):
    code = course_mgr.create_course(
        "cs101", "Intro to CS", "Basics of programming", 3
    )

    assert code == "CS101"

    course = course_mgr.get_course("CS101")

    assert course is not None
    assert course["course_name"] == "Intro to CS"
    assert course["credits"] == 3


def test_invalid_credits_raises_error(course_mgr):
    with pytest.raises(
        ValueError,
        match="Course credits must be an integer between 1 and 5"
    ):
        course_mgr.create_course(
            "CS102", "Data Structures", "DS basics", 6
        )


def test_duplicate_course_code_raises_error(course_mgr):
    course_mgr.create_course(
        "ENG101", "English", "Composition", 3
    )

    with pytest.raises(ValueError, match="already exists"):
        course_mgr.create_course(
            "eng101", "Advanced English", "Literature", 3
        )


def test_update_and_delete_course(course_mgr):
    course_mgr.create_course(
        "PHYS101", "Physics", "Mechanics", 4
    )

    course_mgr.update_course(
        "PHYS101", "Physics I", "Mechanics and Waves", 4
    )

    course = course_mgr.get_course("PHYS101")

    assert course["course_name"] == "Physics I"

    course_mgr.delete_course("PHYS101")

    assert course_mgr.get_course("PHYS101") is None