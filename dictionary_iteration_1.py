friends_ages = {"Rolf": 25, "Anne": 37, "Charlie": 31, "Bob": 22}

print(friends_ages["Rolf"]) # => 25
print(friends_ages["Anne"]) # => 37

for name in friends_ages: # iterates over the dictionary's keys
    print(name) # => Rolf, Anne, etc.

for age in friends_ages.values(): # iterates over the dictionary's values
    print(age) # => 25, 37, etc.

for name, age in friends_ages.items(): # iterates over each item in the dictionary
    print(name, age) # => Rolf 25, Anne 37, etc.

cars = ["ok", "ok", "ok", "faulty", "ok", "ok", ]

for status in cars:
    if status == "faulty":
        print("Stop production line!")
        break # This breaks out of the loop entirely and so any further cars are not processed
    print(f"This car is {status}")
    print("Shipping new car for showroom")

for status in cars:
    if status == "faulty":
        print("** Faulty car found! **")
        continue # This breaks this iteration, so the following lines are not read, but it carries on with the next iteration
    print(f"This car is {status}")
    print("Shipping new car for showroom")

for i in range(100):
    n = i + 1
    if n % 15 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)