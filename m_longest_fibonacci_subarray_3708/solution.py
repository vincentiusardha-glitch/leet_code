# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3708.Longest%20Fibonacci%20Subarray


class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        ans = f = 2
        for i in range(2, n):
            if nums[i] == nums[i - 1] + nums[i - 2]:
                f = f + 1
                ans = max(ans, f)
            else:
                f = 2
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.longestSubarray([1, 1, 1, 1, 2, 3, 5, 1]) == 5
        assert self.longestSubarray([5, 2, 7, 9, 16]) == 5
        assert self.longestSubarray([1000000000, 1000000000, 1000000000]) == 2
