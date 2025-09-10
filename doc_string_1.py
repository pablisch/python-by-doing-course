def add_stuff(x, y):
    """
    It adds stuff - obviously
    Takes two parameters - x and y
    Returns the sum of x and y
    """
    return x + y

my_sum = add_stuff(1, 2)
print(add_stuff.__doc__) # =>
#     It adds stuff - obviously
#     Takes two parameters - x and y
#     Returns the sum of x and y

#  doc strings can be used after the declaration of a class or function, OR directly at the top of a file