# Write your solution here
upper_limit = int(input("Limit: "))
numbers = []
i = 0
sum = 0
while sum < upper_limit:
    i += 1
    sum += i
    numbers.append(str(i))
calc_string = " + ".join(numbers)
print(f"The consecutive sum: {calc_string} = {sum}")
