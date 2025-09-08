# Write your solution here
import string
def separate_characters(my_string: str):
    letters = ""
    punctuations = ""
    others = ""
    for char in my_string:
        if char in string.ascii_letters:
            letters +=char
        elif char in string.punctuation:
            punctuations += char
        else:
            others +=char
    chars = (letters, punctuations, others)
    return chars

if __name__ == "__main__":
    parts = separate_characters("Olé!!! Hey, are ümläüts wörking?")
    print(parts[0])
    print(parts[1])
    print(parts[2])