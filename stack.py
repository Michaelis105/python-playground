class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class Stack:
    def __init__(self):
        self.head = None

    def push(self, node):
        if not self.head:
            self.head = node
        else:
            node.next = self.head
            self.head = node

    def pop(self):
        if self.head:
            popped = self.head
            self.head = self.head.next
        return popped

    def __str__(self):
        cur = self.head
        arr = []
        while cur:
            arr.append(cur.val)
            cur = cur.next
        return str(arr)


if __name__ == "__main__":
    stack = Stack()
    stack.push(Node(0))
    stack.push(Node(1))
    stack.push(Node(2))
    print(stack)
    stack.pop()
    stack.pop()
    print(stack)