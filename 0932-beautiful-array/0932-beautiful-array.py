
class Solution:
    def beautifulArray(self, n: int) -> list[int]:
        arr = [1]

        while len(arr) < n:
            odd = [2 * x - 1 for x in arr if 2 * x - 1 <= n]
            even = [2 * x for x in arr if 2 * x <= n]

            arr = odd + even

        return arr
