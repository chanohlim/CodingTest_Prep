def solution(n, edges, start):

    INF = int(1e9)
    graph = [[] for i in range(n)]
    
    for edge in edges:
        a, b, cost = edge
        graph[a].append((b, cost))

    distance = [INF] * n
    distance[start] = 0

    for i in range(n-1):
        for a in range(n):
            for b, cost in graph[a]:
                if distance[a] == INF:
                    continue
                distance[b] = min(distance[b], distance[a] + cost)

    for a in range(n):
        for b, cost in graph[a]:
            if distance[a] + cost < distance[b]:
                return -1

    return distance


edges = [[0, 1, 4],[0,2,3],[0,4,-6],[1,3,5],[2,1,2],[3,0,7],[3,2,4],[4,2,2]]
print(solution(5, edges, 0))