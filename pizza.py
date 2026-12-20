import csv

import tabulate

import sys


def main():
    """Main function to get the pizza menu and print it."""
    menu = get_pizza_menu()
    print(tabulate.tabulate(menu, headers="firstrow", tablefmt="fancy_grid"))



def get_pizza_menu():
    """Get the pizza menu from a CSV file."""
    try:
        if len(sys.argv) == 1:
            sys.exit("Too few command-line arguments")
        elif len(sys.argv) > 2:
            sys.exit("Too many command-line arguments")
        else:
            if not sys.argv[1].endswith(".csv"):
                sys.exit("Not a CSV file")
            with open(sys.argv[1]) as file:
                reader = csv.reader(file)
                menu = list(reader)
    except FileNotFoundError:
        sys.exit("File does not exist")

    return menu


if __name__ == "__main__":
    main()


