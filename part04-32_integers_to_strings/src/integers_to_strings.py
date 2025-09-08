# Write your solution here
def formatted(float_list1):
    rounded_nums = []
    for float_num in float_list1:
        num = f"{float_num:.2f}"
        rounded_nums.append(num)
    return rounded_nums

if __name__ == "__main__":
    my_list = [1.234, 0.333, 0.11111, 3.446]
    new_list = formatted(my_list)
    print(new_list)


