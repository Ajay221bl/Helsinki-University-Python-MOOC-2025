# Write your solution here
items = int(input("How many items:"))
list1 = []
i=1 
while items > 0:
    item = int(input(f"Item {i}:"))
    list1.append(item)
    items -= 1
    i+=1
print(list1)