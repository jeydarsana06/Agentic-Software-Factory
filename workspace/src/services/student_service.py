from typing import List, Dict, Any, Optional
from src.repositories.student_repo import StudentRepository

class StudentService:
    """Business logic for student operations."""

    def __init__(self, student_repo: StudentRepository):
        self.student_repo = student_repo

    def register_student(self, first_name: str, last_name: str, email: str, date_of_birth: str) -> int:
        """Validates and registers a new student."""
        if not first_name or not first_name.strip():
            raise ValueError("First name cannot be empty.")
        if not last_name or not last_name.strip():
            raise ValueError("Last name cannot be empty.")
        if not email or "@" not in email:
            raise ValueError("Invalid email format.")
        if not date_of_birth:
            raise ValueError("Date of birth is required.")

        existing = self.student_repo.get_by_email(email)
        if existing:
            raise ValueError(f"Student with email '{email}' already exists.")

        return self.student_repo.create(first_name.strip(), last_name.strip(), email.strip().lower(), date_of_birth)

    def get_student(self, student_id: int) -> Optional[Dict[str, Any]]:
        """Retrieves student details by ID."""
        student = self.student_repo.get_by_id(student_id)
        if not student:
            raise ValueError(f"Student with ID {student_id} not found.")
        return student

    def get_all_students(self) -> List[Dict[str, Any]]:
        """Retrieves all registered students."""
        return self.student_repo.get_all()

    def update_student(self, student_id: int, first_name: str, last_name: str, email: str, date_of_birth: str) -> bool:
        """Updates an existing student profile."""
        self.get_student(student_id)  # Ensure student exists

        existing = self.student_repo.get_by_email(email)
        if existing and existing["student_id"] != student_id:
            raise ValueError(f"Email '{email}' is already in use by another student.")

        return self.student_repo.update(student_id, first_name.strip(), last_name.strip(), email.strip().lower(), date_of_birth)

    def delete_student(self, student_id: int) -> bool:
        """Deletes a student record."""
        self.get_student(student_id)  # Ensure student exists
        return self.student_repo.delete(student_id)
