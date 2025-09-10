# This file is really about ENUMERATOR but lets start with a reminder of what ZIP does.
# zip joins multiple lists as a list of tuples
friends = ["Olly", "Gareth", "Bubbly", "Junior", "May"]
time = [23, 12, 14, 32, 16]
penalties = [1, 2, 1, 3, 1]
scores = [5, 10, 10, 20, 8]

# Create a zip object using the four lists above:
game_stats_zip = zip(friends, time, penalties, scores)
print(game_stats_zip) # => <zip object at 0x100373fc0>

# Create a list from the zip:
game_stats_list = list(game_stats_zip)
print(game_stats_list) # => [('Olly', 23, 1, 5), ('Gareth', 12, 2, 10), ('Bubbly', 14, 1, 10), ('Junior', 32, 3, 20), ('May', 16, 1, 8)]

# NOTE that the zip object was consumed and must be made again if needed:
game_stats_zip = zip(friends, time, penalties, scores)

# Create a dictionary using comprehension:
game_stats_dictionary = {friend: (time, penalties, score) for friend, time, penalties, score in game_stats_zip}
print(game_stats_dictionary) # => {'Olly': (23, 1, 5), 'Gareth': (12, 2, 10), 'Bubbly': (14, 1, 10), 'Junior': (32, 3, 20), 'May': (16, 1, 8)}

# ENUMERATOR
# The enumerator creates an enumerate object with the index and item from the list
enumerated_friends = enumerate(friends)
print(enumerated_friends) # => <enumerate object at 0x102669fd0>

# enumerate adds the index (you can call it whatever you like)
for index, friend in enumerate(friends):
    print(f"{index}: {friend}") # =>
    # 0: Olly
    # 1: Gareth
    # 2: Bubbly
    # 3: Junior
    # 4: May

# Use list to create a list of (index, item) tuples
indexed_friends = list(enumerate(friends))
print(indexed_friends) # => [(0, 'Olly'), (1, 'Gareth'), (2, 'Bubbly'), (3, 'Junior'), (4, 'May')]

# Use dict to create a dictionary of (index: item) key/value pairs
indexed_friends_dictionary = dict(enumerate(friends))
print(indexed_friends_dictionary) # => {0: 'Olly', 1: 'Gareth', 2: 'Bubbly', 3: 'Junior', 4: 'May'}

# Use 'start' to set the start number rather than the default 0 index
numbered_friends_dictionary = dict(enumerate(friends, start = 1))
print(numbered_friends_dictionary) # => {1: 'Olly', 2: 'Gareth', 3: 'Bubbly', 4: 'Junior', 5: 'May'}
