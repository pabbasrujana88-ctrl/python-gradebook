class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.marks = []

    def add_marks(self, mark):
        self.marks.append(mark)

    def average(self):
        if len(self.marks) == 0:
            return 0
        return sum(self.marks) / len(self.marks)


class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)


student1 = Student("Student1", 101)
student1.add_marks(85)
student1.add_marks(90)
student1.add_marks(80)

course = Course("Python")
course.add_student(student1)

print("Student:", student1.name)
print("Student ID:", student1.student_id)
print("Course:", course.course_name)
print("Marks:", student1.marks)
print("Average:", student1.average())