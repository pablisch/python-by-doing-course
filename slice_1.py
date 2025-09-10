friends = ["Olly", "Gareth", "Bubbly", "Junior", "May"]

# BELOW is an example of slicing. You can also slice strings

# Below, prints friends from index 2 (inclusive) to index 4 (exclusive), i.e. indices 2 and 3
print(friends[2:4]) # => ['Bubbly', 'Junior']

# EXAMPLE USAGE:

# from index (inclusive) to index (exclusive)
print(friends[2:4]) # => ['Bubbly', 'Junior']

# from index (inclusive) to end
print(friends[2:]) # => ['Bubbly', 'Junior', 'May']

# from start to index (exclusive)
print(friends[:2]) # => ['Olly', 'Gareth']

# from start to end, i.e. ALL items BUT it is a NEW list!
print(friends[:]) # => ['Olly', 'Gareth', 'Bubbly', 'Junior', 'May']

# from n from the end to the end, where n is abs(first_number)
print(friends[-2:]) # => ['Junior', 'May']

# from start to n from the end (exclusive), where n is abs(second_number)
print(friends[1:-2]) # => ['Gareth', 'Bubbly']

# from n from the end (inclusive) to m from the end (exclusive), where n is abs(first_number) and m is abs(second_number)
print(friends[-4:-2]) # => ['Gareth', 'Bubbly']

