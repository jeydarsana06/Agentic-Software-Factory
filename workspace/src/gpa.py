from typing import Dict, Any
from src.database import DatabaseManager
from src.enrollment import EnrollmentManager
from src.student import StudentManager

class GPACalculator:
    """Calculates student Grade Point Average (GPA)."""

    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
        self.enrollment_manager = EnrollmentManager(db_manager)
        self.student_manager = StudentManager(db_manager)

    def calculate_gpa(self, student_id: int) -> float:
        """
        Calculates cumulative GPA for a student based on graded courses.
        Formula: GPA = Sum(Course Credits * Grade Points) / Sum(Course Credits)
        """
        if not self.student_manager.get_student(student_id):
            raise ValueError(f"Student with ID {student_id} does not exist.")

        enrollments = self.enrollment_manager.get_student_enrollments(student_id)
        
        total_quality_points = 0.0
        total_credits = 0

        for enrollment in enrollments:
            grade_points = enrollment.get("grade_points")
            credits = enrollment.get("credits")

            if grade_points is not None and credits is not None:
                total_quality_points += (credits * grade_points)
                total_credits += credits

        if total_credits == 0:
            return 0.0

        gpa = total_quality_points / total_credits
        return round(gpa, 2)
