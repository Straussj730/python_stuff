import sys
def main():
    if len(sys.argv) > 2:
        sys.exit("too many arguments")

    count = 0
    try:
        with open(sys.argv[1]) as file:
            lines = file.readlines()
            for line in lines:
                if not line.isspace() and not line.startswith("#"):
                    count = count +1
    except IndexError:
        sys.exit("Too few command line arguments")
    except FileNotFoundError:
        sys.exit("Not a valid file")
    print(f"Number of lines it {count}")

main()