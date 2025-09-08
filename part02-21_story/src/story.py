# Write your solution here
word = input("Please type in a word: ")
string =""
while True:
    string += " " + word
    new_word = input("Please type in a word: ")
    if new_word == "end" or new_word == word:
        break
    else:
        word = new_word
print(string)