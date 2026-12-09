
class Solution:
    def movesToStamp(self, stamp: str, target: str) -> list[int]:
        s = list(target)
        m = len(stamp)
        n = len(target)

        result = []
        visited = [False] * (n - m + 1)

        def can_stamp(pos):
            changed = False

            for j in range(m):
                if s[pos + j] == '?':
                    continue

                if s[pos + j] != stamp[j]:
                    return False

                changed = True

            return changed

        def do_stamp(pos):
            for j in range(m):
                s[pos + j] = '?'

        while any(ch != '?' for ch in s):
            progress = False

            for i in range(n - m + 1):
                if visited[i]:
                    continue

                if can_stamp(i):
                    do_stamp(i)
                    visited[i] = True
                    result.append(i)
                    progress = True

            if not progress:
                return []

        result.reverse()

        if len(result) > 10 * n:
            return []

        return result
   