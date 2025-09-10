
# This line loads a set of 6 random numbers from the config file
lottery_numbers = {1,3,6,7,9,13}

# Here are your players; find out who has the most numbers matching lottery_numbers!
players = [
    {"name": "Rolf", "numbers": {1, 3, 5, 7, 9, 11}},
    {"name": "Charlie", "numbers": {2, 7, 9, 21, 10, 5}},
    {"name": "Anna", "numbers": {13, 14, 15, 16, 17, 18}},
    {"name": "Jen", "numbers": {19, 20, 12, 7, 3, 5}},
]

# Then, print out a line such as "Jen won 1000.".
# The winnings are calculated with the formula:
# 100 ** len(numbers_matched)

# MY INITIAL ATTEMPT:

results = [
    {
        "name": player["name"],
        "numbers_matched": player["numbers"].intersection(lottery_numbers)
    } for player in players]

print(results) # => [{'name': 'Rolf', 'numbers_matched': {1, 3, 9, 7}}, {'name': 'Charlie', 'numbers_matched': {9, 7}}, {'name': 'Anna', 'numbers_matched': {13}}, {'name': 'Jen', 'numbers_matched': {3, 7}}]

matches = 0
winner = ""

for result in results:
    matched = len(result["numbers_matched"])
    if matched > matches:
        matches = matched
        winner = result["name"]

print(f"{winner} won {matches * 100}") # => Rolf won 400

# SUGGESTED SOLUTION:

top_player = players[0]  # start by saying "the top matching player is the first one"

for player in players:  # Go over each player
    matched_numbers = len(player["numbers"].intersection(lottery_numbers))  # Calculate how many numbers they matched
    if matched_numbers > len(
            top_player["numbers"].intersection(lottery_numbers)):  # If they matched more than the current top player...
        top_player = player  # Say this player is the new top player

# Calculate their winnings using the formula!
winnings = 100 ** len(top_player["numbers"].intersection(lottery_numbers))

print(f"{top_player['name']} won {winnings}.")
