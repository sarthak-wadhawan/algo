class TreeNode():
    def __init__(self,value,left=None, right =None):
        self.value = value
        self.left = None
        self.right = None
    def createTree(array):
        if len(array)==0:
            return None
        root = TreeNode(array[0])
        queue=[root]
        i = 1
        current = queue.pop(0)
        while i<len(array):
            if (i is not None):
                current.left = TreeNode(array[i])
                queue.append(current.left)
            if (i+1) < len(array and (i+1) is not None):
                current.right = TreeNode(array[i+1])
                queue.append(current.right)
            i += 2
        return root
        