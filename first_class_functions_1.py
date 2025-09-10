# Basics: aside from being called, a function is itself a value and can be assigned to a variable though it is not yet clear why you would want to. Example:
def greet():
    print("Hello")

hello = greet

hello() # => Hello
# Now the variable, hello, has the value of the function, greet,  and so hello can be called as a function.

def average(seq):
    return sum(seq) / len(seq)

# OR as a lambda:
avg = lambda seq: sum(seq) / len(seq)

# and the same for total and top (max grade):
total = lambda seq:  sum(seq)
top = lambda seq: max(seq)

students = [
    {"name": "Olly", "grades": (67, 90, 95, 100)},
    {"name": "Bubs", "grades": (56, 78, 80, 90)},
    {"name": "May", "grades": (98, 90, 95, 99)},
    {"name": "G", "grades": (100, 100, 95, 100)},
]

for student in students:
    name = student["name"]
    grades = student["grades"]

    print(f"Student: {name}")
    operation = input("Enter 'average', 'total', or 'top': ")

    if operation == "average":
        print(avg(grades))
    elif operation == "total":
        print(total(grades))
    elif operation == "top":
        print(top(grades))
    elif operation == "quit":
        break
    else:
        print("That was not a given option")

# So above we can choose, for each student, to get the average, total or top grade, but it is written in a typical long-winded way. We could use a dictionary to associate the lambda functions:

operations = {
    "average": avg,
    "total": total,
    "max": top,
}

operation = input("Enter 'average', 'total', or 'max': ")
for student in students:
    print(f"{student['name']}: {operations[operation](student['grades'])}")

# To confuse matters slightly, I have altered the process to take a single input and return the same operation for all students, but now it uses the operations dictionary to apply the intended function thus bypassing the need for the verbose conditional statements.

# Below is the exact same in a more verbose form:

operation = input("Enter 'average', 'total', or 'max': ")
for student in students:
    name = student["name"]
    grades = student["grades"]
    function = operations[operation]
    print(f"{name}: {function(grades)}")

# The whole thing could also be made more concise by writing the lambdas as part of the dictionary:
operations = {
    "average": lambda seq: sum(seq) / len(seq),
    "total": lambda seq:  sum(seq),
    "max": lambda seq:  max(seq),
}

# Note above that the total and max lambdas are simply taking an argument and applying a default function to it so they are actually redundant and so we can refactor to use the default function in their place:
operations = {
    "average": lambda seq: sum(seq) / len(seq),
    "total": sum,
    "max": max,
}

# Since this is now a fairly bitty with various variations, my preferred version optimising verbosity and readability is shown below - the average lambda is declared separately for readability:

average = lambda seq: sum(seq) / len(seq)

students = [
    {"name": "Olly", "grades": (67, 90, 95, 100)},
    {"name": "Bubs", "grades": (56, 78, 80, 90)},
    {"name": "May", "grades": (98, 90, 95, 99)},
    {"name": "G", "grades": (100, 100, 95, 100)},
]

operations = {
    "average": average,
    "total": sum,
    "max": max,
}

operation = input("Enter 'average', 'total', or 'max': ")
for student in students:
    name = student["name"]
    grades = student["grades"]
    function = operations[operation]
    print(f"{name}: {function(grades)}")