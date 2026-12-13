
months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
# Function to parse a date string and return a tuple of (year, month, day).
def get_date(input_date):
    """Parses a date string and returns a tuple of (year, month, day)."""
    try:
        if "/" in input_date:
            month, day, year = input_date.split("/")
            month, day, year = int(month), int(day), int(year)
        elif "," in input_date:
            month_day, year = input_date.split(", ")
            month, day = month_day.split(" ")
            month = months.index(month) + 1
            day, year = int(day), int(year)
        else:
            raise ValueError

        if 1 <= day <= 31 and 1 <= month <= 12 and len(str(year)) == 4:
            return year, month, day
        raise ValueError
    except (ValueError, IndexError):
        pass

# Main function to run the program
def main():
    while True:
        input_date = input("Date: ").strip()
        result = get_date(input_date)
        if result:
            year, month, day = result
            print(f"{year}-{month:02}-{day:02}")
            break

if __name__ == "__main__":
    main()




