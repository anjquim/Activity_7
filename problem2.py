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


def size(node):
    if node == None:
        return 0

    return 1 + size(node.left) + size(node.right)


def height(node):
    if node == None:
        return -1    # edges convention

    left_height = height(node.left)
    right_height = height(node.right)

    if left_height > right_height:
        return left_height + 1
    else:
        return right_height + 1


def iterative_size(root):
    if root == None:
        return 0

    queue = [root]
    count = 0

    while len(queue) > 0:
        current = queue.pop(0)
        count += 1

        if current.left != None:
            queue.append(current.left)

        if current.right != None:
            queue.append(current.right)

    return count


print("Size =", size(root))
print("Height =", height(root))
print("Iterative Size =", iterative_size(root))