# Copy here code of line function from previous exercise and use it in your solution
def line(num, string):
    if string != "":
        print(string * num)
    else:
        print("*" * num)
def shape(t_num, t_char, s_num, s_char):
    i = 1
    while i <= t_num:
        line(i, t_char)
        i+=1
    while s_num > 0:
        line(t_num, s_char)
        s_num -=1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    shape(5, "x", 2, "o")