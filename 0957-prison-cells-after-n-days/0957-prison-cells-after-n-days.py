class Solution:
    def prisonAfterNDays(self, cells: List[int], n: int) -> List[int]:
        seen = {}

        while n > 0:
            state = tuple(cells)

            if state in seen:
                cycle = seen[state] - n
                n %= cycle

            seen[state] = n

            if n > 0:
                n -= 1
                cells = [
                    0 if i == 0 or i == 7
                    else int(cells[i - 1] == cells[i + 1])
                    for i in range(8)
                ]

        return cells     