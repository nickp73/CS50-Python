import csv

import sys

# Main function to handle command-line arguments and initiate CSV processing
def main():
    if len(sys.argv) <= 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) >= 4:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith(".csv") or not sys.argv[2].endswith(".csv"):
        sys.exit("Not a CSV file")
    read_write_csv()

# Function to read from an input CSV file and write to an output CSV file
def read_write_csv():
    """Reads from an input CSV file and writes to an output CSV file."""

    try:
        with (
            open(sys.argv[1], "r") as infile,
            open(sys.argv[2], "w") as outfile,
        ):
            reader = csv.DictReader(infile)
            writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
            writer.writeheader()
            # Split "Last, First" and remove surrounding whitespace, then write with first name, last name, and house to the output CSV
            for i in reader:
                name = i["name"]
                name = name.strip()
                house = i["house"]
                last, first = name.split(", ")
                new_dict = {
                    "first": first,
                    "last": last,
                    "house": house,
                }
                writer.writerow(new_dict)

    except FileNotFoundError:
        sys.exit("File does not exist")

if __name__ == "__main__":
    main()
