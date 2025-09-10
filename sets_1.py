friend_group_1 = {"Rolf", "Anne"}
friend_group_2 = {"Jen", "Charlie"}

friend_group_1.add("Jen")
print(friend_group_1) # => {'Jen', 'Anne', 'Rolf'}

# since values are unique, "Jen" cannot be added again
friend_group_1.add("Jen")
print(friend_group_1) # => {'Jen', 'Anne', 'Rolf'}

# DIFFERENCE shows who is in one set but not the other
group_1_but_not_group_2 = friend_group_1.difference(friend_group_2)
print(group_1_but_not_group_2) # => {'Rolf', 'Anne'} because 'Jen' is in group 2 too

group_2_but_not_group_1 = friend_group_2.difference(friend_group_1)
print(group_2_but_not_group_1) # => {'Charlie'} because 'Jen' is in group 1 too

# SYMMETRIC_DIFFERENCE shows who is NOT in both sets
not_in_both = friend_group_1.symmetric_difference(friend_group_2)
print(not_in_both) # => {'Charlie', 'Anne', 'Rolf'}

# INTERSECTION shows who IS in both
in_both = friend_group_1.intersection(friend_group_2)
print(in_both) # => {'Jen'}

# UNION shows who IS in any set
in_any_group = friend_group_1.union(friend_group_2)
print(in_any_group) # => {'Jen', 'Rolf', 'Charlie', 'Anne'} NOTE that 'Jen' still only appears once