#  function without any params
def greet():
    name = input("What is your name? ")
    print(f"Hello, {name.title()}!")

greet()

# function that takes a parameter
def calculate_mpg(car):
    mpg = car["mileage"] / car["fuel_consumed"]
    name = f"{car["make"]} {car["model"]}"
    print(f"A {name} does {'{0:.1f}'.format(mpg)} miles per gallon.")

fiesta = {
    "make": "Ford",
    "model": "Fiesta",
    "mileage": 23000,
    "fuel_consumed": 460,
}

calculate_mpg(fiesta)

golf = {
    "make": "VW",
    "model": "Golf",
    "mileage": 46000,
    "fuel_consumed": 797,
}

calculate_mpg(golf)

# Splitting out functions. Since the function above actually does three things, we could:
def calculate_mpg(car):
    return '{0:.1f}'.format(car["mileage"] / car["fuel_consumed"])

def generate_car_name(car):
    return f"{car["make"]} {car["model"]}"

def report_mpg(car):
    print(f"A {generate_car_name(car)} does {calculate_mpg(car)} miles per gallon.")

report_mpg(golf)

def divide(x, y):
    if y == 0:
        return "You cannot divide by zero"
    else:
        return x / y

print(divide(10, 2))
print(divide(10, 0))
