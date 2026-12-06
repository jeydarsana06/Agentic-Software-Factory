from src.database import DatabaseManager


def test_database_initialization(tmp_path):
    db_path = tmp_path / "test_database.db"
    db = DatabaseManager(str(db_path))
    db.initialize_schema()

    with db.get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table';"
        )

        tables = {row["name"] for row in cursor.fetchall()}

        assert "Students" in tables
        assert "Courses" in tables
        assert "Enrollments" in tables
        assert "Grades" in tables