# Write your solution here
from random import sample
def words(n: int, beginning: str):
    with open("words.txt") as file:
        random_words_list = []

        for word in file:
            if word.startswith(beginning):
                random_words_list.append(word)
    return list(sample(random_words_list, n))


if __name__ == "__main__":
    word_list = words(3, "ca")
    for word in word_list:
        print(word)