cars = ["ok", "ok", "ok", "faulty", "ok", "ok", ]
# cars = ["ok", "ok", "ok", "ok", "ok", "ok", ]

for status in cars:
    if status == "faulty":
        print("Stop production line!")
        continue
        # break # This breaks out of the loop entirely and so any further cars are not processed
    print(f"This car is {status}")
    print("Shipping new car for showroom")
else: # else in a for loop means that it did not encounter a 'break'
    print("All car production was successful")

# This is interesting. No logical reason I can see to expect this behaviour but if the for loop runs successfully with no breaks then the else is carried out.

# It does not work with 'continue', i.e. if a loop encounters a 'continue' the else will still print.

# This makes the whole else thing even less understandable. It would make sense to say that they for loop failed so else should run but it is actually the opposite of this happening.

