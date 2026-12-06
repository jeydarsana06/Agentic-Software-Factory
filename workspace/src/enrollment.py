from typing import List, Dict, Any, Optional
import sqlite3
from src.database import DatabaseManager
from src.student import StudentManager
from src.course import CourseManager

class EnrollmentManager:
    """Manages student course enrollments and grade assignments."""

    GRADE_POINTS_MAP = {
        'A': 4.0,
        'B': 3.0,
        'C': 2.0,
        'D': 1.0,
        'F': 0.0
    }

    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
        self.student_manager = StudentManager(db_manager)
        self.course_manager = CourseManager(db_manager)

    def enroll_student(self, student_id: int, course_code: str) -> int:
        """Enroll a registered student into an active course."""
        if not self.student_manager.get_student(student_id):
            raise ValueError(f"Student with ID {student_id} does not exist.")
        
        code = course_code.strip().upper()
        if not self.course_manager.get_course(code):
            raise ValueError(f"Course with code '{code}' does not exist.")

        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(
                    "INSERT INTO Enrollments (student_id, course_code) VALUES (?, ?)",
                    (student_id, code)
                )
                return cursor.lastrowid
            except sqlite3.IntegrityError:
                raise ValueError(f"Student {student_id} is already enrolled in course {code}.")

    def unenroll_student(self, student_id: int, course_code: str) -> bool:
        """Unenrolls/drops a student from a course."""
        code = course_code.strip().upper()
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM Enrollments WHERE student_id = ? AND course_code = ?",
                (student_id, code)
            )
            if cursor.rowcount == 0:
                raise ValueError(f"Enrollment for student {student_id} in course {code} not found.")
            return True

    def get_student_enrollments(self, student_id: int) -> List[Dict[str, Any]]:
        """Lists all courses a specific student is enrolled in."""
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """SELECT e.enrollment_id, e.student_id, c.course_code, c.course_name, c.credits, g.letter_grade, g.grade_points
                   FROM Enrollments e
                   JOIN Courses c ON e.course_code = c.course_code
                   LEFT JOIN Grades g ON e.enrollment_id = g.enrollment_id
                   WHERE e.student_id = ?""",
                (student_id,)
            )
            return [dict(row) for row in cursor.fetchall()]

    def get_course_enrollments(self, course_code: str) -> List[Dict[str, Any]]:
        """Lists all students enrolled in a specific course."""
        code = course_code.strip().upper()
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """SELECT e.enrollment_id, s.student_id, s.first_name, s.last_name, s.email, g.letter_grade, g.grade_points
                   FROM Enrollments e
                   JOIN Students s ON e.student_id = s.student_id
                   LEFT JOIN Grades g ON e.enrollment_id = g.enrollment_id
                   WHERE e.course_code = ?""",
                (code,)
            )
            return [dict(row) for row in cursor.fetchall()]

    def assign_grade(self, student_id: int, course_code: str, letter_grade: str) -> bool:
        """Assigns or updates a letter grade for an actively enrolled student."""
        grade = letter_grade.strip().upper()
        if grade not in self.GRADE_POINTS_MAP:
            raise ValueError(f"Invalid letter grade '{grade}'. Must be one of A, B, C, D, F.")
        
        code = course_code.strip().upper()
        
        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            # Verify active enrollment
            cursor.execute(
                "SELECT enrollment_id FROM Enrollments WHERE student_id = ? AND course_code = ?",
                (student_id, code)
            )
            row = cursor.fetchone()
            if not row:
                raise ValueError(f"Student {student_id} is not actively enrolled in course {code}.")
            
            enrollment_id = row["enrollment_id"]
            points = self.GRADE_POINTS_MAP[grade]

            # Upsert grade
            cursor.execute(
                """INSERT INTO Grades (enrollment_id, letter_grade, grade_points) 
                   VALUES (?, ?, ?)
                   ON CONFLICT(enrollment_id) 
                   DO UPDATE SET letter_grade = excluded.letter_grade, grade_points = excluded.grade_points""",
                (enrollment_id, grade, points)
            )
            return True
