class listNode():
    def __init__(self,value, next=None):
        self.value = value
        self.next = None
    
    def generateList(array):
        if len(array)==0:
            return None
        head = listNode(array[0])
        current = head
        for i in range (1, len(array)):
            if array[i] is not None:
                current.next = listNode(array[i])
                current = current.next
        return head
    def printList(linked_list):
        current = linked_list
        while current is not None:
            print(current.value, end = " ")
            current = current.next
        print()
    def list_to_array(linked_list):
        result = []
        current = linked_list
        while (current is not None):
            result.append(current.value)
            current = current.next
        return result
        
array = [1,3,5,7]
linked_list = listNode.generateList(array)
print("Linked list is as follows:")
print(listNode.printList(linked_list))
print("the array generated from a linked list is as follows: ", listNode.list_to_array(linked_list=linked_list))

