import inflect

# Create a program that takes a list of names as input and prints a goodbye message whilst adding a comma and an and
# Create an empty list to store the names
names = []
# Input names, add one per line until the user presses CTRL+D to exit.
while True:
    try:
        name = input("Name: ")
    except EOFError:
        break
    names.append(name)

# Format the goodbye message using the inflect library to handle the commas and 'and' correctly
p = inflect.engine()
print(f"\nAdieu, adieu, to {p.join(names)}")
