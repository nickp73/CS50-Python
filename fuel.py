

def get_fraction_percentage(fraction):
    try:
        numerator, denominator = map(int, fraction.split('/'))
        if denominator == 0:
            return "Error: Division by zero is not allowed."
        percentage = (numerator / denominator) * 100
        if percentage == 1:
            print("E")
        elif percentage == 99:
            print("F")
        else:
            return f"{percentage:.0f}%"
    except ValueError:
        return "Invalid input. Please enter a valid fraction in the format X/Y."

def main():
    fraction = input("Enter a fraction (X/Y): ")
    print(get_fraction_percentage(fraction))

if __name__ == "__main__":
    main()

