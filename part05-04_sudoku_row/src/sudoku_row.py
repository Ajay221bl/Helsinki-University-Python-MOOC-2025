# Write your solution here
def row_correct(sudoku: list, row_no: int):
    previous_squares = []
    valid_squares = list(range(0,10))
    for square in sudoku[row_no]:
        if square != 0:
            if square not in valid_squares:
                return False
            elif square not in previous_squares:
                previous_squares.append(square)
            else:
                return False
    return True


if __name__ == "__main__":

    sudoku = [
  [9, 0, 0, 0, 8, 0, 3, 0, 0],
  [2, 0, 0, 2, 5, 0, 7, 0, 0],
  [0, 2, 0, 3, 0, 0, 0, 0, 4],
  [2, 9, 4, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 7, 3, 0, 5, 6, 0],
  [7, 0, 5, 0, 6, 0, 4, 0, 0],
  [0, 0, 7, 8, 0, 3, 9, 0, 0],
  [0, 0, 1, 0, 0, 0, 0, 0, 3],
  [3, 0, 0, 0, 0, 0, 0, 0, 2]]
    print(row_correct(sudoku, 0))
    print(row_correct(sudoku, 1))