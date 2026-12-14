from pyfiglet import Figlet
import sys



figlet = Figlet()

if len(sys.argv) != 2:
    print("Usage: python script.py <font_name>")
    sys.exit(1)

figlet.getFonts()

figlet.setFont(font=sys.argv[1])

print(figlet.renderText('CS50'))