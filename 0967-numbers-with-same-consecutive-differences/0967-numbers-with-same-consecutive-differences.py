class Solution:
    def numsSameConsecDiff(self, n: int, k: int):
        ans = []

        def solve(num, length):
            if length == n:
                ans.append(num)
                return

            last = num % 10

            if last + k <= 9:
                solve(num * 10 + last + k, length + 1)

            if k != 0 and last - k >= 0:
                solve(num * 10 + last - k, length + 1)

        for i in range(1, 10):
            solve(i, 1)

        return ans