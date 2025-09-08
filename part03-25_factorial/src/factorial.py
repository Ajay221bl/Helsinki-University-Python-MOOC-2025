# Write your solution here
num = int(input("Please type in a number: "))
while num > 0 :
    org_num = num
    i = num-1
    while i > 0 :
        num = num * i
        i -=1
    print(f"The factorial of the number {org_num} is {num}")
    num = int(input("Please type in a number: "))
print("Thanks and bye!")