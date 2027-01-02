def solution(n):

    snail = [[0]*n for _ in range(n)]
    
    num = 1

    start_row, end_row = 0, n-1
    start_col, end_col = 0, n-1
    
    while num <= n*n:

        for i in range(start_col, end_col + 1):
            snail[start_row][i] = num
            num += 1

        start_row += 1

        for i in range(start_row, end_row + 1):
            snail[i][end_col] = num
            num += 1

        end_col -= 1

        for i in range(end_col, start_col - 1, -1):
            snail[end_row][i] = num
            num += 1

        end_row -= 1

        for i in range(end_row, start_row - 1, -1):
            snail[i][start_col] = num
            num += 1

        start_col += 1


    return snail


snail = solution(5)

for row in snail:
    print(*row)