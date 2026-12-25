def main():
    grocery_list = {}
    while True:
        try:
            food = input()
            if food in grocery_list:
                grocery_list[food] = grocery_list[food] + 1
            else:
                grocery_list[food] = 1
        except EOFError:
            for items, number in grocery_list.items():
                print(f"{number} {items.upper()}")
            break

    print("Hello world and shoppers")
        
main()
