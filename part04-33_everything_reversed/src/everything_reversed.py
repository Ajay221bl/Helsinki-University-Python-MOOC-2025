# Write your solution here
def everything_reversed(strings_list):
    reversed_strings_list = []
    for string in reversed(strings_list):
        reversed_strings_list.append(string[::-1])
    return reversed_strings_list

if __name__ == "__main__":
    my_list = ["Hi", "there", "example", "one more"]
    new_list = everything_reversed(my_list)
    print(new_list)
