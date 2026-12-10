grocery_list = {}

# Function to add items to the grocery list.
def add_item(item):
    grocery_list[item] = grocery_list.get(item, 0) + 1


# Print the list of items in the grocery list, in alphabetical order, with each item on a new line, and numbered.
def print_list():
    for item in sorted(grocery_list):
        print(f'{grocery_list[item]} {item}')

# Prompt the user to add items to the list until they type "ctrl + d" to finish.
def main():
    try:
        while True:
            item = input().strip().upper()

            if item.lower() == "ctrl + d":
                break
            add_item(item)
    except EOFError:
        print_list()


# If the script is run directly, execute the main function.
if __name__ == "__main__":
    main()