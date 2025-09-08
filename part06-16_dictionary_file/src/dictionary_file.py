# Write your solution here
def main():
    
    while True:
        print("1 - Add word, 2 - Search, 3 - Quit")
        command = int(input("Function: "))
        if command == 1:
            finnish_word = input("The word in Finnish: ")
            english_word = input("The word in English: ")
            add_to_dictionary(finnish_word, english_word)
            print("Dictionary entry added")
        if command == 2:
            search_term = input("Search term: ")
            search_the_word(search_term)
            
        if command == 3:
            break
    print("Bye!")
    


def add_to_dictionary(finnish_word: str, english_word: str):
    with open("dictionary.txt", "a") as file:
        file.write(f"{finnish_word} - {english_word}\n")

def search_the_word(search_term):
    with open("dictionary.txt") as file:
        words = []
        for word in file:
            if search_term in word:
                words.append(word)
        for word in words:
            print(word)


main()