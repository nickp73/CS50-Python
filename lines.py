import sys


def count_lines_in_file():
    """Count the number of lines in a file."""
    try:
        if len(sys.argv) == 1:
            sys.exit("Too few command-line arguments")
        elif len(sys.argv) > 2:
            sys.exit("Too many command-line arguments")
        else:
            if not sys.argv[1].endswith(".py"):
                sys.exit("Not a Python file")
            with open(sys.argv[1]) as file:
                counter = 0
                for line in file:
                    if line.isspace() == False and not line.strip().startswith("#",) and not line.strip().startswith('"""') and not line.strip().startswith("'''"):
                        counter += 1
    except FileNotFoundError:
            sys.exit("File does not exist")


    return counter

counter = count_lines_in_file()
print(counter)

