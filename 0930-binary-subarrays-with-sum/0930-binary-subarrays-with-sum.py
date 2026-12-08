
class Solution:
    def numSubarraysWithSum(self, nums, goal):
        prefix = 0
        count = 0

        freq = {0: 1}

        for num in nums:
            prefix += num

            # Count subarrays ending at current position
            count += freq.get(prefix - goal, 0)

            # Store current prefix sum
            freq[prefix] = freq.get(prefix, 0) + 1

        return count
