class FixedFloat:
    def __init__(self, amount):
        self.amount = amount

    def __repr__(self):
        return f"<FixedFloat {self.amount:.2f}>"

    # Below, does not take class or instance as a parameter but returns a new FixedFloat object based on the two values entered
    @staticmethod
    def from_sum(value1, value2):
        return FixedFloat(value1 + value2)

    @classmethod
    def from_sum_with_class(cls, value1, value2):
        return cls(value1 + value2)

amount_1 = FixedFloat(42.13123456789)
print(amount_1)

# Above, the FixedFloat class is initialised with an amount but if we want to create a fixed float from two values we would not want to call that on an existing instance, but on a static method - so we use the static method, from_sum:
sum_of_amounts = FixedFloat.from_sum(19.3254324, 3.435345)
print(sum_of_amounts)

class Euro(FixedFloat):
    def __init__(self, amount):
        super().__init__(amount)
        self.symbol = '€'

    def __repr__(self):
        return f"<Euro {self.symbol}{self.amount:.2f}>"

# Above, Euro extends FixedFloat

euros_1 = Euro(25.3343)
print(euros_1) # => <Euro €25.33>

euros_sum_1 = Euro.from_sum(12.353456345, 10.764456)
print(euros_sum_1) # => <FixedFloat 23.12>

# Above, we can see that the staticmethod, from_sum, inherited by Euro returns a FixedFloat object rather than the Euro object that we wanted.
# To fix this, we use a class method instead, i.e. from_sum_with_class that I have now added as an alternative - the method returns an object of whatever class it is called with:

euros_sum_2 = Euro.from_sum_with_class(12.353456345, 10.764456)
print(euros_sum_2) # => <Euro €23.12>

# NOTE: static methods are not well regarded in the Python community and are generally not used in favour of instance or class methods
