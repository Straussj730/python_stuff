import sys
import csv

def main():
    students = {}
    if len(sys.argv) > 3:
        sys.exit("Too many arguments")
    elif len(sys.argv) < 3:
        sys.exit("Too few arguments")
    elif not sys.argv[1].endswith(".csv"):
        sys.exit(f"Could not read {sys.argv[1]}")
    elif not sys.argv[2].endswith(".csv"):
        sys.exit(f"Could not read {sys.argv[2]}")

    students = []

    try:
        with open(sys.argv[1]) as file1:
            reader = csv.DictReader(file1)
            for row in reader:
                students.append({"first name" : row["name"].split(", ")[1],"last name": row["name"].split(", ")[0], "house": row["house"]})
    except FileNotFoundError:
        sys.exit("Invalid reader file")

    try:
        with open(sys.argv[2], "a") as file2:
            writer = csv.DictWriter(file2, fieldnames = ["first name", "last name", "house"])
            writer.writeheader()
            for student in students:
                writer.writerow({"first name": student["first name"], "last name": student["last name"], "house": student["house"]})
    except FileNotFoundError:
        sys.exit("Invalid writer file")

main()
