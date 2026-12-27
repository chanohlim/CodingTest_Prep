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

board = []

for i in range(9):
    board.append(list(map(int, input().split())))

empty = []
    
for i in range(9):
    for j in range(9):
        if board[i][j] == 0:
            empty.append((i, j))
    
def board_col(board, j):
    return [board[i][j] for i in range(9)]

def divide(board, i, j):
    
    mini_board = []
    
    for a in range(3*i, 3*i + 3):
        for b in range(3*j, 3*j + 3):
            mini_board.append(board[a][b])
            
    return mini_board

def possible(i, j, num, board):
    
    row = set(board[i])
    col = set(board_col(board, j))
    mini_board = set(divide(board, i//3, j//3))
    
    if num in row or num in col or num in mini_board:
        return False
    
    return True


def backtracking(now, board, empty):
    
    if now == len(empty):
        return True
    
    i, j = empty[now]
    
    for num in range(1, 10):
        if possible(i, j, num, board):
            board[i][j] = num
            if backtracking(now + 1, board, empty):
                return True
            board[i][j] = 0
            
    return False

backtracking(0, board, empty)

for row in board:
    print(*row)