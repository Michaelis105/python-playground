class Node:
    def __init__(self, val):
        self.val = val
        self.left = self.right = None
    
    def __str__(self):
        return str(self.val)
    
class BST:
    def __init__(self):
        self.root = None

    def insert(self, node):
        if not self.root:
            self.root = node
        else:
            self.__recursive_insert(self.root, node)

    def __recursive_insert(self, cur, node):
        if not cur:
            return cur
        if cur.val <= node.val:
            if not cur.right:
                cur.right = node
            else:
                self.__recursive_insert(cur.right, node)
        if cur.val > node.val:
            if not cur.left:
                cur.left = node
            else:
                self.__recursive_insert(cur.left, node)

    def __str__(self):
        return self.__recursive_traverse(self.root)

    def __recursive_traverse(self, cur):
        return ", ".join([str(cur.val), self.__recursive_traverse(cur.left), self.__recursive_traverse(cur.right)]) if cur else ""

if __name__ == "__main__":
    bst = BST()
    print(bst)
    bst.insert(Node(50))
    
    
    bst.insert(Node(30))
    print(bst)
    bst.insert(Node(20))
    bst.insert(Node(40))
    bst.insert(Node(70))
    bst.insert(Node(60))
    print(bst)
