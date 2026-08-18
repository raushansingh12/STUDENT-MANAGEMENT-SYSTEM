from data import students, teachers
from operations import add_student, add_teacher, view_students, view_teachers, search_student, update_student, delete_student, update_teacher, delete_teacher, sort_students, school_summary


def main():
    while True:
        print("\n" + "=" * 28)
        print("SCHOOL OPERATIONS SYSTEM")
        print("=" * 28)
        print("""
1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Add Teacher
7. View Teachers
8. Update Teacher
9. Delete Teacher
10. Sort Students
11. School Summary
12. Exit
""")

        choice = input("Choose a number between 1-12: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students(students)
        elif choice == '3':
            search_student(students)
        elif choice == '4':
            update_student(students)
        elif choice == '5':
            delete_student(students)
        elif choice == '6':
            add_teacher()
        elif choice == '7':
            view_teachers(teachers)
        elif choice == '8':
            update_teacher(teachers)
        elif choice == '9':
            delete_teacher(teachers)
        elif choice == '10':
            sort_students(students)
        elif choice == '11':
            school_summary()
        elif choice == '12':
            print("Exiting the school management system.")
            break
        else:
            print("Invalid input, Please try again between 1-12.")


if __name__ == "__main__":
    main()