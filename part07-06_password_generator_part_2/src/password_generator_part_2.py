# Write your solution here
import string
from random import shuffle
def generate_strong_password(length, nums_or_not, sp_chars_or_not):
    alphabets = string.ascii_lowercase
    nums = string.digits
    sp_chars = "!?=+-()#"
    if nums_or_not and sp_chars_or_not:
        final_chars = list(alphabets + nums + sp_chars)
    elif nums_or_not:
        final_chars = list(alphabets + nums)
    elif sp_chars_or_not:
        final_chars = list(alphabets + sp_chars)
    elif not nums_or_not and not sp_chars_or_not:
        final_chars = list(alphabets)

    
    while True:
        
        shuffle(final_chars)
        password = "".join(final_chars[:length])
        num_count = 0
        sp_char_count = 0
        letter_count = 0
        for char in password:
            if char in alphabets:
                letter_count += 1
            elif char in nums:
                num_count += 1
            elif char in sp_chars:
                sp_char_count += 1
        if nums_or_not and sp_chars_or_not:
            if letter_count >= 1 and num_count >= 1 and sp_char_count >= 1:
                return password
        elif nums_or_not:
            if letter_count >= 1 and num_count >= 1:
                return password
        elif sp_chars_or_not:
            if letter_count >= 1 and sp_chars_or_not >= 1:
                return password
        elif not nums_or_not and not sp_chars_or_not:
            if letter_count >=1:
                return password
        else:
            num_count = 0
            sp_char_count = 0
            letter_count = 0


if __name__ == "__main__":
    for i in range(10):
        print(generate_strong_password(6, False, True))