
class Solution:
    def partitionDisjoint(self, nums: list[int]) -> int:
        n = len(nums)

        suffixMin = [0] * n
        suffixMin[n - 1] = nums[n - 1]

        # Build suffix minimum array
        for i in range(n - 2, -1, -1):
            suffixMin[i] = min(nums[i], suffixMin[i + 1])

        leftMax = nums[0]

        # Find the smallest valid partition
        for i in range(n - 1):
            leftMax = max(leftMax, nums[i])

            if leftMax <= suffixMin[i + 1]:
                return i + 1

        return n
