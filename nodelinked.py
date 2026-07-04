class ListNode:
    def __init__(self, value):
        self.value = value
        self.next = None

    def generateList(array):
        head = ListNode(array[0])
        current = head
        for i in range(1, len(array)):
            current.next = ListNode(array[i])
            current = current.next
        return head

array = [1, 5, 7, 10]
list = ListNode.generateList(array)
