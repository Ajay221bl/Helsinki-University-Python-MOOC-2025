# Write your solution here
num = int(input("Please type in a number: "))

# write the logic in such a way that the code should print out numbers from 1 to num
# but in the fashion of picking from front and then end and going to the core
# like 1,5,2,4,3


i = 1
if num % 2 == 0:
    iterations = num/2
else:
    iterations = int(num/2 +1)
while i <= iterations:
    print(i)
    if num % 2 != 0 and i == iterations:
        pass
    else:
        print(num-(i-1))
    i+=1