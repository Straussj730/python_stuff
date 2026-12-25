
def math(x):
    x*=300000000
    x*=300000000
    return x
def main():
    x = int(input("What is the mass? "))
    x = math(x)
    print(f"{x}")
main()