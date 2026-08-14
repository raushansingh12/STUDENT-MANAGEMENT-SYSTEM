def find_student(students, student_id):
    for student in students:
        if str(student["id"]) == student_id:
            return student
    return None
    
def get_valid_student_age():
    while True:
        try:
            age = int(input("Enter age: ")) 
            if 1 <= age <= 100:          
                return age 
            else: 
                print("Enter valid Age!!")
        except ValueError:
            print("invalid age. please enter in number")
            
def get_valid_student_marks():
    while True:
        try:
            marks = float(input("Enter student marks: "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Valid Marks. Please Enter Marks in Number.")

def print_student(student):
    print(f"Student ID   : {student['id']}")
    print(f"Student Name : {student['name']}")
    print(f"Student Age  : {student['age']}")
    print(f"City         : {student['city']}")
    print(f"Marks        : {student['marks']}")
    print("-" * 40)