"""Format gradebook results as readable text (no print/input)."""

import gradebook


def format_student(student: dict, weights=gradebook.WEIGHTS) -> str:
    score = gradebook.final_score(student, weights)
    letter = gradebook.letter_grade(score)
    return (
        f"{student['name']}: "
        f"HW={student['homework']}, Mid={student['midterm']}, "
        f"Final exam={student['final']} → {score:.2f} ({letter})"
    )


def format_students(students: list, weights=gradebook.WEIGHTS) -> str:
    if not students:
        return "No students loaded."
    return "\n".join(format_student(student, weights) for student in students)


def format_stats(stats: dict) -> str:
    return (
        f"mean={stats['mean']:.2f}\n"
        f"median={stats['median']:.2f}\n"
        f"min={stats['min']:.2f}\n"
        f"max={stats['max']:.2f}\n"
        f"stdev={stats['stdev']:.2f}"
    )


def format_distribution(distribution: dict) -> str:
    return "\n".join(f"{letter}: {count}" for letter, count in distribution.items())


def format_skipped(skipped: list) -> str:
    if not skipped:
        return "No rows skipped."
    return "\n".join(skipped)
