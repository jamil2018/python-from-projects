from pathlib import Path

import gradebook

DB_FILE_PATH = Path(__file__).parent / "grades.csv"


students, skipped = gradebook.load_students(DB_FILE_PATH)


def print_menu() -> None:
    print(
        """
        Menu:
            1. Show all students
            2. Show statistics
            3. Show distribution
            4. Search student by name
            5. Export report
    """
    )
