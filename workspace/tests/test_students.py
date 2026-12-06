import unittest
import os
import tempfile
from src.database import DatabaseManager
from src.repositories.student_repo import StudentRepository
from src.services.student_service import StudentService

class TestStudentService(unittest.TestCase):
    """Unit tests for Student CRUD operations and validation."""

    def setUp(self):
        self.db_fd, self.db_path = tempfile.mkstemp()
        self.db_manager = DatabaseManager(db_path=self.db_path)
        self.student_repo = StudentRepository(self.db_manager)
        self.student_service = StudentService(self.student_repo)

    def tearDown(self):
        # Close connection explicitly if needed and remove temporary file
        os.close(self.db_fd)
        if os.path.exists(self.db_path):
            try:
                os.unlink(self.db_path)
            except PermissionError:
                pass

    def test_register_student_success(self):
        student_id = self.student_service.register_student("John", "Doe", "john.doe@example.com", "2001-01-01")
        self.assertIsNotNone(student_id)
        student = self.student_service.get_student(student_id)
        self.assertEqual(student["first_name"], "John")
        self.assertEqual(student["email"], "john.doe@example.com")

    def test_register_duplicate_email(self):
        self.student_service.register_student("John", "Doe", "john.doe@example.com", "2001-01-01")
        with self.assertRaises(ValueError):
            self.student_service.register_student("Jane", "Doe", "john.doe@example.com", "2002-02-02")

    def test_invalid_email_format(self):
        with self.assertRaises(ValueError):
            self.student_service.register_student("John", "Doe", "invalid-email", "2001-01-01")

    def test_empty_names(self):
        with self.assertRaises(ValueError):
            self.student_service.register_student("", "Doe", "john@example.com", "2001-01-01")

    def test_get_all_students(self):
        self.student_service.register_student("Alice", "Smith", "alice@example.com", "2000-01-01")
        self.student_service.register_student("Bob", "Brown", "bob@example.com", "1999-05-05")
        students = self.student_service.get_all_students()
        self.assertEqual(len(students), 2)

    def test_update_student(self):
        s_id = self.student_service.register_student("John", "Doe", "john@example.com", "2001-01-01")
        self.student_service.update_student(s_id, "Jonathan", "Doe", "john.doe@example.com", "2001-01-01")
        updated = self.student_service.get_student(s_id)
        self.assertEqual(updated["first_name"], "Jonathan")
        self.assertEqual(updated["email"], "john.doe@example.com")

    def test_delete_student(self):
        s_id = self.student_service.register_student("John", "Doe", "john@example.com", "2001-01-01")
        self.assertTrue(self.student_service.delete_student(s_id))
        with self.assertRaises(ValueError):
            self.student_service.get_student(s_id)

if __name__ == "__main__":
    unittest.main()
