from datetime import date
from num2words import num2words
import sys

def main():

    try:
        d = input("Date: ")
        d = date.fromisoformat(d)
    except ValueError:
        sys.exit("Invalid date")

    new = (date.today() - d).days*24*60
    print(f"{new}")
    print(num2words(new) + " minutes")
    


main()