# Write your solution here
def double_items(numbers: list):
    numbers_clone = numbers[:]
    doubled_list = []
    for i in range(len(numbers)):
        doubled_list.append(numbers_clone[i] *2)
    return doubled_list


if __name__ == "__main__":
    numbers = [2, 4, 5, 3, 11, -4]
    numbers_doubled = double_items(numbers)
    print("original:", numbers)
    print("doubled:", numbers_doubled)
