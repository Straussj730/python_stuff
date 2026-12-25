import random

def main():
    level = get_level()
    level = int(level)
    equations = 1
    while equations < 11:
        incorrect = 0
        x = generate_integer(level)
        y = generate_integer(level)
        while incorrect <3:
            answer = input(f"{x} + {y} = ")
            answer = int(answer)
            real = x+y
            if answer!= real:
                incorrect = incorrect +1
                print("EEE")
            else:
                equations = equations +1
                break
            if incorrect == 3:
                print(f"{x} + {y} = {x+y}")
                equations = equations + 1
        
    


def get_level():
    lev = -1
    while int(lev) < 1 or int(lev) > 3:
        lev = input("Level: ")
    return lev

def generate_integer(level):
    upper =999
    match level:
        case 1:
            upper = 9
        case 2:
            upper = 99
        case 3:
            upper = 999
    rand = random.randint(1, upper)
    return rand


main()
    
    
