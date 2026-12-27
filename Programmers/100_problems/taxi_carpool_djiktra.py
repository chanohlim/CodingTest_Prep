# 양방향 그래프에서 도착 지점이 1개 이상이면,
# 도착 지점에서 출발하는 다익스트라 연산을 각각 한 뒤 교차점을 기준으로 경로의 최단거리를 구하면 된다.

import heapq
INF = int(1e9)

def solution(n, s, a, b, fares):
    
    graph = [[] for i in range(n + 1)]
    for fare in fares:
        start, end, cost = fare
        graph[start].append((end, cost))
        graph[end].append((start, cost))
        
    min_distance = INF
    
    start_dist = djikstra(n, s, graph)
    a_dist = djikstra(n, a, graph)
    b_dist = djikstra(n, b, graph)
    
    for i in range(1, n+1):
        min_distance = min(min_distance,
                           start_dist[i] + a_dist[i] + b_dist[i])
    
                
    return min_distance

def djikstra(n, start, graph):
    
    pq = []
    
    distance = [INF] * (n + 1)
    
    heapq.heappush(pq, (0, start))
    distance[start] = 0
    
    while pq:
        
        dist, now = heapq.heappop(pq)
        
        if dist > distance[now]:
            continue
            
        for node, cost in graph[now]:
            new_cost = dist + cost
            
            if new_cost < distance[node]:
                distance[node] = new_cost
                heapq.heappush(pq, (new_cost, node))
                
    return distance
                
        