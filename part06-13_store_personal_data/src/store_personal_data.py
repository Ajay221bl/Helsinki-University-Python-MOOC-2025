# Write your solution here

def store_personal_data(person: tuple):
    string = ';'.join(str(item) for item in person)  # Convert each item to string before joining
    with open("people.csv", "a") as file:  # Use 'a' to append to the file
        file.write(string + "\n")  # Add a newline for each entry


def print_file_content():
    with open("people.csv") as file:
        for line in file:
            print(line)

if __name__ == "__main__":
    store_personal_data(("Paul Paulson",37,175.5))

    print_file_content()