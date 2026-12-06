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

class TestAcademicService(unittest.TestCase):
    """Unit tests for grade assignment and GPA calculations."""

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

    def test_assign_grade_success(self):
        s_id = self.student_service.register_student("Bob", "Builder", "bob@example.com", "2000-01-01")
        c_id = self.course_service.create_course("ART101", "Art History", 3)
        self.academic_service.enroll_student(s_id, c_id)

        self.academic_service.assign_grade(s_id, c_id, "A")
        courses = self.academic_service.get_student_courses(s_id)
        self.assertEqual(courses[0]["letter_grade"], "A")
        self.assertEqual(courses[0]["grade_points"], 4.0)

    def test_invalid_letter_grade(self):
        s_id = self.student_service.register_student("Bob", "Builder", "bob@example.com", "2000-01-01")
        c_id = self.course_service.create_course("ART101", "Art History", 3)
        self.academic_service.enroll_student(s_id, c_id)

        with self.assertRaises(ValueError):
            self.academic_service.assign_grade(s_id, c_id, "Z")

    def test_assign_grade_unrolled_course(self):
        s_id = self.student_service.register_student("Bob", "Builder", "bob@example.com", "2000-01-01")
        c_id = self.course_service.create_course("ART101", "Art History", 3)

        with self.assertRaises(ValueError):
            self.academic_service.assign_grade(s_id, c_id, "B")

    def test_gpa_calculation(self):
        s_id = self.student_service.register_student("Charlie", "Brown", "charlie@example.com", "2000-01-01")
        c1_id = self.course_service.create_course("MATH101", "Calculus", 4)  # Grade A (4.0) -> 16 points
        c2_id = self.course_service.create_course("ENG101", "English", 3)      # Grade C (2.0) -> 6 points
        c3_id = self.course_service.create_course("HIST101", "History", 3)    # No grade (Incomplete / In progress)

        self.academic_service.enroll_student(s_id, c1_id)
        self.academic_service.enroll_student(s_id, c2_id)
        self.academic_service.enroll_student(s_id, c3_id)

        self.academic_service.assign_grade(s_id, c1_id, "A")
        self.academic_service.assign_grade(s_id, c2_id, "C")

        # Total points = 16 + 6 = 22. Total credits = 4 + 3 = 7. GPA = 22 / 7 = 3.14
        gpa = self.academic_service.calculate_gpa(s_id)
        self.assertEqual(gpa, 3.14)

    def test_gpa_zero_credits(self):
        s_id = self.student_service.register_student("Charlie", "Brown", "charlie@example.com", "2000-01-01")
        gpa = self.academic_service.calculate_gpa(s_id)
        self.assertEqual(gpa, 0.0)

if __name__ == "__main__":
    unittest.main()
