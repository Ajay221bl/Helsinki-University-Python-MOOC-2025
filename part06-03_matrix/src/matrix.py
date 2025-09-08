# write your solution here
def matrix_sum():
    with open("src/matrix.txt") as new_file:
        sum = 0
        for line in new_file:
            line.replace("\n", "")
            matrix_row = (line.split(","))
            for i in range(len(matrix_row)):
                sum += int(matrix_row[i])

    return sum

def matrix_max():
    with open("src/matrix.txt") as new_file:
        current_max = 0
        for line in new_file:
            line.replace("\n", "")
            matrix_row = line.split(",")
            for i in range(len(matrix_row)):
                if int(matrix_row[i]) > current_max:
                    current_max = int(matrix_row[i])
    return current_max

def row_sums():
    with open("src/matrix.txt") as new_file:
        sums_of_rows = []
        for line in new_file:
            line.replace("\n", "")
            matrix_row = line.split(",")
            row_sum = 0
            for i in range(len(matrix_row)):
                row_sum += int(matrix_row[i])
            sums_of_rows.append(row_sum)
    return sums_of_rows




if __name__ == "__main__":
    print(matrix_sum())
    print(matrix_max())
    print(row_sums())