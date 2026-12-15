def solution(graph, start):

    dic = {}

    for node in graph:
        a, b = node

        if a in dic:
            dic[a].append(b)
        else:
            dic[a] = [b]


    answer = dfs(dic, start, [start], set([start]))
    print(answer)




def dfs(graph, next, path, visited):

    if next not in graph:
        return path

    for node in graph[next]:
        if node in visited:
            continue

        path.append(node)
        visited.add(node)
        dfs(graph, node, path, visited)

    return path

    



graph1 = [['A','B'],['B','C'],['C','D'],['D','E']]
graph2 = [['A','B'],['A','C'],['B','D'],['B','E'],['C','F'],['E','F']]

solution(graph2, 'A')