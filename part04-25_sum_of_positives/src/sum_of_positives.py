# Write your solution here
def sum_of_positives(int_list):
    sum = 0
    for integer in int_list:
        if integer > 0:
            sum +=integer
        else:
            continue
    return sum

if __name__ == "__main__":
    my_list = [1, -2, 3, -4, 5]
    result = sum_of_positives(my_list)
    print(f"The result is {result}")