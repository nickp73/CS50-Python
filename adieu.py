names = []
while True:
    try:
        for name in names:
            print(f"Adieu, adieu, to {name}", end=", ")
            name = input("Name: ")  # Input name until the user presses CTRL+D to exit.
            names.append(name)
            #print(f"Adieu, adieu, to {name}")  # Greet the user with their name.
    except EOFError:
        break
