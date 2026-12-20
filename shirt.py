import sys

from PIL import Image, ImageOps


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) >= 4:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith((".jpg", ".jpeg", ".png")) or not sys.argv[2].endswith((".jpg", ".jpeg", ".png")):
        sys.exit("Invalid input")
    elif sys.argv[1].split(".")[1] != sys.argv[2].split(".")[1]:
        sys.exit("Input and output have different extensions")
    convert_image(sys.argv[1], sys.argv[2])


def convert_image(input_file, output_file):
    try:
        with Image.open(sys.argv[1]) as im:
            im = ImageOps.fit(im, (600, 600), Image.size)
            im.save(sys.argv[2])
    except FileNotFoundError:
        sys.exit("Input file does not exist")
    except OSError:
        sys.exit("Invalid input")



#shirt_size = shirtPic.size
#ImageOps.fit(sys.argv[1], (600, 600))