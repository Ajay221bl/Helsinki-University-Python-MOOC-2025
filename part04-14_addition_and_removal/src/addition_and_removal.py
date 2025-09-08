# Write your solution here
print("The list is now []")
list1 = []
num_val = 1
while True:
    command = input("a(d)d, (r)emove or e(x)it: ")
    if command == "d":
        list1.append(num_val)
        num_val +=1
        print(f"The list is now {list1}")
    elif command == "r":
        list1.pop()
        num_val -= 1
        print(f"The list is now {list1}")
    elif command == "x":
        print("Bye!")
        break
    else:
        continue
