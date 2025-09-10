# dictionaries store key/value pairs
# they keep order and cannot have duplicate keys
friend_ages = {"Rolf": 24, "Adam": 30, "Anne": 27}
print(friend_ages["Rolf"]) # => 24

friend_ages["Bob"] = 20
print(friend_ages) # => {'Rolf': 24, 'Adam': 30, 'Anne': 27, 'Bob': 20}

friend_ages["Bob"] = 23
print(friend_ages["Bob"]) # => 23

# although the above example is a dictionary of same information, they can store different information about something, e.g. about a friend
friend_1 = {"name": "Rolf", "age": 24, "trait": "kind"}

# like this, a list or tuple could be a collection of dictionaries about friends:
friends = (
    {"name": "Rolf", "age": 24, "trait": "kind"},
    {"name": "Adam", "age": 30, "trait": "selfish"},
    {"name": "Anne", "age": 27, "trait": "funny"},
)
print(friends[0]["name"]) # => Rolf
print(friends[1]["name"]) # => Adam
print(friends[2]["name"]) # => Anne

print(friends[0]) # => {'name': 'Rolf', 'age': 24, 'trait': 'kind'}

# if you have a tuple like the one below, it can be turned into a dictionary
friend_list = [("Rolf", 24), ("Adam", 30), ("Anne", 27)]
friend_ages = dict(friend_list)
print(friend_ages) # => {'Rolf': 24, 'Adam': 30, 'Anne': 27}
