from tabulate import tabulate
import sys
import csv

def main():
    pizzas = []
    try:
        with open(sys.argv[1]) as file:
            reader = csv.reader(file)
            rows = list(reader)
    except FileNotFoundError:
        sys.exit("File not found")
    except IndexError:
        sys.exit("Argument Invalid")
    print(tabulate(rows, headers = "firstrow", tablefmt="grid"))
main()

    


