class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def generateTree(arr):
    if len(arr) == 0:
        return None
    root = TreeNode(arr[0])
    queue = [root]

    i = 1
    while i < len(arr):
        current = queue.pop(0)
        if arr[i] is not None:
            current.left = TreeNode(arr[i])
            queue.append(current.left)
        if i + 1 < len(arr) and arr[i + 1] is not None:
            current.right = TreeNode(arr[i + 1])
            queue.append(current.right)
        i += 2

    return root

def bfs(root):
    queue = [root]
    result = []

    while len(queue) > 0:
        current = queue.pop()
        result.append(current.value)
        if current.left is not None:
            queue.append(current.left)
        if current.right is not None:
            queue.append(current.right)

    return result

array = [4, 2, 5, 1, 3, None, 7, None, None, None, None, 6, 8]
tree = generateTree(array)
print(tree)
# print("DFS: ", bfs(tree))
