# Write your solution here
def most_common_character(string):
    most_common_char = string[0]
    for char in string:
        char_count = string.count(char)
        if char_count > string.count(most_common_char):
            most_common_char = char
        else:
            continue
    return most_common_char


if __name__ == "__main__":
    first_string = "abcde"
    print(most_common_character(first_string))