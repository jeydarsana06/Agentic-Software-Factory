import sqlite3
import os
from contextlib import contextmanager

DEFAULT_DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "sms.db")

class DatabaseManager:
    """Manages SQLite database connections and schema initialization."""
    
    def __init__(self, db_path: str = DEFAULT_DB_PATH):
        self.db_path = db_path
        os.makedirs(os.path.dirname(os.path.abspath(self.db_path)), exist_ok=True)

    @contextmanager
    def get_connection(self):
        """Context manager for SQLite database connections with foreign keys enabled."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            conn.execute("PRAGMA foreign_keys = ON;")
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def initialize_schema(self):
        """Creates all required tables if they do not exist."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Students Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Students (
                    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    date_of_birth TEXT NOT NULL
                );
            """)
            
            # Courses Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Courses (
                    course_code TEXT PRIMARY KEY,
                    course_name TEXT NOT NULL,
                    description TEXT,
                    credits INTEGER NOT NULL CHECK (credits BETWEEN 1 AND 5)
                );
            """)
            
            # Enrollments Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Enrollments (
                    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id INTEGER NOT NULL,
                    course_code TEXT NOT NULL,
                    FOREIGN KEY (student_id) REFERENCES Students(student_id) ON DELETE CASCADE,
                    FOREIGN KEY (course_code) REFERENCES Courses(course_code) ON DELETE CASCADE,
                    UNIQUE(student_id, course_code)
                );
            """)
            
            # Grades Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Grades (
                    grade_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    enrollment_id INTEGER NOT NULL UNIQUE,
                    letter_grade TEXT NOT NULL CHECK (letter_grade IN ('A', 'B', 'C', 'D', 'F')),
                    grade_points REAL NOT NULL,
                    FOREIGN KEY (enrollment_id) REFERENCES Enrollments(enrollment_id) ON DELETE CASCADE
                );
            """)
