from typing import List, Dict, Any
from src.repositories.course_repo import CourseRepository


class CourseService:
    """Business logic for course operations."""

    def __init__(self, course_repo: CourseRepository):
        self.course_repo = course_repo

    def create_course(
        self,
        course_code: str,
        course_name: str,
        credits: int
    ) -> int:
        """Validates and creates a new course."""

        if not course_code or not course_code.strip():
            raise ValueError("Course code cannot be empty.")

        if not course_name or not course_name.strip():
            raise ValueError("Course name cannot be empty.")

        if not isinstance(credits, int) or not (1 <= credits <= 5):
            raise ValueError(
                "Course credits must be an integer between 1 and 5."
            )

        # Normalize the course code before checking duplicates.
        normalized_code = course_code.strip().upper()

        existing = self.course_repo.get_by_code(normalized_code)

        if existing:
            raise ValueError(
                f"Course with code '{normalized_code}' already exists."
            )

        return self.course_repo.create(
            normalized_code,
            course_name.strip(),
            credits
        )

    def get_course(self, course_id: int) -> Dict[str, Any]:
        """Retrieves course details by ID."""

        course = self.course_repo.get_by_id(course_id)

        if not course:
            raise ValueError(
                f"Course with ID {course_id} not found."
            )

        return course

    def get_all_courses(self) -> List[Dict[str, Any]]:
        """Retrieves all registered courses."""

        return self.course_repo.get_all()

    def delete_course(self, course_id: int) -> bool:
        """Deletes a course record."""

        self.get_course(course_id)

        return self.course_repo.delete(course_id)