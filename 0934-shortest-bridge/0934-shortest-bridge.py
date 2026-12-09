
from collections import deque

class Solution:
    def shortestBridge(self, grid: list[list[int]]) -> int:
        n = len(grid)
        queue = deque()
        visited = set()

        # Find the first island using DFS
        def dfs(r, c):
            if (r < 0 or r >= n or c < 0 or c >= n):
                return
            if grid[r][c] == 0 or (r, c) in visited:
                return

            visited.add((r, c))
            queue.append((r, c))

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        # Find the first island
        found = False
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    dfs(r, c)
                    found = True
                    break
            if found:
                break

        # BFS to reach the second island
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        steps = 0

        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc

                    if nr < 0 or nr >= n or nc < 0 or nc >= n:
                        continue

                    if (nr, nc) in visited:
                        continue

                    if grid[nr][nc] == 1:
                        return steps

                    visited.add((nr, nc))
                    queue.append((nr, nc))

            steps += 1

        return -1
