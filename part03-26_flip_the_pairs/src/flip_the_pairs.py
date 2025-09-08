# Write your solution here
num = int(input("Please type in a number: "))
# write the logic in such a way that the code should print the numbers from 1 to num
# but in flipped pair order i.e. 2,1  4,3  6,5
i = 1
while i <= num:
    if i < num:
        print(i+1)
    while True:
        print(i)
        i+=2
        break