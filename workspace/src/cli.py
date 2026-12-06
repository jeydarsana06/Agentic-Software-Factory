import sys
from src.database import DatabaseManager
from src.student import StudentManager
from src.course import CourseManager
from src.enrollment import EnrollmentManager
from src.gpa import GPACalculator

class CLI:
    """Command-line interface for the Student Management System."""

    def __init__(self):
        self.db_manager = DatabaseManager()
        self.db_manager.initialize_schema()
        self.student_mgr = StudentManager(self.db_manager)
        self.course_mgr = CourseManager(self.db_manager)
        self.enrollment_mgr = EnrollmentManager(self.db_manager)
        self.gpa_calc = GPACalculator(self.db_manager)

    def run(self):
        """Main CLI loop."""
        while True:
            print("\n==============================")
            print(" STUDENT MANAGEMENT SYSTEM")
            print("==============================")
            print("1. Student Management")
            print("2. Course Management")
            print("3. Enrollments & Grading")
            print("4. Calculate GPA")
            print("5. Exit")
            
            choice = input("\nEnter your choice (1-5): ").strip()
            
            try:
                if choice == "1":
                    self.student_menu()
                elif choice == "2":
                    self.course_menu()
                elif choice == "3":
                    self.enrollment_menu()
                elif choice == "4":
                    self.gpa_menu()
                elif choice == "5":
                    print("\nExiting Student Management System. Goodbye!")
                    sys.exit(0)
                else:
                    print("\n[Error] Invalid choice. Please enter a number between 1 and 5.")
            except Exception as e:
                print(f"\n[Error] {e}")

    def student_menu(self):
        while True:
            print("\n--- Student Management ---")
            print("1. Register Student")
            print("2. View All Students")
            print("3. View Student by ID")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Back to Main Menu")
            
            choice = input("Enter choice (1-6): ").strip()
            if choice == "1":
                fn = input("First Name: ")
                ln = input("Last Name: ")
                email = input("Email: ")
                dob = input("Date of Birth (YYYY-MM-DD): ")
                sid = self.student_mgr.register_student(fn, ln, email, dob)
                print(f"\n[Success] Student registered successfully with ID: {sid}")
            elif choice == "2":
                students = self.student_mgr.get_all_students()
                print("\nRegistered Students:")
                for s in students:
                    print(f"ID: {s['student_id']} | Name: {s['first_name']} {s['last_name']} | Email: {s['email']} | DOB: {s['date_of_birth']}")
            elif choice == "3":
                sid = int(input("Student ID: "))
                s = self.student_mgr.get_student(sid)
                if s:
                    print(f"\nStudent Details: {s}")
                else:
                    print("\n[Error] Student not found.")
            elif choice == "4":
                sid = int(input("Student ID to update: "))
                fn = input("New First Name: ")
                ln = input("New Last Name: ")
                email = input("New Email: ")
                dob = input("New Date of Birth (YYYY-MM-DD): ")
                self.student_mgr.update_student(sid, fn, ln, email, dob)
                print("\n[Success] Student updated successfully.")
            elif choice == "5":
                sid = int(input("Student ID to delete: "))
                self.student_mgr.delete_student(sid)
                print("\n[Success] Student deleted successfully.")
            elif choice == "6":
                break
            else:
                print("\n[Error] Invalid choice.")

    def course_menu(self):
        while True:
            print("\n--- Course Management ---")
            print("1. Create Course")
            print("2. View All Courses")
            print("3. View Course by Code")
            print("4. Update Course")
            print("5. Delete Course")
            print("6. Back to Main Menu")
            
            choice = input("Enter choice (1-6): ").strip()
            if choice == "1":
                code = input("Course Code (e.g., CS101): ")
                name = input("Course Name: ")
                desc = input("Description: ")
                credits = int(input("Credits (1-5): "))
                self.course_mgr.create_course(code, name, desc, credits)
                print(f"\n[Success] Course '{code}' created successfully.")
            elif choice == "2":
                courses = self.course_mgr.get_all_courses()
                print("\nAvailable Courses:")
                for c in courses:
                    print(f"Code: {c['course_code']} | Name: {c['course_name']} | Credits: {c['credits']} | Desc: {c['description']}")
            elif choice == "3":
                code = input("Course Code: ")
                c = self.course_mgr.get_course(code)
                if c:
                    print(f"\nCourse Details: {c}")
                else:
                    print("\n[Error] Course not found.")
            elif choice == "4":
                code = input("Course Code to update: ")
                name = input("New Course Name: ")
                desc = input("New Description: ")
                credits = int(input("New Credits (1-5): "))
                self.course_mgr.update_course(code, name, desc, credits)
                print("\n[Success] Course updated successfully.")
            elif choice == "5":
                code = input("Course Code to delete: ")
                self.course_mgr.delete_course(code)
                print("\n[Success] Course deleted successfully.")
            elif choice == "6":
                break
            else:
                print("\n[Error] Invalid choice.")

    def enrollment_menu(self):
        while True:
            print("\n--- Enrollments & Grading ---")
            print("1. Enroll Student in Course")
            print("2. Unenroll Student from Course")
            print("3. Assign/Update Grade")
            print("4. View Student Enrollments")
            print("5. View Course Enrollments")
            print("6. Back to Main Menu")
            
            choice = input("Enter choice (1-6): ").strip()
            if choice == "1":
                sid = int(input("Student ID: "))
                code = input("Course Code: ")
                self.enrollment_mgr.enroll_student(sid, code)
                print("\n[Success] Student enrolled successfully.")
            elif choice == "2":
                sid = int(input("Student ID: "))
                code = input("Course Code: ")
                self.enrollment_mgr.unenroll_student(sid, code)
                print("\n[Success] Student unenrolled successfully.")
            elif choice == "3":
                sid = int(input("Student ID: "))
                code = input("Course Code: ")
                grade = input("Letter Grade (A, B, C, D, F): ")
                self.enrollment_mgr.assign_grade(sid, code, grade)
                print("\n[Success] Grade assigned successfully.")
            elif choice == "4":
                sid = int(input("Student ID: "))
                enrollments = self.enrollment_mgr.get_student_enrollments(sid)
                print(f"\nEnrollments for Student {sid}:")
                for e in enrollments:
                    print(f"Course: {e['course_code']} ({e['course_name']}) | Credits: {e['credits']} | Grade: {e['letter_grade'] or 'Not Graded'}")
            elif choice == "5":
                code = input("Course Code: ")
                enrollments = self.enrollment_mgr.get_course_enrollments(code)
                print(f"\nEnrollments for Course {code}:")
                for e in enrollments:
                    print(f"Student ID: {e['student_id']} | Name: {e['first_name']} {e['last_name']} | Grade: {e['letter_grade'] or 'Not Graded'}")
            elif choice == "6":
                break
            else:
                print("\n[Error] Invalid choice.")

    def gpa_menu(self):
        sid = int(input("Enter Student ID to calculate GPA: "))
        gpa = self.gpa_calc.calculate_gpa(sid)
        print(f"\n[Result] Cumulative GPA for Student {sid}: {gpa:.2f}")


if __name__ == "__main__":
    cli = CLI()
    cli.run()
