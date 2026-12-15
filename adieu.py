# Create a program that takes a list of names as input and prints a goodbye message whilst adding a comma and an and
# Create an empty list to store the names
names = []
# Input names until the user presses CTRL+D to exit.
while True:
    try:
        name = input("Input: ")
    except EOFError:
        break
    names.append(name)
# Enumerate through the list of names and print a goodbye message for each name.
for i, name in enumerate(names):
    if i == 0:
        print(f"Adieu, adieu, to {name}")
    elif 2 <= i < len(names) - 1: # Add a comma and an 'and' before the last name in the list.
        print(f"Adieu, adieu, to {',' .join(names[2:-1])}")
    elif i == 1:
        print(f"Adieu, adieu, to {name} and {names[-1]}")  # Print goodbye message for the first two names.
