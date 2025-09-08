# Write your solution here
def histogram(string):
    char_histo_dict = {}
    for char in string:
        if char not in char_histo_dict:
            char_histo_dict[char] = 0
        char_histo_dict[char] += 1
    for key, value in char_histo_dict.items():
        print(f"{key} {"*" * value}")



if __name__ == "__main__":
    histogram("abba")
    histogram("statistically")