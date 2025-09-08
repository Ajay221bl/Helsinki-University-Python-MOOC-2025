#  this function checks if if each bracket in the string has a partner
def balanced_brackets(my_string: str):
    if len(my_string) == 0:
        return True
    if not ((my_string[0] == '(' and my_string[-1] == ')') or (my_string[0] == "[" and my_string[-1] == "]")):
        return False
    
    if my_string[0] not in "([":
        return balanced_brackets(my_string[1:])
    # remove first and last character
    return balanced_brackets(my_string[1:-1])



# new functionalities to add:
# 1) the function should also work for square brackets
#     just like it works for round brackets
# 2) the function should also ignore all characters which are not
#    not brackets () or []
# 3) the different types of brackets must be matched correctly in order


# examples to test the new code:

# this will give True because the brackets are entirely nested
ok = balanced_brackets("([([])])")
print(ok)

# this will also work as the new code ignores other charcters
ok = balanced_brackets("(python version [3.7]) please use this one!")
print(ok)

# this is no good, the closing bracket doesn't match
ok = balanced_brackets("(()]")
print(ok)

# different type of brackets are mismatched
ok = balanced_brackets("([bad egg)]")
print(ok)




# examples

#if __name__ == "__main__":
#    ok  = balanced_brackets("(((())))")
#    print(ok)
#
#    # one extra closing bracket at the end, hence False
#    ok = balanced_brackets("()())")
#    print(ok)
#
#    # this one starts with a closing bracket, False again
#    ok = balanced_brackets(")()")
#    print(ok)
#
#    # this produces False because the function only handles entirely nested brackets
#    ok = balanced_brackets("()(())")
#    print(ok)



