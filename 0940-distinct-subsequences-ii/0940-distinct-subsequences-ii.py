
class Solution:
    def distinctSubseqII(self, s: str) -> int:
        MOD = 10**9 + 7

        dp = [0] * 26

        for ch in s:
            idx = ord(ch) - ord('a')

            total = (1 + sum(dp)) % MOD
            dp[idx] = total

        return sum(dp) % MOD
