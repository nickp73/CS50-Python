
import re


def f(match):
    h = int(match.group(1))
    m = match.group(2)
    if m is None:
        m = ":00"
    if match.group(3) == "PM" and h < 12:
        h += 12
    if match.group(3) == "AM" and h == 12:
        h = 0
    return f"{h}{m}"


pattern = re.compile(r"([0-9][012]?)(:[0-5][0-9])? (AM|PM)")

if __name__ == "__main__":
    s = input("Hours:  ")
    print(pattern.sub(f, s))