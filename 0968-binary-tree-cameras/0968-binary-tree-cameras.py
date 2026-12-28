class Solution:
    def minCameraCover(self, root):
        cameras = 0

        def dfs(node):
            nonlocal cameras

            if node is None:
                return 1

            left = dfs(node.left)
            right = dfs(node.right)

            if left == 0 or right == 0:
                cameras += 1
                return 2

            if left == 2 or right == 2:
                return 1

            return 0

        if dfs(root) == 0:
            cameras += 1

        return cameras