# Write your solution here
import string
from random import shuffle
def generate_password(length):
    alphabets = list(string.ascii_lowercase)
    shuffle(alphabets)
    password = "".join(alphabets[:length])
    return password






if __name__ == "__main__":
    for i in range(10):
        print(generated_password(8))
