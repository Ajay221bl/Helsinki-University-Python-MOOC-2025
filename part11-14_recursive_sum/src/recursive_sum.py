# WRITE YOUR SOLUTION HERE:
def recursive_sum(number: int):
    """this function calculates the sum of all natural numbers upto the n"""
    # if the number is 1, there is nothing else to add
    if number<=1:
        return number

    # fill in the rest of functon
    return number + recursive_sum(number -1)


if __name__ == "__main__":
    print(recursive_sum(3))
    print(recursive_sum(5))
    print(recursive_sum(10))