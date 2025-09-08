# Write your solution here
def shortest(strings_list):
    shortest = strings_list[0]
    for string in strings_list:
        if len(string)  < len(shortest):
            shortest = string
        else:
            continue
    return shortest

if __name__ == "__main__":
    my_list = ["adele", "mark", "dorothy", "tim", "hedy", "richard"]
    result  = shortest(my_list)
    print(result)