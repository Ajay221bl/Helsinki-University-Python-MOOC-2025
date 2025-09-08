# Write your solution here
def dict_of_numbers():
    num_dict = {}
    one_digits = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    eleven_to_19_digits = ["eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
    tenth_double_digits = ["ten", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    ranges = [[20, 30], [30, 40], [40, 50], [50, 60], [60, 70], [70, 80], [80, 90], [90, 100]]
    # first 10 digits
    for i in range(0, 11):
        if i == 0:
            num_dict[i] = "zero"
        elif i == 10:
            num_dict[i] = "ten"
        else:
            num_dict[i] = one_digits[i-1]
        
    
    # 11 to 19
    for i in range(11, 20):
        num_dict[i] = eleven_to_19_digits[i-11]

    # 20 to 99
    for i in range(len(ranges)):
        start_value = ranges[i][0]
        stop_value = ranges[i][1]
        num_dict[start_value] = tenth_double_digits[i+1]
        k=0
        for j in range(start_value +1, stop_value):
            num_dict[j] = f"{tenth_double_digits[i+1]}-{one_digits[k]}"
            k+=1
    return num_dict

if __name__ == "__main__":
    numbers = dict_of_numbers()
    print(numbers[2])
    print(numbers[11])
    print(numbers[45])
    print(numbers[99])
    print(numbers[0])
    print(len(numbers))




