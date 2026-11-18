import csv
from pathlib import Path
import statistics

WEIGHTS = {"homework": 0.3, "midterm": 0.3, "final": 0.4}


def load_students(path: Path) -> tuple[list, list]:
    students = []
    skipped = []

    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for line_number, row in enumerate(reader, start=2):
            try:
                student = {
                    "name": row["name"],
                    "homework": float(row["homework"]),
                    "midterm": float(row["midterm"]),
                    "final": float(row["final"]),
                }

            except (TypeError, ValueError, KeyError):
                skipped.append(f"Skipping line {line_number}: invalid score")
                continue

            students.append(student)

    return students, skipped


def final_score(student: dict, weights: dict) -> float:
    final_homework_score = student["homework"] * weights["homework"]
    final_midterm_score = student["midterm"] * weights["midterm"]
    final_exam_score = student["final"] * weights["final"]

    return final_homework_score + final_midterm_score + final_exam_score


def letter_grade(score: float) -> str:
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def class_stats(students: list, weights=WEIGHTS) -> dict:
    scores = [final_score(student, weights) for student in students]
    return {
        "mean": statistics.mean(scores),
        "median": statistics.median(scores),
        "min": min(scores),
        "max": max(scores),
        "stdev": statistics.stdev(scores),
    }


def grade_distribution(students: list, weights=WEIGHTS) -> dict:
    scores = [final_score(student, weights) for student in students]
    grades = [letter_grade(score) for score in scores]
    return {letter: grades.count(letter) for letter in "ABCDF"}


def top_students(students: list, n: int, weights=WEIGHTS) -> list:
    ranked = sorted(
        students, key=lambda student: final_score(student, weights), reverse=True
    )
    return ranked[:n]


def export_report(students: list, path: Path, weights=WEIGHTS) -> None:
    ranked = sorted(students, key=lambda s: final_score(s, weights), reverse=True)

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "final", "letter"])
        writer.writeheader()

        for student in ranked:
            score = final_score(student, weights)
            writer.writerow(
                {
                    "name": student["name"],
                    "final": f"{score:.2f}",
                    "letter": f"{letter_grade(score)}",
                }
            )
