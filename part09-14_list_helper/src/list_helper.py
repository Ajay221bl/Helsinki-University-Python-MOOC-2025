class ListHelper:
    def greatest_frequency(my_list: list):
        freq_dict = {}
        for num in my_list:
            if num in freq_dict:
                freq_dict[num] += 1
            else:
                freq_dict[num] = 1
        max_freq = 0
        max_freq_num = ""
        for num, value in freq_dict.items():
            if value > max_freq:
                max_freq = value
                max_freq_num = num
        return max_freq_num
    def doubles(my_list: list):
        freq_dict = {}
        for num in my_list:
            if num in freq_dict:
                freq_dict[num] += 1
            else:
                freq_dict[num] = 1
        num_of_items = 0
        for num, value in freq_dict.items():
            if value >= 2:
                num_of_items +=1
        return num_of_items


if __name__ == "__main__":
    numbers = [1, 1, 2,1, 3, 3, 4, 5, 5, 5, 6, 5, 5, 5]
    print(ListHelper.greatest_frequency(numbers))
    print(ListHelper.doubles(numbers))