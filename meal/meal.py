def main():
    user = input("What time is it? ")
    user = convert(user)
    if user>6 and user<9:
        print(f"Time for breakfast!")
    elif user>9 and user<14:
        print(f"Time for Lunch!")
    elif user>14 and user<20:
        print(f"Time for dinner!")
def convert(time):
    a, b = time.split(":")
    a = float(a)
    b = float(b)
    b = (b/60)
    return a+b
if __name__ == "__main__":
    main()