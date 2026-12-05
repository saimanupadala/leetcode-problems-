
from collections import deque

class CBTInserter:

    def __init__(self, root):
        self.root = root
        self.queue = deque()

        # BFS traversal
        q = deque([root])

        while q:
            node = q.popleft()

            # Store nodes that have an empty child
            if node.left is None or node.right is None:
                self.queue.append(node)

            if node.left:
                q.append(node.left)

            if node.right:
                q.append(node.right)

    def insert(self, v):
        newNode = TreeNode(v)

        parent = self.queue[0]

        # Insert into the left child
        if parent.left is None:
            parent.left = newNode

        # Insert into the right child
        else:
            parent.right = newNode
            self.queue.popleft()

        # New node has no children yet
        self.queue.append(newNode)

        return parent.val

    def get_root(self):
        return self.root
