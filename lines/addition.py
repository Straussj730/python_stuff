def main():
    print("This file will simulate addition")
    x = input("enter first number")
    y = input("enter second number")
    z = doAddition(x, y)
    print(f"{z} is the result")

def doAddition(x, y):
    return x+y

main()