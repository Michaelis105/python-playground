class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class Queue:
    def __init__(self):
        self.head = self.tail = None

    def insert(self, node):
        if not self.head and not self.tail:
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head = node

    def remove(self):
        cur = self.head
        while cur and cur.next is not self.tail:
            cur = cur.next
        self.tail = cur
        self.tail.next = None
        return cur
    
    def __str__(self):
        cur = self.head
        arr = []
        while cur:
            arr.append(cur.val)
            cur = cur.next
        return str(arr)

if __name__ == "__main__":
    q = Queue()
    q.insert(Node(0))
    q.insert(Node(1))
    q.insert(Node(2))
    print(q)
    q.remove()
    print(q)
    q.remove()
    q.remove()
    print(q)
