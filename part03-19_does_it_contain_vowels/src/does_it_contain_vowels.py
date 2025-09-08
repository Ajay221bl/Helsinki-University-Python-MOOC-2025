# Write your solution here
string  = input("Please type in a string: ")
vowels = "aeo"
length = 0
while  length < len(vowels):
    if vowels[length] in string:
        print(f"{vowels[length]} found")
    else:
        print(f"{vowels[length]} not found")
    length += 1