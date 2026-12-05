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

cost =[]
loop = True

while loop:
    try:
        item = input("Item: ")
        
        if item.lower() == "exit":
            loop = False
            break
        elif item.title() in menu:
            print(f"Price: £{menu[item]:.2f}")
            cost.append(menu[item])

        
    except EOFError:
        print("\nEnd of input reached. Goodbye!")
        break
total_cost = sum(cost)
print(f"Total: £{total_cost:.2f}")