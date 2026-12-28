class Solution:
    def flipMatchVoyage(self, root, voyage):
        ans = []
        index = 0

        def dfs(node):
            nonlocal index

            if node is None:
                return True

            if node.val != voyage[index]:
                return False

            index += 1

            if node.left and node.left.val != voyage[index]:
                ans.append(node.val)

                return dfs(node.right) and dfs(node.left)

            return dfs(node.left) and dfs(node.right)

        if dfs(root):
            return ans

        return [-1]