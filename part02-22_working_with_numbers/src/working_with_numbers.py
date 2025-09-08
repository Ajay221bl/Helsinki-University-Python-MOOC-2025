# Write your solution here
print("Please type in integer numbers. Type in 0 to finish.")
num_of_numbers = 0
positive_nums = 0
negative_nums = 0
sum = 0
while True:
	num = int(input("Number:"))
	if num == 0:
		break

	elif num < 0:
		negative_nums += 1
		num_of_numbers += 1
		sum += num
	elif num > 0:
		positive_nums += 1
		num_of_numbers += 1
		sum += num
print(f"Numbers typed in {num_of_numbers}")
print(f"The sum of the numbers is {sum}")
print(f"The mean of the numbers is {sum/num_of_numbers}")
print(f"Positive numbers {positive_nums}")
print(f"Negative numbers {negative_nums}")