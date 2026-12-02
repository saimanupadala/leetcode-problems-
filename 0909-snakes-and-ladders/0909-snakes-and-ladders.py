
from collections import deque

class Solution:
    def snakesAndLadders(self, board):
        n = len(board)
        target = n * n

        queue = deque([(1, 0)])
        visited = set([1])

        while queue:
            curr, moves = queue.popleft()

            if curr == target:
                return moves

            for next_square in range(curr + 1, min(curr + 6, target) + 1):

                # Convert square number to board row and column
                idx = next_square - 1
                row_from_bottom = idx // n
                row = n - 1 - row_from_bottom
                col = idx % n

                # Reverse column direction for alternating rows
                if row_from_bottom % 2 == 1:
                    col = n - 1 - col

                # Take snake or ladder only once
                if board[row][col] != -1:
                    destination = board[row][col]
                else:
                    destination = next_square

                if destination not in visited:
                    visited.add(destination)
                    queue.append((destination, moves + 1))

        return -1
