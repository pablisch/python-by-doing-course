class Student:
    def __init__(self, name, school):
        self.name = name
        self.school = school
        self.marks = []

    @property
    def average(self):
        return sum(self.marks) / len(self.marks)

# Above, the @property is a property decorator which makes the average function seem like a property rather than a method and so it is called - average, rather than with the parentheses, average()
# NOTE: this can only be done with methods that only take self as an argument
# This is neat as the method is not performing an action, just deriving a value

pablo = Student("Pablo", "BPP")

pablo.marks.append(56)
pablo.marks.append(72)
pablo.marks.append(66)
print(pablo.average) # => 64.66666666666667