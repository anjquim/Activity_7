class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root == None:
            self.root = Node(data)
            return

        current = self.root

        while True:
            if data < current.data:
                if current.left == None:
                    current.left = Node(data)
                    return
                current = current.left

            elif data > current.data:
                if current.right == None:
                    current.right = Node(data)
                    return
                current = current.right

            else:
                return    

    def search(self, data):
        current = self.root

        while current != None:
            if data == current.data:
                return True

            if data < current.data:
                current = current.left
            else:
                current = current.right

        return False

    def inorder(self):
        result = []

        def traverse(node):
            if node != None:
                traverse(node.left)
                result.append(node.data)
                traverse(node.right)

        traverse(self.root)
        return result

    def delete(self, data):
        self.root = self.delete_node(self.root, data)

    def delete_node(self, node, data):
        if node == None:
            return None

        if data < node.data:
            node.left = self.delete_node(node.left, data)

        elif data > node.data:
            node.right = self.delete_node(node.right, data)

        else:
            
            if node.left == None and node.right == None:
                return None

            
            if node.left == None:
                return node.right

            if node.right == None:
                return node.left

            
            smallest = node.right

            while smallest.left != None:
                smallest = smallest.left

            node.data = smallest.data
            node.right = self.delete_node(node.right, smallest.data)

        return node


if __name__ == "__main__":
    bst = BST()

    for key in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
        bst.insert(key)

    print(bst.inorder())
    print(bst.search(35))
    print(bst.search(99))

    bst.delete(20)   
    bst.delete(40)  

    print(bst.inorder())