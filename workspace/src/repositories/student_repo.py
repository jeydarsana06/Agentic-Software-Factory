from typing import List, Optional, Dict, Any
from src.database import DatabaseManager

class StudentRepository:
    """Data Access Object for Students table."""

    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager

    def create(self, first_name: str, last_name: str, email: str, date_of_birth: str) -> int:
        """Inserts a new student record and returns the generated student_id."""
        with self.db_manager.transaction() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO students (first_name, last_name, email, date_of_birth)
                VALUES (?, ?, ?, ?)
                """,
                (first_name, last_name, email, date_of_birth)
            )
            return cursor.lastrowid

    def get_by_id(self, student_id: int) -> Optional[Dict[str, Any]]:
        """Retrieves a student record by ID."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """Retrieves a student record by email."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM students WHERE email = ?", (email,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_all(self) -> List[Dict[str, Any]]:
        """Retrieves all registered students."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM students")
            return [dict(row) for row in cursor.fetchall()]

    def update(self, student_id: int, first_name: str, last_name: str, email: str, date_of_birth: str) -> bool:
        """Updates an existing student's details."""
        with self.db_manager.transaction() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE students
                SET first_name = ?, last_name = ?, email = ?, date_of_birth = ?
                WHERE student_id = ?
                """,
                (first_name, last_name, email, date_of_birth, student_id)
            )
            return cursor.rowcount > 0

    def delete(self, student_id: int) -> bool:
        """Deletes a student record by ID."""
        with self.db_manager.transaction() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))
            return cursor.rowcount > 0
