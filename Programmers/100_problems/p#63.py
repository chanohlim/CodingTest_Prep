def matrix_multiplication(matrix1, matrix2):

    row = len(matrix1)
    col = len(matrix2[0])
    new_matrix = [[0] * col for _ in range(row)]

    for i in range(row):
        for j in range(col):
            val = sum([matrix1[i][k] * matrix2[k][j] for k in range(col)])
            new_matrix[i][j] = val

    return new_matrix


def matrix_transpose(matrix):

    n = len(matrix)
    new_matrix = [[0]*n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            new_matrix[i][j] = matrix[j][i]

    return new_matrix



def solution(matrix1, matrix2):

    new_matrix = matrix_multiplication(matrix1, matrix2)
    transposed_matrix = matrix_transpose(new_matrix)

    return transposed_matrix


matrix1 = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

matrix2 = [
    [9,8,7],
    [6,5,4],
    [3,2,1]
]

print(solution(matrix1, matrix2))