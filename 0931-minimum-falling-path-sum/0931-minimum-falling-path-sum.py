
class Solution:
    def minFallingPathSum(self, matrix):
        n = len(matrix)

        dp = [row[:] for row in matrix]

        for row in range(1, n):
            for col in range(n):

                # Directly above
                minimum = dp[row - 1][col]

                # Diagonal left
                if col > 0:
                    minimum = min(
                        minimum,
                        dp[row - 1][col - 1]
                    )

                # Diagonal right
                if col < n - 1:
                    minimum = min(
                        minimum,
                        dp[row - 1][col + 1]
                    )

                dp[row][col] += minimum

        return min(dp[n - 1])
