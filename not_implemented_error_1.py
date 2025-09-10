class Garage:
    def __init__(self):
        self.cars = []

    def __len__(self):
        return len(self.cars)

    def add_car(self, car):
        raise NotImplementedError("Adding cars to a Garage has not been implemented yet.")

ford = Garage()
ford.add_car("Fiesta") # =>     raise NotImplementedError("Adding cars to a Garage has not been implemented yet.")
                       # NotImplementedError: Adding cars to a Garage has not been implemented yet.
print(len(ford))