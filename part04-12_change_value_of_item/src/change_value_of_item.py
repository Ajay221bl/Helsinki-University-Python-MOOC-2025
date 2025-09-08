# Write your solution here
list1 = [1, 2, 3, 4 ,5]
while True:
    idx = int(input("Index:"))
    if idx == -1:
        break
    else:
        new_val = int(input("New value:"))
        list1[idx] = new_val
        print(list1)