from typing import List, Dict, Any
from src.repositories.enrollment_repo import EnrollmentRepository
from src.repositories.student_repo import StudentRepository
from src.repositories.course_repo import CourseRepository

GRADE_SCALE = {
    'A': 4.0,
    'B': 3.0,
    'C': 2.0,
    'D': 1.0,
    'F': 0.0
}

class AcademicService:
    """Business logic for enrollments, grade assignments, and GPA calculation."""

    def __init__(self, enrollment_repo: EnrollmentRepository, student_repo: StudentRepository, course_repo: CourseRepository):
        self.enrollment_repo = enrollment_repo
        self.student_repo = student_repo
        self.course_repo = course_repo

    def enroll_student(self, student_id: int, course_id: int) -> int:
        """Enrolls a student in a course with validation for duplicates and existence."""
        if not self.student_repo.get_by_id(student_id):
            raise ValueError(f"Student with ID {student_id} does not exist.")
        if not self.course_repo.get_by_id(course_id):
            raise ValueError(f"Course with ID {course_id} does not exist.")

        existing = self.enrollment_repo.get_enrollment(student_id, course_id)
        if existing:
            raise ValueError(f"Student {student_id} is already enrolled in course {course_id}.")

        try:
            return self.enrollment_repo.enroll(student_id, course_id)
        except Exception as e:
            raise ValueError(f"Enrollment failed: {str(e)}")

    def get_student_courses(self, student_id: int) -> List[Dict[str, Any]]:
        """Retrieves all courses for a student."""
        if not self.student_repo.get_by_id(student_id):
            raise ValueError(f"Student with ID {student_id} does not exist.")
        return self.enrollment_repo.get_courses_for_student(student_id)

    def get_course_students(self, course_id: int) -> List[Dict[str, Any]]:
        """Retrieves all students in a course."""
        if not self.course_repo.get_by_id(course_id):
            raise ValueError(f"Course with ID {course_id} does not exist.")
        return self.enrollment_repo.get_students_for_course(course_id)

    def assign_grade(self, student_id: int, course_id: int, letter_grade: str) -> int:
        """Assigns or updates a letter grade for a student in a specific course."""
        letter_grade = letter_grade.upper()
        if letter_grade not in GRADE_SCALE:
            raise ValueError(f"Invalid letter grade '{letter_grade}'. Valid grades are {list(GRADE_SCALE.keys())}.")

        enrollment = self.enrollment_repo.get_enrollment(student_id, course_id)
        if not enrollment:
            raise ValueError(f"Student {student_id} is not enrolled in course {course_id}.")

        grade_points = GRADE_SCALE[letter_grade]
        return self.enrollment_repo.assign_grade(enrollment["enrollment_id"], letter_grade, grade_points)

    def calculate_gpa(self, student_id: int) -> float:
        """Calculates cumulative GPA for a student, excluding courses without grades."""
        courses = self.get_student_courses(student_id)

        total_points = 0.0
        total_credits = 0

        for course in courses:
            grade_points = course.get("grade_points")
            credits = course.get("credits")

            # Exclude courses without assigned grades (FR-14)
            if grade_points is not None:
                total_points += grade_points * credits
                total_credits += credits

        if total_credits == 0:
            return 0.0

        return round(total_points / total_credits, 2)
