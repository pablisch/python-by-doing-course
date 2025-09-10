friends = [["Rolf", 32], ["Bill", 55], ["Alice", 43]]
print(friends) # => [['Rolf', 32], ['Bill', 55], ['Alice', 43]]
print(friends[1][0]) # => Bill
print(friends[2][1]) # => 43

friends.append(["Tim", 44])
print(friends) # => [['Rolf', 32], ['Bill', 55], ['Alice', 43], ["Tim", 44]]

friends.remove(['Rolf', 32])
print(friends) # => [['Bill', 55], ['Alice', 43], ["Tim", 44]]

friends[2].remove(44)
print(friends) # => [['Bill', 55], ['Alice', 43], ["Tim"]]

friends[2].append(39)
print(friends) # => [['Bill', 55], ['Alice', 43], ["Tim", 39]]

more_friends = [["Janet", 47], ["Bob", 67]]
friends.extend(more_friends)
print(friends) # => [['Bill', 55], ['Alice', 43], ['Tim', 39], ['Janet', 47], ['Bob', 67]]

friends.insert(2, ["Jim", 33]) # (position index, item to insert)
print(friends) # => [['Bill', 55], ['Alice', 43], ["Jim", 33], ['Tim', 39], ['Janet', 47], ['Bob', 67]]

