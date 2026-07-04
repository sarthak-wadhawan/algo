class tree():
    def __init__(self, value, left, right):
        self.value = value
        self.right = right
        self.left= left
    
    def bfslevel(self):
        root