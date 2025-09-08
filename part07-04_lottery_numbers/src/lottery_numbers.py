# Write your solution here
from random import shuffle
def lottery_numbers(amount: int, lower: int, upper: int):
    pool = list(range(lower, upper))
    shuffle(pool)
    drawn_nums = pool[:amount]
    return sorted(drawn_nums)


if __name__ == "__main__":

    for number in lottery_numbers(7, 1, 40):
        print(number)