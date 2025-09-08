# Write your solution here
from difflib import get_close_matches
text = input("write text: ")
words = text.split(" ")
highlighted_text = []
mispelled_words = []
while True:
    for i in range(len(words)):
        word = words[i]
        found = False
        with open("wordlist.txt") as file:
            for line in file:
                if word.lower() == line.strip():
                    found = True
                    highlighted_text.append(word)
                    break
            if found == False:
                  mispelled_words.append(word)
                  word = f"*{word}*"
                  highlighted_text.append(word)
                  index = i
    break

highlighted_text = " ".join(highlighted_text)
print(highlighted_text)
print("suggestions")
wordlist = []
with open("wordlist.txt") as file:
    for line in file:
        wordlist.append(line.strip())
for word in mispelled_words:
    matched_words = get_close_matches(word, wordlist, 3)
    print(f"{word}: {", ".join(matched_words)}")
