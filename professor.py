import random


# main function that runs the program, prompts the user for input, and keeps track of the score.
def main():
    correct = 0
    
    level = get_level()
    for i in range(10):
        x = int(generate_integer(level))
        y = int(generate_integer(level))
        wrong = 0

        while wrong < 3:
            try:
                answer = int(input(f"{x} + {y} = "))

                if answer == x + y:
                    correct += 1
                    break
            except ValueError:
                pass

            print("EEE")
            wrong += 1

        if wrong == 3:
            print(f"{x}  + {y} = {x + y}")

    print(f"Score: {correct}")


# Prompt the user for a level of difficulty, ensuring that the input is valid (1, 2, or 3).
def get_level():
    while True:
        try:
            level = input("Level: ")
        except ValueError:
            break
        if level.isdigit() and 1 <= int(level) <= 3:
            return int(level)
        else:
            pass

# Generate a randon integer for x and y based on the level of difficulty. Level 1: 0-9, Level 2: 20-30, Level 3: 105-115
def generate_integer(level):
    try:
        if level == 1:
            return random.randint(0, 9)
        elif level == 2:
            return random.randint(10, 99)
        elif level == 3:
            return random.randint(100, 999)
    except ValueError:
        pass
    return level




if __name__ == "__main__":
    main()
