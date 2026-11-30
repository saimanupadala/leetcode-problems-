class Solution:
    def numPermsDISequence(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)

        dp = [1] * (n + 1)

        for i in range(1, n + 1):
            ndp = [0] * (n + 1)

            for j in range(i + 1):
                if s[i - 1] == 'I':
                    for k in range(j):
                        ndp[j] += dp[k]

                else:
                    for k in range(j, i):
                        ndp[j] += dp[k]

                ndp[j] %= MOD

            dp = ndp

        return sum(dp) % MOD