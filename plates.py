# A vanity plate is considered valid if it meets the following criteria:
# 1. It must start with at least two letters.
# 2. It can only contain letters and numbers.
# 3. Numbers cannot be used in the middle of the plate; they must come at the end. For example, "ABC123" is valid, but "AB1C23" is not.

# Main function to prompt the user for a vanity plate and check if it is valid.
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) < 2 or len(s) > 6: # Check length of vanity plate. Minimum length is 2 and maximum length is 6.
        return False

    if not s[0].isalpha() or not s[1].isalpha(): # Check if the first two characters are letters. If not, return False.
        return False

    if not s.isalnum(): # Check if the vanity plate contains only letters and numbers. If not, return False.
        return False

    for i in range(len(s)):
        if s[i].isdigit(): # Check if the character is a digit. If it is, check if it is '0' or if it is not the first digit in the string. If either condition is true, return False.
            if s[i] == '0':
                return False
            if not s[i:].isdigit(): # Check if there are no numbers in between any letters.
                return False
            break

    return True

if __name__ == "__main__":
    main()