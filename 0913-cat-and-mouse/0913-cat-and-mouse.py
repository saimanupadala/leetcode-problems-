
from collections import deque

class Solution:
    def catMouseGame(self, graph):
        n = len(graph)

        DRAW = 0
        MOUSE = 1
        CAT = 2

        # color[mouse][cat][turn]
        color = [[[DRAW] * 2 for _ in range(n)] for _ in range(n)]

        # degree[mouse][cat][turn]
        degree = [[[0] * 2 for _ in range(n)] for _ in range(n)]

        queue = deque()

        # Initialize degrees
        for m in range(n):
            for c in range(n):
                degree[m][c][0] = len(graph[m])
                degree[m][c][1] = len(graph[c])

                # Cat cannot move to node 0
                if 0 in graph[c]:
                    degree[m][c][1] -= 1

        # Terminal states: Mouse reaches hole
        for c in range(1, n):
            for turn in range(2):
                color[0][c][turn] = MOUSE
                queue.append((0, c, turn, MOUSE))

        # Terminal states: Cat catches Mouse
        for i in range(1, n):
            for turn in range(2):
                color[i][i][turn] = CAT
                queue.append((i, i, turn, CAT))

        # Reverse BFS
        while queue:
            m, c, turn, winner = queue.popleft()

            # Find predecessor states
            if turn == 0:
                # Previous move was made by Cat
                for pc in graph[c]:
                    if pc == 0:
                        continue

                    pm, pcat, pturn = m, pc, 1

                    if color[pm][pcat][pturn] != DRAW:
                        continue

                    # Cat can move to a state where Cat wins
                    if winner == CAT:
                        color[pm][pcat][pturn] = CAT
                        queue.append((pm, pcat, pturn, CAT))
                    else:
                        degree[pm][pcat][pturn] -= 1

                        # Cat has no winning move left
                        if degree[pm][pcat][pturn] == 0:
                            color[pm][pcat][pturn] = MOUSE
                            queue.append((pm, pcat, pturn, MOUSE))

            else:
                # Previous move was made by Mouse
                for pm in graph[m]:
                    pcat, pturn = c, 0

                    if color[pm][pcat][pturn] != DRAW:
                        continue

                    # Mouse can move to a state where Mouse wins
                    if winner == MOUSE:
                        color[pm][pcat][pturn] = MOUSE
                        queue.append((pm, pcat, pturn, MOUSE))
                    else:
                        degree[pm][pcat][pturn] -= 1

                        # Mouse has no winning move left
                        if degree[pm][pcat][pturn] == 0:
                            color[pm][pcat][pturn] = CAT
                            queue.append((pm, pcat, pturn, CAT))

        # Mouse starts at 1, Cat starts at 2, Mouse moves first
        return color[1][2][0]
