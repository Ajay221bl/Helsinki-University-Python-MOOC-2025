# Write your solution here
def transpose(matrix: list):
    trans_matrix = []
    for i in range(len(matrix)):
        row = []
        for j in range(len(matrix)):
            row.append(matrix[j][i])
        trans_matrix.append(row)
    for i in range(len(matrix)):
        matrix[i] = trans_matrix[i]
    
    


if __name__ == "__main__":
    matrix = [[1,2,3], [4,5,6], [7,8,9]]
    print(matrix)
    transpose(matrix)
    print(matrix)


