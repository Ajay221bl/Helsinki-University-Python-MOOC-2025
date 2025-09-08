# Write your solution here
word = input("Please type in word: ")
character = input("Please type in a character: ")

if word.find(character) != -1:
    if word.find(character) == len(word)-1 or word.find(character) == len(word) -2 or word.find(character) == len(word) - 3:
        pass
    else:
        print(word[word.find(character) : (word.find(character) + 3)])
elif word.find(character) == -1:
    pass


