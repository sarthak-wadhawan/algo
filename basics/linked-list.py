class ListNode():
    def __init__(self, value, next):
        self.value = value
        self.next = None
    def createNodeFromArr(arr):
        if len(arr)==0:
            return None
        head = ListNode(arr[0])
        current = head
        for i in range(1,len (arr)):
            current = ListNode(arr[i])
            current = current.next
        return head
    def printForward(li):
        current = head
        while current:
            print(current.value)

