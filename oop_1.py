# So far, we have had code that works as below, where the student dictionary is closely coupled to the average_grade function, but they are completely separate - this is where a class would be much better.
student_1 = {
    'name': 'Rolf Smith',
    'grades': [70, 88, 90, 99]
}

def average_grade(student):
    return sum(student['grades']) / len(student['grades'])

print(average_grade(student_1))

# The solution:
class Student:
    def __init__(self, new_name, new_grades):
        self.name = new_name
        self.grades = new_grades

    def average_grade(self):
        return sum(self.grades) / len(self.grades)

    def display_name(self):
        print(f"Name: {self.name}")

    def display_grades(self):
        print(f"Grades: {self.grades}")

    def display_student(self):
        self.display_name()
        self.display_grades()
        print(f"Average grade: {self.average_grade()}")

rolf = Student('Rolf Smith', [70, 88, 90, 99])

print(rolf.average_grade())
rolf.display_student()

print(rolf.__class__) # => <class '__main__.Student'>