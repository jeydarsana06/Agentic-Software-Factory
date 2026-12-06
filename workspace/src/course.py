from typing import List, Dict, Any, Optional
import sqlite3
from src.database import DatabaseManager

class CourseManager:
    """Handles course creation, retrieval, updates, and deletion."""

    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager

    def create_course(self, course_code: str, course_name: str, description: str, credits: int) -> str:
        """Creates a new course with a unique course_code and credits between 1 and 5."""
        if not course_code or not course_name:
            raise ValueError("Course code and course name are required.")
        if not isinstance(credits, int) or not (1 <= credits <= 5):
            raise ValueError("Course credits must be an integer between 1 and 5.")

        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(
                    "INSERT INTO Courses (course_code, course_name, description, credits) VALUES (?, ?, ?, ?)",
                    (course_code.strip().upper(), course_name.strip(), description.strip() if description else "", credits)
                )
                return course_code.strip().upper()
            except sqlite3.IntegrityError:
                raise ValueError(f"Course with code '{course_code}' already exists.")

    def get_course(self, course_code: str) -> Optional[Dict[str, Any]]:
        """Retrieves a course by course_code."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Courses WHERE course_code = ?", (course_code.strip().upper(),))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_all_courses(self) -> List[Dict[str, Any]]:
        """Retrieves all available courses."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Courses")
            return [dict(row) for row in cursor.fetchall()]

    def update_course(self, course_code: str, course_name: str, description: str, credits: int) -> bool:
        """Updates course metadata."""
        code = course_code.strip().upper()
        if not self.get_course(code):
            raise ValueError(f"Course with code '{code}' does not exist.")
        if not isinstance(credits, int) or not (1 <= credits <= 5):
            raise ValueError("Course credits must be an integer between 1 and 5.")

        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """UPDATE Courses 
                   SET course_name = ?, description = ?, credits = ? 
                   WHERE course_code = ?""",
                (course_name.strip(), description.strip() if description else "", credits, code)
            )
            return True

    def delete_course(self, course_code: str) -> bool:
        """Deletes a course by course_code."""
        code = course_code.strip().upper()
        if not self.get_course(code):
            raise ValueError(f"Course with code '{code}' does not exist.")

        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Courses WHERE course_code = ?", (code,))
            return True
