import json

from school import Student, Teacher

STUDENT_FILE = "students.json"
TEACHER_FILE = "teachers.json"


def load_students():
    try:
        with open(STUDENT_FILE, "r") as file:
            data = json.load(file)
            return [Student.from_dict(student) for student in data]
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def load_teachers():
    try:
        with open(TEACHER_FILE, "r") as file:
            data = json.load(file)
            return [Teacher.from_dict(teacher) for teacher in data]
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_students(students):
    with open(STUDENT_FILE, "w") as file:
        json.dump([student.to_dict() for student in students], file, indent=4)


def save_teachers(teachers):
    with open(TEACHER_FILE, "w") as file:
        json.dump([teacher.to_dict() for teacher in teachers], file, indent=4)


students = load_students()
teachers = load_teachers()
