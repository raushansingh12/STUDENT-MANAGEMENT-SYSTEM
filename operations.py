from helper import (
    find_student,
    find_teacher,
    get_valid_experience,
    get_valid_student_age,
    get_valid_student_marks,
    get_valid_student_roll_no,
    print_student,
    print_teacher,
)
from data import save_students, save_teachers, students, teachers
from school import Student, Teacher, School


def add_student():
    if not students:
        student_id = 1
    else:
        student_id = max(student.id for student in students) + 1

    student_name = input("Enter student name: ")
    student_age = get_valid_student_age()
    student_city = input("Enter student city: ")
    student_marks = get_valid_student_marks()
    student_standard = input("Enter standard: ")
    student_section = input("Enter section: ")
    student_roll_no = get_valid_student_roll_no()

    student = Student(
        student_id,
        student_name,
        student_age,
        student_city,
        student_marks,
        student_standard,
        student_section,
        student_roll_no,
    )
    students.append(student)
    save_students(students)
    print(f"Student {student_name} added successfully!")


def add_teacher():
    if not teachers:
        teacher_id = 1
    else:
        teacher_id = max(teacher.id for teacher in teachers) + 1

    teacher_name = input("Enter teacher name: ")
    teacher_subject = input("Enter teacher subject: ")
    teacher_experience = get_valid_experience()
    teacher_contact = input("Enter teacher contact number: ")

    teacher = Teacher(teacher_id, teacher_name, teacher_subject, teacher_experience, teacher_contact)
    teachers.append(teacher)
    save_teachers(teachers)
    print(f"Teacher {teacher_name} added successfully!")


def search_student(students_list):
    student_id = int(input("Enter Student ID: "))
    student = find_student(students_list, student_id)
    if student:
        print("=" * 15)
        print("SEARCH RESULTS")
        print("=" * 15)
        print_student(student)
    else:
        print(f"No records found for student ID: {student_id}")


def update_student(students_list):
    student_id = int(input("Enter Student ID to update: "))
    student = find_student(students_list, student_id)
    if student:
        print(f"Updating Student ID {student_id}")
        student.name = input("Enter new name: ")
        student.age = get_valid_student_age()
        student.city = input("Enter new city: ")
        student.marks = get_valid_student_marks()
        student.standard = input("Enter new standard: ")
        student.section = input("Enter new section: ")
        student.roll_no = get_valid_student_roll_no()
        save_students(students_list)
        print("Student updated successfully!")
    else:
        print(f"No records found for student ID: {student_id}")


def delete_student(students_list):
    student_id = int(input("Enter Student ID to delete: "))
    student = find_student(students_list, student_id)
    if student:
        students_list.remove(student)
        save_students(students_list)
        print("Student deleted successfully!")
    else:
        print(f"No records found for student ID: {student_id}")


def view_students(students_list):
    if not students_list:
        print("STUDENT RECORDS NOT FOUND!")
        return

    print("=" * 15)
    print("STUDENT RECORDS")
    print("=" * 15)

    for student in students_list:
        print_student(student)


def view_teachers(teachers_list):
    if not teachers_list:
        print("TEACHER RECORDS NOT FOUND!")
        return

    print("=" * 15)
    print("TEACHER RECORDS")
    print("=" * 15)

    for teacher in teachers_list:
        print_teacher(teacher)


def sort_students(students_list):
    if not students_list:
        print("No students to sort.")
        return

    choice = input(
        """
1. Sort by ID
2. Sort by Name
3. Sort by Age
4. Sort by Marks
5. Sort by City
Choose sorting option: """
    )

    if choice == "1":
        sorted_students = sorted(students_list, key=lambda student: student.id)
    elif choice == "2":
        sorted_students = sorted(students_list, key=lambda student: student.name.lower())
    elif choice == "3":
        sorted_students = sorted(students_list, key=lambda student: student.age)
    elif choice == "4":
        sorted_students = sorted(students_list, key=lambda student: student.marks)
    elif choice == "5":
        sorted_students = sorted(students_list, key=lambda student: student.city.lower())
    else:
        print("Invalid sorting option.")
        return

    for student in sorted_students:
        print_student(student)


def school_summary():
    school = School()
    school.students = students
    school.teachers = teachers

    print("=" * 25)
    print("SCHOOL SUMMARY")
    print("=" * 25)
    print(f"School Name: {school.name}")
    print(f"Total Students: {school.total_students()}")
    print(f"Total Teachers: {school.total_teachers()}")
    print(f"Average Student Marks: {school.average_marks():.2f}")


def update_teacher(teachers_list):
    teacher_id = int(input("Enter Teacher ID to update: "))
    teacher = find_teacher(teachers_list, teacher_id)
    if teacher:
        teacher.name = input("Enter new teacher name: ")
        teacher.subject = input("Enter new subject: ")
        teacher.experience = get_valid_experience()
        teacher.contact = input("Enter new contact number: ")
        save_teachers(teachers_list)
        print("Teacher updated successfully!")
    else:
        print(f"No records found for teacher ID: {teacher_id}")


def delete_teacher(teachers_list):
    teacher_id = int(input("Enter Teacher ID to delete: "))
    teacher = find_teacher(teachers_list, teacher_id)
    if teacher:
        teachers_list.remove(teacher)
        save_teachers(teachers_list)
        print("Teacher deleted successfully!")
    else:
        print(f"No records found for teacher ID: {teacher_id}")

