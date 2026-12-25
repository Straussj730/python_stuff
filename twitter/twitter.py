def main():
    twitter = input("Input: ")
    for c in twitter:
        a = c
        c = c.lower()
        if c != "a" and c != "e" and c != "i" and c != "o" and c != "u":
            print(f"{a}", end = "")


main()