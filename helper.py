def find_student(students, student_id):
    for student in students:
        if str(student["id"]) == student_id:
            return student
    return None


# adding a library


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