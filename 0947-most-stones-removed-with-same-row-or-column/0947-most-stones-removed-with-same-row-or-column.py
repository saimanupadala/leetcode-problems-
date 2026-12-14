class Solution:
    def removeStones(self, stones: List[List[int]]) -> int:
        graph = {}

        for i, (x1, y1) in enumerate(stones):
            for j, (x2, y2) in enumerate(stones):
                if x1 == x2 or y1 == y2:
                    graph.setdefault(i, []).append(j)

        visited = set()

        def dfs(node):
            visited.add(node)

            for nei in graph[node]:
                if nei not in visited:
                    dfs(nei)

        components = 0

        for i in range(len(stones)):
            if i not in visited:
                dfs(i)
                components += 1

        return len(stones) - components