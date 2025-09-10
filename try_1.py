class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def __repr__(self):
        return f"<Car {self.make} {self.model}>"

class Garage:
    def __init__(self):
        self.cars = []

    def __len__(self):
        return len(self.cars)

    def add_car(self, car):
        if not isinstance(car, Car):
            raise TypeError(f"Cannot add a '{car.__class__.__name__}' to the Garage. You can only add 'Car' objects.")
        self.cars.append(car)

fiesta = Car("Ford", "Fiesta")

ford = Garage()

# Below, since a Car object is being passed in, the 'try' will succeed and the 'except' will not run
try:
    ford.add_car(fiesta)
except TypeError:
    print("Can only add Car objects to the Garage")

print(len(ford)) # => 1

# Below, since a string is passed in, the 'try' will fail but the 'except' will catch the error. The message will be printed and the error will not stop the program from running.
try:
    ford.add_car("Focus")
except TypeError:
    print("Can only add Car objects to the Garage")

print(len(ford)) # => 1

# NOTE that we are only catching TypeErrors with the current code - we could add except for other types of errors or catch all errors.

try:
    ford.add_car("Ka")
except:
    print("I catch ALL error types")

try:
    ford.add_car("Capri")
except TypeError:
    print("I catch TypeErrors")
except ValueError:
    print("I catch ValueErrors")
finally:
    print("I always run, whether the try is successful or not")

