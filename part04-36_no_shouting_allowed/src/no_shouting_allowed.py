# Write your solution here
def no_shouting(strings_list):
    lower_strings_list= []
    for string in strings_list:
        if not string.isupper():
            lower_strings_list.append(string)
    return lower_strings_list

if __name__ == "__main__":
    my_list = ["ABC", "def", "UPPER", "ANOTHERUPPER", "lower", "another lower", "Capitalized"]
    pruned_list = no_shouting(my_list)
    print(pruned_list)
