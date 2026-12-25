import re
import sys
from typing import Any


def main():
    try:
        print(convert(input("Hours:  ")))
    except ValueError as e:
        print(e)


def convert(s: str) -> str:
    hour = int(match.group(1))
    minutes = int(match.group(2))
    if minutes is None:
        minutes = ":00"
    if ma

    

    if start_am_pm == "PM" and start_hour != 12:
        start_hour += 12
    elif start_am_pm == "AM" and start_hour == 12:
        start_hour = 0
    return f"{start_hour:02}:{start_minute:02}"

if __name__ == "__main__":
    main()

"""    start_hour, start_minute, start_am_pm = re.search(
        r"^(([0-9][0-9]):*([0-5][0-9])*) ([A-P]M) to (([0-9][0-9]):*([0-5][0-9])*) ([A-P]M)$",
        s,
        re.MULTILINE,
    )"""