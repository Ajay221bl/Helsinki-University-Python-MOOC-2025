# write your solution here
def largest():
    with open(f"src/numbers.txt") as new_file:
        current_largest = 0
        for line in new_file:
            line.replace("\n", "")
            num = line
            if int(num) > int(current_largest):
                current_largest  = int(num)
    return current_largest


if __name__ == "__main__":
    print(largest())