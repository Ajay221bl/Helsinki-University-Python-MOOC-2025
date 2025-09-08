# Write your solution here
def even_numbers(list1):
    list2 = []
    for num in list1:
        if num % 2 == 0:
            list2.append(num)
        else:
            continue
    return list2

if __name__ == "__main__":
    my_list = [1, 2, 3, 4, 5]
    new_list = even_numbers(my_list)
    print(f"original list {my_list}")
    print(f"new {new_list}")