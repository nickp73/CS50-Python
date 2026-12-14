import random
import sys

import pyfiglet

figlet = pyfiglet.Figlet()

font_list = figlet.getFonts()
random_font = random.choice(font_list)




if len(sys.argv) == 1:
    user_input = input("Input: ")
    font = random_font
    figlet.setFont(font=random_font)
    print(figlet.renderText(user_input))
    sys.exit(0)

elif len(sys.argv) == 3 and sys.argv[1] in ("-f", "--font") and sys.argv[2] in font_list:
    user_input = input("Input: ")
    figlet.setFont(font=sys.argv[2])
    print(figlet.renderText(user_input))
    sys.exit(0)
else:
    print("Invalid usage")
    sys.exit(1)





