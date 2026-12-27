def solution(N):

    answer = []
    arr = [i for i in range(1, N+1)]

    backtracking(0, 0, [], answer, arr)

    return answer

def backtracking(curr_sum, start, path, answer, arr):

    if curr_sum == 10:
        answer.append(list(path))
        return

    for i in range(start, len(arr)):
        if curr_sum + arr[i] <= 10:
            path.append(arr[i])
            backtracking(curr_sum + arr[i], i + 1, path, answer, arr)
            path.pop()


print(solution(7))