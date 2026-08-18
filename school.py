class Student:
    school_name = "RPS Public School"

    def __init__(self, student_id, name, age, city, marks, standard, section, roll_no):
        self.id = student_id
        self.name = name
        self.age = age
        self.city = city
        self.marks = marks
        self.standard = standard
        self.section = section
        self.roll_no = roll_no

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "city": self.city,
            "marks": self.marks,
            "standard": self.standard,
            "section": self.section,
            "roll_no": self.roll_no,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data.get("id"),
            data.get("name"),
            data.get("age"),
            data.get("city"),
            data.get("marks"),
            data.get("standard"),
            data.get("section"),
            data.get("roll_no"),
        )


class Teacher:
    school_name = "RPS Public School"

    def __init__(self, teacher_id, name, subject, experience, contact):
        self.id = teacher_id
        self.name = name
        self.subject = subject
        self.experience = experience
        self.contact = contact

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "subject": self.subject,
            "experience": self.experience,
            "contact": self.contact,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data.get("id"),
            data.get("name"),
            data.get("subject"),
            data.get("experience"),
            data.get("contact"),
        )


class School:
    def __init__(self, name="RPS Public School"):
        self.name = name
        self.students = []
        self.teachers = []

    def total_students(self):
        return len(self.students)

    def total_teachers(self):
        return len(self.teachers)

    def average_marks(self):
        if not self.students:
            return 0
        return sum(student.marks for student in self.students) / len(self.students)
