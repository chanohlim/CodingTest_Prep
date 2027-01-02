def rotate(arr):
    
    l = len(arr)
    new_arr = [[0] * l for _ in range(l)]

    for i in range(l):
        for j in range(l):
            new_arr[j][l-i-1] = arr[i][j]

    return new_arr


def solution(arr, n):


    for i in range(n):
        arr = rotate(arr)

    return arr


arr = [
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
    [13,14,15,16]
]

print(solution(arr, 2))