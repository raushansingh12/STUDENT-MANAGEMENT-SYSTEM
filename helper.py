def find_student(students, student_id):
    for student in students:
        if student.id == student_id:
            return student
    return None


def find_teacher(teachers, teacher_id):
    for teacher in teachers:
        if teacher.id == teacher_id:
            return teacher
    return None


def get_valid_student_age():
    while True:
        try:
            age = int(input("Enter age: "))
            if 1 <= age <= 100:
                return age
            print("Enter valid age between 1 and 100.")
        except ValueError:
            print("Invalid age. Please enter a number.")


def get_valid_student_marks():
    while True:
        try:
            marks = float(input("Enter student marks: "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid marks. Please enter a number.")


def get_valid_student_roll_no():
    while True:
        try:
            roll_no = int(input("Enter roll number: "))
            if roll_no > 0:
                return roll_no
            print("Roll number must be greater than 0.")
        except ValueError:
            print("Invalid roll number. Please enter a number.")


def get_valid_experience():
    while True:
        try:
            experience = int(input("Enter teacher experience in years: "))
            if experience >= 0:
                return experience
            print("Experience cannot be negative.")
        except ValueError:
            print("Invalid experience. Please enter a number.")


def print_student(student):
    print(f"Student ID   : {student.id}")
    print(f"Student Name : {student.name}")
    print(f"Student Age  : {student.age}")
    print(f"City         : {student.city}")
    print(f"Marks        : {student.marks}")
    print(f"Class        : {student.standard}")
    print(f"Section      : {student.section}")
    print(f"Roll No      : {student.roll_no}")
    print("-" * 40)


def print_teacher(teacher):
    print(f"Teacher ID   : {teacher.id}")
    print(f"Teacher Name : {teacher.name}")
    print(f"Subject      : {teacher.subject}")
    print(f"Experience   : {teacher.experience} years")
    print(f"Contact      : {teacher.contact}")
    print("-" * 40)