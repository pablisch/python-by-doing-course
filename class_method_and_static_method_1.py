class Foo:
    @classmethod
    def hi(cls):
        print(cls.__name__)

my_object = Foo()
my_object.hi()

# Above, there is no __init__ function so no values are passed in
# Previously, we have seen instance methods where the first arg is the instance, but here, the first arg is the class, hence the arg name, 'cls'.
# When the 'hi' method is called, it prints the class name since it was the class rather than instance that was was passed in - it is a pretty dumb method but demonstrates the point

class Bar:
    @staticmethod
    def hi():
        print('static methods do not take parameters')

my_object_2 = Bar()
my_object_2.hi()

# Above, there is no __init__ function so no values are passed in
# The class method took the class as the argument rather than the instance, but here, there is no parameter at all and so no arg is passed.
# When the 'hi' method is called, it prints the given statement since there is no arg to work with
