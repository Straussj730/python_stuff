def main():
    greeting = input("Greeting: ")
    if greeting.lower().startswith("hello"):
        print(f"$0")
    elif greeting.lower().startswith("h"):
        print(f"$20")
    else:
        print(f"$100")
main()