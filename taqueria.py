import re


# Get the uppercase chars of a string.
def get_upper_chars(string):
    return "".join([char for char in string if char.isupper()]).upper()

menu = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

# Store the price of each accepted item so it can be added to the total.
cost = []
loop = True
while loop:
    try:
        items = input("Item: ")
        # Split at whitespace unless it comes immediately after lowercase "super".
        # (?<!super) checks the text just before each potential split.
        entered_items = re.split(r"(?<!super)\s", items)
        entered_items = [item.title() for item in entered_items]

        for item in entered_items:
            # Look for menu initials such as "TS" and case-insensitive fragments
            # such as "tac". The length checks below reject ambiguous matches.
            uppercase_match = [key for key in menu if (item == get_upper_chars(key))]
            matching_keys = [key for key in menu if (item.lower() in key.lower())]

            # break leaves the for loop, and setting loop to False ends the while loop.
            if item.lower() == "exit":
                loop = False
                break
            elif item.title() in menu:
                chosen_item = item.title()
            elif len(uppercase_match) == 1:
                chosen_item = uppercase_match[0]
            elif len(matching_keys) == 1:
                chosen_item = matching_keys[0]
            else:
                # Show the current total and skip adding a price for this input.
                total_cost = sum(cost)
                print(f"Total: ${total_cost:.2f}")
                continue

            cost.append(menu[chosen_item])
    except EOFError:
        # input() raises EOFError when the input stream closes (Ctrl+D on Linux).
        break

total_cost = sum(cost)
# .2f displays the amount with two decimal places, including trailing zeros.
print(f"Total: ${total_cost:.2f}")

