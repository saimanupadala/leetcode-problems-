
class Solution:
    def regionsBySlashes(self, grid):
        n = len(grid)
        size = n * 3
        matrix = [[0] * size for _ in range(size)]

        for i in range(n):
            for j in range(n):
                if grid[i][j] == '/':
                    matrix[i*3][j*3+2] = 1
                    matrix[i*3+1][j*3+1] = 1
                    matrix[i*3+2][j*3] = 1

                elif grid[i][j] == '\\':
                    matrix[i*3][j*3] = 1
                    matrix[i*3+1][j*3+1] = 1
                    matrix[i*3+2][j*3+2] = 1

        def dfs(r, c):
            if r < 0 or c < 0 or r >= size or c >= size:
                return

            if matrix[r][c] == 1:
                return

            matrix[r][c] = 1

            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)

        regions = 0

        for i in range(size):
            for j in range(size):
                if matrix[i][j] == 0:
                    regions += 1
                    dfs(i, j)

        return regions
