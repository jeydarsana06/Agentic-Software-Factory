from src.database import DatabaseManager
from src.repositories.student_repo import StudentRepository
from src.repositories.course_repo import CourseRepository
from src.repositories.enrollment_repo import EnrollmentRepository
from src.services.student_service import StudentService
from src.services.course_service import CourseService
from src.services.academic_service import AcademicService

def main():
    """Demonstrates the core functionality of the Student Management System."""
    print("Initializing Student Management System...")
    db_manager = DatabaseManager()

    student_repo = StudentRepository(db_manager)
    course_repo = CourseRepository(db_manager)
    enrollment_repo = EnrollmentRepository(db_manager)

    student_service = StudentService(student_repo)
    course_service = CourseService(course_repo)
    academic_service = AcademicService(enrollment_repo, student_repo, course_repo)

    # 1. Register Students
    print("\n--- Registering Students ---")
    s1_id = student_service.register_student("Alice", "Smith", "alice.smith@example.com", "2000-05-15")
    s2_id = student_service.register_student("Bob", "Johnson", "bob.johnson@example.com", "1999-11-22")
    print(f"Registered Alice with ID: {s1_id}")
    print(f"Registered Bob with ID: {s2_id}")

    # 2. Create Courses
    print("\n--- Creating Courses ---")
    c1_id = course_service.create_course("CS101", "Introduction to Computer Science", 3)
    c2_id = course_service.create_course("MATH201", "Calculus I", 4)
    print(f"Created course CS101 with ID: {c1_id}")
    print(f"Created course MATH201 with ID: {c2_id}")

    # 3. Enroll Students
    print("\n--- Enrolling Students ---")
    academic_service.enroll_student(s1_id, c1_id)
    academic_service.enroll_student(s1_id, c2_id)
    academic_service.enroll_student(s2_id, c1_id)
    print("Alice enrolled in CS101 and MATH201.")
    print("Bob enrolled in CS101.")

    # 4. Assign Grades
    print("\n--- Assigning Grades ---")
    academic_service.assign_grade(s1_id, c1_id, "A")  # 4.0 * 3 = 12.0
    academic_service.assign_grade(s1_id, c2_id, "B")  # 3.0 * 4 = 12.0
    # Alice GPA: (12 + 12) / 7 = 24 / 7 = 3.43
    print("Assigned Alice 'A' in CS101 and 'B' in MATH201.")
    print("Bob has no grades yet (in progress).")

    # 5. Calculate GPA
    print("\n--- Calculating GPAs ---")
    alice_gpa = academic_service.calculate_gpa(s1_id)
    bob_gpa = academic_service.calculate_gpa(s2_id)
    print(f"Alice's GPA: {alice_gpa}")
    print(f"Bob's GPA (should be 0.0 due to no graded courses): {bob_gpa}")

    print("\nStudent Management System demonstration completed successfully!")

if __name__ == "__main__":
    main()
