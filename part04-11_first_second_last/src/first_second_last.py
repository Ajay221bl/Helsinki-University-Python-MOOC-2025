# Write your solution here
def first_word(string):
    i = 1
    while True:
        if string[i] == " ":
            return string[0 : i]
        i+=1

def second_word(string):
    i = 0
    j = 0
    while True:
        if string[i] == " ":
            if j== 0:
                front_space = i
                j +=1
                
            elif j == 1 and i != len(string)-1:
                rear_space = i
                return string[front_space+1 : rear_space]
        elif j ==1 and i == len(string)-1:
            return string[front_space +1 :]
        i+=1


def last_word(string):
    i = len(string) -1 
    while True:
        if string[i] == " ":
            return string[i+1 : ]
        i-=1
# You can test your function by calling it within the following block
if __name__ == "__main__":
    sentence = "once upon a time there was a programmer"
    print(first_word(sentence))
    print(second_word("first second"))
    print(last_word(sentence))