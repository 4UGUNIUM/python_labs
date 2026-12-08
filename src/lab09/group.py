import csv
from pathlib import Path
from tempfile import NamedTemporaryFile

from src.lab08.models import STUDENT_FIELDS, student_from_dict
from src.lab08.models import update_student as update_record
from src.lab08.serialize import students_from_csv


def ensure_storage(path):
    """Создаёт хранилище с заголовком, если файла ещё нет."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        file = path.open("x", encoding="utf-8", newline="")
    except FileExistsError:
        if not path.is_file():
            raise
        return
    with file:
        csv.DictWriter(file, fieldnames=STUDENT_FIELDS).writeheader()


def load_students(path):
    """Читает и проверяет записи средствами ЛР8."""
    try:
        return students_from_csv(path)
    except csv.Error as error:
        raise ValueError(f"Некорректный CSV: {error}") from error


def save_students(path, students):
    """Проверяет все записи и заменяет CSV после успешной записи."""
    rows = [student_from_dict(student) for student in students]
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", newline="", dir=path.parent, delete=False
    ) as file:
        temporary = Path(file.name)
        try:
            writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS)
            writer.writeheader()
            writer.writerows(rows)
            file.close()
            temporary.replace(path)
        finally:
            file.close()
            temporary.unlink(missing_ok=True)


def add_student(path, student):
    student = student_from_dict(student)
    ensure_storage(path)
    students = load_students(path)
    if any(row["fio"] == student["fio"] for row in students):
        raise ValueError(f"Студент с таким ФИО уже есть: {student['fio']}")
    students.append(student)
    save_students(path, students)


def list_students(path, sort_by=None):
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"Неизвестное поле сортировки: {sort_by}")
    students = load_students(path)
    if sort_by is None:
        return students
    return sorted(students, key=lambda row: row[sort_by])


def find_students(path, substr):
    query = substr.casefold()
    return [row for row in load_students(path) if query in row["fio"].casefold()]


def remove_student(path, fio):
    students = load_students(path)
    remaining = [row for row in students if row["fio"] != fio.strip()]
    count = len(students) - len(remaining)
    if count:
        save_students(path, remaining)
    return count


def update_student(path, fio, **fields):
    for field in fields:
        if field not in STUDENT_FIELDS:
            raise KeyError(field)
    students = load_students(path)
    for index, row in enumerate(students):
        if row["fio"] == fio.strip():
            students[index] = update_record(row, **fields)
            save_students(path, students)
            return True
    return False


def stats(path):
    students = load_students(path)
    grades = [row["gpa"] for row in students]
    groups = {}
    for row in students:
        name = row["group"]
        groups[name] = groups.get(name, 0) + 1
    top = sorted(students, key=lambda row: (-row["gpa"], row["fio"]))[:5]
    return {
        "count": len(students),
        "min_gpa": min(grades, default=None),
        "max_gpa": max(grades, default=None),
        "avg_gpa": sum(grades) / len(grades) if grades else None,
        "groups": groups,
        "top_5_students": [{"fio": row["fio"], "gpa": row["gpa"]} for row in top],
    }
