name = "Pablo"
greeting = f'How are you, {name}?'
print(greeting) # => How are you, Pablo?

# NOTE below that greeting does not update when the value of greeting changes. The value of greeting has already been set
name = "Sabina"
print(greeting) # => How are you, Pablo?

# If we redefine greeting exactly as it was before, it gets the new value of name
greeting = f'How are you, {name}?'
print(greeting) # => How are you, Sabina?

updated_greeting = "How are you, {}?"
print(updated_greeting) # => How are you, {}?

# We can make updated_greeting get the current value of name
sabina_greeting = updated_greeting.format(name)
print(sabina_greeting) # => How are you, Sabina?

# Again, changing the name will not update sabina_greeting
name = "Pablo"
print(sabina_greeting) # => How are you, Sabina?

# But we can make updated_greeting get the current value of name
pablo_greeting = updated_greeting.format(name)
print(pablo_greeting) # => How are you, Pablo?

# The formatted variable will always have the value that it was set at:
name = "George"
name = "Sally"
name = "Emma"
current_greeting = updated_greeting.format(name)
name = "David"
name = "Anthony"
print(current_greeting) # => How are you, Emma?

# We can also format directly with a string
current_greeting = updated_greeting.format("Karen")
print(current_greeting) # => How are you, Karen?

# We can set variables up in strings to be formatted:
greeting = "How are you, {name}?" # has no use without formatting - it will not grab the existing name variable
print(greeting) # => How are you, {name}?
# but we can format the name:
ed_greeting = greeting.format(name="Ed")
print(ed_greeting) # => How are you, {name}?

# This is useful in targeting the correct format:
phrase = "{greeting}, {name}. {question}?"
phrase_1 = phrase.format(name="Pablo", greeting="Good afternoon", question="How are you")
print(phrase_1) # => Good afternoon, Pablo. How are you?
phrase_1 = phrase.format(name="Sabina", greeting="Good night", question="When shall we meet again")
print(phrase_1) # => Good night, Sabina. When shall we meet again?
