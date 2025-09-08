# Write your solution here
word = input("Please type in a word: ")
char = input("Please type in a character: ")
 
while word.find(char) != -1 and len(word[word.find(char): word.find(char) + 3]) >= 3:
    index = word.find(char)
    print(word[index : index + 3])
    word = word[index+1: ]

