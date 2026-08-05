from helper import view_students
from data import students
#from operations import add_student, search_student, update_student, delete_student
import operations as o




def main():
    while True:
        choice = input("Enter your choice (1-6): ")
        if choice == '1':
            o.add_student()
        elif choice == '2':
            view_students(students)
        elif choice == '3':
            o.search_student(students)
        elif choice == '4':
            o.update_student(students)
        elif choice == '5':
            o.delete_student(students)
        elif choice == '6':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")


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
    6 Exit
    """)

    main()