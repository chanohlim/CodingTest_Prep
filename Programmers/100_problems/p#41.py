def solution(num_vertices, edges, source):

    INF = int(1e9)
    
    graph = [[] for i in range(num_vertices)]
    for edge in edges:
        a, b, cost = edge
        graph[a].append((b, cost))

    distance = [INF] * num_vertices
    distance[source] = 0

    for i in range(num_vertices - 1):
        for u in range(num_vertices):
            for v, weight in graph[u]:
                if distance[u] != INF and distance[u] + weight < distance[v]:
                    distance[v] = distance[u] + weight

    for u in range(num_vertices):
        for v, weight in graph[u]:
            if distance[u] + weight < distance[v]:
                return [-1]

    return distance

edges = [[0, 1, 4],[0,2,3],[0,4,-6],[1,3,5],[2,1,2],[3,0,7],[3,2,4],[4,2,2]]
print(solution(5, edges, 0))

