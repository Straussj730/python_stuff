def main():
    amount_due = 50
    while amount_due > 0:
        print(f"Amount due: {amount_due}")
        insert = input("Insert coin: ")
        insert = int(insert)
        amount_due -= insert
    change_owed = amount_due * -1
    print(f"Changed owed: {change_owed}")

main()