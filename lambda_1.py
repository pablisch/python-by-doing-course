# Lambdas are small functions that perform some processing, give outputs or both

# Example:

def divide(x, y):
    return x / y

# could also be written as a lambda:

divide_lambda = lambda x, y: x / y
# var = lambda params: action

print(divide(10, 2))
print(divide_lambda(10, 2))

# Example 2:

students = [
    {"name": "Olly", "grades": (67, 90, 95, 100)},
    {"name": "Bubs", "grades": (56, 78, 80, 90)},
    {"name": "May", "grades": (98, 90, 95, 99)},
    {"name": "G", "grades": (100, 100, 95, 100)},
]

# Using a standard function:
def average(sequence):
    return sum(sequence) / len(sequence)

for student in students:
    print(average(student["grades"]))

# Using a standard function:
average_lambda = lambda sequence: sum(sequence) / len(sequence)

for student in students:
    print(average_lambda(student["grades"]))