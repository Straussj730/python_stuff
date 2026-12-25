def main():
    x, y, z = input("Expression: ").split()
    x = float(x)
    z = float(z)
    match y:
        case "+":
            answer = x+z
        case "-":
            answer = x-z
        case "*":
            answer = x*z
        case "/":
            answer = x/z
    print(f"{answer:.1f}")
main()