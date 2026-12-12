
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

def get_date(input_date):
    """Parses a date string and returns a tuple of (year, month, day)."""

    try:
        if "/" in input_date:
            month, day, year = input_date.split("/")
            month = int(month)
            day = int(day)
            year = int(year)
            print(f"{year}-{month:02}-{day:02}")


        else:
            month, day, year = input_date.split()
            if month in months and "," in day:
                month = int(months.index(month)) + 1
                day = int(day.removesuffix(","))
                year = int(year)
                print(f"{year}-{month:02}-{day:02}")
            else:
                raise ValueError

        if 1 <= day <= 31 and 1 <= month <= 12 and len(str(year)) == 4:
            return year, month, day
        else:
            raise ValueError

    except (ValueError, IndexError):
        pass


def main():
    while True:
        input_date = input("Enter a date: ")
        get_date(input_date)
        break


if __name__ == "__main__":
    main()




