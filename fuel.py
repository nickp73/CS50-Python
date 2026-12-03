def main():
    percentage = get_percentage()
    print(fuel_gauge(percentage))


def get_percentage():
    while True:
        fraction = input("Please enter a fraction (X/Y): ")
        try:
            numerator, denominator = fraction.split("/")
            numerator, denominator = int(numerator), int(denominator)
            if denominator == 0:
                raise ZeroDivisionError
            if numerator < 0 or denominator < 0 or numerator > denominator:
                raise ValueError("Invalid fraction.")
            return round(numerator / denominator * 100)
        except (ValueError, ZeroDivisionError):
            print("Invalid input. Please try again.")
            pass  # invalid input -> prompt again


def fuel_gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()