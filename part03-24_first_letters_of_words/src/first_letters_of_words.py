# Write your solution here
sentence = input("Please type in a sentence: ")
space = " "
i = 0
while i != len(sentence)-1:
    if i == 0:
        print(sentence[i])
        i+=1
    else:
        if sentence[i] != " ":
            i+=1

        else:
            print(sentence[i+1])
            i+=1

