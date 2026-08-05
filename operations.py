from helper import find_student
from data import students

def add_student():
#   student_id      = len(students) + 1
    if len(students) == 0:
        student_id = 1
    else:
        Last_student_added = students[-1]
        student_id=Last_student_added["id"]+1

    student_name    = input("Enter student name: ")
    student_age     = int(input("Enter student age: "))
    student_city    = input("Enter student city: ")
    student_marks   = float(input("Enter student marks: "))
    students.append({"id": student_id, 
                     "name": student_name, 
                     "age": student_age, 
                     "city": student_city, "marks": student_marks})
    print(f"Student {student_name} added successfully!")



def search_student(students):
    student_id = input("Enter Student ID: ")
    student = find_student(students, student_id)
    if student:
        print("=" * 15)
        print("SEARCH RESULTS")
        print("=" * 15)
        print(f"Student ID   : {student['id']}")
        print(f"Student Name : {student['name']}")
        print(f"Student Age  : {student['age']}")
        print(f"City         : {student['city']}")
        print(f"Marks        : {student['marks']}")
        print("-" * 40)
    else:
        print(f"No records found for student ID: {student_id}")
        
def update_student(students):
    student_id = input("Enter Student ID to update: ")
    student = find_student(students, student_id)
    if student:
        print(f"Updating Student ID {student_id}")
        student["name"] = input("Enter new name: ")
        student["age"] = int(input("Enter new age: "))
        student["city"] = input("Enter new city: ")
        student["marks"] = float(input("Enter new marks: "))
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
