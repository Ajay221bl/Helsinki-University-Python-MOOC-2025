# Copy here code of line function from previous exercise
def line(num, string):
    if string != "":
        print(string * num)
    else:
        print("*" * num)
def square_of_hashes(size):
    size_org = size
    while size > 0:
    # You should call function line here with proper parameters
        line(size_org, "#")
        size -= 1
# You can test your function by calling it within the following block
if __name__ == "__main__":
    square_of_hashes(5)
