class TreeNode():
    def __init__(self,value, left=None, right=None):
        self.value=value
        self.left=None
        self.right=None
    def createTree(array):
        if len(array)==0:
            return None
        root= TreeNode(array[0])
        queue=[root]
        current=queue.pop(0)
        for i in range(1,len(array),2):
            if array[i] is not None:
                current.left= TreeNode(array[i])
                queue.append(current.left)
            if i+1>len(array) and array[i+1] is not None:
                current.right = TreeNode(array[i+1])
                queue.append(current.right)
        return root
        
array = [4,2,5,1,3,None,7,None,None,None,None,6,8]
tree = TreeNode.createTree(array)