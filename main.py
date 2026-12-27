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


from sys import stdin
input = stdin.readline

board = [list(map(int, input().split())) for _ in range(9)]

used_row = [[False] * 10 for _ in range(9)]
used_col = [[False] * 10 for _ in range(9)]
used_box = [[False] * 10 for _ in range(9)]
empty = []

for i in range(9):
    for j in range(9):
        num = board[i][j]
        if num == 0:
            empty.append((i, j))
        else:
            used_row[i][num] = True
            used_col[j][num] = True
            used_box[(i//3) * 3 + (j // 3)][num] = True


def backtracking(now):

    if now == len(empty):
        return True

    i, j = empty[now]
    box_idx = (i//3) * 3 + (j//3)

    for num in range(1, 10):
        if used_row[i][num] or used_col[j][num] or used_box[box_idx][num]:
            continue

        
        board[i][j] = num
        used_row[i][num], used_col[j][num], used_box[box_idx][num] = True, True, True
        if backtracking(now + 1):
            return True
        board[i][j] = 0
        used_row[i][num], used_col[j][num], used_box[box_idx][num] = False, False, False



if backtracking(0):

    for row in board:
        print(*row)

else:
    print('impossible')