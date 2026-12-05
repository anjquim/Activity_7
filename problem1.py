class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


root = Node(15)

root.left = Node(10)
root.right = Node(25)

root.left.left = Node(4)
root.left.right = Node(12)

root.right.left = Node(20)
root.right.right = Node(30)

root.left.left.left = Node(2)
root.left.left.right = Node(6)


def inorder(node):
    if node != None:
        inorder(node.left)
        print(node.data, end=" ")
        inorder(node.right)


def preorder(node):
    if node != None:
        print(node.data, end=" ")
        preorder(node.left)
        preorder(node.right)


def postorder(node):
    if node != None:
        postorder(node.left)
        postorder(node.right)
        print(node.data, end=" ")


def level_order(root):
    if root == None:
        return

    queue = [root]

    while len(queue) > 0:
        current = queue.pop(0)

        print(current.data, end=" ")

        if current.left != None:
            queue.append(current.left)

        if current.right != None:
            queue.append(current.right)


print("Inorder:", end=" ")
inorder(root)

print("\nPreorder:", end=" ")
preorder(root)

print("\nPostorder:", end=" ")
postorder(root)

print("\nLevel-order:", end=" ")
level_order(root)

print()