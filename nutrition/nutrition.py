def main():
    fruit = input("Item: ")
    fruit = fruit.lower()
    match fruit:
        case "apple":
            print("130")
        case "orange":
            print("70")
        case _:
            print("N/A")
main()