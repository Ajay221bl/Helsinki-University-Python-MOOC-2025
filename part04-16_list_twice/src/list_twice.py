# Write your solution here
list1 = []
while True:
    new_item = int(input("New item:"))
    if new_item != 0:
        list1.append(new_item)
        print(f"The list now: {list1}")
        print(f"The list in order: {sorted(list1)}")
    else:
        print("Bye!")
        break
