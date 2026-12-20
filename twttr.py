# A program that removes all vowels from a string.

def main():
    s = input("Input: ")
    print(f"Output: {shorten(s)}")


def shorten(word):
    vowels = "aeiouAEIOU"
    return ''.join(char for char in word if char not in vowels)


if __name__ == "__main__":
    main()
def main():
    s = input("Input: ")
    print(f"Output: {shorten(s)}")


def shorten(word):
    vowels = "aeiouAEIOU"
    return ''.join(char for char in word if char not in vowels)

