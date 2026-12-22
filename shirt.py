import os
import sys

from PIL import Image, ImageOps


# main function to handle command-line arguments and call the convert_image function
def main():
    convert_image()
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) >= 4:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith((".jpg", ".jpeg", ".png")) or not sys.argv[2].endswith((".jpg", ".jpeg", ".png")):
        sys.exit("Invalid input")
    elif os.path.splitext(sys.argv[1])[1] != os.path.splitext(sys.argv[2])[1]:
        sys.exit("Input and output have different extensions")



# Function to convert the image by overlaying the shirt.png onto the input image and saving it as the output image
def convert_image():
    try:
        with Image.open(sys.argv[1]) as photo:
            shirt = Image.open("shirt.png")
            photo = ImageOps.fit(photo, shirt.size)
            photo.paste(shirt,shirt)
            photo.save(sys.argv[2])
    except FileNotFoundError:
        sys.exit("Input does not exist")
    except OSError:
        sys.exit("Invalid input")
    except Exception as e:  # noqa: BLE001
        sys.exit(f"An error occurred: {e}")
    return photo

if __name__ == "__main__":
    main()
