import sqlite3
from typing import List, Dict, Any, Optional

from src.database import DatabaseManager


class StudentManager:
    """Handles student CRUD business logic and data access."""

    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager

    def register_student(self, first_name: str, last_name: str, email: str, date_of_birth: str) -> int:
        """Registers a new student and returns the generated student_id."""
        if not first_name or not last_name or not email or not date_of_birth:
            raise ValueError("All student fields (first_name, last_name, email, date_of_birth) are required.")
        
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(
                    "INSERT INTO Students (first_name, last_name, email, date_of_birth) VALUES (?, ?, ?, ?)",
                    (first_name.strip(), last_name.strip(), email.strip().lower(), date_of_birth.strip())
                )
                return cursor.lastrowid
            except sqlite3.IntegrityError as e:
                if "UNIQUE constraint failed: Students.email" in str(e):
                    raise ValueError(f"Student with email '{email}' already exists.")
                raise e

    def get_student(self, student_id: int) -> Optional[Dict[str, Any]]:
        """Retrieves a student by student_id."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Students WHERE student_id = ?", (student_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_all_students(self) -> List[Dict[str, Any]]:
        """Retrieves all registered students."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Students")
            return [dict(row) for row in cursor.fetchall()]

    def update_student(self, student_id: int, first_name: str, last_name: str, email: str, date_of_birth: str) -> bool:
        """Updates existing student details."""
        if not self.get_student(student_id):
            raise ValueError(f"Student with ID {student_id} does not exist.")
        
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(
                    """UPDATE Students 
                       SET first_name = ?, last_name = ?, email = ?, date_of_birth = ? 
                       WHERE student_id = ?""",
                    (first_name.strip(), last_name.strip(), email.strip().lower(), date_of_birth.strip(), student_id)
                )
                return True
            except sqlite3.IntegrityError as e:
                if "UNIQUE constraint failed: Students.email" in str(e):
                    raise ValueError(f"Student with email '{email}' already exists.")
                raise e

    def delete_student(self, student_id: int) -> bool:
        """Deletes a student record and associated enrollments/grades (cascading)."""
        if not self.get_student(student_id):
            raise ValueError(f"Student with ID {student_id} does not exist.")
        
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Students WHERE student_id = ?", (student_id,))
            return True
