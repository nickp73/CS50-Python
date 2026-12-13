import sys

"""if len(sys.argv) < 2:
    print("Too few command-line arguments")
elif len(sys.argv) > 2:
    print("Too many command-line arguments")
else:
    print("Hello, my name is",sys.argv[1])

#print("hello, my name is",sys.argv[1])"""


"""if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")


print("hello, my name is",sys.argv[1])"""

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
for arg in sys.argv[1:]:
    print("hello, my name is", arg)