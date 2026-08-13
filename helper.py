def find_student(students, student_id):
    for student in students:
        if str(student["id"]) == student_id:
            return student
    return None
    
def get_valid_student_age():
    while True:
        try:
            age = int(input("Enter age: ")) 
            if 0 <= age <= 100:          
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