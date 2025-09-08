# Write your solution here
def spruce(num):
    print("a spruce!")
    num_org = num
    while num >= 0:
        i = num
        while i-1 >= 0:
            print(" "*(i-1) + "*"*((2*num -1)- 2*(i-1)) + " "*(i-1))
            i-=1
        print(" "*(num_org -1) + "*")
        break
# You can test your function by calling it within the following block
if __name__ == "__main__":
    spruce(5)