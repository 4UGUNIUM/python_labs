import argparse
import json
import sys

from src.lab08.models import format_student, make_student
from src.lab09 import group


def main(argv=None):
    parser = argparse.ArgumentParser(description="Список студентов на CSV")
    parser.add_argument("--db", default="data/lab09/students.csv", help="путь к CSV")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="добавить студента")
    add.add_argument("--fio", required=True)
    add.add_argument("--birthdate", required=True)
    add.add_argument("--group", required=True)
    add.add_argument("--gpa", required=True)

    listing = commands.add_parser("list", help="показать студентов")
    listing.add_argument("--sort", choices=("fio", "gpa"))

    find = commands.add_parser("find", help="найти по части ФИО")
    find.add_argument("--q", required=True)

    remove = commands.add_parser("remove", help="удалить по ФИО")
    remove.add_argument("--fio", required=True)

    update = commands.add_parser("update", help="изменить данные по ФИО")
    update.add_argument("--fio", required=True)
    update.add_argument("--gpa")
    update.add_argument("--group")
    update.add_argument("--birthdate")

    commands.add_parser("stats", help="показать статистику")
    args = parser.parse_args(argv)
    try:
        if args.command == "add":
            student = make_student(args.fio, args.birthdate, args.group, parse_gpa(args.gpa))
            group.add_student(args.db, student)
            print(f"Добавлен студент: {student['fio']}")
        elif args.command == "list":
            for student in group.list_students(args.db, args.sort):
                print(format_student(student))
        elif args.command == "find":
            for student in group.find_students(args.db, args.q):
                print(format_student(student))
        elif args.command == "remove":
            print(f"Удалено записей: {group.remove_student(args.db, args.fio)}")
        elif args.command == "update":
            fields = {}
            for field in ("gpa", "group", "birthdate"):
                value = getattr(args, field)
                if value is not None:
                    fields[field] = parse_gpa(value) if field == "gpa" else value
            if not fields:
                raise ValueError("Укажи хотя бы одно поле для обновления")
            found = group.update_student(args.db, args.fio, **fields)
            print("Запись обновлена" if found else "Студент не найден")
        else:
            print(json.dumps(group.stats(args.db), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    return 0


def parse_gpa(value):
    try:
        return float(value)
    except ValueError as error:
        raise ValueError(f"gpa: ожидалось число, получено {value!r}") from error


if __name__ == "__main__":
    sys.exit(main())
