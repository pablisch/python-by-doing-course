always = True

# NOTE: if the code below was uncommented, it would run forever...
# while always:
#     print("I just keep printing")

condition = True

# while condition:
#     print("The condition is true!")
#     is_still_true = input("Is it still true? ")
#     condition = is_still_true != "no"
#     if not condition:
#         print("Phew!")


p_or_q = "Would you like to print something (p) or quit without printing (q): "
something_else = "Well, I can only really print or quit."
user_input = input(p_or_q)

if user_input == "p":
    print("Hello")
elif user_input != "q":
    print(something_else)
    user_input = input(p_or_q)

while user_input != "q":
    if user_input == "p":
        print("Hello")
        user_input = input(p_or_q)
    elif user_input != "q":
        print(something_else)
        user_input = input(p_or_q)

print("Ok, we're done here")
