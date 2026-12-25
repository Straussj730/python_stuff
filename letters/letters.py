import pyfiglet
import sys

def main():
    if len(sys.argv) >1 and sys.argv[1] != "-f" and sys.argv[1] != "--font":
        sys.exit("invalid input(s)")
    words = input("Input: ")
    try:
        words = pyfiglet.figlet_format(words, font = sys.argv[2])
    except pyfiglet.FontNotFound:
        sys.exit("invalid input(s)")
    
    print(f"{words}")

main()