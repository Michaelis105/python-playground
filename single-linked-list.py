class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    

class SingleLinkedList:
    def __init__(self):
        self.head = None

    def get_head(self):
        return self.head
    
    def add_node(self, node):
        if self.head is None:
            self.head = node
            return self.head

        head = self.head
        while head.next is not None:
            head = head.next
        head.next = node
        return head.next

    def __str__(self):
        allNodes = []
        head = self.head
        while head.next is not None:
            allNodes.append(head.data)
            head = head.next
        return str(allNodes)


