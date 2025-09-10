# tuples are a bit like lists but note there are no bounding brackets
short_tuple = "one", "two"

# although not needed, tuples often have brackets around them to make it clearer
clearer_tuple = ("one", "two")

# the parentheses are needed in some cases, e.g. when you have a tuple in a list
tuple_in_list = [("one", "two")]

# below, the presence of the comma denotes that this is a tuple even though it has only one item:
small_tuple = ("one",)

# you cannot add to a tuple or remove an item from one but you can join them or reassign them:
tuple_one = ("one", "two")
tuple_one = tuple_one + ("three",)
# NOTE that tuple_one has not been changed, the new tuple_one is a NEW tuple
print(tuple_one) # => ('one', 'two', 'three')