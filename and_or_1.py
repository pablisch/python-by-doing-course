# The example below shows 'and' in an expected way:
age = int(input("Enter your age: "))
lower_age_limit = 18
upper_age_limit = 60
print(f'You are within the age limit: {age >= lower_age_limit and age <= upper_age_limit}')

# For 'and', if the first expression is falsy, that that is returned, and if it is truthy, then the result of the second expression is returned:
print("\nFirst 'and' expression is falsy and its result is returned:")
print(None and True) # => None
print(False and True) # => False
print(13 < 7 and True) # => False

print("\nFirst 'and' expression is truthy so the result of the second expression is returned:")
print(True and None) # => None
print(1 > 0 and False) # => False
print(1 >= 1 and 42) # => 42
print(True == True and 42 > 13) # => True
print(2 + 2 == 4 and "Hello!") # => Hello!

# For 'or', if the first expression is truthy, that that is returned, and if it is falsy, then the result of the second expression is returned:
print("\nFirst 'or' expression is truthy and its result is returned:")
print(True or False) # => True
print("Hello!" or True) # => Hello!
print(42 or True) # => 42

print("\nFirst 'or' expression is falsy so the result of the second expression is returned:")
print(None or True) # => True
print(1 < 0 or False) # => False
print(1 > 1 or 42) # => 42
print(True != True or 42 > 13) # => True
print(2 + 2 == 3 or "Hello!") # => Hello!

# Example use for 'or'
default_greeting_address = "friend"
name = input("Enter your name (optional): ")

user_name = name or default_greeting_address
print(f"\nHello, {user_name}!")
