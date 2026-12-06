import unittest
import os
import tempfile
from src.database import DatabaseManager
from src.repositories.course_repo import CourseRepository
from src.services.course_service import CourseService

class TestCourseService(unittest.TestCase):
    """Unit tests for Course management and validation."""

    def setUp(self):
        self.db_fd, self.db_path = tempfile.mkstemp()
        self.db_manager = DatabaseManager(db_path=self.db_path)
        self.course_repo = CourseRepository(self.db_manager)
        self.course_service = CourseService(self.course_repo)

    def tearDown(self):
        os.close(self.db_fd)
        if os.path.exists(self.db_path):
            try:
                os.unlink(self.db_path)
            except PermissionError:
                pass

    def test_create_course_success(self):
        c_id = self.course_service.create_course("PHYS101", "Physics I", 4)
        self.assertIsNotNone(c_id)
        course = self.course_service.get_course(c_id)
        self.assertEqual(course["course_code"], "PHYS101")
        self.assertEqual(course["credits"], 4)

    def test_duplicate_course_code(self):
        self.course_service.create_course("CHEM101", "Chemistry I", 3)
        with self.assertRaises(ValueError):
            self.course_service.create_course("chem101", "Advanced Chemistry", 3)

    def test_invalid_credits(self):
        with self.assertRaises(ValueError):
            self.course_service.create_course("BIO101", "Biology I", 6)
        with self.assertRaises(ValueError):
            self.course_service.create_course("BIO102", "Biology II", 0)

    def test_list_courses(self):
        self.course_service.create_course("CS101", "Intro to CS", 3)
        self.course_service.create_course("MATH101", "Calculus I", 4)
        courses = self.course_service.get_all_courses()
        self.assertEqual(len(courses), 2)

    def test_delete_course(self):
        c_id = self.course_service.create_course("ENG101", "English Composition", 3)
        self.assertTrue(self.course_service.delete_course(c_id))
        with self.assertRaises(ValueError):
            self.course_service.get_course(c_id)

if __name__ == "__main__":
    unittest.main()
