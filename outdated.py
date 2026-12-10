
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

def convert_date(date_str):
    parts = date_str.split()


    year = parts[2]
    day = parts[0][:-2]  # Remove ordinal suffix (st, nd, rd, th)
    

    # Add leading zero if single digit
    if len(day) < 2:
        day = "0" + day

    # Find month number and add leading zero if needed
    month = str(months.index(parts[1]) + 1)
    if len(month) < 2:
        month = "0" + month

    return f"{year}-{month}-{day}"

#date = input("Date: ")
#print(convert_date(date))




def get_date(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass

def main():
    date = input("Date: ")
    print(convert_date(date))

if __name__ == "__main__":
    main()




