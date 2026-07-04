class Tree():
    def __init__(self,value, right, left):
        self.value = value
        self.right = right
        self.left = left

    def createTree(arr):
        if len(arr)==0:
            return None
        root = Tree(arr[0])
        queue= [root]
        i =1
        while i< len(arr):
            current = queue.pop(0)
            if arr[i] is not None:
                current.left = Tree(arr[i])
                queue.append(current.left)
            if i+1 < len(arr) and arr[i+1] is not None:
                current.right = Tree(arr[i+1])
            i+=2
        return root