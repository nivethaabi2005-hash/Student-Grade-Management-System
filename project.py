class Student:
    def __init__(self, name, marks):
        if marks < 0 or marks > 100:
            raise ValueError("Invalid marks")

        self.name = name
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Needs Improvement"


students = []

try:
    n = int(input("Enter number of students: "))

    for i in range(n):
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))

        student = Student(name, marks)
        students.append(student)

    print("\nStudent Results")

    for student in students:
        print("Name:", student.name)
        print("Marks:", student.marks)
        print("Grade:", student.calculate_grade())
        print("------------------")

except ValueError as e:
    print("Error:", e)
