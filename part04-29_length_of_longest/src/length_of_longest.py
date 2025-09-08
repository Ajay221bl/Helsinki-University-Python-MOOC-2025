# Write your solution here
def length_of_longest(strings_list):
    longest_string = strings_list[0]
    for string in strings_list:
        if len(string)  > len(longest_string):
            longest_string = string
        else:
            continue
        print(longest_string)
    return len(longest_string)

if __name__ == "__main__":
    my_list = ["adele", "mark", "dorothy", "tim", "hedy", "richard"]
    result  = length_of_longest(my_list)
    print(result)