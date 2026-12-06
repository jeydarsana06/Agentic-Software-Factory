import unittest
import os
import tempfile
from src.database import DatabaseManager
from src.repositories.student_repo import StudentRepository
from src.repositories.course_repo import CourseRepository
from src.repositories.enrollment_repo import EnrollmentRepository
from src.services.student_service import StudentService
from src.services.course_service import CourseService
from src.services.academic_service import AcademicService

class TestEnrollmentService(unittest.TestCase):
    """Unit tests for student enrollments and cascade deletion."""

    def setUp(self):
        self.db_fd, self.db_path = tempfile.mkstemp()
        self.db_manager = DatabaseManager(db_path=self.db_path)
        self.student_repo = StudentRepository(self.db_manager)
        self.course_repo = CourseRepository(self.db_manager)
        self.enrollment_repo = EnrollmentRepository(self.db_manager)

        self.student_service = StudentService(self.student_repo)
        self.course_service = CourseService(self.course_repo)
        self.academic_service = AcademicService(self.enrollment_repo, self.student_repo, self.course_repo)

    def tearDown(self):
        os.close(self.db_fd)
        if os.path.exists(self.db_path):
            try:
                os.unlink(self.db_path)
            except PermissionError:
                pass

    def test_enroll_student_success(self):
        s_id = self.student_service.register_student("Alice", "Smith", "alice@example.com", "2000-01-01")
        c_id = self.course_service.create_course("CS101", "Intro to CS", 3)

        enrollment_id = self.academic_service.enroll_student(s_id, c_id)
        self.assertIsNotNone(enrollment_id)

        courses = self.academic_service.get_student_courses(s_id)
        self.assertEqual(len(courses), 1)
        self.assertEqual(courses[0]["course_code"], "CS101")

        students = self.academic_service.get_course_students(c_id)
        self.assertEqual(len(students), 1)
        self.assertEqual(students[0]["first_name"], "Alice")

    def test_duplicate_enrollment_prevention(self):
        s_id = self.student_service.register_student("Alice", "Smith", "alice@example.com", "2000-01-01")
        c_id = self.course_service.create_course("CS101", "Intro to CS", 3)

        self.academic_service.enroll_student(s_id, c_id)
        with self.assertRaises(ValueError):
            self.academic_service.enroll_student(s_id, c_id)

    def test_enroll_nonexistent_student_or_course(self):
        s_id = self.student_service.register_student("Alice", "Smith", "alice@example.com", "2000-01-01")
        c_id = self.course_service.create_course("CS101", "Intro to CS", 3)

        with self.assertRaises(ValueError):
            self.academic_service.enroll_student(999, c_id)

        with self.assertRaises(ValueError):
            self.academic_service.enroll_student(s_id, 999)

    def test_cascade_delete_student(self):
        s_id = self.student_service.register_student("Alice", "Smith", "alice@example.com", "2000-01-01")
        c_id = self.course_service.create_course("CS101", "Intro to CS", 3)
        self.academic_service.enroll_student(s_id, c_id)

        self.student_service.delete_student(s_id)
        courses = self.enrollment_repo.get_courses_for_student(s_id)
        self.assertEqual(len(courses), 0)

if __name__ == "__main__":
    unittest.main()
