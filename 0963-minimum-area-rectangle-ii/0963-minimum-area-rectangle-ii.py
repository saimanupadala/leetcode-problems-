class Solution:
    def minAreaFreeRect(self, points: List[List[int]]) -> float:
        seen = set()
        for x, y in points:
            seen.add((x, y))

        ans = float('inf')

        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                for k in range(j + 1, len(points)):
                    x1, y1 = points[i]
                    x2, y2 = points[j]
                    x3, y3 = points[k]

                    dx1 = x2 - x1
                    dy1 = y2 - y1
                    dx2 = x3 - x1
                    dy2 = y3 - y1

                    if dx1 * dx2 + dy1 * dy2 != 0:
                        continue

                    x4 = x2 + x3 - x1
                    y4 = y2 + y3 - y1

                    if (x4, y4) in seen:
                        area = abs(dx1 * dy2 - dy1 * dx2)
                        ans = min(ans, area)

        return 0 if ans == float('inf') else ans