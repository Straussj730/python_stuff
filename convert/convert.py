def main():
    response = input("What is your phrase? ")
    response = response.replace(':)', '🙂')
    response = response.replace(':(', '☹️')
    print(f"{response}")
main()