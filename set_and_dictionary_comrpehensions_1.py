best_friends = ["Olly", "gareth", "BUBS", "junior", "mAy"]
guests = ["puja", "sAbinA", "am", "OLLY", "bubs"]

best_friends_lower = {name.lower() for name in best_friends}
guests_lower = {name.lower() for name in guests}

best_friend_guests = guests_lower.intersection(best_friends_lower)
print(best_friend_guests) # => {'olly', 'bubs'}

best_friend_guests_titled = [name.title() for name in best_friend_guests]
print(best_friend_guests_titled) # => ['Olly', 'Bubs']

best_friend_guests_titled_set = {name.title() for name in guests_lower.intersection(best_friends_lower)}
print(best_friend_guests_titled_set) # => {'Olly', 'Bubs'}

# Creating a dictionary from two lists:
friends = ["Olly", "Gareth", "Bubbly", "Junior", "May"]
time_since_last_met = [5, 10, 10, 20, 8]

last_met_friends = {
    friends[index]: time_since_last_met[index]
    for index in range(len(friends))
}
print(last_met_friends) # => {'Olly': 5, 'Gareth': 10, 'Bubbly': 10, 'Junior': 20, 'May': 8}

absent_friends = {
    friends[index]: time_since_last_met[index]
    for index in range(len(friends))
    if time_since_last_met[index] >= 14
}
print(absent_friends) # => {'Junior': 20}

#  ALTERNATIVE way to do the same:
last_met_friends = dict(zip(friends, time_since_last_met))
print(last_met_friends) # => {'Olly': 5, 'Gareth': 10, 'Bubbly': 10, 'Junior': 20, 'May': 8}

# To do this, zip combined the two lists into a single list of tuples; and then dict made a dictionary from them
friends_and_last_met_zip = zip(friends, time_since_last_met)
print(friends_and_last_met_zip) # => <zip object at 0x102b3bdc0>
friends_and_last_met = dict(friends_and_last_met_zip)
print(friends_and_last_met) # => {'Olly': 5, 'Gareth': 10, 'Bubbly': 10, 'Junior': 20, 'May': 8}
