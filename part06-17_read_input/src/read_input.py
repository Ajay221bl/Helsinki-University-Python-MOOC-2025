# Write your solution here
def read_input(request: str, initial: int, final: int):
    while True:
        try:
            user_input = int(input(request))
            if user_input > initial and user_input < final:
                return user_input
        except ValueError:
            pass
        print(f"You must type in an integer between {initial} and {final}")



if __name__ == "__main__":
    number = read_input("Please type in a number: ", 5, 10)
    print("You typed in:", number)
