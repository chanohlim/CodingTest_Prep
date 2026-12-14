max_sheep = 0

def solution(info, edges):
        
    visited = [False] * len(info)
    visited[0] = True
    
    backtracking(edges, info, 1, 0, visited)
    
    return max_sheep

def backtracking(edges, info, sheep, wolf, visited):
    global max_sheep
    
    if sheep <= wolf:
        return
    
    max_sheep = max(max_sheep, sheep)
    
    for parent, child in edges:
        if visited[parent] and not visited[child]:
            visited[child] = True
            
            if info[child]:
                backtracking(edges, info, sheep, wolf + 1, visited)
            else:
                backtracking(edges, info, sheep + 1, wolf, visited)
                
            visited[child] = False # core of backtracking