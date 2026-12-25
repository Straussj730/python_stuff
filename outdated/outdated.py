def main():
    months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
    ]
    while True:
        date = input("Date: ")
        format = check_format(date)
        if format == 1:
            date = date.replace(",", "")
            new_date = date.split(" ")
            if new_date[0] in months:
                month = months.index(new_date[0]) + 1
            else:
                continue
            if int(new_date[1]) <= 31:
                day = new_date[1]
            else:
                continue
            year = new_date[2]
            print(f"{year}-{month}-{day}")
            break

        else:
            new_date = date.split("/")
            if int(new_date[0]) > 12 or int(new_date[1]) >31:
                continue
            else:
                year = new_date[2]
                month = new_date[0]
                day = new_date[1]
                print(f"{year}-{month}-{day}")
                break
        
def check_format(date):
    first = date[0]
    if first.isalpha():
        return 1
    else:
        return 2

main()