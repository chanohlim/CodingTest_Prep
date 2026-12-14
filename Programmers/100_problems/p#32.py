class Node:

    def __init__(self, key, x, y):
        self.left = None
        self.right = None
        self.key = key
        self.x = x
        self.y = y


class Tree:

    def __init__(self):
        self.root = None

    def insert(self, key, x, y):
        if not self.root:
            self.root = Node(key, x, y)
        else:
            curr = self.root

            while True:

                if x < curr.x:
                    if curr.left:
                        curr = curr.left
                    else:
                        curr.left = Node(key, x, y)
                        break
                else:
                    if curr.right:
                        curr = curr.right
                    else:
                        curr.right = Node(key, x, y)
                        break
        


def solution(nodeinfo):

    answer = []

    tree = Tree()

    for i in range(len(nodeinfo)):
        nodeinfo[i].append(i+1)

    nodeinfo.sort(key = lambda x:(-x[1], x[0]))

    for node in nodeinfo:
        x, y, key = node
        tree.insert(key, x, y)

    answer.append(preorder_iter(tree.root, []))
    answer.append(postorder_iter(tree.root, []))

    return answer


def preorder(node, path):

    path.append(node.key)

    if node.left:
        preorder(node.left, path)
    if node.right:
        preorder(node.right, path)

    return path

def postorder(node, path):

    if node.left:
        postorder(node.left, path)

    if node.right:
        postorder(node.right, path)

    path.append(node.key)

    return path
    

def preorder_iter(root, path):
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        path.append(node.key)
        stack.append(node.right)
        stack.append(node.left)

    return path
    

def postorder_iter(root, path):
    stack = [(root, False)]
    while stack:
        node, visited = stack.pop()

        if node is None:
            continue
        if visited:
            path.append(node.key)
        else:
            stack.append((node, True))
            stack.append((node.right, False))
            stack.append((node.left, False))

    return path






nodeinfo = [[5,3],[11,5],[13,3],[3,5],[6,1],[1,3],[8,6],[7,2],[2,2]]
print(solution(nodeinfo))