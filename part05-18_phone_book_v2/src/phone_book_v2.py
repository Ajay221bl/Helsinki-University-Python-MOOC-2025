# Write your solution here
def add(phone_book):
    name = input("name: ")
    number = input("number: ")
    if name not in phone_book:
        phone_book[name] = [number]
    else:
        phone_book[name].append(number)
    print("ok!")
    
        


def search(phone_book):
    name = input("name: ")
    if name not in phone_book:
        print("no number")
    else:
        for i in range(len(phone_book[name])):
            print(phone_book[name][i])

def main():
    phone_book= {}
    while True:
        command = int(input("command(1 search, 2 add, 3 quit): "))
        if command == 1:
            search(phone_book)
        elif command == 2:
            add(phone_book)
        elif command == 3:
            break
        else:
            continue
    print("quitting...")


main()
