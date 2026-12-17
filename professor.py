import random




def main(false=0):
    score = 0
    false = 0
    try:
        level = get_level()
        for _ in range(10):
            x = generate_integer(level)
            y = generate_integer(level)
            answer = x + y
            
            # professor.py calculates
            user = int(input(f"{x} + {y} = "))
            if user == answer:
                score = score + 1
            elif user != answer:
                false = false + 1
                #print("EEE")
              #  user = int(input(f"{x} + {y} = "))
                if false == 3:
                    print("EEE")
                    continue

    except ValueError:
        pass
    except  EOFError:
        pass

def get_level():
    level = input("Level: ")
    if level.isdigit() and 1 <= int(level) <= 3:
        return int(level)
    else:
        return get_level()


def generate_integer(level):
    try:
        if level == 1:
            return random.randint(0, 9)
        elif level == 2:
            return random.randint(20, 30)
        elif level == 3:
            return random.randint(105, 115)
    except ValueError:
        pass
    except  EOFError:
        pass
    return level






if __name__ == "__main__":
    main()