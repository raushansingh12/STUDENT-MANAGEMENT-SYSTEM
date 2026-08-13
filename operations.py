from helper import find_student,get_valid_student_age,get_valid_student_marks
from data import students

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

def view_students(students, student_ID=None): 
    student = find_student(students, student_ID)
    if not students:
        print("STUDENT RECORDS NOT FOUND!")
    else:
        print("=" * 15)
        print("STUDENT RECORDS")
        print("=" * 15)
        for i, student in enumerate(students, start=1):
            print(f"Student ID   : {student['id']}")
            print(f"Student Name : {student['name']}")
            print(f"Student Age  : {student['age']}")
            print(f"City         : {student['city']}")
            print(f"Marks        : {student['marks']}")
            print("-" * 40)

def sort_students(students):
    while True:
        try:
            sorted_students = sorted(students, key=lambda student: student["id","name","marks","age","city"])
        except:
            if not students:
                print("No students to sort.")
        return


       
