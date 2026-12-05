
class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total = sum(nums)

        # Kadane's algorithm for maximum subarray
        currMax = 0
        maxSum = nums[0]

        # Kadane's algorithm for minimum subarray
        currMin = 0
        minSum = nums[0]

        for num in nums:
            currMax = max(num, currMax + num)
            maxSum = max(maxSum, currMax)

            currMin = min(num, currMin + num)
            minSum = min(minSum, currMin)

        # If all numbers are negative
        if maxSum < 0:
            return maxSum

        return max(maxSum, total - minSum)
