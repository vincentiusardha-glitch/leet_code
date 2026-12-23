# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1493.Longest%20Subarray%20of%201%27s%20After%20Deleting%20One%20Element


class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        left = [0] * (n + 1)
        right = [0] * (n + 1)
        for i, x in enumerate(nums, 1):
            if x:
                left[i] = left[i - 1] + 1
        for i in range(n - 1, -1, -1):
            if nums[i]:
                right[i] = right[i + 1] + 1
        return max(left[i] + right[i + 1] for i in range(n))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.longestSubarray([1, 1, 0, 1]) == 3
        assert self.longestSubarray([0, 1, 1, 1, 0, 1, 1, 0, 1]) == 5
        assert self.longestSubarray([1, 1, 1]) == 2
