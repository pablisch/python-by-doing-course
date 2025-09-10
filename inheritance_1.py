class Student:
    def __init__(self, name, school):
        self.name = name
        self.school = school
        self.marks = []

    def average(self):
        return sum(self.marks) / len(self.marks)

# Above we have the Student class - Below, the WorkingStudent class inherits the properties and methods of the Student class
# NOTE: the manual calling of the Student __init__ method - super().__init__(name, school) - this seems really clunky, but I guess you get used to it.

class WorkingStudent(Student):
    def __init__(self, name, school, salary):
        super().__init__(name, school)
        self.salary = salary

pablo = WorkingStudent("Pablo", "Arm", 27000)
print(pablo.salary)
pablo.marks.append(67)
pablo.marks.append(56)
pablo.marks.append(82)
# WorkingStudent Pablo has the Student method average:
print(pablo.average())