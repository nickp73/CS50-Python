# A small program that calculates the total cost of items ordered from a menu.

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


while True:
    try:
        item = input("Item: ").strip().title()
    except EOFError:
        break
    if item in menu:
        cost.append(menu[item])
        total_cost = sum(cost)
        print(f"Total: ${total_cost:.2f}")
    else:
        pass

            
    # Get the price of the item from the menu dictionary.


total_cost = sum(cost)
# .2f displays the amount with two decimal places, including trailing zeros.
print(f"Total: ${total_cost:.2f}")

