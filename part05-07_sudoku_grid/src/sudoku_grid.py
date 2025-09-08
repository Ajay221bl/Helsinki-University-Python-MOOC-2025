# Write your solution here

def check_row(sudoku: list, row: int):
    prev_squares = []
    for square in sudoku[row]:
        if square != 0:
            if square not in prev_squares:
                prev_squares.append(square)
            elif square in prev_squares:
                return False
    return True



def check_column(sudoku: list, column: int):
    prev_squares = []
    for row in sudoku:
        if row[column] != 0:
            square = row[column]
            if square not in prev_squares:
                prev_squares.append(square)
            elif square in prev_squares:
                return False
    return True

def check_block(sudoku: list, row: int, column: int):
    prev_squares = []
    for i in range(3):
        for j in range(3):
            square = sudoku[row + i][column + j]
            if square != 0:
                if square not in prev_squares:
                    prev_squares.append(square)
                elif square in prev_squares:
                    return False
    return True


def sudoku_grid_correct(sudoku: list):
    essential_indexes = [[0,0], [0,3], [0,6], [3,0], [3,3], [3,6], [6,0], [6,3], [6,6]]

    # checking rows
    for i in range(9):
        row_checking = check_row(sudoku, i)
        if not row_checking:
            return False
    # checking columns
    for i in range(9):
        column_checking = check_column(sudoku, i)
        if not column_checking:
            return False

    # checking the 9 blocks
    for essential_index in essential_indexes:
        row = essential_index[0]
        column = essential_index[1]
        if not check_block(sudoku, row, column):
            return False
    return True

if __name__ =="__main__":

    def main():
        sudoku = [
    [9, 0, 0, 0, 8, 0, 3, 0, 0],
    [2, 0, 0, 2, 5, 0, 7, 0, 0],
    [0, 2, 0, 3, 0, 0, 0, 0, 4],
    [2, 9, 4, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 7, 3, 0, 5, 6, 0],
    [7, 0, 5, 0, 6, 0, 4, 0, 0],
    [0, 0, 7, 8, 0, 3, 9, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 2]
    ]
        
        sudoku2 = [
    [2, 6, 7, 8, 3, 9, 5, 0, 4],
    [9, 0, 3, 5, 1, 0, 6, 0, 0],
    [0, 5, 1, 6, 0, 0, 8, 3, 9],
    [5, 1, 9, 0, 4, 6, 3, 2, 8],
    [8, 0, 2, 1, 0, 5, 7, 0, 6],
    [6, 7, 4, 3, 2, 0, 0, 0, 5],
    [0, 0, 0, 4, 5, 7, 2, 6, 3],
    [3, 2, 0, 0, 8, 0, 0, 5, 7],
    [7, 4, 5, 0, 0, 3, 9, 0, 1]
    ]
        

        print(sudoku_grid_correct(sudoku2))
        

    main()