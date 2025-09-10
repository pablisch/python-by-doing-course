my_string = "Hello, world!"
print(my_string)

# Using double quotes allows a string to contain an apostrophe
string_with_double_quotes = "I'm a string."
print(string_with_double_quotes)

# Using single quotes allows a string to contain double quotes for speech
string_with_single_quotes = '"That is nice!", she said.'
print(string_with_single_quotes)

# You can mix and match by escaping characters with a backslash. This allows the string to contain both double and single quotes
mixed_quotes_with_escape = "\"Oh, dear! It's all wrong\", she said."
print(mixed_quotes_with_escape)

multi_line_string = """I am a string
which occupies multiple lines
and gets outputted on multiple lines!"""
print(multi_line_string)

my_number = 13
my_string = str(13)
my_phrase = "Lucky " + my_string
print(my_phrase)