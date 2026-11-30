class Solution:
    def atMostNGivenDigitSet(self, digits: List[str], n: int) -> int:
        s = str(n)
        k = len(s)
        d = len(digits)

        ans = 0

        # Count numbers with fewer digits than n
        for i in range(1, k):
            ans += d ** i

        # Count numbers with the same number of digits as n
        for i in range(k):
            smaller = sum(1 for digit in digits if digit < s[i])
            ans += smaller * (d ** (k - i - 1))

            if s[i] not in digits:
                break
        else:
            ans += 1

        return ans