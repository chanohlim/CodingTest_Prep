def solution(s):

    count = [0] * 26

    for ch in s:
        count[ord(ch) - ord('a')] += 1

    for i in range(26):
        if count[i] == 0:
            continue

        print(chr(i + ord('a')) * count[i], end = '')

s = 'algorithm'
solution(s)
