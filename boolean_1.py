truthy = True
falsy = False

# Example use of boolean
max_age_limit = 70
customer_1_age = 23
customer_2_age = 80
customer_1_is_too_old = customer_1_age > max_age_limit
customer_2_is_too_old = customer_2_age > max_age_limit
print(customer_1_is_too_old)
print(customer_2_is_too_old)

customer_1_is_23 = customer_1_age == 23
print(customer_1_is_23)

# A simple number guessing game using a boolean:
my_number = 5
guess = int(input("Guess my number: "))
print(guess == my_number)