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
        raise NotImplementedError("Adding cars to a Garage has not been implemented yet.")

ford = Garage()
ford.add_car("Fiesta") # =>     raise TypeError(f"Cannot add a '{car.__class__.__name__}' to the Garage. You can only add 'Car' objects.")
                       # TypeError: Cannot add a 'str' to the Garage. You can only add 'Car' objects.
print(len(ford))