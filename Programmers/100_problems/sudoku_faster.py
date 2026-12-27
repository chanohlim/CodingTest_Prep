'''
0 3 5 4 6 9 2 7 8
7 8 2 1 0 5 6 0 9
0 6 0 2 7 8 1 3 5
3 2 1 0 4 6 8 9 7
8 0 4 9 1 3 5 0 6
5 9 6 8 2 0 4 1 3
9 1 7 6 5 2 0 8 0
6 0 3 7 0 1 9 5 2
2 5 8 3 9 4 7 6 0
'''

import sys

input = sys.stdin.readline

board = [list(map(int, input().split())) for _ in range(9)]

row_used = [[False] * 10 for _ in range(9)]
col_used = [[False] * 10 for _ in range(9)]
box_used = [[False] * 10 for _ in range(9)]
empty = []

for i in range(9):
    for j in range(9):
        num = board[i][j]
        if num == 0:
            empty.append((i, j))
        else:
            row_used[i][num] = True
            col_used[j][num] = True
            box_used[(i//3) * 3 + (j // 3)][num] = True



def backtracking(now):

    if now == len(empty):
        return True

    i, j = empty[now]

    for num in range(1, 10):

        if row_used[i][num] or col_used[j][num] or box_used[(i//3) * 3 + (j // 3)][num]:
            continue

        row_used[i][num] = True
        col_used[j][num] = True
        box_used[(i//3) * 3 + (j // 3)][num] = True
        board[i][j] = num
        if backtracking(now + 1):
            return True
        row_used[i][num] = False
        col_used[j][num] = False
        box_used[(i//3) * 3 + (j // 3)][num] = False
        board[i][j] = 0

    return False


backtracking(0)

for row in board:
    print(*row)