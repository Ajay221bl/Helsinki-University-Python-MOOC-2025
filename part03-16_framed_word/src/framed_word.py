# Write your solution here
word = input("Word: ")
print("*"*30)
req_total_spaces = 28 - len(word)
if req_total_spaces % 2 == 0:
    left_total_spaces = req_total_spaces / 2
    right_total_spaces = req_total_spaces / 2
elif req_total_spaces % 2 != 0:
    left_total_spaces = int(req_total_spaces / 2)
    right_total_spaces = req_total_spaces - left_total_spaces
print("*" + " "*int(left_total_spaces) + word  + " "*int(right_total_spaces) + "*")
print("*"*30)

