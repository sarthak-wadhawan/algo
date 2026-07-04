class TreeNode:
    def __init__(self,value=0, right = None, left = None):
        self.value = value
        self.left=left
        self.right= right

    def makeTree(arr):
        if len(arr)==0:
            return None
        root = TreeNode(arr[0])
        queue = [root]
        i = 1
        while i <len(arr):
            current=queue.pop(0)
            if arr[i] is not None:
                current.left=arr[i]
            if i + 1 < len(arr) and arr[i+1] is not None:
                current.right=TreeNode(arr[i+1])
                queue.append(current.right)
            i += 2
        return root
    
    def isBalanced(self,root):

        def dfs(root):
            if not root: 
                return [True,0]
            left = dfs(root.left)
            right = dfs(root.right)
            balanced = (left[0] and right[0] and #l[0]and r[0] should have true in them
                        abs(left[1]-right[1])<=1)
            return [balanced,1 + max(left[1],right[1])]
        
        return dfs(root)[0]
    




