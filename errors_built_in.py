# ====> IndexError - invalid iterable index
my_list = [0, 1]
# print(my_list[2])
#   print(my_list[2])
#         ~~~~~~~^^^
# IndexError: list index out of range


# ===> KeyError - invalid dictionary key
my_dict = {"name": "Pablo", "age": 55}
# print(my_dict["names"])
#     print(my_dict["names"])
#           ~~~~~~~^^^^^^^^^
# KeyError: 'names'


# ===> NameError - invalid variable name
# print(undefined_var)
#     print(undefined_var)
#           ^^^^^^^^^^^^^
# NameError: name 'undefined_var' is not defined


# ===> AttributeError - invalid attribute, e.g. calling a method that does not exist on an object
list_1 = [0, 1]
list_2 = [3, 4]
# print(list_1.intersection(list_2))
#     print(list_1.intersection(list_2))
#           ^^^^^^^^^^^^^^^^^^^
# AttributeError: 'list' object has no attribute 'intersection'


# ===> NotImplementedError - more commonly an error that you can use in development
class User:
    def __init__(self, email):
        self.email = email

    def create_password(self):
        raise NotImplementedError("This feature has not been written yet.")

pablo = User("pablo@fakeemail.com")
# pablo.create_password()
#     raise NotImplementedError("This feature has not been written yet.")
# NotImplementedError: This feature has not been written yet.


# ===> RunTimeError - a base error and it is not clear exactly when you will see it.

# ===> SyntaxError - invalid Python syntax
# class User
#     def __init__(self, email):
#         self.email = email
#     class User
#               ^
# SyntaxError: expected ':'


# ===> SyntaxError - invalid indentation
# def add(x, y):
# return x + y
#     return x + y
#     ^
# IndentationError: expected an indented block after function definition on line 59


# ===> TabError - can occur if indentation is made with spaces or tabs mixed - I tried to reproduce this but could not. It was suggested that this can occur when switching editors.


# ===> TypeError - invalid type for operation
# 5 + "hello"
#     5 + "hello"
#     ~~^~~~~~~~~
# TypeError: unsupported operand type(s) for +: 'int' and 'str'


# ===> ValueError - invalid value for operation - in example, the string, "20.5" cannot become an integer as it should be a float
# int("20.5")
#     int("20.5")
# ValueError: invalid literal for int() with base 10: '20.5'


# ===> ImportError - when Python cannot import the specified import - NOTE: would get ModuleNotFoundError if the entire module simply did not exist
# from math import non_existent_module
#     from math import non_existent_module
# ImportError: cannot import name 'non_existent_module' from 'math' (/Library/Frameworks/Python.framework/Versions/3.12/lib/python3.12/lib-dynload/math.cpython-312-darwin.so)
#


# ===> DeprecationError - when using a deprecated method, operation, etc. - Feels like it should just be a warning as implied but is treated just like any other error.
class User:
    def __init__(self, firstName, lastName):
        self.firstName = firstName
        self.lastName = lastName

    def alter_first_name(self, newFirstName):
        self.firstName = newFirstName
        raise DeprecationWarning("Use User#update_name instead - User#alterFirstName is deprecated")
    
    def update_name(self, newFirstName, newLastName):
        self.firstName = newFirstName
        self.lastName = newLastName

bob = User("Bob", "Smith")
bob.alter_first_name("Jim")

#     raise DeprecationWarning("Use User#update_name instead - User#alterFirstName is deprecated")
# DeprecationWarning: Use User#update_name instead - User#alterFirstName is deprecated
