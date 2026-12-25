def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(plate):
    if len(plate) > 6 or len(plate) < 2:
        return False
    index = 0
    num_found = False
    for c in plate:
        if index < 2 and c.isdecimal():
            return False
        if not num_found and c == "0":
            return False
        if c.isdecimal():
            num_found = True
        if num_found and c.isalpha():
            return False
        if c == " " or c == "." or c == "!" or c == "?" or c == ",":
            return False
        
        index += 1
    return True

main()