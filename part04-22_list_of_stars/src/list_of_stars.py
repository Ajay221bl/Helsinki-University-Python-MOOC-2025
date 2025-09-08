# Write your solution here
def list_of_stars(list1):
    for ele in list1:
        print("*" * ele)


if __name__ == "__main__":
    list1 = [3, 7, 1, 1, 2]
    list_of_stars(list1)