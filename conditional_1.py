friend_1 = "Rolf"
friend_2 = "Bob"
# name = input("Enter your name: ")
#
# if name == friend_1:
#     print(f"Hello, {name}, great to see you again!")
# elif name == friend_2:
#     print(f"Oh, {name}, I was hoping it was {friend_1}!")
# else:
#     print(f"Hello, {name}, lovely to meet you.")

friends = ["Sabina", "Olly", "May"]
brothers = ["Toby", "Sam", "Tom"]

name = input("Enter your name: ")

if name in friends:
    print(f"Hello, {name}, great to see you my friend!")
elif name in brothers:
    print(f"Hello, {name}, how are you bro?")
else:
    print(f"Hello, {name}, lovely to meet you.")
