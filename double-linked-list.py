class Node:
    def __init__(self, val):
        self.val = val
        self.prev = self.next = None

class DoubleLinkedList:
    def __init__(self):
        self.head = self.tail = None

    def append(self, node):
        if self.head is None and self.tail is None:
            self.head = node
            self.tail = node
            return

        self.tail.next = node
        node.prev = self.tail
        self.tail = node

    def prepend(self, node):
        if self.head is None and self.tail is None:
            self.head = node
            self.tail = node

        node.next = self.head
        self.head.prev = node
        self.head = node

    def search(self, val):
        cur = self.head
        i = 0
        while cur is not None:
            if cur.val == val:
                return i
            cur = cur.next
            i += 1
        return -1


    def delete(self, index):
        cur = self.head
        i = 0
        while cur is not None and i < index:
            cur = cur.next
            i += 1        
        #print(cur.prev.val)
        #print(cur.next.val)
        if cur:
            if cur is self.head:    
                self.head = self.head.next
                if self.head:
                    self.head.prev = None
                else:
                    self.tail = None
            elif cur is self.tail:
                
                self.tail = self.tail.prev
                if self.tail:
                    self.tail.next = None
            elif cur.prev and cur.next:
                cur.prev.next = cur.next
                cur.next.prev = cur.prev
        
        return cur
    
    def __str__(self):
        cur = self.head
        arr = []
        while cur is not None:
            arr.append(cur.val)
            cur = cur.next
        return str(arr)

if __name__ == "__main__":
    dll = DoubleLinkedList()
    dll.append(Node(0))
    dll.append(Node(1))    
    dll.append(Node(2))
    dll.prepend(Node(3))
    print(dll)
    dll.delete(4)
    print(dll)