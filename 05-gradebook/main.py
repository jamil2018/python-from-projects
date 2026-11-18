from pathlib import Path

import gradebook
import report

DB_FILE_PATH = Path(__file__).parent / "grades.csv"
REPORT_PATH = Path(__file__).parent / "report.csv"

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
    0. Quit
"""
    )


def show_all_students() -> None:
    sort_by = input("Sort by name or score? [name/score]: ").strip().lower()
    if sort_by == "score":
        ordered = sorted(
            students,
            key=lambda s: gradebook.final_score(s, gradebook.WEIGHTS),
            reverse=True,
        )
    else:
        ordered = sorted(students, key=lambda s: s["name"].lower())
    print(report.format_students(ordered))


def search_student() -> None:
    name = input("Enter student name: ").strip()
    match = next(
        (s for s in students if s["name"].lower() == name.lower()),
        None,
    )
    if match is None:
        print(f"No student found named '{name}'.")
    else:
        print(report.format_student(match))


def handle_menu_choice(choice: int) -> bool:
    """Handle a menu choice. Returns False when the user wants to quit."""
    match choice:
        case 0:
            return False

        case 1:
            show_all_students()

        case 2:
            print(report.format_stats(gradebook.class_stats(students)))

        case 3:
            print(report.format_distribution(gradebook.grade_distribution(students)))

        case 4:
            search_student()

        case 5:
            gradebook.export_report(students, REPORT_PATH)
            print(f"Report exported to {REPORT_PATH.name}")

        case _:
            print("Invalid choice. Pick a number from the menu.")

    return True


def main() -> None:
    if skipped:
        print(report.format_skipped(skipped))
    else:
        print("Loaded all rows successfully.")

    while True:
        print_menu()
        raw = input("Enter your choice: ").strip()
        try:
            choice = int(raw)
        except ValueError:
            print("Invalid choice. Enter a number.")
            continue

        if not handle_menu_choice(choice):
            print("Goodbye.")
            break


if __name__ == "__main__":
    main()
