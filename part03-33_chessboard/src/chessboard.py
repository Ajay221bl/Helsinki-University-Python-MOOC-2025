# Write your solution here
def chessboard(length):
    i = length
    while i > 0:
        j = length
        while j > 0:
            if i % 2 != 0:
                if j % 2 != 0:
                    print("1", end="")
                elif j % 2 == 0:
                    print("0", end="")
            elif i % 2 == 0:
                if j % 2 == 0:
                    print("1", end= "")
                elif j % 2 != 0:
                    print("0", end= "")
            
            j-=1
        print()
        i-=1
# Testing the function
if __name__ == "__main__":
    chessboard(3)
