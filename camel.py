# A program that converts a users variable names from camelCase to snake_case.
# get input from the user
text = input("Input: ")

# Function to convert camelCase to snake_case, enumerating through each character in the input string and checking if it is uppercase.
# If it is, an underscore is added before the lowercase version of the character. The final result is returned as a string in snake_case format.
def convert_camel_to_snake(camel_case):
    snake_case = ""
    for i, char in enumerate(camel_case):
        if char.isupper() and i > 0:
            snake_case += "_"
        snake_case += char.lower()
    return snake_case

print(convert_camel_to_snake(text))