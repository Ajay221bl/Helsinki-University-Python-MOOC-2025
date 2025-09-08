# Write your solution here
import string
def change_case(orig_str: str):
    new_str = ""
    for letter in orig_str:
        if letter.isupper():
            letter = letter.lower()
        elif letter.islower():
            letter  = letter.upper()
        new_str += letter
    return new_str



def split_in_half(org_string: str):
    length = len(org_string)
    if length % 2 == 0:
        first_half_count= length // 2
        first_half_string = org_string[0: first_half_count]
        second_half_string = org_string[first_half_count: ]
        
    elif length % 2 != 0:
        first_half_count = length // 2
        first_half_string = org_string[0: first_half_count]
        second_half_string = org_string[first_half_count: ]

    return (first_half_string, second_half_string)



def remove_special_characters(orig_string: str):
    alphabets = string.ascii_letters
    numbers = "0123456789"
    space = " "
    output_string = ""
    legit_chars = alphabets + numbers + space
    for char in orig_string:
        if char in legit_chars:
            output_string += char
    return output_string

if __name__ == "__main__":

    my_string = "Well hello there!"

    print(change_case(my_string))

    p1, p2 = split_in_half(my_string)

    print(p1)
    print(p2)

    m2  = remove_special_characters("This is a test, lets see how it goes!!!11!")
    print(m2)