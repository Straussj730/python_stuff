import random

def main():
    answer = -1
    while int(answer) < 0:
        answer = input("Level: ")
    rand = random.randint(1, int(answer))
    guess = -1
    while int(guess) != rand:
        guess = input("Guess: ")
        if int(guess) > rand:
            print("Too large!")
        elif int(guess) < rand:
            print("Too small!")
        else:
            print("Just right!")
            break


main()