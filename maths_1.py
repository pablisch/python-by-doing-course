# normal division always returns a float in python, even if the answer is a whole number
float_division = 13 / 5
print(float_division)
float_division_2 = 10 / 5
print(float_division_2)

# using the double division sign drops any decimal places and returns an integer - effectively rounding down
integer_division = 13 // 5
print(integer_division)

# modulo returns the remainder of a division operation as an integer
remainder = 13 % 5
print(remainder)

# SUM adds values in a collection together while LEN gives the number of items in a collection
grades = [80, 70, 55, 93]
total = sum(grades)
length = len(grades)
average = total / length
print(total, length, average) # => 298 4 74.5

