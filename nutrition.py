# A program that prompts the user for a fruit and outputs the number of calories in that fruit.

fruity_calories = {
    "apple": 130,
    "avocado": 50,
    "banana": 110,
    "cantaloupe": 50,
    "grapefruit": 60,
    "grapes": 90,
    "honeydew melon": 50,
    "kiwifruit": 90,
    "lemon": 15,
    "lime": 20,
    "nectarine": 60,
    "orange": 80,
    "peach": 60,
    "pear": 100,
    "pineapple": 80,
    "plum": 70,
    "strawberry": 32,
    "sweet cherries": 100,
    "tangerine": 50,
    "watermelon": 80
}

def main():
    try:
        fruit = input("Item: ").lower()
        if fruit in fruity_calories:
            print(f"Calories: {fruity_calories[fruit]}")
    except ValueError:
        return

if  __name__ == "__main__":
    main()