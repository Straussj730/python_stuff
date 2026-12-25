def main():
    answer = input("What is the Answer to the Great Question of Life, the universe, and Everything? ")
    if int(answer) == 42 or answer.lower() == "forty two" or answer.lower == "forty-two":
        print(f"Yes")
    else:
        print(f"No")
main()