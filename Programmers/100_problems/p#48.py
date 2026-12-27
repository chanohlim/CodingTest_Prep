import time

def solution(board):

    empties = []
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                empties.append((i, j))

    backtracking(0, board, empties)
    print(board)

    


def divide(board, i, j):

    mini_board = []
    
    for a in range(i*3, i*3 + 3):
        for b in range(j*3, j*3 + 3):
            mini_board.append(board[a][b])

    return mini_board


def rotate(board):
    
    return [[board[j][i] for j in range(9)] for i in range(9)]


def possible(num, i, j, board):

    row = set(board[i])
    col = set(rotate(board)[j])
    mini_board = set(divide(board, i//3, j//3))

    if num in row or num in col or num in mini_board:
        return False

    return True

    

def backtracking(now, board, empties):

    #종료 조건
    if now == len(empties):
        return True

    # 굳이 k를 다음 칸부터 전부 순회하지 않고, 그저 다음 빈 칸만 보면 된다.
    i, j = empties[now]

    for num in range(1, 10):
        if possible(num, i, j, board):
            board[i][j] = num
            # 만약 종료가 되면 True로 끝까지 전파해서 백트래킹 종료시키기
            if backtracking(now + 1, board, empties):
                return True
            board[i][j] = 0

    return False

    



board1 = [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,1,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,4,1,9,0,0,5],
    [0,0,0,0,8,0,0,7,9]
]

board2 = [
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0]
]

solution(board1)