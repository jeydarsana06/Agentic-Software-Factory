from typing import List, Optional, Dict, Any
from src.database import DatabaseManager

class CourseRepository:
    """Data Access Object for Courses table."""

    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager

    def create(self, course_code: str, course_name: str, credits: int) -> int:
        """Inserts a new course record and returns the generated course_id."""
        with self.db_manager.transaction() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO courses (course_code, course_name, credits)
                VALUES (?, ?, ?)
                """,
                (course_code, course_name, credits)
            )
            return cursor.lastrowid

    def get_by_id(self, course_id: int) -> Optional[Dict[str, Any]]:
        """Retrieves a course by ID."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM courses WHERE course_id = ?", (course_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_by_code(self, course_code: str) -> Optional[Dict[str, Any]]:
        """Retrieves a course by its unique course code."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM courses WHERE course_code = ?", (course_code,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_all(self) -> List[Dict[str, Any]]:
        """Retrieves all registered courses."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM courses")
            return [dict(row) for row in cursor.fetchall()]

    def delete(self, course_id: int) -> bool:
        """Deletes a course record by ID."""
        with self.db_manager.transaction() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM courses WHERE course_id = ?", (course_id,))
            return cursor.rowcount > 0
