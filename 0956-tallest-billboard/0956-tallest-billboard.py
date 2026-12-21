class Solution:
    def tallestBillboard(self, rods: List[int]) -> int:
        dp = {0: 0}

        for rod in rods:
            new_dp = dp.copy()

            for diff, height in dp.items():
                new_dp[diff + rod] = max(
                    new_dp.get(diff + rod, 0), height
                )

                new_diff = abs(diff - rod)
                new_height = height + min(diff, rod)

                new_dp[new_diff] = max(
                    new_dp.get(new_diff, 0), new_height
                )

            dp = new_dp

        return dp[0]