class ListNode:
    def __init__(self,value):
        self.value = value
        self.next = None

    def generateList(arr):
        if len(arr)==0:
            return None
        head = ListNode(arr[0])
        current = head
        for i in range (1, len(arr)):
            current.next = ListNode(arr[i])
            current = current.next
    def printForward(li):
        current = li
        while (current is not None):
            print(current.value)
            current = current.next
    def list_to_arr(li):
        current = li
        res = []
        while (current is not None):
            res.append(current.value)
            current = current.next
        return res


arr = [1,5,3,7]
li = ListNode.generateList(arr)
res= ListNode.printForward(li=li)