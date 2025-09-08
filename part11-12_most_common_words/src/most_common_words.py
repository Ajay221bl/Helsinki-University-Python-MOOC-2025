# WRITE YOUR SOLUTION HERE:
def most_common_words(filename: str, lower_limit: int):
    with open(f"{filename}", 'r') as file:
        content = file.read()
        sentence_without_punc = "".join([char for char in content if char not in ".,-"])
        common_words = {}
        
        for word in sentence_without_punc.split():
            if word not in common_words:
                common_words[word] = 0
            common_words[word] += 1

        return { word: freq for (word, freq) in common_words.items() if freq >=lower_limit}
        
                         





if __name__ == "__main__":
    print(most_common_words("comprehensions.txt",3))
