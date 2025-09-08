# Write your solution here
def copy_and_add(sudoku: list, row_no: int, column_no: int, number: int):
    sudoku_copy = []
    for r in sudoku:
        row_copy = []
        for s in r:
            row_copy.append(s)
        sudoku_copy.append(row_copy)

    sudoku_copy[row_no][column_no] = number

    return sudoku_copy



def print_sudoku(sudoku: list):
   important_squares = [3, 6]
   for i in range(9):
      for j in range(9):

        if j in important_squares:
            print(" ", end= "")
        if i in important_squares and j ==0:
            print()


    
        if j == 8:
            if sudoku[i][j] == 0:
                print("_")
            else:
                print(sudoku[i][j])
        else:
            if sudoku[i][j] == 0:
                print("_", end=" ")
            else:
                print(sudoku[i][j], end = " ")





if __name__ == "__main__":
    sudoku  = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0]
    ]

    grid_copy = copy_and_add(sudoku, 0, 0, 2)
    print("Original")
    print_sudoku(sudoku)
    print()
    print("Copy:")
    print_sudoku(grid_copy)
