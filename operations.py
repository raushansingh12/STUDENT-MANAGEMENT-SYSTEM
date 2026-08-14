from helper import find_student,get_valid_student_age, get_valid_student_marks,print_student
from data import students
from data import students, save_students

def add_student(): 
    if len(students) == 0:
        student_id = 1
    else:
        Last_student_added = students[-1]
        student_id=Last_student_added["id"]+1

    student_name    = input("Enter student name: ")
    student_age     = get_valid_student_age()
    student_city    = input("Enter student city: ")
    student_marks   = get_valid_student_marks()
    students.append({"id": student_id, 
                     "name": student_name, 
                     "age": student_age, 
                     "city": student_city, "marks": student_marks})
    
    new_student = {
        "id": student_id,
        "name": student_name,
        "age": student_age,
        "city": student_city,
        "marks": student_marks
    }

    students.append(new_student)
    save_students(students)

    print(f"Student {student_name} added successfully!")

def search_student(students):
    student_id = input("Enter Student ID: ")
    student = find_student(students, student_id)
    if student:
        print("=" * 15)
        print("SEARCH RESULTS")
        print("=" * 15)

        print_student(student)
    else:
        print(f"No records found for student ID: {student_id}")
        
def update_student(students):
    student_id = input("Enter Student ID to update: ")
    student = find_student(students, student_id)
    if student:
        print(f"Updating Student ID {student_id}")
        student["name"] = input("Enter new name: ")
        student["age"] = get_valid_student_age()
        student["city"] = input("Enter new city: ")
        student["marks"] = get_valid_student_marks()
        print("Student updated successfully!")
    else:
        print(f"No records found for student ID: {student_id}")

def delete_student(students):
    student_id = input("Enter Student ID to delete: ")
    student = find_student(students, student_id)
    if student:
        students.remove(student)
        print("Student deleted successfully!")
    else:
        print(f"No records found for student ID: {student_id}")

def view_students(students):
    
    if not students:
        print("STUDENT RECORDS NOT FOUND!")
        return

    print("=" * 15)
    print("STUDENT RECORDS")
    print("=" * 15)

    for student in students:
        print_student(student)

def sort_students(students):

    if not students:
        print("No students to sort.")
        return 
    choice = input("""
1. Sort by ID
2. Sort by Name
3. Sort by Age
4. Sort by Marks
5. sort by city
Choose sorting option: """)

    if choice == "1":
        sorted_students = sorted(
            students,
            key=lambda student:student ["id"]
        )
    elif choice == "2":
        sorted_students = sorted(
            students,
            key=lambda student:student ["name"]
        )
    elif choice == "3":
        sorted_students = sorted(
            students,
            key=lambda student:student ["age"]
        )
    elif choice == "4":
        sorted_students = sorted(
            students,
            key=lambda student:student ["marks"]
        )
    elif choice == "5":
        sorted_students = sorted(
            students,
            key=lambda student:student ["city"]
        )   
    else:
        print("Invalid sorting option.")
    return

    for student in sorted_students:
        print_student(student)


       
