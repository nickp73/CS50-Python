import re


# Prompt user for IPv4 address.
def main():
    print(validate(input("IPv4 Address: ")))


# Validates IPv4 address by checking for 4 octets with regex. 255 is the maximum value for an octet.
def validate(ip):
    return bool(re.match(r"^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])$", ip))



if __name__ == "__main__":
    main()