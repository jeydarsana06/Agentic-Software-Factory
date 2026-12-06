from typing import List, Optional, Dict, Any
from src.database import DatabaseManager

class EnrollmentRepository:
    """Data Access Object for Enrollments and Grades tables."""

    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager

    def enroll(self, student_id: int, course_id: int) -> int:
        """Enrolls a student in a course, returns enrollment_id."""
        with self.db_manager.transaction() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO enrollments (student_id, course_id)
                VALUES (?, ?)
                """,
                (student_id, course_id)
            )
            return cursor.lastrowid

    def get_enrollment(self, student_id: int, course_id: int) -> Optional[Dict[str, Any]]:
        """Retrieves an enrollment record by student and course ID."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT * FROM enrollments WHERE student_id = ? AND course_id = ?
                """,
                (student_id, course_id)
            )
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_courses_for_student(self, student_id: int) -> List[Dict[str, Any]]:
        """Retrieves all courses a specific student is enrolled in."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT c.*, e.enrollment_id, g.letter_grade, g.grade_points
                FROM courses c
                JOIN enrollments e ON c.course_id = e.course_id
                LEFT JOIN grades g ON e.enrollment_id = g.enrollment_id
                WHERE e.student_id = ?
                """,
                (student_id,)
            )
            return [dict(row) for row in cursor.fetchall()]

    def get_students_for_course(self, course_id: int) -> List[Dict[str, Any]]:
        """Retrieves all students enrolled in a specific course."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT s.*, e.enrollment_id, g.letter_grade, g.grade_points
                FROM students s
                JOIN enrollments e ON s.student_id = e.student_id
                LEFT JOIN grades g ON e.enrollment_id = g.enrollment_id
                WHERE e.course_id = ?
                """,
                (course_id,)
            )
            return [dict(row) for row in cursor.fetchall()]

    def assign_grade(self, enrollment_id: int, letter_grade: str, grade_points: float) -> int:
        """Assigns or updates a grade for a specific enrollment."""
        with self.db_manager.transaction() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO grades (enrollment_id, letter_grade, grade_points)
                VALUES (?, ?, ?)
                ON CONFLICT(enrollment_id) DO UPDATE SET
                    letter_grade = excluded.letter_grade,
                    grade_points = excluded.grade_points
                """,
                (enrollment_id, letter_grade, grade_points)
            )
            return cursor.lastrowid
