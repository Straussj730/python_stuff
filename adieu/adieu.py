def main():
    line = "Adieu, adieu, to "
    count = 0
    names = []
    while True:
        try:
            name = input("Name: ")       
        except EOFError:
            break
        names.append(name)
    print("Adieu, adieu, to ", end = "")
    for name1 in names[0:-1]:
        print(f"{name1}, ", end = "")
    last = names[-1]
    print(f"and {last}")
    

main()