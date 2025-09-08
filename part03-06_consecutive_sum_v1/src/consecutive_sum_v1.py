# Write your solution here
limit_set = int(input("Limit:"))
# sum of consecutive integers until it is equal to atleast the set_limit
sum = 0
i = 0
while sum < limit_set:
    i += 1
    sum += i
print(sum)
