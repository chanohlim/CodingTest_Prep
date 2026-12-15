import heapq

def solution(start, numNodes, edges):

    INF = int(1e9)

    graph = [[] for i in range(numNodes)]
    distance = [INF] * numNodes

    for edge in edges:
        a, b, cost = edge
        graph[a].append((b, cost))


    pq = []
    heapq.heappush(pq, (0, start))
    distance[start] = 0


    while pq:

        dist, now = heapq.heappop(pq)

        if distance[now] < dist:
            continue

        for node, d in graph[now]:
            cost = dist + d
            if cost < distance[node]:
                distance[node] = cost
                heapq.heappush(pq, (cost, node))

    print(distance)




edges1 = [[0,1,9],[0,2,3],[1,0,5],[2,1,1]]
edges2 = [[0,1,1],[1,2,5],[2,3,1]]

solution(0, 4, edges2)