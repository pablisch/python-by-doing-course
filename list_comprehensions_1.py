numbers = [0, 1, 2, 3, 4]

# BELOW is how not to create a doubles list (each number doubled)
doubles = []
for number in numbers:
    doubles.append(number * 2)

print(doubles) # => [0, 2, 4, 6, 8]

# INSTEAD, we would use list comprehension:
doubles = [number * 2 for number in numbers]
print(doubles) # => [0, 2, 4, 6, 8]

remainders = [number % 2 for number in numbers]
print(remainders) # => [0, 1, 0, 1, 0]

is_even = [number % 2 == 0 for number in numbers]
print(is_even) # => [True, False, True, False, True]

odd_or_even = ["even" if number % 2 == 0 else "odd" for number in numbers]
print(odd_or_even) # => ['even', 'odd', 'even', 'odd', 'even']

odd_numbers = [number for number in numbers if number % 2 == 1]
print(odd_numbers) # => [1, 3]

even_numbers = [number for number in numbers if number % 2 == 0]
print(even_numbers) # => [0, 2, 4]

phrases = [f"Lucky number {number}" for number in numbers]
print(phrases) # => ['Lucky number 0', 'Lucky number 1', 'Lucky number 2', 'Lucky number 3', 'Lucky number 4']


friends = ["Olly", "Gareth", "Bubbly", "Junior", "May"]

lower_friends = [friend.lower() for friend in friends]
print(lower_friends) # => ['olly', 'gareth', 'bubbly', 'junior', 'may']

# BELOW is two ways of finding which guests are also a best friend where both best_friends and guests have mixed casing:

best_friends = ["Olly", "gareth", "BUBS", "junior", "mAy"]
guests = ["puja", "sAbinA", "am", "OLLY", "bubs"]

# The first way uses sets to find the unique value intersection:
friends_title = set([friend.title() for friend in best_friends])
guests_title = set([guest.title() for guest in guests])

best_friend_guests = friends_title.intersection(guests_title)
print(best_friend_guests) # => {'Bubs', 'Olly'}

# The second uses a list comprehension:
guests_lower = [guest.lower() for guest in guests]
best_friend_guests = [friend.title() for friend in best_friends if friend.lower() in guests_lower]
print(best_friend_guests) # => ['Olly', 'Bubs']

# For READABILITY, a list comprehension can be written on multiple lines:
best_friend_guests = [
    friend.title()
    for friend in best_friends
    if friend.lower() in guests_lower
]
print(best_friend_guests) # => ['Olly', 'Bubs']


