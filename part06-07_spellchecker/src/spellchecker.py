# write your solution here
def spell_checker(sentence):
    unchecked_sentence_list = sentence.split(" ")
    words_dictionary = words_dict()
    refined_word_list = []
    for word in unchecked_sentence_list:
        if word.lower() not in words_dictionary:
            word = f"*{word}*"
            refined_word_list.append(word)
        else:
            refined_word_list.append(word)
    corrected_sentence = " ".join(refined_word_list)
    return corrected_sentence

    


def words_dict():
    list1 = []
    with open("wordlist.txt") as new_file:
        for line in new_file:
            list1.append(line.strip())
    print()
    return list1


def main():
    sentence = input("Write text: ")
    print(spell_checker(sentence))

main()

