# Write your solution here
posi_int_range = int(input("Please type in a positive integer:"))
nega_int_range = -1*posi_int_range

for i in range(nega_int_range, posi_int_range+1):
    if i != 0:
        print(i)
    else:
        continue