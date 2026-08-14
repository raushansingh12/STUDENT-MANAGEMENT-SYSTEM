from data import students
import operations as o


def main():
    while True:
        print(o)
        choice = input("Choose a number between 1-7 ")
        if choice == '1':
            o.add_student()
        elif choice == '2':
            o.view_students(students)
        elif choice == '3':
            o.search_student(students)
        elif choice == '4':
            o.update_student(students)
        elif choice == '5':
            o.delete_student(students)
        elif choice == '6':
            o.sort_students(students)
        elif choice == "7":
            print("Exiting the program.")
            break
        else:
            print("Invalid input, Please try again between 1-7.")


if __name__ == "__main__":
    print("=" * 25)
    print("STUDENT MANAGEMENT SYSTEM")
    print("=" * 25)

    print ("""
    1 Add Student
    2 View Students
    3 Search Student
    4 Update Student
    5 Delete Student
    6 Sort Student
    7 Exit
    """)

    main()