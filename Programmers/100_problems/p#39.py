from collections import deque

def solution(graph, start):

    dic = {}

    for node in graph:
        a, b = node

        if a in dic:
            dic[a].append(b)
        else:
            dic[a] = [b]

    q = deque()
    q.append(start)

    visited = set([start])
    answer = []

    while q:

        now = q.popleft()
        answer.append(now)

        if now not in dic:
            continue

        for node in dic[now]:
            if node in visited:
                continue

            q.append(node)
            visited.add(node)

    print(answer)

graph1 = [(1,2),(1,3),(2,4),(2,5),(3,6),(3,7),(4,8),(5,8),(6,9),(7,9)]
graph2 = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)]

solution(graph2, 1)