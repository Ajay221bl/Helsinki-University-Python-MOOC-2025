# Write your solution here
string = input("Please type in a string: ")
substring = input("Please type in a substring: ")

i = 0 
index = 0
while True:
    if i==0  and string.find(substring) != -1:
        i+=1
        index = string.find(substring) + len(substring) #index value of where to start for next iteration
    elif i==1 and string.find(substring, index) != -1:
        index = string.find(substring, index)
        print(f"The second occurrence of the substring is at index {index}.")
        break
    elif string.find(substring, index) == -1 or string.find(substring):
        print("The substring does not occur twice in the string.")
        break