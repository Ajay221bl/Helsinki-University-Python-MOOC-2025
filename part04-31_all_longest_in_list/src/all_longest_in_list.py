# Write your solution here
def all_the_longest(strings_list):
    longest_strings = []
    length_list = []
    for string in strings_list:
        length_list.append(len(string))
    max_length = max(length_list)
    for i in range(len(length_list)):
        if length_list[i] == max_length:
            longest_strings.append(strings_list[i])
    return longest_strings

if __name__ == "__main__":
    my_list = ["adele", "mark", "dorothy", "tim", "hedy", "richard"]
    result = all_the_longest(my_list)
    print(result)