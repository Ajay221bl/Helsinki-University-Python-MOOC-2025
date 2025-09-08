# Write your solution here

#if the input is a combination of letters,
# then find the exact words

#if the input contains "." (one or many) and 
# some combination of bunch of letters, 
# then all the words that contain these letters and anything
# would be acceptable at the place of full stops

# if the input contains a bunch of letters and
# if there is asterisk at the starting of these letters
        # then find all the words that end with the combination
        # of those bunch of letters
# if there is asterisk at the end of these letters
        # then find all the words that start with the combination
        #of those bunch of letters
import string
import re

def find_words(search_term):
    num_of_dots= 0
    position_of_dots = []
    star_at_beginning = False
    star_at_ending = False
    for i in range(len(search_term)):
        if search_term[i] == ".":
            num_of_dots +=1
            position_of_dots.append(i)
        elif search_term.startswith("*"):
            star_at_beginning = True
            return star_before_letters(search_term)

        elif search_term.endswith("*"):
            star_at_ending = True
            return star_after_letters(search_term)
    if num_of_dots:
        return dots_in_search_term(search_term, num_of_dots, position_of_dots)
      
    else:
        return pure_letters(search_term)

# function for finding words for search terms containing star before lettes
def star_before_letters(search_term):
    found_words = []
    with open("words.txt") as file:
        for word in file:
            if word.lower().strip().endswith(search_term[1:].lower()):
                found_words.append(word.strip())
    return found_words

# function for finding words for search term containing star after letters
def star_after_letters(search_term):
    found_words = []
    with open("words.txt") as file:
        for word in file:
            if word.startswith(search_term[:len(search_term)-1].lower()):
                found_words.append(word.strip())
    return found_words

# function for finding words if search term consists only of letters
def pure_letters(search_term):
    found_words = []
    with open("words.txt") as file:
        for word in file:
            if search_term.lower() == word.strip():
                found_words.append(word.strip())
    return found_words

# function for finding the relevant words if search term containing dots and letters
def dots_in_search_term(search_term: str, num_of_dots: int, position_of_dots: list):
    found_words = []
    # Convert search term to regex pattern: replace '.' with '.', escape other special chars
    pattern = re.escape(search_term).replace(r'\.', '.')
    # Compile regex pattern with case-insensitive flag
    regex = re.compile(f'^{pattern}$', re.IGNORECASE)
    try:
        with open("words.txt", "r") as file:
            for word in file:
                word = word.strip()
                if regex.match(word):
                    found_words.append(word)
        return found_words
    except FileNotFoundError:
        print("Error: words.txt not found.")
        return []



if __name__ == "__main__":
    search_term = "ca."
    print(find_words(search_term))
