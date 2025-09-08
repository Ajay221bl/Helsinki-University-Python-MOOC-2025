# Write your solution here
def no_vowels(string):
    new_string = ""
    for char in "aeiou":
        string = string.replace(char, "")
    return string

if __name__ == "__main__":
    my_string = "this is an example"
    print(no_vowels(my_string))

