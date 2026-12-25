def main():
    camel = input("Camel case: ")
    print(f"Snake case: ", end = "")
    for c in camel:
        if c.isupper():
            print(f"_", end = "")
            c = c.lower()
            print(f"{c}", end = "")
        else:
            print(f"{c}", end = "")

        

main()