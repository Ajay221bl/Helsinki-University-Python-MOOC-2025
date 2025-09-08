# Write your solution here
def main():
    while True:
        print("1 -add an entry, 2 -read entries, 0 -quit")
        command = int(input("Function: "))
        if command == 1:
            entry = input("Diary entry: ")
            add_entry(entry)
            print("Diary saved")
        elif command == 2:
            print("Entries:")
            read_entries()

        elif command == 0:
            print("Bye now!")
            break



def read_entries():
    with open("diary.txt") as new_file:
        for line in new_file:
            print(line)


def add_entry(entry):
    with open("diary.txt", "a") as new_file:
        new_file.write(f"{entry}\n")

main()