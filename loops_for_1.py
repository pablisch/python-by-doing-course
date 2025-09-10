# can use any iterable for this, e.g. list, tuple, set
friends = ["Rolf", "Jen", "Anne"]

for friend in friends:
    print(friend)

# NOTE: the below example is out of context as this is not what was being taught at this time
elements = [0, 31, 2, 53, 74, 85, 6, 37, 8, 109, 170]

for index, value in enumerate(elements):
    print(f"The element at index {index} was {value}")

for index_number in range(10): # range(10) creates a list of number 0 to 9 because the 10 is exclusive
    print(index_number)

students = [
    {"name": "Rolf", "grade": 90},
    {"name": "Bob", "grade": 78},
    {"name": "Jen", "grade": 100},
    {"name": "Anne", "grade": 80},
]

for student in students:
    name = student["name"]
    grade = student["grade"]
    print(f"{name} got {grade}%")
