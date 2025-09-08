# Write your solution here
list1 = []
unique_words = 0
while True:
    word = input("Word:")
    if word not in list1:
        list1.append(word)
        unique_words+=1
    elif word in list1:
        print(f"You typed in {unique_words} different words")
        break