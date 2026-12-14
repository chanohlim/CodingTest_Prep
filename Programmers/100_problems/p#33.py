def find_root(x, root):

    if root[x] != x:
        root[x] = find_root(root[x], root)

    return root[x]

def union(a, b, root, rank):

    root_a = find_root(a, root)
    root_b = find_root(b, root)

    if root_a == root_b:
        return False

    if rank[root_a] > rank[root_b]:
        root[root_b] = root_a
    elif rank[root_b] > rank[root_a]:
        root[root_a] = root_b
    else:
        root[root_b] = root_a
        rank[root_a] += 1

    return True

    

def solution(k, operations):
    
    answer = []

    root = [i for i in range(k)]
    rank = [0 for i in range(k)]

    for op, x, y in operations:
        x = int(x)
        y = int(y)

        if op == 'u':
            union(x, y, root, rank)
        elif op == 'f':
            root_x = find_root(x, root)
            root_y = find_root(y, root)

            if root_x == root_y:
                answer.append(True)
            else:
                answer.append(False)

    return answer


k = 4
operations = [['u','0','1'], ['u','2','3'], ['f','0','1'], ['f','0','2']]
print(solution(k, operations))
