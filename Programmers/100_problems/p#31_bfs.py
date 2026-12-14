from collections import deque

def solution(info, edges):

    tree = [[] for i in range(len(info))]
    for edge in edges:
        tree[edge[0]].append(edge[1])

    max_sheep = 0

    q = deque([(0, 1, 0, set())])

    while q:

        now, sheep, wolf, able_to_visit = q.popleft()

        max_sheep = max(max_sheep, sheep)
        able_to_visit.update(tree[now])

        for next in able_to_visit:

            if info[next]: # if wolf
                if sheep > wolf + 1:
                    q.append(
                        (next, sheep, wolf + 1, able_to_visit - {next})
                    )
            else:
                q.append(
                    (next, sheep + 1, wolf, able_to_visit - {next})
                )

    return max_sheep